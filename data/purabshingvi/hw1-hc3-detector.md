# purabshingvi/hw1-hc3-detector

## Resumen

hw1-hc3-detector es un clasificador binario de texto obtenido mediante fine-tuning de sentence-transformers/all-MiniLM-L6-v2, un transformer tipo BERT de 22,7 millones de parametros. Lo publica el usuario purabshingvi en Hugging Face y su tarea es distinguir respuestas escritas por personas (etiqueta 0) de respuestas generadas por ChatGPT (etiqueta 1) sobre el conjunto de datos HC3. No es un modelo generativo: es un cabezal de clasificacion de secuencias que devuelve una probabilidad por clase.

Su interes es principalmente academico y metodologico. El autor reporta una exactitud del 99,19 % en el conjunto de test de HC3 (4.668 respuestas), frente al 84,49 % de una linea base con embeddings congelados y regresion logistica. Esa mejora de casi 15 puntos ilustra cuanto puede aportar un ajuste fino supervisado sobre un encoder pequeno y barato de ejecutar.

Conviene subrayar desde el principio que el propio autor advierte de que HC3 es un benchmark historico y que el modelo no es un detector fiable de texto generado por IA actual. Por tanto, debe tratarse como una pieza de experimentacion o docencia sobre deteccion de texto generado, no como un componente de produccion para moderacion o control de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: sentence-transformers/all-MiniLM-L6-v2) con cabezal de clasificacion de 2 clases |
| Parametros totales | 22.713.986 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max_length 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el dataset HC3 es predominantemente en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-classification |
| Tamano del repositorio | 0,1 GB |
| Etiquetas | 0 = humano, 1 = ChatGPT |

## Arquitectura y entrenamiento

El modelo parte de all-MiniLM-L6-v2, un encoder MiniLM de 6 capas y 384 dimensiones ocultas disenado originalmente para similitud semantica de frases. Sobre esa representacion se anade un cabezal de clasificacion de dos clases y se ajusta de forma supervisada con el optimizador AdamW, tasa de aprendizaje 2e-5, 5 epocas, tamano de lote 32 y longitud maxima de 256 tokens. La funcion de perdida es la entropia cruzada estandar para clasificacion de secuencias.

Los datos de entrenamiento provienen de HC3, un corpus de pares pregunta-respuesta donde cada respuesta esta etiquetada como humana o generada por ChatGPT. La model card no detalla el numero exacto de ejemplos de entrenamiento ni la composicion por dominio, solo el tamano del conjunto de test (4.668 respuestas). No se menciona uso de RLHF, DPO ni tecnicas de aumentacion de datos. La innovacion tecnica es limitada por diseno: se trata de un fine-tuning convencional que demuestra la ventaja de adaptar un encoder pequeno frente a congelar los embeddings.

## Capacidades

- Clasificacion binaria de texto: asigna una probabilidad de que una respuesta sea humana o generada por ChatGPT.
- Clasificacion de secuencias cortas y medias, con truncamiento a 256 tokens durante el entrenamiento.
- Inferencia muy rapida y con huella de memoria reducida gracias a sus 22,7 millones de parametros.
- Despliegue directo con la clase `AutoModelForSequenceClassification` de transformers.
- No soporta generacion de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidades multilingues no documentadas; el dominio de entrenamiento es el de HC3, mayoritariamente en ingles.
- No dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Docencia y practicas de NLP: sirve como ejemplo completo de fine-tuning de un encoder para clasificacion binaria, con linea base y resultado comparados en la propia model card.
- Reproduccion de experimentos academicos: permite replicar el resultado reportado sobre HC3 y contrastarlo con la linea base de embeddings congelados mas regresion logistica.
- Analisis de sesgo de detectores: util para estudiar como un detector entrenado en un corpus historico se degrada frente a modelos generativos posteriores.
- Filtrado de datasets de investigacion: puede usarse como heuristica rapida para separar respuestas humanas y de ChatGPT dentro de corpus con formato similar a HC3, siempre con revision manual.
- Prototipado de pipelines de moderacion: como primer filtro de bajo coste en un entorno de laboratorio antes de aplicar clasificadores mas grandes o basados en LLM.
- Benchmarking de tecnicas de ajuste fino: comparar hiperparametros (epocas, tasa de aprendizaje, longitud maxima) contra el resultado de referencia del 99,19 % de exactitud.
- Inferencia en CPU: al ser un modelo de 0,1 GB, puede ejecutarse en entornos sin GPU para pruebas unitarias o demostraciones.

## Benchmarks y rendimiento

| Modelo | Conjunto de evaluacion | Exactitud |
|---|---|---|
| Linea base (embeddings congelados + regresion logistica) | HC3 test, 4.668 respuestas | 0,8449 |
| hw1-hc3-detector (fine-tuning, 5 epocas, lr 2e-5) | HC3 test, 4.668 respuestas | 0,9919 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas estandar, algo esperable en un clasificador especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en precision completa (fp32); aproximadamente 0,1 GB en pesos y overhead minimo del runtime.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060 y superiores, y tambien en CPU.
- GPU recomendadas para lotes grandes: A100, H100 o L4 si se procesan millones de textos; para uso individual basta una GPU integrada o una CPU moderna.
- Opciones de despliegue: transformers con PyTorch, pipeline de text-classification, TorchScript o exportacion a ONNX para inferencia en CPU; tambien es compatible con Text Embeddings Inference si se adapta el cabezal.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw1-hc3-detector | 22,7 M | 256 tokens en entrenamiento | Clasificacion humano/ChatGPT | no disponible | Hugging Face |
| all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Embeddings de frases | Apache 2.0 | Hugging Face |
| RoBERTa-base (fine-tune para deteccion) | 125 M | 512 tokens | Clasificacion de texto generado | MIT | Hugging Face |
| Detectores basados en LLM (zero-shot) | miles de millones | 8k-128k tokens | Deteccion de texto IA | variable | APIs y pesos abiertos |

La comparacion con RoBERTa-base y con detectores basados en LLM es orientativa: no se dispone de resultados de esos modelos sobre el mismo subconjunto de HC3 en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que HC3 es un benchmark historico y que el modelo no es un detector fiable de texto generado por IA actual; el 99,19 % de exactitud no se traslada a modelos como GPT-4, Claude o Gemini.
- Riesgo alto de falsos positivos y negativos fuera de la distribucion de HC3 (otros dominios, otros idiomas, otros estilos).
- Sesgos no documentados: al entrenarse sobre pares de HC3, puede aprender artefactos del corpus (longitud, formato, estilo de pregunta) en lugar de senales genuinas de autoria.
- Capacidad multilingue no declarada; el uso en castellano no esta validado.
- Licencia no disponible: no puede asumirse permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin garantias de calibracion de probabilidades; no debe usarse como evidencia en contextos academicos o disciplinarios.
- Modelo con 3 descargas y 0 likes en el momento de la consulta: no ha pasado por una validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/purabshingvi/hw1-hc3-detector
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset HC3 (referencia del benchmark): https://huggingface.co/datasets/Hello-SimpleAI/HC3
- Paper de HC3 (How is ChatGPT's behavior changing over time? / Human-ChatGPT Comparison Corpus): no disponible en la informacion proporcionada
- Repositorio o demo del autor: no disponible en la informacion proporcionada
