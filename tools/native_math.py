"""Small build-time TeX subset to native, selectable MathML; no image or client dependency."""
import re,html
E=html.escape
SYMS={'in':'∈','times':'×','perp':'⊥','cup':'∪','cap':'∩','subseteq':'⊆','subset':'⊂','neq':'≠','leq':'≤','geq':'≥','pm':'±','approx':'≈','cdot':'·','Rightarrow':'⇒','emptyset':'∅','lambda':'λ','Lambda':'Λ','beta':'β','infty':'∞','ldots':'…','cdots':'⋯','vdots':'⋮','ddots':'⋱'}
class Parser:
 def __init__(self,s):self.ts=re.findall(r'\\[A-Za-z]+|\\.|\d+(?:\.\d+)?|[^\s]',str(s));self.i=0
 def group(self):
  if self.i<len(self.ts) and self.ts[self.i]=='{':
   self.i+=1;out=self.seq('}');self.i+=1;return '<mrow>'+out+'</mrow>'
  return self.atom()
 def atom(self):
  tok=self.ts[self.i];self.i+=1
  if tok=='{':
   out=self.seq('}');self.i+=1;return '<mrow>'+out+'</mrow>'
  if tok in [r'\mathbf',r'\mathbb',r'\mathcal',r'\mathrm',r'\operatorname']:
   variant={r'\mathbf':'bold',r'\mathbb':'double-struck',r'\mathcal':'script',r'\mathrm':'normal',r'\operatorname':'normal'}[tok]
   g=self.group();text=re.sub('<[^>]+>','',g);return '<mi mathvariant="'+variant+'">'+text+'</mi>'
  if tok==r'\frac':return '<mfrac>'+self.group()+self.group()+'</mfrac>'
  if tok==r'\sqrt':return '<msqrt>'+self.group()+'</msqrt>'
  if tok in [r'\hat',r'\bar']:
   return '<mover accent="true">'+self.group()+'<mo>'+('^' if tok==r'\hat' else '¯')+'</mo></mover>'
  if tok in [r'\left',r'\right']:return self.atom()
  if tok==r'\,':return '<mspace width=".15em"/>'
  if tok.startswith('\\'):
   key=tok[1:]
   if key in SYMS:
    v=SYMS[key];return ('<mi>'+v+'</mi>') if key in ['lambda','Lambda','beta'] else '<mo>'+v+'</mo>'
   if key in ['{','}']:return '<mo stretchy="true">'+E(key)+'</mo>'
   raise ValueError('Unknown math command '+tok)
  if re.fullmatch(r'\d+(?:\.\d+)?',tok):return '<mn>'+tok+'</mn>'
  if tok=='T':return '<mi mathvariant="normal">T</mi>'
  if tok.isalpha():return '<mi>'+E(tok)+'</mi>'
  return '<mo>'+E('−' if tok=='-' else tok)+'</mo>'
 def seq(self,end=None):
  out=[]
  while self.i<len(self.ts) and self.ts[self.i]!=end:
   a=self.atom();sub=sup=None
   while self.i<len(self.ts) and self.ts[self.i] in ['_','^']:
    op=self.ts[self.i];self.i+=1;g=self.group()
    if op=='_':sub=g
    else:sup=g
   if sub and sup:a='<msubsup>'+a+sub+sup+'</msubsup>'
   elif sub:a='<msub>'+a+sub+'</msub>'
   elif sup:a='<msup>'+a+sup+'</msup>'
   out.append(a)
  return ''.join(out)
def body(s):return Parser(s).seq()
def m(s):return '<math xmlns="http://www.w3.org/1998/Math/MathML" class="native-math" aria-label="'+E(str(s),quote=True)+'"><mrow>'+body(s)+'</mrow></math>'
def matrix(rows):
 assert rows and all(len(r)==len(rows[0]) for r in rows)
 return '<math xmlns="http://www.w3.org/1998/Math/MathML" class="native-math native-matrix" data-rows="'+str(len(rows))+'" data-cols="'+str(len(rows[0]))+'"><mrow><mo stretchy="true" fence="true">[</mo><mtable columnalign="center" rowspacing=".15em" columnspacing=".7em">'+''.join('<mtr>'+''.join('<mtd><mrow>'+body(v)+'</mrow></mtd>' for v in row)+'</mtr>' for row in rows)+'</mtable><mo stretchy="true" fence="true">]</mo></mrow></math>'
def v(*xs):return matrix([[str(x)] for x in xs])
def vs(*vectors):
 parts=[]
 for xs in vectors:
  mm=v(*xs);parts.append(re.sub(r'^<math[^>]*>|</math>$','',mm))
 return '<math xmlns="http://www.w3.org/1998/Math/MathML" class="native-math"><mrow><mo stretchy="true" fence="true">{</mo>'+('<mo>,</mo>'.join(parts))+'<mo stretchy="true" fence="true">}</mo></mrow></math>'

def R(n):return m(r'\mathbb{R}^{'+str(n)+'}')
