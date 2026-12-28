# The big user flow diagram as SVG
X=[230,450,720,940,1150]; Y={'s':62,'p':166,'b':270,'f':374}; W,H=160,62
N=[('s1',0,'s','Adds the stock','file, photo or sheet'),('p1',0,'p','Reads the list','shows the days left'),('s2',1,'s','Chooses the lots','and who sees them'),
('p2',1,'p','Sends the offer','to one buyer group'),('b1',1,'b','Checks the lot','and makes a bid'),('p3',2,'p','Collects the bids','side by side'),
('s3',2,'s','Accepts a bid','or answers it'),('p4',3,'p','Writes the deal','ready to sign'),('b2',3,'b','Signs online','both sides sign'),('b3',4,'b','Gets the goods','pickup or delivery'),
('p5',4,'p','Keeps the record','bids, papers, notes'),('f1',2,'f','Gets the rest','cases with no buyer')]
R={'s1':'s','s2':'s','s3':'s','p1':'s','p2':'s b','p3':'s b f','p4':'s b','b1':'b','b2':'b','b3':'b','p5':'s b f','f1':'f'}
E=[('s','M230 93V135'),('s','M310 166H342V62H370'),('s','M450 93V135'),('s b','M450 197V239'),('b','M530 270H680V197'),('s','M720 135V93'),('s','M800 62H940V135'),('b','M940 197V239'),('b','M1020 270H1070'),('s b','M1150 239V197')]
D=[('s','M640 166H530'),('f','M760 197V343')]
def svg():
    o='<svg viewBox="0 0 1240 436" role="img" aria-labelledby="dt dd"><title id="dt">User flow</title><desc id="dd">The supplier adds stock and chooses lots. Surplus sends the offer to one buyer group. Buyers bid, the supplier accepts, both sign online, and the buyer gets the goods. Without a sale the next group gets the offer. Cases with no buyer go to a food bank.</desc><defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L8 4L0 8z" fill="#123b35"/></marker></defs>'
    for i,(k,n) in enumerate((('s','Supplier'),('p','Surplus'),('b','Buyer'),('f','Food bank'))):
        o+=f'<rect class="lane l{k}" x="0" y="{10+104*i}" width="1240" height="104"/><text class="ln" x="18" y="{Y[k]+6}">{n}</text>'
    for c,l in ((' ',E),(' dash',D)):
        for r,d in l: o+=f'<path class="e{c}" data-r="{r}" d="{d}" marker-end="url(#a)"/>'
    o+='<g data-r="s"><text class="t" x="585" y="154">No sale?</text><text class="t" x="585" y="187">Next group</text></g><g data-r="f"><text class="t" x="770" y="262" style="text-anchor:start">Still some</text><text class="t" x="770" y="280" style="text-anchor:start">left?</text></g>'
    for i,c,l,a,b in N:
        x,y=X[c]-W/2,Y[l]-H/2
        o+=f'<g class="n n{l}" data-r="{R[i]}"><rect x="{x}" y="{y}" width="{W}" height="{H}" rx="7"/><text x="{X[c]}" y="{Y[l]-4}">{a}</text><text class="s" x="{X[c]}" y="{Y[l]+16}">{b}</text></g>'
    return o+'</svg>'
