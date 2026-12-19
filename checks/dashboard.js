const fs=require('fs'),assert=require('assert'),vm=require('vm')
const items={},messages=[]
class E{
 constructor(){this.children=[];this.dataset={};this.style={};this.classList={toggle(){}}}
 append(...x){this.children.push(...x)}
 replaceChildren(...x){this.children=x}
 add(x){this.append(x)}
 get length(){return this.children.length}
}
let snapshot={languages:[['te','Telugu']],language:'te',mode:'Assistant',level:20,history:[['user','now','hello']],providers:[['Groq','speech',true]],examples:['test']}
const context={document:{getElementById:id=>items[id]??=new E(),querySelectorAll:()=>[],createElement:()=>new E(),querySelector:()=>items.form??=new E(),createTextNode:t=>t},location:{hash:'#token'},sessionStorage:{},history:{replaceState(){}},Option:E,fetch:async(u,o)=>{messages.push(JSON.parse(o.body));return {ok:true,json:async()=>snapshot}},setTimeout:()=>{}}
vm.runInNewContext(fs.readFileSync('panel.html','utf8').split('<script>')[1].split('</script>')[0],context)
setImmediate(async()=>{assert.equal(items.feed.length,1);assert.equal(items.chips.length,3);context.document.getElementById('request').value='Open tab five';await items.form.onsubmit({preventDefault(){}});items.stop.onclick();assert.deepStrictEqual(messages,[['state',''],['submit','Open tab five'],['stop','']]);console.log('JS dashboard simulation passed')})
