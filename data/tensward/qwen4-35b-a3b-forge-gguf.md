# Tensward/Qwen4-35B-A3B-Forge-GGUF

## Resumen

Qwen4-35B-A3B-Forge es una familia de cuantizaciones GGUF del modelo Qwen4-35B-A3B desarrollado por el equipo Qwen, publicada por el usuario Tensward. El objetivo es empaquetar el modelo completo en una unica GPU de 24 GB manteniendo una ventana de contexto de 64k tokens, algo que las cuantizaciones estandar no consiguen por el tamano del modelo base. Se ofrecen dos variantes: Balanced (4,33 bpw) y Speed (4,01 bpw), ademas de una copia en 4 bits de la cabeza MTP (multi-token prediction) del modelo.

El modelo base es un transformer de tipo mixture-of-experts con 56.376.690.560 parametros totales segun los safetensors del repositorio original, aunque la nomenclatura comercial lo denomine "35B-A3B", lo que sugiere del orden de 3.000 millones de parametros activos por token. Incorpora ademas una cabeza MTP de una sola capa que permite decodificacion especulativa, y una tabla de embeddings n-gram que el autor mantiene fuera de la GPU.

La relevancia de esta ficha es practica: demuestra que es posible servir un modelo MoE de gran tamano con contexto largo en hardware consumer de gama alta (RTX 4090) o en GPUs de centro de datos de gama media (NVIDIA L4), con mediciones reales de throughput y divergencia KL frente al Q8_0 de referencia. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP de una capa y tabla de embeddings n-gram (per_layer_token_embd) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (la denominacion A3B sugiere ~3B, sin confirmacion en la informacion) |
| Longitud de contexto | 64k tokens (configuracion de referencia del autor); 32k en la configuracion rapida para RTX 4090 |
| Tipos de cuantizacion | GGUF: Q4_K, IQ4_XS, Q3_K, Q5_K, Q6_K, Q8_0, IQ4_NL; dos recetas (Balanced 4,33 bpw, Speed 4,01 bpw) y cabeza MTP en Q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards por cuantizacion |
| Tamano en GPU | Balanced 19,38 GiB; Speed 18,09 GiB; cabeza MTP Q4 1,01 GiB |
| Tamano del repositorio | 53,2 GB |
| Herramienta de cuantizacion | llama-quantize (llama.cpp b12980) sobre el Q8_0 de Unsloth |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con proyecciones enrutadas (routed experts) y expertos compartidos, ademas de modulos `ssm_*` que apuntan a componentes de tipo state-space hybrid. Incluye un indexer de atencion, componentes `hc_*`, `nextn.*` y `ple_*`, y una cabeza MTP de una sola capa que actua como modelo borrador para decodificacion especulativa. La tabla de embeddings n-gram (`per_layer_token_embd`, 10,73 GiB en IQ4_NL) se mantiene en disco y se lee bajo demanda, lo que permite que el resto del modelo quepa en VRAM.

Esta publicacion no entrena el modelo: solo cambia la precision de los pesos. La cuantizacion se hizo con `llama-quantize` de llama.cpp b12980 a partir del GGUF Q8_0 de Unsloth, usando una importance matrix (imatrix) calculada sobre cinco fragmentos de 2.048 tokens de codigo, llamadas a herramientas y prosa. La receta Balanced usa Q4_K en las proyecciones down de los expertos enrutados, IQ4_XS en gate y up, Q6_K en expertos compartidos y `ssm_*`, y Q8_0 en atencion, indexer y componentes auxiliares. La receta Speed rebaja capas intermedias a Q3_K e IQ4_XS y los expertos compartidos a Q5_K. No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens ni las fases de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto conversacional, con soporte de plantilla Jinja (`--jinja`) en llama-server.
- Razonamiento multi-paso y uso como agente, segun los tags del repositorio y la presencia de cabeza MTP para decodificacion especulativa.
- Generacion de codigo y llamadas a herramientas (tool calling): la imatrix se construyo especificamente con texto de codigo y tool-calls.
- Decodificacion especulativa mediante la cabeza MTP incluida o una copia separada en 4 bits, con hasta dos tokens borrador por paso.
- Servicio multi-usuario: la configuracion de referencia para L4 usa cuatro slots (`-np 4`) con 64k de contexto.
- Soporte de endpoints compatibles (tag `endpoints_compatible`), lo que sugiere integracion con APIs estilo OpenAI a traves de llama-server.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo: con la variante Speed en una RTX 4090 y 32k de contexto, un desarrollador puede mantener conversaciones largas sobre un repositorio completo, con decodificacion especulativa a dos tokens borrador que acelera la generacion de parches y tests.
- Servicio de agente con tool calling en produccion: la variante Speed en una L4 con cuatro slots permite atender varias sesiones concurrentes de un agente que invoca funciones, aprovechando la imatrix afinada con texto de tool-calls para preservar la calidad en ese dominio.
- Procesamiento de documentos largos: con 64k de contexto en una unica GPU de 24 GB, el modelo puede resumir o extraer informacion de contratos, informes o transcripciones sin trocear el texto.
- Despliegue en infraestructura de coste contenido: una L4 de 24 GB es una opcion habitual en entornos cloud economicos; la configuracion Balanced sin cabeza MTP deja el modelo completo en 19,38 GiB y permite servir con contexto de 64k y cuatro slots.
- Evaluacion comparativa de cuantizaciones: el repositorio publica divergencias KL frente al Q8_0 de referencia en codigo y prosa, lo que permite a un equipo decidir entre Balanced y Speed segun su tolerancia a la perdida de fidelidad.
- Chat de atencion al cliente multi-turno: la ventana de 64k y el soporte de plantilla Jinja permiten mantener historiales largos y sistem prompts complejos en un solo servidor local, sin depender de APIs externas.
- Experimentacion en investigacion: al estar bajo Apache 2.0 y en formato GGUF, el modelo se puede modificar, redistribuir y ejecutar en laboratorios con GPUs consumer para estudiar el comportamiento de MoE con decodificacion especulativa.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Si publica mediciones de fidelidad y throughput:

