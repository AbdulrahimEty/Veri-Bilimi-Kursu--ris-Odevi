🌸 Iris Species Classification
Selam! Bu repo, Atıl Samancıoğlu'nun Udemy Veri Bilimi kursu (Bölüm 44) kapsamında 
hazırladığım Iris sınıflandırma ödevini içeriyor. 

🧐 Neler Yaptım?
Bu projede amacım, üç farklı çiçeği (Setosa, Versicolor, 
Virginica) birbirinden en doğru ayıran algoritmayı bulmaktı. İşte izlediğim yol:

Veri Hazırlığı: Veri setindeki gereksiz Id kolonunu hemen eledim (çünkü tahmin gücü yok).

Seri Üretim (Automation): Her model için ayrı ayrı kod yazmak yerine bir models sözlüğü kurdum. 
Bu sayede modelleri tek bir döngüde (for loop) koşturarak zaman kazandım.

El İşçiliği Fonksiyonu: Sonuçları her seferinde manuel yazdırmamak için calculate_matrix adında bir 
fonksiyon yazdım. Bu fonksiyon sayesinde her modelin başarısını (Accuracy, Precision, Recall) 
standart bir formatta görebiliyorum.

🧠 Kullandığım Algoritmalar
Hangi modelin daha "akıllı" olduğunu görmek için şu üçlüyü kapıştırdım:

Logistic Regression: Sınıflandırmanın emektarı.

Support Vector Machine (SVC): Karmaşık sınırları çizmede usta.

Gaussian Naive Bayes: Olasılık tabanlı, hızlı ve etkili.