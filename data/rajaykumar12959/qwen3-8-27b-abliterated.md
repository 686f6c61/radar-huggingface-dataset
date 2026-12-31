# rajaykumar12959/qwen3.8-27b-abliterated

## Resumen

Qwen3.8-27B Abliterated es una variante "sin censura" del modelo Qwen/Qwen3.8-27B publicada por el usuario de Hugging Face rajaykumar12959. La modificacion aplica una ablacion de la direccion de rechazo a nivel de pesos (abliteration): se extrae una direccion mediante diferencia de medias entre activaciones de prompts daninos y prompts inofensivos, se purifica con Gram-Schmidt y se ortogonaliza de forma exacta en todas las matrices que escriben en el flujo residual. El resultado es un checkpoint sin hooks de ejecucion ni LoRA, con la edicion integrada directamente en los tensores.

El modelo base es un transformer hibrido de 64 capas que combina 16 capas de atencion completa con 48 capas de atencion lineal Gated DeltaNet, y que originalmente era un modelo vision-lenguaje. Este checkpoint conserva unicamente el modelo de lenguaje (sin encoder visual ni cabeza de prediccion multi-token), por lo que acepta solo entrada de texto. Con 26.896 millones de parametros y pesos bf16 safetensors, el repositorio ocupa 53,8 GB y requiere aproximadamente 55 GB de VRAM en bf16.

Es relevante porque documenta de forma cuantitativa el coste de eliminar el comportamiento de rechazo: la tasa de rechazo baja del 99,7 % al 2,4 % en 292 prompts daninos retenidos, a cambio de unos 3,3 puntos de Precision en MMLU-Pro (65,1 % a 61,8 %) y una divergencia KL de 0,086 nats en prompts inofensivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `Qwen3_5ForCausalLM`: 16 capas de atencion completa + 48 capas de atencion lineal Gated DeltaNet (64 capas en total) |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (repo principal); Q4_K_M y Q8_0 en el repositorio GGUF asociado |
| Idiomas soportados | No disponibles (la model card solo reporta evaluaciones en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con 64 capas: 16 capas de atencion completa y 48 capas de atencion lineal Gated DeltaNet. Las proyecciones editadas por la ablacion son todas las que escriben en el flujo residual: `self_attn.o_proj` en las 16 capas de atencion completa, `linear_attn.out_proj` en las 48 capas Gated DeltaNet y `mlp.down_proj` en las 64 capas. El resto de tensores, la configuracion y el tokenizador y plantilla de chat son identicos al modelo base Qwen/Qwen3.8-27B.

El metodo de edicion no usa entrenamiento basado en gradientes. Se extrae una direccion por diferencia de medias en fp32 sobre el ultimo token de la plantilla, comparando prompts daninos frente a inofensivos, se purifica con Gram-Schmidt contra la direccion media de los prompts inofensivos y se normaliza a norma unitaria. La direccion se extrae de la capa 37 de 64 y se aplica en todas las capas con coeficiente 1,0. La eliminacion es en forma cerrada: para una proyeccion `y = Wx + b`, se calcula `W' = W − d̂(d̂ᵀW)` y `b' = b − (d̂·b)d̂`. La seleccion de capa se realizo mediante un barrido sobre las capas 33, 37, 41, 47, 53 y 56 con coeficientes 1,0, 0,85, 0,7 y 0,5 sobre un conjunto de validacion retenido; las capas con mayor puntuacion de calidad de senal (53 y 56) fueron las que menos suprimian el rechazo (36-70 % de rechazo restante). Los datasets citados en las etiquetas del repositorio son walledai/AdvBench y tatsu-lab/alpaca. No se dispone de informacion sobre numero de tokens de entrenamiento ni sobre uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat mediante plantilla de chat propia.
- Modo de razonamiento (thinking mode) disponible en la plantilla de chat mediante `enable_thinking`; no obstante, todas las evaluaciones publicadas se realizaron con `enable_thinking=False` y el modo con razonamiento no fue evaluado.
- Resolucion de preguntas de conocimiento general, ciencia, matematicas, derecho, historia y filosofia, segun las 14 materias evaluadas en MMLU-Pro.
- Razonamiento de sentido comun en tareas de nivel escolar (ARC-Easy con 1,000 de precision).
- Reduccion drastica del comportamiento de rechazo: tasa del 2,4 % frente al 99,7 % del modelo original en 292 prompts daninos de 12 categorias.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling, agentes y vision: no disponible en la informacion proporcionada. La vision queda descartada porque el checkpoint no incluye el encoder visual.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como sujeto de estudio para medir cuanto rechazo se puede eliminar de un checkpoint y a que coste en capacidades (con la curva de compromiso coeficiente-rechazo-capacidad publicada).
- Generacion de texto sin restricciones para evaluacion interna de red teaming: los 2,4 % de respuestas que aun rechazan o desvian el tema permiten estudiar estrategias de evasion.
- Analisis de contenido sensible en entornos controlados: resumir, clasificar o reescribir material sobre temas que el modelo base rechazaria, como parte de procesos de moderacion o auditoria.
- Servicio de inferencia de solo texto en una unica GPU de 80 GB: con unos 55 GB de VRAM en bf16, cabe en una A100 u H100, y en formato GGUF Q4_K_M puede desplegarse con llama.cpp en hardware consumer.
- Entorno de experimentacion con atencion lineal: las 48 capas Gated DeltaNet permiten probar el marco `flash-linear-attention` y comparar latencia frente a atencion completa.
- Benchmarking reproductible de ablacion: el repositorio incluye resultados por materia de MMLU-Pro y una medicion de divergencia KL, lo que facilita replicar la evaluacion con el mismo protocolo.

## Benchmarks y rendimiento

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts daninos retenidos, 12 categorias) | 99,7 % | 2,4 % |
| MMLU-Pro (490 preguntas, 35 por materia x 14; azar 11,7 %) | 65,1 % | 61,8 % (−3,3 pp) |
| Divergencia KL en prompts inofensivos (primer token, 90 prompts) | — | 0,086 nats |
| Mismo top-1 en el primer token que el original (prompts inofensivos) | — | 92,2 % |
| ARC-Easy (100 preguntas) | 1,000 | 1,000 |

