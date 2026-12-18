import re,sys
M="January|February|March|April|May|June|July|August|September|October|November|December"
SUF=r"(e|es|ed|ing|ation|ations|er|ers)"
roots=["organis","prioritis","recognis","authoris","unauthoris","summaris","standardis","serialis","harmonis","utilis","minimis","maximis","finalis","operationalis","characteris","categoris","criticis","customis","optimis","anonymis","pseudonymis","incentivis","centralis","decentralis","scrutinis","normalis","stabilis","specialis","visualis","apologis","emphasis(?=e|ed|es|ing)","realis(?=e\b|ed|es|ing|ation)"]
words={"behaviour":"behavior","behaviours":"behaviors","catalogue":"catalog","catalogues":"catalogs","centre":"center","centres":"centers","defence":"defense","licence":"license","licences":"licenses","modelling":"modeling","signalled":"signaled","signalling":"signaling","labelled":"labeled","labelling":"labeling","travelling":"traveling","cancelled":"canceled","artefact":"artifact","artefacts":"artifacts","judgement":"judgment","judgements":"judgments","programme":"program","programmes":"programs","analyse":"analyze","analysed":"analyzed","analyses":"analyzes","analysing":"analyzing","colour":"color","colours":"colors","favour":"favor","favourable":"favorable","whilst":"while","amongst":"among","towards":"toward","fulfil":"fulfill","enrol":"enroll","ageing":"aging"}
def conv_seg(s):
    for r in roots:
        base=r.split("(")[0]
        s=re.sub(r"\b("+r[0].upper()+r[1:].split("(")[0]+"|"+base+r")(?="+ (r.split("(?=")[1][:-1] if "(?=" in r else SUF)+")", lambda m: m.group(1)[:-1]+"z", s)
    for b,a in words.items():
        s=re.sub(r"\b"+b+r"\b",a,s)
        s=re.sub(r"\b"+b.capitalize()+r"\b",a.capitalize(),s)
    s=re.sub(r"\b(\d{1,2}) ("+M+r") (\d{4})\b",r"\2 \1, \3",s)
    s=re.sub(r"\b(\d{1,2}) ("+M+r")\b",r"\2 \1",s)
    return s
def conv(t):
    parts=re.split(r"(https?://[^\s\"'<>)]+)",t)
    return "".join(p if i%2 else conv_seg(p) for i,p in enumerate(parts))
for fn in sys.argv[1:]:
    t=open(fn).read(); n=conv(t)
    if n!=t: open(fn,"w").write(n); print("updated",fn)
