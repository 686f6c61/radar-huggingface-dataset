# SLM-Records/MinimaLabs__KLM-1.1

## Resumen

KLM 1.1 es un modelo de lenguaje base de 88,1 millones de parametros desarrollado por MinimaLabs (publicado en el Hub bajo la cuenta SLM-Records). Se trata de la continuacion del entrenamiento de KeyLM-75M, el primer modelo del equipo, y mantiene su arquitectura sin cambios: un transformer decoder-only de estilo Llama/Qwen3 con 24 capas, 512 de dimension oculta y atencion con GQA. La unica modificacion estructural es el crecimiento de las capas de embedding y de salida tras ampliar el vocabulario de 12.020 a 24.576 tokens.

El objetivo declarado del lanzamiento era medir cuanto podia mejorarse el modelo base solo con mas entrenamiento y datos de mayor calidad, sin tocar la arquitectura. Para ello se anadieron unos 120.000 millones de tokens adicionales (hasta un total de aproximadamente 138.600 millones) con una mezcla mucho mas centrada en educacion, matematicas y razonamiento, y se completo una decaimiento de learning rate que KeyLM-75M no habia terminado. El resultado es una subida de 10,44 a 17,40 en el Open SLM Intelligence Index, que lleva al modelo del puesto 38 al puesto 9 entre los modelos de menos de 100 millones de parametros del ranking Open SLM.

