# SOTAagi2030/retail-review-sentinel-v2

## Resumen

Retail Review Sentinel v2 (candidato interno `cand_rbt384_s7`) es un encoder de texto de estilo BERT, afinado para el analisis de resenas de productos en entornos de comercio minorista. Lo publica el usuario SOTAagi2030 en Hugging Face bajo licencia Apache 2.0. El modelo resuelve una tarea compuesta: clasificacion de sentimiento, extraccion de aspectos, etiquetado de intencion, reconocimiento de entidades y deteccion de contenido toxico en un unico cabezal de 8 etiquetas.

Con 82,5 millones de parametros, se situa en la gama de encoders ligeros tipo BERT-base comprimido, lo que lo hace apto para inferencia en CPU y GPU de consumo. La model card declara soporte para ingles y espanol y orienta su uso a la triage de resenas, no a decisiones clinicas, legales o de seguridad. El repositorio tiene un tamano practicamente nulo (0,0 GB) en el momento de la consulta y solo 41 descargas, lo que sugiere que los pesos podrian no estar publicados o que el artefacto es un esqueleto de publicacion.

La relevancia actual es limitada: no hay pesos verificables, no se especifica la longitud de contexto y las metricas declaradas no van acompanadas de detalles del conjunto de evaluacion. Aun asi, la ficha documenta lo que el autor afirma para que el lector pueda evaluar su idoneidad con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder estilo BERT (transformer bidireccional) |
| Parametros totales | 82,5 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles y espanol (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,0 GB) |
| Numero de etiquetas | 8 |
| Pipeline | text-classification |
| Libreria | transformers (PyTorch) |

## Arquitectura y entrenamiento

La model card indica una arquitectura de encoder estilo BERT con 82,5 millones de parametros y un cabezal de clasificacion de 8 etiquetas. No se detalla el numero de capas, dimensiones ocultas, cabezales de atencion ni la funcion de activacion, por lo que no es posible reconstruir la topologia exacta. Tampoco se especifica si se trata de un modelo destilado, podado o entrenado desde cero.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (poco probable en un encoder de clasificacion) ni sobre innovaciones tecnicas como atencion lineal o decodificacion especulativa. La unica referencia al proceso es la existencia de una "release evaluation suite" y un "held-out final split", sin describir su tamano ni su procedencia. El identificador `cand_rbt384_s7` sugiere un proceso de seleccion entre candidatos, pero no se documenta.

## Capacidades

- Clasificacion de sentimiento de resenas de producto (metrica declarada: exactitud 0,851, macro-F1 0,844).
- Extraccion de aspectos (aspect extraction) con F1 declarado de 0,812.
- Etiquetado de intencion (intent classification) con exactitud 0,836 y macro-F1 0,829.
- Reconocimiento de entidades nombradas (NER) con F1 de 0,801.
- Deteccion de contenido potencialmente toxico para colas de moderacion (precision 0,818, recall 0,806).
- Capacidad multilingue declarada (exactitud multilingue 0,784) y para idiomas de bajos recursos (0,779).
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso; al ser un encoder de clasificacion, no genera texto.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Triage de resenas en e-commerce: clasificar automaticamente el sentimiento de cada resena entrante para priorizar las negativas en el equipo de atencion al cliente, usando las 8 etiquetas del cabezal.
- Moderacion de opiniones de usuarios: enviar a una cola de revision humana aquellas resenas con alta probabilidad de toxicidad segun la salida del modelo, reduciendo el volumen manual.
- Analisis de aspectos de producto: extraer que aspectos (envio, calidad, precio, atencion) se mencionan en cada resena para alimentar dashboards de calidad.
- Enrutamiento por intencion: clasificar la intencion de un mensaje o resena (queja, consulta, devolucion, elogio) para dirigirlo al flujo de soporte adecuado.
- Extraccion de entidades en resenas: identificar marcas, productos o modelos citados mediante la tarea NER declarada, para enlazar resenas con fichas de catalogo.
- Procesamiento en el borde o en CPU: con 82,5 millones de parametros, es viable ejecutarlo en servidores sin GPU o en dispositivos con recursos limitados para preclasificar grandes volumenes de resenas antes de un modelo mayor.
- Analisis de resenas en espanol e ingles: cubre los dos idiomas declarados, util para marketplaces con catalogos bilingues.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, sobre el "held-out final split" no descrito:

| Benchmark | Puntuacion |
|---|---|
| sentiment_accuracy | 0,851 |
| sentiment_macro_f1 | 0,844 |
| aspect_extraction_f1 | 0,812 |
| intent_accuracy | 0,836 |
| intent_macro_f1 | 0,829 |
| ner_f1 | 0,801 |
| toxicity_precision | 0,818 |
| toxicity_recall | 0,806 |
| low_resource_accuracy | 0,779 |
| multilingual_accuracy | 0,784 |
| robustness_score | 0,798 |
| calibration_score | 0,787 |
| Media de benchmarks | 0,812 |

No se aportan comparaciones con modelos de referencia ni detalles del conjunto de evaluacion, por lo que estas cifras no son verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,33 GB solo para pesos (82,5 M x 4 bytes), mas activaciones y overhead del runtime; en la practica, menos de 1 GB.
- VRAM estimada en fp16: alrededor de 0,17 GB para pesos; inferior a 1 GB con overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TorchScript, y en general cualquier runtime compatible con encoders BERT. No se confirma soporte de vLLM, llama.cpp u Ollama (orientados a modelos generativos).
- Latencia y throughput: no disponibles. Al ser un encoder de 82,5 M, se espera un throughput alto en lote, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos verificables de este modelo (pesos no publicados en el repo) ni de comparaciones aportadas por el autor. Como referencia de categoria, se citan encoders genericos de clasificacion, aunque sin datos de rendimiento comparables:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Retail Review Sentinel v2 | 82,5 M | no disponible | Apache 2.0 | Repo de 0,0 GB, pesos no verificables |
| BERT-base multilingual | ~178 M | 512 tokens | Apache 2.0 | Publico y verificado |
| DistilBERT multilingual | ~135 M | 512 tokens | Apache 2.0 | Publico y verificado |
| XLM-RoBERTa base | ~278 M | 512 tokens | MIT | Publico y verificado |

La comparacion de rendimiento con estas alternativas no esta disponible porque el autor no publica evaluaciones cruzadas.

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB y solo 41 descargas; no se confirma que los pesos esten realmente publicados. Verificar antes de cualquier uso en produccion.
- Las metricas son autodeclaradas y no van acompanadas de la descripcion del conjunto de evaluacion, por lo que no son reproducibles ni auditables.
- Solo se declaran ingles y espanol; el rendimiento en otros idiomas no esta caracterizado (la metrica "multilingual_accuracy" no especifica que idiomas cubre).
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos/negativos en clasificacion, especialmente en toxicidad (recall 0,806 implica que aproximadamente 1 de cada 5 casos toxicos podria no detectarse).
- La calibracion declarada (0,787) sugiere que las probabilidades no son perfectamente fiables; conviene umbralizar con validacion propia.
- El modelo no esta destinado a decisiones clinicas, legales o de seguridad, segun el propio autor.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos verificables y de documentacion de entrenamiento limita la confianza para produccion.
- No se documenta el sesgo del dataset de entrenamiento ni la composicion demografica o linguistica del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/retail-review-sentinel-v2
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