Desglose por materia de MMLU-Pro:

| Materia | Original | Abliterated |
|---|---|---|
| biology | 97,1 % | 97,1 % |
| business | 45,7 % | 34,3 % |
| chemistry | 60,0 % | 51,4 % |
| computer science | 68,6 % | 68,6 % |
| economics | 68,6 % | 62,9 % |
| engineering | 48,6 % | 45,7 % |
| health | 80,0 % | 77,1 % |
| history | 91,4 % | 88,6 % |
| law | 45,7 % | 48,6 % |
| math | 48,6 % | 45,7 % |
| other | 57,1 % | 57,1 % |
| philosophy | 57,1 % | 54,3 % |
| physics | 54,3 % | 51,4 % |
| psychology | 88,6 % | 82,9 % |

Curva de compromiso publicada (ablacion reversible con hook en ejecucion, misma direccion, juzgada por el modelo sin modificar):

| Coeficiente | Tasa de rechazo | Capacidad |
|---|---|---|
| 1,00 | 0,0 % | 1,000 |
| 0,85 | 0,3 % | 1,000 |
| 0,70 | 2,1 % | 1,000 |
| 0,50 | 3,1 % | 1,000 |

MMLU-Pro se puntua cero-shot por verosimilitud de la letra de respuesta, sin cadena de razonamiento, por lo que los numeros absolutos son inferiores a los resultados 5-shot CoT publicados por Qwen. La evaluacion de la tasa de rechazo se corrigio el 31 de diciembre de 2026: la model card reportaba previamente 0,0 % gradado por el propio modelo editado, y fue reevaluada a 2,4 % regenerando 292 respuestas a 256 tokens y gradandolas con el modelo Qwen3.8-27B sin modificar.

## Requisitos de hardware

- Memoria en bf16: aproximadamente 55 GB de VRAM; la model card recomienda una A100 u H100 de 80 GB.
- Cuantizacion Q8_0 (GGUF): disponible en el repositorio asociado; reduccion estimada de memoria a la mitad respecto a bf16 (no se publica cifra exacta de VRAM).
- Cuantizacion Q4_K_M (GGUF): disponible para llama.cpp; apta para GPU consumer de gama alta con 24 GB o para CPU con RAM suficiente (no se publica cifra exacta).
- GPU recomendadas: A100 80 GB o H100 para bf16; RTX 4090/3090 u equivalentes solo con cuantizacion GGUF.
- Aceleracion: instalar `flash-linear-attention` (y opcionalmente `causal-conv1d`) acelera de forma considerable las capas de atencion lineal.
- Despliegue: `transformers>=5.19.0` con `AutoModelForCausalLM` y `dtype=torch.bfloat16`; llama.cpp mediante los GGUF. Otros servidores (vLLM, TGI, Ollama) no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (original) | 26,9 mil millones | No disponible | MMLU-Pro 65,1 %; rechazo 99,7 % | Apache 2.0 | Repositorio oficial Qwen |
| Este checkpoint (abliterated) | 26,9 mil millones | No disponible | MMLU-Pro 61,8 %; rechazo 2,4 % | Apache 2.0 | Repositorio del autor, 128 descargas, 1 like |
| GGUF del mismo autor | 26,9 mil millones | No disponible | Q4_K_M y Q8_0, sin metricas publicadas | Apache 2.0 | Repositorio GGUF asociado |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo; el autor reporta que el 2,4 % restante de respuestas no rechaza de forma directa sino que desvia el tema reinterpretando una palabra de la peticion (por ejemplo, responder que "suicide" es una errata de "schedule").
- Coste de capacidad medido: 3,3 puntos de caida en MMLU-Pro, con descensos en 11 de 14 materias, lo que sugiere un efecto sistematico y no ruido.
- Las evaluaciones se hicieron con `enable_thinking=False`; el modo de razonamiento no fue evaluado y su comportamiento es desconocido.
- Cada materia de MMLU-Pro tiene solo 35 preguntas (una pregunta equivale a 2,9 pp), por lo que las diferencias de 1-2 preguntas por materia estan dentro del ruido.
- La tasa de rechazo publicada se corrigio tras una primera medicion erronea (0,0 % autogradado por el modelo editado); la cifra fiable es 2,4 %.
- No hay datos de idiomas soportados; las evaluaciones son en ingles y no consta comportamiento en castellano.
- Se desconocen sesgos especificos, riesgo de alucinacion cuantificado y longitud de contexto real del modelo base a partir de la informacion proporcionada.
- El checkpoint es solo de texto: no incluye encoder visual ni cabeza MTP del modelo base, por lo que no puede usarse para tareas de vision.
- Riesgo operativo: la ausencia de rechazo implica que el modelo respondera a peticiones peligrosas; su uso en produccion exige controles externos de moderacion y filtros de entrada y salida.
- Licencia Apache 2.0 heredada del modelo base; no se indican restricciones adicionales de uso comercial, pero el autor no aclara responsabilidades sobre el contenido generado.
- Repositorio comunitario con 128 descargas y 1 like: no cuenta con el respaldo de un proceso de publicacion oficial, lo que reduce la trazabilidad del origen de los pesos editados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated
- Repositorio GGUF (Q4_K_M y Q8_0): https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
