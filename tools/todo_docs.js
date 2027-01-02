// Build a Word copy of TODO.md: node tools/todo_docs.js TODO.md "Little Summit Labs To-Do <date>.docx"
// Usually run through tools/todo_docs.sh, which also makes the PDF.
// House style (keep unless Nathan says otherwise): US Letter, 0.5" margins all round,
// who tags as coloured chips, "Done when" lines shaded, footer with the Last updated date.
// Bold lead words come from TODO.md itself: start each item with **Project: task**.
// Needs the docx package (npm install --no-save docx@9).
const fs=require('fs');
const d=require('docx');
const {Document,Packer,Paragraph,TextRun,HeadingLevel,AlignmentType,LevelFormat,Footer,PageNumber,BorderStyle,ExternalHyperlink}=d;
const src=fs.readFileSync(process.argv[2],'utf8').split('\n');
const WHO={'🧑':'You','🤖':'Claude','🤝':'Both'};
const ACC='3B3A8F';
function runs(text,base={}){
  // who tags
  let who=[];
  text=text.replace(/\s*(🧑|🤖|🤝)/g,(m,e)=>{if(!who.includes(WHO[e]))who.push(WHO[e]);return ''});
  const out=[];
  const re=/(\[[^\]]+\]\([^)]+\)|\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*|https?:\/\/[^\s),]+)/g;
  let i=0,m;
  while((m=re.exec(text))){
    if(m.index>i) out.push(new TextRun({text:text.slice(i,m.index),...base}));
    const t=m[0];
    if(t.startsWith('[')){ // Markdown link: relative paths point at the repo on GitHub
      const [,label,href]=t.match(/^\[([^\]]+)\]\(([^)]+)\)$/);
      const url=/^https?:/.test(href)?href:'https://github.com/nmuschin/littlesummitlabs/blob/main/'+href;
      const code=label.startsWith('`')&&label.endsWith('`');
      out.push(new ExternalHyperlink({link:url,children:[new TextRun({text:code?label.slice(1,-1):label,style:'Hyperlink',...(code?{font:'Consolas',size:19}:{}),...base})]}));
    }
    else if(t.startsWith('**')) out.push(...inner(t.slice(2,-2),{...base,bold:true}));
    else if(t.startsWith('`')) out.push(new TextRun({text:t.slice(1,-1),font:'Consolas',size:19,...(base.bold?{bold:true}:{})}));
    else if(t.startsWith('*')) out.push(new TextRun({text:t.slice(1,-1),italics:true,...base}));
    else out.push(new ExternalHyperlink({link:t,children:[new TextRun({text:t,style:'Hyperlink',...base})]}));
    i=m.index+t.length;
  }
  if(i<text.length) out.push(new TextRun({text:text.slice(i),...base}));
  return {out,who};
}
function inner(t,base){ // code inside bold
  return t.split(/(`[^`]+`)/).filter(Boolean).map(p=>p.startsWith('`')?new TextRun({text:p.slice(1,-1),font:'Consolas',size:19,bold:true}):new TextRun({text:p,...base}));
}
function whoRun(w){if(Array.isArray(w))return w.flatMap(x=>whoRun(x));const who=w;return who?[new TextRun({text:'  '}),new TextRun({text:who.toUpperCase(),bold:true,size:15,color:'FFFFFF',shading:{type:d.ShadingType.CLEAR,fill:{You:'B5562B',Claude:'3B3A8F',Both:'2E7D5B'}[who],color:'auto'}})]:[]}
const kids=[];
for(let raw of src){
  const line=raw.trimEnd();
  if(!line.trim()) continue;
  if(line==='---'){kids.push(new Paragraph({border:{bottom:{style:BorderStyle.SINGLE,size:6,color:'BBBBBB',space:1}},spacing:{after:120}}));continue;}
  let m;
  if((m=line.match(/^# (.*)/))){kids.push(new Paragraph({heading:HeadingLevel.TITLE,children:[new TextRun(m[1])]}));continue;}
  if((m=line.match(/^## (.*)/))){kids.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:runs(m[1]).out}));continue;}
  if((m=line.match(/^### (.*)/))){kids.push(new Paragraph({heading:HeadingLevel.HEADING_2,children:runs(m[1]).out}));continue;}
  if((m=line.match(/^- \[ \] (.*)/))){const r=runs(m[1]);kids.push(new Paragraph({numbering:{reference:'box',level:0},spacing:{after:80},children:[...r.out,...whoRun(r.who)]}));continue;}
  if((m=line.match(/^- (.*)/))){const r=runs(m[1]);kids.push(new Paragraph({numbering:{reference:'dot',level:0},spacing:{after:60},children:[...r.out,...whoRun(r.who)]}));continue;}
  // Who-does-it legend line
  if(line.startsWith('**Who does it:**')){
    kids.push(new Paragraph({spacing:{after:120},children:[new TextRun({text:'Who does it: ',bold:true}),...whoRun('You'),new TextRun(' Apple portal, App Store Connect, Xcode, devices, dashboards   '),...whoRun('Claude'),new TextRun(' in a session   '),...whoRun('Both'),new TextRun(' Claude prepares, you finish')]}));continue;}
  const r=runs(line);
  const isDone=line.startsWith('**Done when:**');
  kids.push(new Paragraph({spacing:{after:120,before:isDone?60:0},shading:isDone?{type:d.ShadingType.CLEAR,fill:'EEEEF7',color:'auto'}:undefined,children:r.out}));
}
const doc=new Document({
  creator:'Little Summit Labs',title:'Little Summit Labs — to-do list',
  styles:{default:{document:{run:{font:'Arial',size:21}}},
    paragraphStyles:[
      {id:'Title',name:'Title',basedOn:'Normal',run:{font:'Arial',size:40,bold:true,color:ACC},paragraph:{spacing:{before:0,after:160},keepNext:true}},
      {id:'Heading1',name:'Heading 1',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:'Arial',size:30,bold:true,color:ACC},paragraph:{spacing:{before:320,after:140},keepNext:true,outlineLevel:0}},
      {id:'Heading2',name:'Heading 2',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:'Arial',size:24,bold:true,color:'222222'},paragraph:{spacing:{before:240,after:100},keepNext:true,outlineLevel:1,border:{bottom:{style:BorderStyle.SINGLE,size:4,color:'D8D8E8',space:2}}}},
    ]},
  numbering:{config:[
    {reference:'box',levels:[{level:0,format:LevelFormat.BULLET,text:'☐',alignment:AlignmentType.LEFT,style:{run:{font:'DejaVu Sans'},paragraph:{indent:{left:400,hanging:300}}}}]},
    {reference:'dot',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:400,hanging:260}}}}]}]},
  sections:[{properties:{page:{size:{width:12240,height:15840},margin:{top:720,bottom:720,left:720,right:720}}},
    footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.RIGHT,children:[new TextRun({text:'Little Summit Labs to-do · updated '+(src.join('\n').match(/Last updated (\d{4}-\d{2}-\d{2})/)||[,''])[1]+' · page ',size:16,color:'888888'}),new TextRun({children:[PageNumber.CURRENT],size:16,color:'888888'})]})]})},
    children:kids}]});
Packer.toBuffer(doc).then(b=>fs.writeFileSync(process.argv[3],b));
