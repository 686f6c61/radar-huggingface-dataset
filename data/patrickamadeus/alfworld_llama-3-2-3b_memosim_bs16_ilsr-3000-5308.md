# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.3000.5308

## Resumen

Este modelo es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario patrickamadeus, orientado especificamente a tareas de agentes en entornos de texto. El objetivo concreto es resolver ALFWorld, un benchmark de tareas domesticas en TextWorld donde un agente debe navegar, manipular objetos y completar instrucciones en lenguaje natural mediante interacciones multi-paso. No se trata de un modelo de proposito general, sino de un artefacto de investigacion para evaluar una metodologia de entrenamiento concreta denominada MemoSim.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parametros (3.606.752.256 reales segun los pesos en safetensors) y hereda su ventana de contexto y tokenizador. La innovacion no reside en la arquitectura, que es un transformer decoder-only estandar, sino en la receta de datos: se combinan 21.335 trayectorias expertas del dataset `osunlp/early-experience` con 21.126 filas de reflexion generadas por un modelo mayor (Qwen3.8-27B-FP8) que simulan resultados alternativos bajo el esquema MemoSim.

Es relevante ahora porque documenta un punto de control intermedio (paso 3.000 de 5.308) de un entrenamiento supervisado con un 73,4% de exito en el split visto de ALFWorld, lo que sirve como referencia reproducible para quienes investigan agentes basados en modelos pequenos y tecnicas de reflexion sintetica. El repositorio tiene un uso muy limitado (39 descargas, 1 like) y su interes es fundamentalmente academico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2-3B no disponible en la informacion |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (heredados de Llama 3.2-3B-Instruct, no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/License-3.2-3B-Instruct (meta-llama/Llama-3.2-3B-Instruct) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2-3B-Instruct sin modificaciones estructurales: un transformer decoder-only con atencion causal estandar, RoPE y normalizacion RMSNorm. El ajuste es completo (todos los pesos se actualizan), no LoRA ni adaptadores. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, scheduler coseno con un 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

La receta de datos es el elemento diferenciador. La etapa 1 (`ILSR.3000.5308`) mezcla y baraja dos fuentes: 21.335 filas expertas publicadas en `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) y 21.126 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (denominado `r2`), filtradas con el modelo base. El total son 42.461 filas, lo que equivale a 1,13 epocas sobre el conjunto; el checkpoint publicado corresponde al paso 3.000 de un schedule de 5.308 pasos, es decir, un snapshot intermedio y no el modelo final. Cada paso equivale a una actualizacion del optimizador con 16 filas efectivas (bs16).

## Capacidades

- Generacion de texto y razonamiento multi-paso en entornos de texto estructurado (TextWorld/ALFWorld).
- Planificacion de acciones secuenciales: navegar entre habitaciones, localizar y manipular objetos, cumplir instrucciones compuestas.
- Formato de interaccion de agente: el modelo esta entrenado para emitir acciones y procesar observaciones del entorno en turnos sucesivos.
- Reflexion y correccion: parte del entrenamiento usa filas de reflexion que modelan alternativas y sus consecuencias simuladas, lo que favorece la reconsideracion de acciones.
- Capacidades generales de Llama 3.2-3B-Instruct presumiblemente conservadas (generacion, codigo basico, matematicas simples), aunque no se documentan ni se evaluan en la model card.
- Soporte de tool calling / function calling: no disponible de forma nativa documentada; el modelo usa el formato de acciones de ALFWorld, no un esquema generico de funciones.
- Capacidades multilingues: no documentadas; el entrenamiento es en ingles (ALFWorld y las reflexiones sinteticas).
- Modo thinking explicito: no disponible; no se mencionan etiquetas think en la model card.

## Casos de uso

- Investigacion en agentes de texto: reproducir el resultado de 73,4% de exito en ALFWorld (split visto, 128 episodios, 50 pasos, temperatura 0,4) y comparar recetas de datos con y sin reflexion sintetica.
- Evaluacion de reflexion sintetica: analizar el impacto de las 21.126 filas generadas por Qwen3.8-27B-FP8 frente a un ajuste solo con datos expertos, aislando la contribucion de MemoSim.
- Baseline para agentes domesticos simulados: usar el modelo como punto de partida en entornos tipo TextWorld para tareas de manipulacion de objetos e instrucciones compuestas.
- Estudio de checkpoints intermedios: al ser un snapshot del paso 3.000 de 5.308, permite analizar la curva de aprendizaje y el sobreajuste en tareas de agente con pocos datos.
- Destilacion y comparativas de tamano: servir como referencia de un modelo de 3B frente a alternativas mayores (por ejemplo, el Qwen3.8-27B usado para generar reflexiones) en coste y latencia de inferencia.
- Docencia y experimentacion con LlamaFactory: el repositorio documenta hiperparametros completos (lr, scheduler, optimizador, precision, semilla), lo que facilita replicar el pipeline en laboratorios con recursos limitados.
- Despliegue en entornos con GPU de gama media para simulaciones por lotes de episodios ALFWorld, dado el reducido tamano del modelo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split visto) | Tasa de exito | 73,4 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos del update 3000 de 5308 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible. Tampoco se aportan comparaciones con el modelo base ni con otras variantes del mismo autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, mas overhead (valores estimados, no publicados por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion por lotes a gran escala; RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX A6000 para desarrollo e inferencia individual.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) y, con cuantizacion agresiva, en tarjetas de 8-12 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: vLLM y TGI para servido con throughput alto; llama.cpp y Ollama para ejecucion local con cuantizacion GGUF (requiere conversion desde safetensors); transformers con `AutoModelForCausalLM` para scripts de evaluacion de agentes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (visto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_MemoSim) | 3,6B | 4.096 (entrenamiento) | 73,4% | llama3.2 | Hugging Face, 39 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K nativo (no confirmado en la card) | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B-FP8 (generador de reflexiones) | ~27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en ALFWorld dentro de la informacion proporcionada, por lo que la comparativa de rendimiento queda limitada a la referencia del modelo base, cuyo resultado en este benchmark no se documenta.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.308): no representa el modelo final del schedule y su rendimiento puede no ser el maximo alcanzable.
- Especializacion estrecha: el ajuste esta orientado a ALFWorld y el formato de acciones de TextWorld; su rendimiento en conversacion general, codigo o tareas fuera del benchmark no esta evaluado y probablemente se degrade respecto al modelo base.
- Entrenamiento solo en ingles: el dataset experto y las reflexiones sinteticas estan en ingles, por lo que el uso en castellano no esta validado.
- Riesgo de alucinacion en la planificacion de acciones: el modelo puede emitir acciones invalidas o inventar objetos y ubicaciones no presentes en el entorno, especialmente fuera de la distribucion de entrenamiento.
- Sesgos: no documentados por el autor; al heredar Llama 3.2-3B-Instruct, conserva los sesgos del modelo base, agravados por la falta de evaluacion especifica.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, requisitos de atribucion y politicas de uso aceptable de Meta; es necesario revisar el texto completo antes de cualquier despliegue productivo.
- Trazabilidad limitada: solo 39 descargas y 1 like, sin pipeline declarado ni idiomas; el autor no publica evaluacion en el split no visto de ALFWorld, lo que impide estimar la generalizacion.
- Dependencia del generador de reflexiones: la calidad de las filas sinteticas depende de Qwen3.8-27B-FP8 y del filtrado con el modelo base, un proceso no documentado en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.3000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Framework de entrenamiento (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
- Repositorio de evaluacion mencionado (verl-agent): https://github.com/langfengQ/verl-agent
