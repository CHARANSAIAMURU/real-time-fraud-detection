from core import *
TITLE='Real-time fraud detection and decision engine'



def demo(root):
    w=train(dataset()); metrics=accuracy(w,dataset(9,200)); low=score(w,[.05,.05]); high=score(w,[.95,.95]); assert metrics>.90 and low['decision']=='allow' and high['decision']=='review'; (root/'model.json').write_text(json.dumps(w)); return {'held_out_accuracy':metrics,'low_risk':low,'high_risk':high,'dataset':'synthetic'}
