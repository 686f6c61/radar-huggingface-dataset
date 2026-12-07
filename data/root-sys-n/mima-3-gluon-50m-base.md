# root-sys-n/Mima-3-Gluon-50m-Base

## Resumen

Mima 3 Gluon 50m Base es un modelo de lenguaje encoder-decoder de 50,02 millones de parametros, entrenado desde cero para turco por el autor root-sys-n. Forma parte de la familia Mima 3 y se presenta como un modelo base de pre-entrenamiento, no ajustado para instrucciones, con una ventana de contexto definida por un vocabulario BPE de 16K tokens turcos. Su interes principal no es el rendimiento bruto, sino su caracter experimental: incorpora una arquitectura hibrida poco habitual (GRU bidireccional combinada con transformer en el encoder, y FiLM mas ShortConv en el decoder) y publica una auditoria mecanicista con ablaciones cuantificadas.

El modelo se entreno sobre 2.390 millones de tokens en 73.000 pasos, alcanzando una perplejidad de validacion de 29,88. La model card documenta hallazgos de ablacion que miden la contribucion de cada componente al rendimiento, lo que lo convierte en un caso de estudio util para investigadores interesados en arquitecturas alternativas a los transformers puros y en el analisis de circuitos internos.

Por su tamano y su naturaleza de modelo base sin alineacion, no esta pensado para uso en produccion como asistente, sino como punto de partida para fine-tuning, experimentacion arquitectonica o investigacion en mecanistica interpretability aplicada al turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder hibrida: encoder con BiGRU + transformer bidireccional; decoder con FiLM + ShortConv causal |
| Parametros totales | 50,02 M (4E + 14D) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (vocabulario BPE de 16K; la model card no especifica ventana) |
| Tipos de cuantizacion | INT8 (50 MB, +0,0% PPL), INT4 group-64 (28 MB, +5,7% PPL) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,2 GB; la model card no detalla safetensors/GGUF) |

## Arquitectura y entrenamiento

El encoder consta de 4 capas: una GRU bidireccional de 2 capas, una cabeza de "afecto subcortical" de 8 canales y un transformer bidireccional de 2 capas. El decoder tiene 14 capas: las 10 primeras (D0-D9) aplican modulacion FiLM con inicializacion a cero, y las 4 restantes (D10-D13) son de cristalizacion pura. Cada capa del decoder incorpora una ShortConv causal de kernel 4, QK-Norm y Logit Soft-Cap con valor 30,0. La dimension del modelo es d=512 y la de la capa feed-forward d_ff=1024.

El entrenamiento se realizo desde cero sobre 2.390 millones de tokens de turco durante 73.000 pasos, con un vocabulario BPE turco de 16K. La model card no menciona RLHF, DPO ni ajuste por instrucciones, coherente con su etiqueta de modelo base. La innovacion tecnica destacable es la auditoria mecanicista publicada en el paso 61.000, que cuantifica el impacto de cada componente: desactivar ShortConv(k=4) incrementa la PPL un 36,9%, desactivar la direccion inversa de la BiGRU la incrementa un 35,0%, y desactivar FiLM en el decoder la incrementa un 6,4%. La cuantizacion INT8 no degrada la perplejidad (0,0%), mientras que INT4 group-64 la empeora un 5,7%.

## Capacidades

- Generacion de texto en turco (modelo base, sin alineacion para instrucciones).
- Razonamiento linguistico basico y comprension lectora en turco, segun los benchmarks publicados.
- Conversacion en turco a nivel de continuacion de texto (TR-Conversation: 70,5% en Mima-TR-MicroBench v2).
- Conocimiento cultural turco limitado (35,25% en el subconjunto de cultura de MicroBench v1).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo turco.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion en mecanistica interpretability: la publicacion de ablaciones por componente permite reproducir experimentos sobre la contribucion de ShortConv, BiGRU y FiLM al rendimiento, usando el modelo como banco de pruebas controlado.
- Fine-tuning para tareas turcas de clasificacion o generacion: al ser un modelo base de 50 M, se puede ajustar con pocos recursos en tareas como resumen, parafrasis o respuesta a preguntas sobre dominios acotados.
- Estudio de arquitecturas hibridas GRU-transformer: util para comparar el coste y beneficio de combinar recurrencia bidireccional con atencion en modelos pequenos.
- Prototipado educativo: su tamano reducido (28-50 MB cuantizado) permite desplegarlo en entornos con recursos minimos para demostrar pipelines de NLP en turco.
- Generacion de texto turco de bajo coste en dispositivos: la cuantizacion INT4 group-64 con solo +5,7% de PPL lo hace viable en CPU o hardware embebido para tareas de continuacion de texto no criticas.
- Base para experimentos de destilacion o pre-entrenamiento continuado en turco: sirve como inicializacion para modelos mayores o para estudiar el efecto de mas datos en un vocabulario BPE de 16K.

## Benchmarks y rendimiento

| Benchmark | Preguntas | Puntuacion | Taban aleatoria |
|---|---|---|---|
| Mima-TR-MicroBench v1 | 2.000 | 32,25% (Dil: 42,0% · Kultur: 35,25%) | 25,0% |
| Mima-TR-MicroBench v2 | 1.600 | 29,19% (TR-Conversation: 70,5% · TR-Knowledge: 37,0%) | no disponible |
| Belebele-TR | 900 | 26,89% | 25,0% |
| XCOPA-TR | 500 | 52,60% | 50,0% |
| XNLI-TR | 2.490 | 33,73% | 33,33% |

Los resultados se sitúan en general ligeramente por encima del azar, lo que es coherente con un modelo base de 50 M sin ajuste por instrucciones. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (50 M de parametros); aproximadamente 50 MB en INT8 y 28 MB en INT4 group-64.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo cabe en CPU sin problema.
- Cabe en consumer GPU: si, en cualquier GPU con al menos 1 GB de memoria, e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la arquitectura hibrida no estandar probablemente requiera el codigo propio del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Mima 3 Gluon 50m Base | 50,02 M | no disponible | Turco | Apache 2.0 | Encoder-decoder hibrida con auditoria mecanicista |
| Otros modelos base turcos de ~50 M | no disponible | no disponible | Turco | no disponible | No se dispone de comparativas publicadas en la informacion proporcionada |
| Modelos multilingues pequenos (p. ej., distilados) | no disponible | no disponible | Multiples | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de comparativas directas con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene conversaciones de forma fiable sin fine-tuning.
- Rendimiento cercano al azar en la mayoria de benchmarks de conocimiento y comprension, lo que indica capacidad limitada.
- Riesgo alto de alucinacion y de generar texto incoherente en dominios fuera de su distribucion de entrenamiento.
- Solo soporta turco; no hay capacidades multilingues documentadas.
- La longitud de contexto no esta especificada en la model card, lo que dificulta planificar su uso en tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el bajo rendimiento y la falta de alineacion lo hacen inadecuado para produccion sin validacion exhaustiva.
- La arquitectura hibrida no estandar puede limitar la compatibilidad con herramientas de inferencia convencionales (vLLM, llama.cpp, TGI).
- No se documentan sesgos especificos, pero al entrenarse solo con turco puede reflejar sesgos del corpus utilizado.

## Enlaces

- Hugging Face: https://huggingface.co/root-sys-n/Mima-3-Gluon-50m-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
