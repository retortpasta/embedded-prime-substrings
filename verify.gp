\\ Run from the repository root with gp -fq verify.gp.
\\ isprime() runs a rigorous primality test. ispseudoprime() only prefilters.
verify(s) = {
  my(chars=Vecsmall(s), n=#chars, found=Map(), total=0);
  if(n < 1 || chars[1] < 49 || chars[1] > 57, error("Invalid leading digit"));
  for(i=1,n,if(chars[i]<48 || chars[i]>57,error("Invalid character")));
  for(i=1,n,
    if(chars[i]==48,next);
    my(v=0);
    for(j=i,n,
      v=10*v+chars[j]-48;
      if(v<2 || mapisdefined(found,v), next);
      if(ispseudoprime(v),
         if(isprime(v),mapput(found,v,1);total++)
      );
    );
  );
  print(n," digits, ",total," distinct prime substrings, versus 6n = ",6*n);
  if(n != 162 || total != 973 || total <= 6*n, error("Unexpected result"));
}
iferr(verify(readstr("witness.txt")[1]),E,print("Verification failed: ",E);quit(1));
quit(0);