| Metrica | Unsloth UD-IQ4_XS (ref.) | Balanced 4,33 bpw | Speed 4,01 bpw |
|---|---|---|---|
| KLD en codigo (menor es mejor) | 0,0131 | 0,0123 | 0,0184 |
| Mismo token top en codigo | 98,0 % | 97,8 % | 97,6 % |
| KLD en prosa | 0,0508 | 0,0559 | 0,0754 |
| Mismo token top en prosa | 89,4 % | 89,9 % | 88,0 % |

| Configuracion | Throughput |
|---|---|
| L4, Speed, un token borrador, umbral 0 | 78,4 tok/s |
| L4, Speed, un token borrador, umbral 0,5 | 67,7 tok/s |
| L4, cabeza MTP Q8_0 integrada, umbral 0,5 | 66,9 tok/s |
| RTX 4090, Speed, dos tokens borrador, umbral 0 | 143 tok/s |
| RTX 4090, Speed, dos tokens borrador, umbral 0,5 | 126 tok/s |

Con la cabeza MTP activa, las respuestas a temperatura 0 no coinciden palabra por palabra con las del modelo sin cabeza: en los diez puntos de divergencia medidos en L4, el token elegido con cabeza era la segunda opcion sin ella, con probabilidad entre el 33 % y el 49 %. No se midio si cambia la calidad de las respuestas.

## Requisitos de hardware

- VRAM para inferencia: Balanced ocupa 19,38 GiB en GPU; Speed ocupa 18,09 GiB; la cabeza MTP en Q4 anade 1,01 GiB (la Q8_0 integrada ocupa 1,87 GiB).
- GPU recomendadas: NVIDIA L4 (22,0 GiB utilizables) y RTX 4090 (24 GB). Cualquier tarjeta de 24 GB sirve para la variante Balanced; la L4 deja unos 0,6 GiB libres con la configuracion Speed y cuatro slots a 64k.
- Cabe en GPU consumer: si, en RTX 4090 y en tarjetas de 24 GB. No cabe en GPUs de 16 GB ni de 12 GB con contexto de 64k.
- Despliegue: llama.cpp b12980 con un parche pequeno del autor (necesario para la variable `LLAMA_SPEC_MAX_CONCURRENCY`); llama-server como servidor. No se mencionan vLLM, TGI ni Ollama en la informacion.
- Almacenamiento: el repositorio completo pesa 53,2 GB; la tabla n-gram de 10,73 GiB permanece en disco y se lee bajo demanda (tras la prueba completa en L4, 265 MiB estaban en RAM).
- Latencia y throughput: 78,4 tok/s en L4 y 143 tok/s en RTX 4090 con umbral 0; bajan a 67,7 y 126 tok/s respectivamente con umbral 0,5.
- Nota operativa: las lineas de ejemplo escuchan solo en 127.0.0.1; para exponer el servidor hay que anadir `--api-key-file`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Forge (esta ficha) | 56,4 B totales | 64k | GGUF, Apache 2.0 | Optimizado para una GPU de 24 GB; incluye cabeza MTP y tabla n-gram en disco |
| Qwen4-35B-A3B (base, Qwen) | 56,4 B totales | no disponible | safetensors, Apache 2.0 | Modelo original sin cuantizar; requiere mas VRAM |
| Unsloth Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 56,4 B totales | no disponible | GGUF, Apache 2.0 | Referencia de cuantizacion; KLD en codigo 0,0131 y en prosa 0,0508 |
| Unsloth Qwen4-35B-A3B-GGUF (Q8_0) | 56,4 B totales | no disponible | GGUF, Apache 2.0 | Fuente de la cuantizacion Forge; no cabe en 24 GB con contexto largo |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- No se han publicado benchmarks de tareas; las unicas metricas son divergencia KL y throughput. La calidad real en codigo, matemáticas o razonamiento no esta cuantificada.
- La variante Speed pierde fidelidad frente a Balanced: KLD en prosa de 0,0754 frente a 0,0559, y en codigo de 0,0184 frente a 0,0123. Para tareas sensibles a la precision conviene Balanced.
- Con la cabeza MTP activa, las respuestas a temperatura 0 no son identicas a las del modelo sin cabeza; no se midio si esto afecta a la calidad.
- La configuracion de referencia depende de un parche no publicado en el repositorio principal de llama.cpp; sin el, el comportamiento de `LLAMA_SPEC_MAX_CONCURRENCY` no esta medido.
- El servidor llama-server no tiene autenticacion propia; hay que usar `--api-key-file` antes de exponerlo en red.
- En L4 con Speed y cuatro slots quedan unos 0,6 GiB libres; una sesion de escritorio en la misma tarjeta puede consumir mas y provocar OOM.
- El rendimiento multi-usuario en RTX 4090 requiere scripts adicionales del autor; los numeros publicados son de un solo usuario.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingue concreto sin evaluacion propia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base Qwen4-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tensward/Qwen4-35B-A3B-Forge-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth usado como fuente: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Ejemplos y parche de llama.cpp del autor: https://github.com/Tensward/tensward/tree/main/examples/qwen4-35b-a3b-24gb
