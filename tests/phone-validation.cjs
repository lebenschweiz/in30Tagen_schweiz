const {readFileSync}=require('node:fs');const vm=require('node:vm');const assert=require('node:assert/strict');
const base=__dirname+'/../community/';
const context={document:{querySelectorAll:()=>[],addEventListener:()=>{}},console};context.window=context;vm.createContext(context);
vm.runInContext(readFileSync(base+'vendor/libphonenumber-mobile-1.13.19.js','utf8'),context);
vm.runInContext(readFileSync(base+'phone.js','utf8'),context);
const P=context.LPPhone;
for(const [input,expected] of [
 ['+41 79 123 45 67','+41791234567'],['079 123 45 67','+41791234567'],['0041 79 123 45 67','+41791234567'],
 ['+49 (0)151 23456789','+4915123456789'],['0151 23456789','+4915123456789'],['+49 170 1234567','+491701234567'],
 ['+43 664 1234567','+436641234567'],['0664 1234567','+436641234567'],['+352 621 123 456','+352621123456'],['621 123 456','+352621123456']
]) assert.equal(P.required(input).value,expected,input);
for(const bad of ['','+49','0041','123','+41 44 123 45 67','+49 30 12345678','+49 151 abc 23456789','+49 151 2345678','+41 79 123 45 678','+41 79 0000000','+49 151 00000000','+33 612345678','+49 151 23456789 ext 3','++4915123456789']) assert.equal(P.required(bad).ok,false,bad);
assert.equal(P.check('').ok,true);
console.log('25 phone checks passed');
