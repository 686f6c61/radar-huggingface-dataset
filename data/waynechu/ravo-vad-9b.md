# waynechu/RAVO-VAD-9B

## Resumen

RAVO-VAD-9B es un modelo vision-language multimodal desarrollado por waynechu, construido sobre Qwen3.5-9B mediante una combinacion de dos tecnicas de destilacion: RAVO (Reliability-Aware Visual On-Policy Distillation) y VAD (Visual Attribution Distillation). El modelo parte de un checkpoint de Qwen3.5-9B y se afina para mejorar la capacidad de razonamiento visual sobre imagenes de alta resolucion y evidencia regional, es decir, sobre detalles finos que ocupan una porcion pequena de la imagen.

El problema que aborda es la supervision debil en tareas de percepcion visual fina: en lugar de entrenar solo con la imagen completa, RAVO transfiere conocimiento perceptual desde un "teacher" privilegiado que ve recortes regionales hacia un "student" que solo ve la imagen completa. La seleccion de consultas se regula mediante verificacion independiente de respuestas y un mecanismo de gating por fiabilidad, mientras que VAD refina la supervision a nivel de token contrastando predicciones del teacher con evidencia presente frente a evidencia degradada.

El modelo tiene 9.409.813.744 parametros (aproximadamente 9,4 mil millones), se distribuye en formato safetensors bajo licencia Apache 2.0, soporta ingles y chino, y esta pensado para tareas de image-text-to-text. Su relevancia actual radica en que demuestra que la destilacion on-policy con control de fiabilidad puede mejorar benchmarks de percepcion visual de alta resolucion sin aumentar el tamano del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), base Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (sujeta tambien a la licencia de Qwen3.5-9B) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer multimodal de aproximadamente 9,4 mil millones de parametros que procesa entradas de imagen y texto. Sobre esa base se aplica un proceso de destilacion on-policy en dos niveles. RAVO opera a nivel de consulta: compara las respuestas del student bajo tres condiciones visuales (evidencia privilegiada, imagen completa y entrada visual corrupta), usa verificacion independiente de respuestas para obtener recompensas verificadas, refuerza al teacher privilegiado y aplica un gating por fiabilidad que decide que consultas admitir para destilacion. Ademas, el student recibe RLVR (refuerzo con recompensas verificables) de forma independiente al gating.

VAD opera a nivel de token: en cada prefijo generado por el student, contrasta las predicciones del teacher bajo vistas con evidencia presente y evidencia degradada para estimar la componente visualmente atribuible de la correccion, y reconstruye un objetivo de aprendizaje token a token alrededor de la distribucion actual del student. En esta implementacion, la perdida OPD estandar sobre las consultas admitidas se sustituye por el objetivo de self-distillation de VAD, manteniendo el resto de componentes de RAVO con sus ajustes originales. El entrenamiento se realizo durante una epoca sobre aproximadamente 6.200 muestras Vision-OPD, y la evaluacion usa el checkpoint del paso final de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de pares imagen-texto.
- Razonamiento visual sobre detalles finos y regiones pequenas de la imagen (percepcion regional).
- Comprension de imagenes de alta resolucion (evaluado en HR-Bench 4K y 8K).
- Respuesta a preguntas visuales (VQA) y tareas de atribucion visual.
- Capacidad multilingue limitada a ingles y chino.
- Soporte de conversacion multi-turno (tag "conversational").
- Integracion con la libreria transformers y endpoints compatibles.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Analisis de documentos e imagenes de alta resolucion: el modelo esta afinado especificamente para retener detalle en imagenes grandes (evaluado en HR-Bench 4K/8K), por lo que resulta adecuado para inspeccion de planos, capturas de pantalla extensas o documentos escaneados donde los detalles pequenos importan.
- Inspeccion visual de calidad (QA) industrial: puede responder preguntas sobre defectos o elementos concretos en fotografias de alta resolucion, aprovechando su entrenamiento en percepcion regional.
- Asistencia en lectura de graficos y tablas densas: el enfasis en evidencia regional y atribucion visual lo hace util para extraer valores o tendencias de figuras complejas.
- Moderacion y descripcion de contenido visual: generacion de descripciones y respuestas sobre imagenes en ingles o chino en pipelines de catalogacion.
- Investigacion en destilacion multimodal: sirve como referencia reproducible de la combinacion RAVO + VAD para experimentos de on-policy distillation sobre modelos base Qwen.
- Prototipado de asistentes visuales conversacionales: al soportar conversacion multi-turno y cargarse con transformers, puede integrarse en demos y prototipos de chat con imagen.
- Evaluacion comparativa de percepcion fina: util como baseline en benchmarks como V* Bench, ZoomBench o MME-RealWorld para medir mejoras de destilacion.

## Benchmarks y rendimiento

Evaluacion con entrada de imagen completa al student, emparejamiento determinista de respuestas y un juez fijo Qwen3.8-27B para respuestas no resueltas.

| Benchmark | Precision |
|---|---|
| V* Bench | 94,24 |
| ZoomBench | 63,43 |
| HR-Bench 4K | 86,62 |
| HR-Bench 8K | 85,00 |
| MME-RealWorld EN | 73,38 |
| MME-RealWorld CN | 71,54 |
| Media no ponderada | 79,04 |

No se proporcionan en la informacion disponible resultados de benchmarks de texto (MMLU, HumanEval, GSM8K) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 19-20 GB solo para pesos, mas overhead de activaciones y del codificador visual; se recomienda al menos 24 GB para inferencia comoda.
- En cuantizacion de 8 bits: en torno a 10-11 GB de pesos; en 4 bits: en torno a 5-6 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para produccion; RTX 4090 (24 GB) viable en BF16 para inferencia de una sola peticion; GPUs consumer de 16 GB o menos requeririan cuantizacion.
- Despliegue: compatible con transformers; para alto throughput se puede usar vLLM o TGI si soportan la arquitectura Qwen3.5 multimodal. No se confirma soporte de llama.cpp/Ollama para la parte vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RAVO-VAD-9B | 9,4 B | no disponible | Apache 2.0 | Afinado sobre Qwen3.5-9B con RAVO + VAD; benchmarks de percepcion fina publicados |
| Qwen3.5-9B (base) | ~9 B | no disponible | Apache 2.0 | Modelo base sin destilacion RAVO/VAD; referencia directa de partida |
| Alternativas de ~9-10 B vision-language | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se han publicado en la informacion disponible comparaciones numericas frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos generativos multimodales; la evaluacion usa un juez externo para respuestas no resueltas, lo que indica que parte de las respuestas no son directamente verificables.
- Entrenado con solo aproximadamente 6.200 muestras durante una epoca, lo que puede limitar la generalizacion fuera de los dominios de percepcion fina evaluados.
- Los benchmarks publicados se centran en tareas de percepcion regional y alta resolucion; no hay evidencia de rendimiento en otras tareas (codigo, matematicas, agentes).
- Uso comercial permitido bajo Apache 2.0, pero sujeto tambien a la licencia del modelo base Qwen3.5-9B, que debe revisarse.
- No se documentan cuantizaciones oficiales ni soporte confirmado en runtimes de inferencia alternativos (llama.cpp, Ollama).
- Modelo con muy pocas descargas y sin likes en el momento de la ficha; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/waynechu/RAVO-VAD-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repositorio GitHub: https://github.com/waynechu1021/RAVO
- Paper RAVO (arXiv:2612.00724): https://arxiv.org/abs/2612.00724
- Paper VAD (arXiv:2607.28590): https://arxiv.org/abs/2607.28590
