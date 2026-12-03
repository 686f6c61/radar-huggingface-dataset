# prithivMLmods/flint-v1.1-GGUF

## Resumen

flint-v1.1-GGUF es la distribucion cuantizada en formato GGUF del modelo Recursive Flint 1.1, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Recursive y orientado especificamente a agentes autonomos de programacion. El modelo original cuenta con 39.800 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, activando 6 de 256 expertos enrutados mas 1 experto compartido a lo largo de 47 capas MoE que siguen a 2 capas densas. Su ventana de contexto alcanza los 262.144 tokens, lo que lo situa en la gama alta para tareas de ingenieria de software con repositorios extensos.

La innovacion arquitectonica principal es su atencion intercalada: combina 35 capas de atencion deslizante codificadas con RoPE (ventana de 513 tokens) con 14 capas de atencion completa sin codificacion posicional. Esto reduce el coste computacional del contexto largo sin sacrificar el acceso global a la informacion. El modelo soporta razonamiento explicito mediante el campo `reasoning_content` y tool calling multi-turno, y esta disenado para integrarse en arneses de agentes de codigo.

Esta publicacion concreta, mantenida por prithivMLmods, ofrece seis variantes cuantizadas de 4 bits (NVFP4, MXFP4_MOE, IQ4_NL, IQ4_XS, Q4_K_M y Q4_K_S) que reducen el checkpoint BF16 original de aproximadamente 80 GB a ficheros de entre 21,3 y 24,2 GB. Las variantes NVFP4 y MXFP4_MOE estan optimizadas para aceleradores NVIDIA Blackwell con Tensor Cores FP4 nativos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion intercalada (sliding-window + full attention) |
| Parametros totales | 39.785.323.896 (~39,8B) |
| Parametros activos | ~2,5B por token (6 de 256 expertos enrutados + 1 compartido, 47 capas MoE tras 2 densas) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4, MXFP4_MOE, IQ4_NL, IQ4_XS, Q4_K_M, Q4_K_S (todas de 4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint original en BF16, ~80 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE sobre transformer con dos capas densas iniciales seguidas de 47 capas MoE. El enrutamiento selecciona 6 expertos de un total de 256 mas un experto compartido, lo que da lugar a los ~2,5B parametros activos por token. La capa de atencion es intercalada: 35 capas usan atencion deslizante con ventana de 513 tokens y codificacion posicional RoPE, mientras que 14 capas aplican atencion completa sin codificacion posicional. Esta combinacion permite manejar contextos de 262.144 tokens con un coste de atencion contenido.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo soporta razonamiento explicito (`reasoning_content`) y tool calling multi-turno, y la model card reporta que mantiene una precision solida bajo cuantizacion NVFP4 de 4 bits. Se distribuye con un kit de servicio SGLang para GPUs B300 y H200.

## Capacidades

- Generacion de texto y razonamiento explicito mediante el modo de pensamiento (`reasoning_content`).
- Programacion y resolucion de tareas de ingenieria de software: parcheo de repositorios, ejecucion en terminal y tareas de tipo SWE-bench.
- Tool calling y function calling multi-turno, con una tasa de errores de tool call no ejecutables de ≤0,4% en seis arneses de agentes de codigo.
- Razonamiento multi-paso y comportamiento agentico autonomo.
- Razonamiento matematico (la model card incluye pruebas de problemas de algebra y aritmetica de palabras).
- Capacidades multilingues limitadas: solo se declara soporte de ingles.
- No se declara soporte de vision ni de audio en la informacion disponible.

## Casos de uso

- Agentes autonomos de programacion: el modelo puede operar en entornos de terminal y aplicar parches a repositorios, con un 64,5% en Terminal-Bench 2.1 y un 91,5% en SWE-bench Pro v2, lo que lo hace adecuado para pipelines de correccion automatica de bugs.
- Resolucion de issues en repositorios reales: con 262.144 tokens de contexto puede ingerir grandes fragmentos de codigo y documentacion, y su 76,6% en SWE-bench Verified respalda su uso en tareas de parcheo verificadas.
- Integracion en CI/CD: el soporte de tool calling multi-turno y la baja tasa de errores de ejecucion (≤0,4%) permiten conectarlo a herramientas de build, test y despliegue dentro de pipelines automatizados.
- Asistentes de codigo en IDE: la cuantizacion IQ4_NL de 22,6 GB cabe en GPUs de consumo alto o profesionales, permitiendo inferencia local con velocidades de generacion de ~235 tokens/s en una RTX PRO 6000 Blackwell.
- Automatizacion de tareas de terminal y shell: el rendimiento en Terminal-Bench 2.1 lo hace apto para agentes que ejecutan comandos y validan resultados en entornos controlados.
- Evaluacion de instrucciones y agentes: su 96,2% en IFEval y 66,8% en MCP-Atlas lo hacen util para construir asistentes que deben seguir instrucciones estrictas y coordinar herramientas MCP.
- Despliegue en servidores Blackwell: las variantes NVFP4 y MXFP4_MOE aprovechan Tensor Cores FP4 de GPUs B200, B300 o RTX PRO 6000 para inference de baja latencia en produccion.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 64,5% |
| SWE-bench Pro v2 | 91,5% |
| SWE-bench Verified | 76,6% |
| MCP-Atlas | 66,8% |
| IFEval | 96,2% |
| Errores de tool call no ejecutables | ≤0,4% (en 6 arneses) |

Prueba de inferencia con IQ4_NL en NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB VRAM), `llama-cli`, Flash Attention activado, KV cache `q8_0`, contexto de 16.384 tokens:

| Metrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 111,04 tokens/s |
| Velocidad media de generacion | 235,24 tokens/s |
| Tiempo total de ejecucion | 51,9 s |
| VRAM pico | 22,07 GiB |
| Uso pico de GPU | 92% |
| Capas offloaded | 99 (`-ngl 99`) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada: entre 21,3 GB (IQ4_XS) y 24,2 GB (Q4_K_M) para los pesos; con contexto de 16.384 tokens y KV cache `q8_0` el consumo pico medido fue de 22,07 GiB para IQ4_NL.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell, B200, B300 y RTX 50-series para las variantes NVFP4 y MXFP4_MOE (Tensor Cores FP4 nativos); H200 y B300 para el kit SGLang del checkpoint BF16.
- GPU de consumo: las variantes de 4 bits (~21-24 GB) caben en GPUs con 24 GB de VRAM como la RTX 4090, aunque con contexto limitado; para contexto completo de 262.144 tokens se requiere mucha mas VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-cpp`), text-generation-inference (tag declarado), SGLang (kit oficial para B300 y H200) y transformers para el modelo base.
- Latencia y throughput: ~235 tokens/s de generacion y ~111 tokens/s de procesamiento de prompt en RTX PRO 6000 Blackwell con IQ4_NL; el rendimiento varia segun hardware, prompt y configuracion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni especificaciones de modelos comparables de la misma categoria (MoE orientados a agentes de codigo). Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo donde puede producir parches sintacticamente validos pero funcionalmente incorrectos.
- La tasa de errores de tool call no ejecutables (≤0,4%) no es cero; en produccion conviene validar y sandboxear las llamadas a herramientas.
- Las cuantizaciones de 4 bits pueden degradar ligeramente la calidad frente al checkpoint BF16; la model card solo afirma precision solida bajo NVFP4.
- El contexto completo de 262.144 tokens exige una VRAM muy superior a la de GPUs de consumo; en configuraciones de 24 GB habra que limitar el contexto.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base RecursiveSI/flint-v1.1 por si anaden restricciones adicionales.
- Las variantes NVFP4 y MXFP4_MOE dependen de hardware Blackwell; en GPUs anteriores no se aprovecha la aceleracion FP4.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Fichero NVFP4: https://huggingface.co/prithivMLmods/flint-v1.1-GGUF/blob/main/flint-v1.1-NVFP4.gguf
- Fichero MXFP4_MOE: https://huggingface.co/prithivMLmods/flint-v1.1-GGUF/blob/main/flint-v1.1.MXFP4_MOE.gguf
- Fichero IQ4_NL: https://huggingface.co/prithivMLmods/flint-v1.1-GGUF/blob/main/flint-v1.1.IQ4_NL.gguf
- Fichero IQ4_XS: https://huggingface.co/prithivMLmods/flint-v1.1-GGUF/blob/main/flint-v1.1.IQ4_XS.gguf
- Fichero Q4_K_M: https://huggingface.co/prithivMLmods/flint-v1.1-GGUF/blob/main/flint-v1.1.Q4_K_M.gguf
- Fichero Q4_K_S: https://huggingface.co/prithivMLmods/flint-v1.1-GGUF/blob/main/flint-v1.1.Q4_K_S.gguf
- Log de la prueba IQ4_NL: https://huggingface.co/buckets/prithivMLmods/flint-v1-1-iq4-nl-12-03-2026/tree/session_20261203_022327_IST
- llama.cpp: https://github.com/ggml-org/llama.cpp
