import sys,time,os
n=sys.argv[1]; time.sleep(2); os.makedirs('done',exist_ok=True)
open(f'done/{n}.txt','w').write('ok '+time.strftime('%H:%M:%S')); print('done',n)
