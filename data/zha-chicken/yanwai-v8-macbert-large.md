# zha-chicken/yanwai-v8-macbert-large

## Resumen

Yanwai v8 MacBERT-Large es un modelo de clasificación de texto en chino para análisis pragmático y detección de hostilidad, desarrollado por el autor independiente zha-chicken bajo el paraguas del proyecto Yanwai. Se trata de un fine-tuning del encoder `hfl/chinese-macbert-large` (24 capas, dimensión oculta 1024, 344,9 millones de parámetros) orientado a predecir de forma conjunta cuatro dimensiones desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial. Su nicho es la moderación de comunidades de mensajería instantánea y la protección de menores, por ejemplo en relojes inteligentes infantiles.

El modelo aborda un problema concreto: los filtros léxicos y los LLM de propósito general tienen dificultades para separar agresiones encubiertas (cumplidos con segundas, gaslighting, DARVO, chantaje moral) de comentarios benignos, y generan falsos positivos en contextos ambiguos. Yanwai v8 MacBERT-Large se presenta como un especialista de precisión con cero reglas regex de post-procesado y cero fuga de datos de test, pensado para despliegue en la nube con baja tasa de falsos positivos y también como referencia de la familia de destilados más pequeños (lite, mini, tiny) orientados a edge.

Es relevante ahora porque la familia Yanwai publica comparativas frente a LLM frontera (deepseek-flash) en coste, latencia y privacidad sobre cortes sin fuga de datos, y porque este checkpoint concreto lidera varias pruebas internas de la familia: 8/8 escenarios de simulación de chat y 22/22 pares de contraste de mismo enunciado con distinto contexto (ROC AUC 1.000, cero falsos positivos). La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MacBERT-Large, 24 capas, hidden 1024) con cabezas de clasificación múltiple y codificador fonético dual-stream |
| Parámetros totales | 344.928.889 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 ONNX (usado en benchmarks de la familia); otras cuantizaciones no disponibles |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,4 GB); exportación ONNX mencionada para despliegue edge |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-macbert-large`, un encoder tipo BERT/MacBERT de 24 capas y 1024 dimensiones ocultas, sobre el que se añaden cabezas específicas para cuatro tareas desacopladas: clasificación de emoción subyacente en 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), detección de sarcasmo, detección de hostilidad implícita y detección de hostilidad superficial. La model card menciona una cabeza "reply-pure" y un codificador de secuencia fonética mandarín de doble flujo (`feature_version=9`) para desacoplar la hostilidad superficial de la implícita y capturar homófonos y variantes evasivas. Los buffers de búsqueda fonética están embebidos en `model.safetensors`, de modo que la inferencia no requiere `pypinyin` ni el repositorio de entrenamiento.

El modelo se evalúa en cinco contextos (`standalone`, `social`, `dialogue`, `weibo-irony` y `event`) y la model card declara entrenamiento sin fuga de datos de test, verificado mediante un script de auditoría (`scripts/audit_v6_leakage.py --synth-v8`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; al ser un encoder de clasificación, lo habitual sería fine-tuning supervisado, pero este dato no se confirma.

## Capacidades

- Clasificación de emoción subyacente en 7 clases, orientada a la actitud real y no a la superficie sarcástica.
- Detección de sarcasmo e ironía dependiente de contexto en respuestas, hilos sociales, eventos narrativos y publicaciones de Weibo.
- Detección de hostilidad implícita: manipulación encubierta, cumplidos con segundas, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusión social.
- Detección de hostilidad superficial: insultos directos, amenazas, blasfemias y escarnio público.
- Procesamiento de contexto conversacional: acepta `previous` (turno anterior) y `context` (contexto narrativo) junto al texto a evaluar.
- Procesamiento de texto individual ultracorto, incluida la detección de homófonos y evasiones fonéticas en mandarín.
- Salida con flags y probabilidades por dimensión (por ejemplo `implied_hostility_probability`).
- Capacidad multilingüe: limitada al chino.
- No se mencionan tool calling, function calling, razonamiento multi-paso ni modo thinking; es un modelo de extracción de características y clasificación, no generativo.

## Casos de uso

- Moderación de chats de mensajería instantánea: el modelo clasifica mensajes y respuestas en contexto de conversación para alertar de hostilidad implícita o superficial sin disparar falsos positivos en conversaciones benignas, gracias a su evaluación declarada de 8/8 escenarios con cero alertas benignas.
- Protección de menores en dispositivos vestibles: la variante de este checkpoint sirve como referencia de precisión en la nube para relojes inteligentes infantiles, con detección de exclusión social y manipulación encubierta entre compañeros.
- Detección de ciberacoso a nivel de sesión: con resultados declarados de `SCCD` session top5 AUC 0,9751 y BestF1 0,9350, es adecuado para pipelines que agregan mensajes de un mismo hilo y evalúan el riesgo global.
- Análisis de ironía y sarcasmo en redes sociales: el contexto `weibo-irony` permite estudiar la carga irónica de publicaciones y comentarios para estudios de opinión o investigación de pragmática computacional.
- Filtrado previo a revisión humana en plataformas comunitarias: el modelo actúa como primera capa de triaje con baja tasa de falsos positivos, derivando solo los casos con probabilidad alta a moderadores humanos.
- Investigación en pragmática y seguridad juvenil: los cuatro ejes desacoplados permiten construir datasets etiquetados de emoción subyacente, sarcasmo y hostilidad implícita/superficial con anotación automática asistida.
- Despliegue en la nube con requisitos de privacidad: al ser un modelo pequeño (344,9 M de parámetros) puede ejecutarse en infraestructura propia sin enviar texto de menores a APIs de terceros, a diferencia de los LLM frontera comparados en la model card.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluación zero-shot sobre cortes sin fuga de datos):

| Benchmark | Métrica | Yanwai v8 MacBERT-Large |
|---|---|---|
| Auditoría pragmática ciega (74 preguntas) | Aciertos | 70/74 (94,6 %) |
| Suite H (22 pares mismo enunciado, distinto contexto) | Pares ganados / ROC AUC / FP | 22/22 / 1,000 / 0/22 |
| IM Stream (8 escenarios de chat) | Escenarios superados | 8/8 (100 %, 0 falsos positivos) |
| Suite I (manipulación encubierta PUA) | Aciertos / inversiones de contexto | 22/26 (84,6 %) / 6/6 |
| SCCD (ciberacoso a nivel de sesión) | top5 AUC / BestF1 | 0,9751 / 0,9350 |
| SCCD `social` | AUC | 0,8515 |
| CIRON | Métrica reportada | 0,8877 |
| NLPCC | Métrica reportada | 0,5184 |
| ToxiCloakCN no visto (`base` / `homo_kw` / `homo_full`) | AUC | 0,9238 / 0,8718 / 0,8178 |

Comparativa interna de la familia Yanwai v8 (mismos benchmarks):

| Modelo | Parámetros | SCCD social / Session top5 | ToxiCloakCN no visto (base / homo_kw / homo_full) | IM Stream | Suite H |
|---|---|---|---|---|---|
| yanwai-v8 (24L RoBERTa KD) | 344,9 M | 0,8691 / 0,9731 | 0,9278 / 0,8744 / 0,8305 | 7/8 | 21/22 |
| yanwai-v8-macbert-large | 344,9 M | 0,8515 / 0,9751 | 0,9238 / 0,8718 / 0,8178 | 8/8 (0 FP) | 22/22 (1,000, 0 FP) |
| yanwai-v8-lite | 117,6 M | 0,8671 / 0,9726 | 0,9330 / 0,8710 / 0,8292 | 8/8 (0 FP) | 0,959 |
| yanwai-v8-mini | 55,8 M | 0,8426 / 0,9686 | 0,9304 / 0,8507 / 0,8372 | 8/8 (0 FP) | 22/22 (1,000, 0 FP) |
| yanwai-v8-tiny | 14,0 M | 0,8147 / 0,9595 | 0,8916 / 0,8325 / 0,8190 | 8/8 (0 FP) | 22/22 (0,994) |

La model card también incluye una comparativa frente a `deepseek-flash` en la que `yanwai-v8-tiny` (14 M, INT8) reporta latencia p50 de 2,81 ms por mensaje, coste de 0 dólares en dispositivo o 0,06 dólares en CPU cloud por millón de mensajes y privacidad 100 % local, frente a los costes y latencias del LLM frontera. Esta comparativa está truncada en la información disponible para el resto de filas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 344,9 M de parámetros, en FP32 rondaría 1,4 GB de pesos y en FP16 unos 0,7 GB, más memoria de activaciones; en INT8 ONNX aproximadamente 345 MB.
- GPU recomendadas: no especificadas. Por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090; también puede ejecutarse en CPU, ya que la familia reporta benchmarks en CPU de 4 hilos.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (dato inferido del recuento de parámetros; la model card no lo confirma explícitamente).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código personalizado del modelo), exportación ONNX para edge y, presumiblemente, `vLLM`/`TGI` no aplican al ser un encoder de clasificación; `llama.cpp` y `Ollama` no están soportados al no ser un modelo generativo.
- Latencia y throughput: la familia reporta para `yanwai-v8-lite` INT8 ONNX 16,0 ms p50 en CPU de 4 hilos y para `yanwai-v8-tiny` 2,8 ms p50; para este checkpoint concreto no se publica latencia. La model card lo etiqueta como "Cloud GPU" en la columna de tamaño INT8 ONNX, indicando que su despliegue previsto es en GPU en la nube.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanwai-v8-macbert-large | 344,9 M | No disponible | Suite H 22/22 (AUC 1,000); SCCD session 0,9751; IM Stream 8/8 | Apache 2.0 | Hugging Face |
| yanwai-v8 (RoBERTa KD) | 344,9 M | No disponible | Suite H 21/22; SCCD session 0,9731; IM Stream 7/8 | Apache 2.0 | Hugging Face |
| yanwai-v8-lite | 117,6 M | No disponible | Suite H 0,959; SCCD session 0,9726; IM Stream 8/8 | Apache 2.0 | Hugging Face |
| deepseek-flash (LLM frontera) | No disponible | No disponible | Inferior en varias pruebas de la comparativa según el autor; mayor coste y latencia | No disponible | API |

La comparativa con `deepseek-flash` procede de la model card del autor y debe interpretarse con cautela, ya que está elaborada por el propio desarrollador del modelo. No se dispone de comparaciones independientes con otros detectores de ciberacoso en chino.

## Limitaciones y advertencias

- El modelo solo procesa chino; no soporta otros idiomas.
- Es un encoder de clasificación, no un modelo generativo: no puede usarse para generar respuestas, resumir ni razonar de forma abierta.
- Los benchmarks son internos y autoinformados por el autor; no se han verificado de forma independiente. La comparativa con `deepseek-flash` también es del autor.
- La model card no detalla el dataset de entrenamiento ni los posibles sesgos; al tratarse de un modelo entrenado sobre datos de redes sociales y chats, puede heredar sesgos lingüísticos, de género o culturales presentes en esos corpus.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en contextos ambiguos, ironía muy sutil o jerga emergente no vista en entrenamiento.
- La longitud máxima de contexto no se publica, lo que dificulta planificar el truncado de conversaciones largas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de desplegarlo en producción.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la responsabilidad sobre el uso en moderación automatizada (falsos positivos que silencien a usuarios) recae en el integrador.
- El modelo está etiquetado como orientado a edge/ONNX, pero este checkpoint concreto se recomienda para nube; para dispositivos con recursos limitados la familia ofrece variantes lite, mini y tiny.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v8-macbert-large
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/chinese-macbert-large
- Variante yanwai-v8: https://huggingface.co/zha-chicken/yanwai-v8
- Variante yanwai-v8-lite: https://huggingface.co/zha-chicken/yanwai-v8-lite
- Variante yanwai-v8-mini: https://huggingface.co/zha-chicken/yanwai-v8-mini
- Variante yanwai-v8-tiny: https://huggingface.co/zha-chicken/yanwai-v8-tiny
