# ziona-zyy/indobertweet-app-feedback-ewallet

## Resumen

IndoBERTweet para clasificación de feedback de usuarios de aplicaciones de monedero electrónico es un modelo de clasificación de texto en indonesio, resultado del ajuste fino de `indolem/indobertweet-base-uncased` sobre reseñas de Google Play de cuatro carteras digitales (DANA, GoPay, OVO y ShopeePay). Lo desarrolla la usuaria ziona-zyy en el contexto de un proyecto académico de la asignatura de PLN (Grupo 2), con el objetivo de enrutar automáticamente el feedback de usuarios hacia cinco categorías: petición de funcionalidad, error de aplicación, diseño de interfaz, rendimiento y seguridad.

El modelo resuelve un problema concreto de triaje de opiniones: en lugar de que un equipo de producto lea manualmente miles de reseñas, el clasificador asigna cada una a una categoría accionable. Con 110,5 millones de parámetros y una ventana de 128 tokens, es un modelo compacto pensado para inferencia barata (unos 73 ms por reseña en CPU con dos hilos) y despliegue sencillo en pipelines de análisis de reseñas.

Es relevante por su enfoque metodológico cuidadoso: partición con StratifiedGroupKFold para evitar fugas de reseñas duplicadas, comparación contra baselines clásicos (SVM con TF-IDF, BiLSTM con FastText) y contra IndoBERT base, y un conjunto de test manual de 260 ejemplos revisados a mano. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), fine-tuning de `indolem/indobertweet-base-uncased` |
| Parámetros totales | 110.562.053 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrada en entrenamiento e inferencia) |
| Tipos de cuantización | no disponible (pesos en safetensors fp32; admite cuantización estándar de transformers/BERT, no documentada por el autor) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB; tamaño del modelo 443 MB) |

## Arquitectura y entrenamiento

El modelo es un BERT base (12 capas, 768 dimensiones ocultas) adaptado al indonesio mediante el preentrenamiento de IndoBERTweet, que combina texto formal e informal de redes sociales. Sobre esa base se añade una cabeza de clasificación de secuencia con cinco etiquetas. La entrada se limita a 128 tokens y se aplica un preprocesado ligero (`clean_light`) que normaliza Unicode NFKC, elimina URLs, HTML y emojis, pasa a minúsculas y colapsa caracteres repetidos.

El ajuste fino usó 18.901 reseñas de entrenamiento, 2.708 de validación y 5.652 de test, etiquetadas primero por reglas de palabras clave y corregidas manualmente, con partición StratifiedGroupKFold agrupando por texto limpio para evitar que reseñas idénticas cayeran en splits distintos. Se entrenó con AdamW (lr 2e-5, weight decay 0,01), scheduler lineal con warmup del 10 %, batch de 32, cross-entropy con pesos de clase equilibrados, fp16 en una Tesla T4 y early stopping sobre F1 macro de validación (mejor epoch: 4, de un máximo de 5). El autor reporta una auditoría que estima un 6,9 % de etiquetas aún incorrectas en el dataset, concentradas en la frontera entre error de aplicación y rendimiento.

## Capacidades

- Clasificación de texto multietiqueta a nivel de documento en indonesio, con cinco categorías de feedback de usuario.
- Salida de probabilidades por clase; la aplicación de referencia muestra una segunda etiqueta como "también relacionada" si su probabilidad supera 0,30.
- Manejo de texto informal de reseñas de tienda de aplicaciones (abreviaturas, repeticiones, emojis tras el preprocesado).
- Inferencia rápida en CPU (unos 73 ms por reseña con dos hilos), apta para procesamiento por lotes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al indonesio; no se ha evaluado en otros idiomas.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Triaje automático de reseñas en Google Play: el modelo clasifica cada nueva reseña de DANA, GoPay, OVO o ShopeePay en una de las cinco categorías, permitiendo enrutar los bugs y problemas de seguridad a los equipos correspondientes de forma inmediata.
- Monitorización de sentimiento operativo por categoría: agregando las predicciones por semana se obtiene una serie temporal de incidencias de rendimiento o seguridad, útil para detectar regresiones tras un despliegue.
- Priorización de tickets de soporte: las reseñas clasificadas como "Bug Aplicación" o "Keamanan Aplicación" pueden escalarse automáticamente con mayor prioridad que las peticiones de funcionalidad.
- Análisis de producto y roadmap: las reseñas de "Permintaan Fitur" se agrupan para alimentar la planificación de nuevas funcionalidades con evidencia cuantitativa del volumen de demanda.
- Investigación académica en PLN indonesio: sirve como baseline reproducible para experimentos de clasificación de feedback con particiones agrupadas y test manual.
- Filtrado previo en pipelines de moderación o encuestas: descarta o etiqueta reseñas irrelevantes antes de pasarlas a modelos más costosos o a revisión humana.
- Integración en cuadros de mando de atención al cliente: con la latencia de 73 ms en CPU, puede desplegarse en un endpoint ligero que clasifique en tiempo real cada reseña entrante.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). F1 macro sobre el mismo split para todos los modelos:

| Modelo | Validación | Test | Test manual |
|---|---|---|---|
| IndoBERTweet base (este modelo) | 0,9489 | 0,9378 | 0,9360 |
| IndoBERT base p1 (comparación) | 0,9468 | 0,9411 | 0,9403 |
| Linear SVM + TF-IDF palabras | 0,9396 | 0,9317 | 0,9059 |
| BiLSTM + FastText | 0,9332 | 0,9225 | 0,9125 |

Accuracy en test: 0,9448. Estabilidad con tres semillas (42, 43, 44): F1 de test 0,9411 ± 0,0042. El autor señala que IndoBERTweet e IndoBERT base son estadísticamente equivalentes (la diferencia es menor que la variación entre semillas) y que se eligió IndoBERTweet por su mayor F1 de validación.

F1 por etiqueta en test:

| Etiqueta | Precision | Recall | F1 | Muestras |
|---|---|---|---|---|
| Permintaan Fitur | 0,9414 | 0,9647 | 0,9529 | 283 |
| Bug Aplikasi | 0,9631 | 0,9538 | 0,9584 | 3.503 |
| Desain Antarmuka | 0,9500 | 0,8986 | 0,9236 | 148 |
| Performa Aplikasi | 0,8848 | 0,9172 | 0,9007 | 1.147 |
| Keamanan Aplikasi | 0,9592 | 0,9475 | 0,9533 | 571 |

## Requisitos de hardware

- VRAM para inferencia: menos de 1 GB en fp32 (443 MB de pesos más activaciones); en fp16 o cuantización de 8 bits, por debajo de 500 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una Tesla T4. Para producción basta con CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en Raspberry Pi para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (el repo está marcado como compatible con endpoints), ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte el modelo.
- Latencia: unos 73 ms por reseña en CPU con dos hilos, según el autor. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 test (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IndoBERTweet fine-tuned) | 110,6 M | 128 | 0,9378 | Apache 2.0 | Hugging Face |
| IndoBERT base p1 fine-tuned (comparación del autor) | ~124 M | 512 | 0,9411 | no disponible en la información | no disponible |
| Linear SVM + TF-IDF | no aplica | no aplica | 0,9317 | no aplica | reproducible con el repo del autor |
| BiLSTM + FastText | ~variable | no aplica | 0,9225 | no aplica | reproducible con el repo del autor |

No se dispone de comparación con otros clasificadores de feedback de carteras digitales en indonesio publicados en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con reseñas de DANA, GoPay, OVO y ShopeePay; su comportamiento en reseñas de otras aplicaciones no se ha evaluado.
- Las reseñas que abordan dos temas reciben una sola etiqueta; la confusión más frecuente es entre error de aplicación y rendimiento.
- El autor estima que alrededor del 6,9 % de las etiquetas del dataset siguen siendo incorrectas, lo que introduce ruido en las métricas y en el modelo.
- Ventana de contexto de solo 128 tokens: reseñas largas se truncan y pueden perder información relevante.
- Solo indonesio; no se ha validado en otros idiomas ni en variantes regionales.
- Riesgo de alucinación bajo en una tarea de clasificación, pero las predicciones de baja confianza deben tratarse con cautela y, idealmente, revisarse manualmente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base IndoBERTweet tiene su propia licencia que conviene verificar antes de un despliegue en producción.
- El modelo se creó en un contexto académico y no se ha sometido a pruebas de sesgo o robustez adversarial documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ziona-zyy/indobertweet-app-feedback-ewallet
- Modelo base: https://huggingface.co/indolem/indobertweet-base-uncased
- Repositorio del proyecto: https://github.com/zhafrandzaky/app-feedback-classifier
- Notebook de entrenamiento: `notebooks/07_indobert.ipynb` (Kaggle `07-indobert-app-feedback`, Save Version v2)