Es relevante ahora porque demuestra que los modelos pequenos de la categoria sub-100M siguen teniendo margen de mejora significativo (un 66% de incremento en el indice) simplemente con un pipeline de datos bien filtrado y una agenda de learning rate correcta. Publicado bajo licencia Apache 2.0 y en formato transformers/safetensors, es directamente desplegable con text-generation-inference y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Llama/Qwen3), GQA, RoPE, SwiGLU, QK-RMSNorm |
| Parametros totales | 88.108.544 (88,1M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de transformers/GGUF por su arquitectura, pero no documentada por el autor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Capas | 24 |
| Dimension oculta | 512 |
| Atencion | 8 cabezas de consulta, 2 de clave/valor (GQA), QK-RMSNorm por cabeza |
| Vocabulario | 24.576 tokens (BPE a nivel de byte) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

KLM 1.1 conserva integramente la arquitectura de KeyLM-75M: un transformer decoder-only de 24 capas, dimension oculta 512, 8 cabezas de atencion de consulta y 2 de clave/valor con GQA, RoPE, activacion SwiGLU y normalizacion RMS aplicada a QK por cabeza. El unico cambio estructural viene de la expansion del tokenizador: se conservaron los 12.020 tokens originales y se anadieron 12.299 merges BPE nuevos aprendidos sobre la mezcla de entrenamiento, con cada token nuevo inicializado como la media de los tokens antiguos que reemplaza. El vocabulario final de 24.576 tokens codifica el mismo texto con entre 1,31 y 1,41 veces menos tokens, con los mayores ahorros en codigo y matematicas.

El entrenamiento se organizo en tres etapas continuadas desde los pesos de KeyLM-75M. La etapa de expansion de tokenizador consumio 20.000 millones de tokens sobre web (UltraX Ultra-FineWeb, 80%), matematicas (UltraData-Math, 15%) y codigo (Code-Reasoning, 5%), llevando el indice de 10,47 a 15,15. Una continuacion corta de 5.000 millones de tokens con re-calentamiento del learning rate lo subio a 15,52. La continuacion larga de 94.900 millones de tokens uso una agenda warmup-stable-decay: el learning rate subio hasta 3e-5, se mantuvo en el 80% de la ejecucion (75.900 millones de tokens) y decayo linealmente hasta el 10% del pico en el 20% final (19.000 millones de tokens), con una mezcla mas cargada de matematicas y libros de texto en la fase de decaimiento. Las fuentes del tramo estable fueron DCLM-baseline (35%), FineWeb-Edu deduplicado (30%), Cosmopedia v2 (15%), UltraData-Math L2 (12,5%), UltraData-Math L3 (2,5%), Pretrain-Behaviors (3%) y Code-Reasoning (2%); en el decaimiento se anadieron OpenMathInstruct-2 (8%) y mas peso para UltraData-Math L3 (6%) y Pretrain-Behaviors (8%). El optimizador fue AdamW (betas 0,9/0,95, weight decay 0,1) con autocast bf16 sobre pesos fp32 y clipping de gradiente de 1,0. El filtrado descarto documentos ya vistos, duplicados exactos, documentos vacios y cualquier documento que compartiera una secuencia de 13 palabras con los cinco conjuntos de evaluacion. La perdida en datos retenidos bajo de 2,131 a 1,814 nats por token a lo largo de la continuacion larga. No se documenta RLHF ni DPO: es un modelo exclusivamente preentrenado (`base`/`pretrained`).

## Capacidades

- Generacion de texto en ingles en modo completion y few-shot, al estilo de un modelo base preentrenado.
- Razonamiento basico y resolucion de problemas aritmeticos: la mezcla de entrenamiento con peso en matematicas y libros de texto se refleja en mejoras claras en ArithMark-3 (+5,7 puntos frente a KeyLM-75M).
- Conocimiento general y sentido comun acotado al tamano: HellaSwag 33,65%, PIQA 64,80%, ARC-Challenge 25,17%.
- Capacidad de razonamiento de formato limitada: los datos de Pretrain-Behaviors introducen ejemplos de razonamiento y reescritura de formato, pero no se documenta un modo thinking explicito ni etiquetas think.
- Codigo: el tokenizador ampliado ahorra tokens en codigo y se entreno con Code-Reasoning, pero no se publican resultados de benchmarks de codigo.
- Sin soporte documentado de tool calling ni function calling.
- Sin capacidades de vision ni audio.
- Multilingue limitado: solo ingles.
- No es un modelo instruct: no hay fine-tuning de instrucciones documentado, por lo que la aplicacion requiere prompting few-shot o fine-tuning posterior.

## Casos de uso

- Pruebas de infraestructura de inferencia y benchmarking: por su tamano (88,1M de parametros, repo de 0,4 GB) sirve para validar pipelines de vLLM, llama.cpp o TGI, medir throughput de cuantizacion y comparar kernels antes de pasar a modelos mayores.
- Fine-tuning para clasificacion de texto: como modelo base pequeno puede ajustarse con LoRA o full fine-tuning para tareas de analisis de sentimiento, moderacion o etiquetado; su coste de entrenamiento es minimo y la licencia Apache 2.0 permite uso comercial sin restricciones.
- Completado de texto en entornos con recursos muy limitados: despliegue en portatiles, CPUs o Raspberry Pi para autocompletar plantillas, rellenar formularios o generar texto corto offline.
- Experimentacion academica con agendas de learning rate y tokenizadores: la model card documenta de forma inusual cada etapa (expansion de tokenizador, warmup-stable-decay, mezclas de datos), lo que lo convierte en un caso reproducible para estudiar el efecto de estas decisiones en modelos sub-100M.
- Generacion de datos sinteticos a baja escala: puede usarse como generador barato de ejemplos para aumentar datasets de entrenamiento en tareas de aritmetica o texto educativo, aunque con control de calidad por su tasa de error.
- Destilacion y research de escalado: punto de partida para estudiar tecnicas de destilacion desde modelos grandes o para prototipar arquitecturas QK-RMSNorm + GQA en la categoria de 100M antes de escalar.

## Benchmarks y rendimiento

Todos los resultados son zero-shot. ARC, HellaSwag y PIQA se evaluaron con lm-eval 0.4.12 con accuracy normalizada por longitud; ArithMark-3 con el script oficial ArithMark-3.0. El harness del autor reproduce las cifras publicadas en el leaderboard para KeyLM con un error de +-0,17 puntos por tarea.

| Metrica | KeyLM-75M | KLM 1.1 | Delta |
|---|---|---|---|
| Open SLM Intelligence Index | 10,44 | 17,40 | +6,96 |
| Ranking (<100M) | 38 | 9 | +29 puestos |
| HellaSwag | 29,66% | 33,65% | +3,99 |
| ARC-Easy | 35,73% | 44,36% | +8,63 |
| ARC-Challenge | 23,98% | 25,17% | +1,19 |
| PIQA | 60,50% | 64,80% | +4,30 |
| ArithMark-3 | 30,10% | 35,80% | +5,70 |
| Parametros | 75,3M | 88,1M | +12,8M |
| Vocabulario | 12.020 | 24.576 | +12.556 |
| Tokens de entrenamiento | ~18,7B | ~138,6B | +~120B |

Progreso por etapas (Int Index, evaluacion propia del autor):

| Etapa | Tokens | Cambio | Int Index |
|---|---|---|---|
| KeyLM-75M (inicio) | 18,7B | - | 10,47 |
| Expansion de tokenizador | 20,0B | Vocabulario 12.020 -> 24.576 | 15,15 |
| Continuacion corta | 5,0B | Misma mezcla, LR re-calentado | 15,52 |
| Continuacion larga | 94,9B | Nueva mezcla, warmup-stable-decay | 17,40 |

No se publican resultados de MMLU, HumanEval, GSM8K ni de comparativas directas frente a otros modelos sub-100M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16 los 88,1M de parametros ocupan aproximadamente 176 MB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits entorno a 90 MB y en 4 bits alrededor de 50 MB. Cabe holgadamente en cualquier GPU con 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna funciona; para throughput alto se usan A100, H100 o L40S con batching grande (el modelo esta limitado por memoria de activaciones y overhead de lanzamiento de kernels, no por pesos). En consumo, RTX 4090, RTX 3090 o incluso GTX 1660 son suficientes; tambien corre en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de los ultimos diez anos y en CPU (la inferencia en CPU es viable por debajo del centenar de millones de parametros).
- Opciones de despliegue: transformers (libreria nativa, `pipeline_tag` text-generation), text-generation-inference y endpoints compatibles segun los tags del Hub; tambien es convertible a GGUF para llama.cpp/Ollama y compatible con vLLM por su arquitectura Llama/Qwen3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano y la arquitectura, cabe esperar latencias de milisegundos por token en GPU y un throughput alto con batching, pero el autor no publica mediciones.
- Longitud de contexto: no disponible; condiciona directamente la memoria de la KV cache y, por tanto, el maximo de peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KLM 1.1 | 88,1M | No disponible | Int Index 17,40 (puesto 9 en <100M); HellaSwag 33,65%; ARC-Easy 44,36% | Apache 2.0 | Hugging Face (SLM-Records/MinimaLabs__KLM-1.1) |
| KeyLM-75M | 75,3M | No disponible | Int Index 10,44 (puesto 38 en <100M); HellaSwag 29,66%; ARC-Easy 35,73% | No disponible en esta informacion | Modelo predecesor del mismo autor |
| Otros modelos sub-100M del leaderboard Open SLM | <100M | No disponible | KLM 1.1 ocupa el puesto 9 de la lista; no se detallan nombres ni cifras individuales | No disponible | No disponible |

La comparativa directa con otros modelos sub-100M no esta disponible en la informacion proporcionada; el unico punto de referencia publicado es el ranking Open SLM, donde KLM 1.1 pasa del puesto 38 al 9 entre modelos de menos de 100 millones de parametros.

## Limitaciones y advertencias

- Es un modelo base sin fine-tuning de instrucciones: no responde a ordenes de forma fiable; requiere prompting few-shot o un ajuste posterior.
- Solo ingles: el rendimiento en castellano u otros idiomas no esta evaluado ni se espera que sea util.
- Riesgo de alucinacion alto por el tamano (88,1M) y por el estilo de entrenamiento de continuacion de texto; no debe usarse para hechos sin verificacion.
- Suelos de capacidad bajos en razonamiento complejo: ARC-Challenge 25,17% y HellaSwag 33,65% estan muy por debajo del azar de un modelo grande; no es adecuado para tareas que requieran conocimiento enciclopedico o inferencia multi-paso.
- Longitud de contexto no documentada: hay que validar empiricamente el comportamiento mas alla de las pocas miles de tokens antes de desplegarlo en casos de uso con contexto largo.
- No consta soporte de tool calling, agentes ni razonamiento de varios pasos; la mezcla de Pretrain-Behaviors introduce ejemplos de formato y razonamiento, pero no hay evaluacion publicada de su fiabilidad.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero el usuario debe cumplir las condiciones de atribucion de la licencia y los terminos de los datasets de entrenamiento (varios con licencias propias que conviene revisar).
- El modelo se publica en una cuenta comunitaria (SLM-Records) y tiene 0 descargas y 0 likes en el momento de la consulta: conviene verificar la reproducibilidad y las cifras del leaderboard antes de basar decisiones de produccion en el.
- El codigo de evaluacion y el harness no se distribuyen en el repo (solo se describen en la model card), lo que limita la auditoria independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/MinimaLabs__KLM-1.1
- Datasets referenciados:
  - https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
  - https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
  - https://huggingface.co/datasets/openbmb/UltraData-Math
  - https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
  - https://huggingface.co/datasets/IFM/Pretrain-Behaviors
  - https://huggingface.co/datasets/IFM/Code-Reasoning
  - https://huggingface.co/datasets/openbmb/UltraX-Preview
  - https://huggingface.co/datasets/AxiomicLabs/ArithMark-3.0
- Repositorios, papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
