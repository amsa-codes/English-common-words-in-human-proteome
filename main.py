import words_in_proteome

log_file=open("log_proteome.txt","w")

W= words_in_proteome.read_words("english-common-words.txt")
log_file.write("Le nombre de mots séléctionnés :")
log_file.write(str(len(W))+"\n")

P=words_in_proteome.read_sequences("human-proteome.fasta")
log_file.write("Le nombre de séquences lues :")
log_file.write(str(len(P))+"\n")
log_file.write("La séquence associée à la protéine 095139 :")
log_file.write(P["O95139"])

D=words_in_proteome.search_words_in_proteome(W,P)
m , w =words_in_proteome.find_most_frequent_word(D)
log_file.write("\n"+w+" found in  "+str(m)+" sequences \n")
log_file.write("the percentage of proteome sequences containing this word : "+str( m/len(P)*100)+"\n")

DO=words_in_proteome.occurence_nbr_in_proteome(W,P)
mo , wo =words_in_proteome.find_most_frequent_word(DO)
log_file.write(wo+" found in  "+str(mo)+" sequences")
log_file.close()
