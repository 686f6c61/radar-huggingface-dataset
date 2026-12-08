# ziona-zyy/indobertweet-app-feedback-ewallet

## Resumen

IndoBERTweet para clasificación de feedback de aplicaciones de monedero electrónico (e-wallet) es un modelo de clasificación de texto en indonesio, resultado del ajuste fino (fine-tuning) de `indolem/indobertweet-base-uncased` sobre reseñas de Google Play de cuatro monederos digitales: DANA, GoPay, OVO y ShopeePay. Lo desarrolla la usuaria de Hugging Face ziona-zyy en el contexto de un proyecto académico de la asignatura de Procesamiento de Lenguaje Natural (Praktikum NLP, Grupo 2), con el caso de estudio "Clasificación de feedback de usuarios para el desarrollo de aplicaciones digitales".

El modelo resuelve una tarea de clasificación monolabel en cinco categorías de feedback: solicitud de funcionalidad, error de la aplicación, diseño de interfaz, rendimiento de la aplicación y seguridad de la aplicación. Emplea una arquitectura BERT base con 110,5 millones de parámetros y una longitud máxima de entrada de 128 tokens, suficiente para reseñas de tienda de aplicaciones, que suelen ser breves.

Su relevancia es acotada pero concreta: ofrece una línea base reproducible y bien documentada para el triaje automático de reseñas de usuarios en indonesio, un idioma con menos recursos que el inglés, con métricas declaradas de F1 macro de 0,9378 y accuracy de 0,9448 sobre el conjunto de prueba. La licencia Apache 2.0 facilita su reutilización comercial, aunque su dominio de aplicación está restringido a reseñas de monederos electrónicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), fine-tuning para clasificación de secuencias |
| Parámetros totales | 110.562.053 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrada en entrenamiento e inferencia) |
| Tipos de cuantización | No disponible (se distribuyen pesos safetensors y ONNX; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de IndoBERTweet base uncased, un encoder BERT base adaptado al indonesio mediante preentrenamiento sobre tuits, y se ajusta para clasificación de secuencias con una cabeza lineal de cinco clases. La entrada se compone de texto de reseña sometido a una limpieza ligera (`clean_light`): normalización Unicode NFKC, eliminación de URL, HTML y emojis, conversión a minúsculas, reducción de caracteres repetidos y colapso de espacios. La longitud máxima es de 128 tokens.

El conjunto de datos procede de reseñas de Google Play de DANA, GoPay, OVO y ShopeePay, etiquetadas inicialmente con reglas de palabras clave y corregidas manualmente. La partición emplea StratifiedGroupKFold con el texto limpio como grupo, evitando fugas de reseñas idénticas entre conjuntos: 18.901 ejemplos de entrenamiento, 2.708 de validación y 5.652 de prueba, más un subconjunto manual de 260 ejemplos revisados uno a uno y equilibrado por clase. El entrenamiento usa AdamW con learning rate 2e-5, weight decay 0,01, scheduler lineal con warmup del 10 por ciento, batch size 32, hasta 5 épocas con early stopping sobre F1 macro de validación (mejor época: la 4), pérdida cross-entropy con pesos de clase equilibrados, en una GPU Tesla T4 con precisión mixta fp16. No se documenta RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Clasificación de texto monolabel en cinco categorías de feedback de usuario: solicitud de funcionalidad, error de aplicación, diseño de interfaz, rendimiento y seguridad.
- Salida de probabilidades por clase, lo que permite mostrar una segunda etiqueta como "también relacionada" si su probabilidad alcanza 0,30.
- Procesamiento de reseñas en indonesio informal, con limpieza previa para URL, HTML, emojis y repeticiones.
- Inferencia rápida en CPU: aproximadamente 73 ms por reseña con 2 hilos.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento; es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingüe limitada al indonesio; no se ha evaluado en otros idiomas.

## Casos de uso

- Triaje automático de reseñas en Google Play para monederos electrónicos: el modelo asigna cada reseña a una de las cinco categorías, permitiendo enrutar incidencias de seguridad o errores críticos a los equipos correspondientes y agrupar solicitudes de funcionalidad para priorización de producto.
- Monitorización de la percepción de rendimiento: las reseñas clasificadas como "rendimiento de la aplicación" permiten correlacionar quejas de lentitud con despliegues o picos de carga, usando la probabilidad de clase como señal de confianza.
- Detección temprana de problemas de seguridad: la categoría de seguridad (F1 0,9533) facilita alertar sobre reseñas que mencionan cuentas comprometidas o saldos desaparecidos, con revisión humana posterior.
- Análisis de voz del cliente en soporte: integrado en un pipeline que procese tickets o encuestas en indonesio, el modelo etiqueta el motivo principal y reduce el tiempo de clasificación manual.
- Investigación académica y docencia: sirve como línea base reproducible (código en GitHub, notebook en Kaggle) para comparar con SVM, BiLSTM o IndoBERT en tareas de clasificación de feedback.
- Prototipado de asistentes de feedback para otras apps: aunque no se ha validado fuera de monederos, puede adaptarse mediante fine-tuning adicional con datos propios, dado que los pesos están en safetensors y la licencia Apache 2.0 lo permite.
- Despliegue en entornos con recursos limitados: su tamaño de 443 MB y su latencia en CPU lo hacen apto para servicios ligeros o edge sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | F1 macro validación | F1 macro prueba | F1 macro test manual |
|---|---|---|---|
| IndoBERTweet base (este modelo) | 0,9489 | 0,9378 | 0,9360 |
| IndoBERT base p1 (comparativa) | 0,9468 | 0,9411 | 0,9403 |
| Linear SVM + TF-IDF palabra | 0,9396 | 0,9317 | 0,9059 |
| BiLSTM + FastText | 0,9332 | 0,9225 | 0,9125 |

Accuracy en prueba: 0,9448. Estabilidad con tres semillas (42, 43, 44): F1 de prueba 0,9411 +/- 0,0042.

F1 por etiqueta en el conjunto de prueba:

| Etiqueta | Precision | Recall | F1 | Ejemplos |
|---|---|---|---|---|
| Solicitud de funcionalidad | 0,9414 | 0,9647 | 0,9529 | 283 |
| Error de aplicación | 0,9631 | 0,9538 | 0,9584 | 3.503 |
| Diseño de interfaz | 0,9500 | 0,8986 | 0,9236 | 148 |
| Rendimiento de aplicación | 0,8848 | 0,9172 | 0,9007 | 1.147 |
| Seguridad de aplicación | 0,9592 | 0,9475 | 0,9533 | 571 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones; en fp16, alrededor de 0,25 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para lotes grandes, una T4, RTX 3060 o superior es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (hay pesos ONNX en el repositorio), Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`), y servidores de inferencia compatibles con Hugging Face Endpoints.
- Latencia y throughput: aproximadamente 73 ms por reseña en CPU con 2 hilos. El throughput en GPU no está documentado, pero por el tamaño del modelo se espera del orden de cientos a miles de predicciones por segundo en una T4 con batch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 macro prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ziona-zyy/indobertweet-app-feedback-ewallet | 110,5 M | 128 | 0,9378 | Apache 2.0 | Hugging Face |
| indolem/indobertweet-base-uncased (base) | 110,5 M | 512 (BERT base) | No aplica (no ajustado a esta tarea) | No disponible en la información | Hugging Face |
| IndoBERT base p1 (comparativa del autor) | No disponible | No disponible | 0,9411 | No disponible | No disponible |
| Linear SVM + TF-IDF | No aplica | No aplica | 0,9317 | No aplica | Implementación propia |

## Limitaciones y advertencias

- Entrenado exclusivamente con reseñas de cuatro monederos electrónicos (DANA, GoPay, OVO, ShopeePay); su rendimiento en reseñas de otras categorías de aplicaciones no se ha evaluado.
- Las reseñas que abordan dos temas reciben una sola etiqueta; la model card indica que el par más confundido es Error de aplicación y Rendimiento de aplicación.
- El autor reporta que alrededor del 6,9 por ciento de las etiquetas del conjunto de datos siguen siendo incorrectas tras la auditoría, lo que introduce ruido en las métricas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en casos límite, especialmente en la clase de rendimiento (F1 0,9007, la más baja).
- Limitación de idioma: solo indonesio; no se ha probado en malayo, inglés ni en mezclas de código.
- Longitud máxima de 128 tokens: reseñas largas se truncan y pueden perder información relevante.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base IndoBERTweet puede tener condiciones propias que conviene revisar antes de producción.
- Modelo de proyecto académico con 40 descargas y 1 like en el momento de la consulta; no hay validación independiente de las métricas declaradas (marcadas como no verificadas).

## Enlaces

- Hugging Face: https://huggingface.co/ziona-zyy/indobertweet-app-feedback-ewallet
- Modelo base: https://huggingface.co/indolem/indobertweet-base-uncased
- Repositorio de código: https://github.com/zhafrandzaky/app-feedback-classifier
- Notebook de entrenamiento: `notebooks/07_indobert.ipynb` en el repositorio anterior (Kaggle `07-indobert-app-feedback`, Save Version v2)
