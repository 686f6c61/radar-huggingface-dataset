# samurai-hps/Qwen4-35B-A3B-UD-Q8_K_XL-Basalt

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo Mixture of Experts (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para tareas de razonamiento, generacion de codigo y comprension de imagen, video y texto. Esta ficha cubre la conversion comunitaria de `samurai-hps`, que transforma el GGUF `UD-Q8_K_XL` de Unsloth en un paquete para el motor de inferencia Basalt, manteniendo los expertos en cuantizacion Q8_0 e incorporando la cabecera MTP (Multi-Token Prediction) del checkpoint BF16 oficial de Qwen y el torre de vision del modelo.

La relevancia de este paquete radica en el rendimiento medido: sobre el mismo conjunto de pesos, Basalt alcanza unos 270 tokens/s de decodificacion frente a 94-106 tokens/s de llama.cpp (2,5-2,9x), y prefill de 10.000-14.000 tokens/s frente a unos 2.400 tokens/s. El repositorio ocupa 122,5 GB y el archivo `.basalt` principal pesa 57,4 GiB, lo que lo situa en el rango de despliegue en dos GPU de gama alta (RTX 5090 + RTX 5070 Ti en las pruebas del autor).

Se trata de una conversion no oficial con licencia Apache 2.0, orientada a desarrolladores que necesitan maxima fidelidad a los pesos de 8 bits y velocidad de inferencia en contextos largos (hasta 256K tokens), no a un despliegue ligero en una sola GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con cabecera MTP y torre de vision |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, A3B) |
| Longitud de contexto | 256K tokens (segun configuracion de pruebas del autor) |
| Tipos de cuantizacion | Q8_K_XL (expertos enrutados en Q8_0); KV cache int8 en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack (`.basalt`); origen GGUF UD-Q8_K_XL de Unsloth |
| Tamano del archivo principal | 57,4 GiB (61.683.324.310 bytes) |
| Tamano del repositorio | 122,5 GB |
| Modelo base | Qwen/Qwen4-35B-A3B; unsloth/Qwen4-35B-A3B-GGUF |
| Libreria / motor | Basalt (v0.10.0 o superior) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Sobre esa base, el paquete de `samurai-hps` conserva los bytes Q8_0 de los expertos enrutados sin recuantizar, de modo que la fidelidad respecto al GGUF original es practicamente total. Ademas incorpora dos componentes tomados del checkpoint BF16 oficial de Qwen: la cabecera MTP (Multi-Token Prediction), usada como borrador para decodificacion especulativa, y el encoder de vision, que habilita la entrada de imagenes y video.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO; la model card del paquete no los detalla. La innovacion tecnica destacable de esta conversion es el uso combinado de MTP como drafter especulativo (`spec=8` por defecto) con un motor (Basalt) que reparte todos los expertos en VRAM en modo `gpu-mode peer`: 25,6 GiB en la RTX 5090 y 6,3 GiB en la RTX 5070 Ti, sin volcar expertos a RAM del sistema. En la version 0.10.0 de Basalt el soporte de este modelo (`qwen4exp`) es oficial y requiere un perfil de expertos (`data/profiles/qwen4exp-40x256.prof`).

## Capacidades

- Generacion de texto y razonamiento en modo estandar y con modo de pensamiento (etiquetas think), desactivable para reducir latencia.
- Generacion de codigo: en las pruebas del autor se genero un programa Python de 1.200 tokens.
- Comprension multimodal: lectura de imagenes y video mediante el encoder de vision incluido en el paquete (pipeline image-text-to-text).
- Contexto largo: ventana de hasta 256K tokens, con pruebas reales en prompts de 78,8K y sesiones de agente de 104K a 182K tokens.
- Decodificacion especulativa nativa mediante cabecera MTP del propio modelo.
- Capacidades multilingues: no disponible (la model card no detalla idiomas).
- Soporte de tool calling y agentes multi-paso: no confirmado explicitamente en la informacion disponible, aunque el autor reporta una sesion de agente de 49 turnos con 150K+ tokens de contexto, lo que indica uso agentico en la practica.

## Casos de uso

- Sesiones de agente de largo alcance: el modelo mantiene decodificacion de 230-257 tokens/s con 104K-182K tokens de contexto en Basalt, lo que permite agentes con historial extenso, multiples herramientas y decenas de turnos sin degradacion severa de velocidad.
- Analisis de documentos extensos: prompts de 78,8K tokens se procesan en 6,6 s (prefill de 10K-14K tokens/s), adecuado para resumir o consultar contratos, informes o bases de codigo completas con una latencia de primer token de 0,4 s de mediana.
- Revision de codigo en pipelines de CI/CD: la generacion de programas Python de 1.200 tokens a 265 tokens/s y el contexto de 256K permiten analizar repositorios completos o diffs grandes en un unico paso.
- Procesamiento de imagen y video: el encoder de vision incluido permite describir, clasificar o extraer informacion de fotogramas y clips, util en moderacion de contenido o catalogacion de medios.
- Atencion al cliente multimodal: conversaciones multi-turno con contexto largo donde el usuario adjunta capturas o imagenes, aprovechando la ventana de 256K para conservar el historial completo.
- Extraccion de informacion con contexto masivo: la prueba de "needle" del autor (recuperar un dato enterrado en un prompt de 78,8K tokens) respalda tareas de busqueda y recuperacion dentro de documentos largos.
- Despliegue en estaciones de trabajo con dos GPU: el reparto de expertos en VRAM (25,6 + 6,3 GiB) hace viable servir el modelo en una pareja RTX 5090 + RTX 5070 Ti para equipos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se reportan mediciones de rendimiento del motor, realizadas en una RTX 5090 (32 GB) + RTX 5070 Ti (16 GB), con contexto de 256K, KV cache int8 y MTP activo:

| Prueba | llama.cpp b12973 | Basalt (este paquete) | Mejora |
|---|---:|---:|---:|
| Decodificacion, media ponderada de 3 prompts (<=1.500 tokens) | 94,0 tok/s | 269,7 tok/s | 2,9x |
| Decodificacion, programa Python de 1.200 tokens | 105,5 tok/s | 265,5 tok/s | 2,5x |
| Prompt de 78,8K tokens + respuesta corta (tiempo total) | 33,2 s | 6,6 s | 5,0x |
| Prefill de tokens nuevos | aprox. 2.400 tok/s | 10.212-13.810 tok/s | 4-6x |

En una sesion de agente de 49 turnos con 104K-182K tokens de contexto, Basalt registro una mediana de 230 tokens/s de decodificacion, 257 tokens/s por encima de 150K tokens, y un tiempo hasta el primer token de 0,4 s de mediana. Las comprobaciones de calidad fueron identicas en ambos motores: 4/4 preguntas cortas de razonamiento a temperatura 0 y recuperacion de un dato "needle" en un prompt de 78,8K tokens.

## Requisitos de hardware

- VRAM estimada: el archivo principal pesa 57,4 GiB; en la configuracion del autor los expertos ocupan 25,6 GiB en la RTX 5090 y 6,3 GiB en la RTX 5070 Ti, mas KV cache int8 para 256K de contexto.
- GPU recomendadas: RTX 5090 (32 GB) + RTX 5070 Ti (16 GB) es la configuracion probada; en general, dos GPU con al menos 48 GB combinados de VRAM para Q8_K_XL con contexto largo.
- GPU de consumo: no cabe en una unica GPU de consumo (ni en una RTX 4090 de 24 GB) con esta cuantizacion; requeriria cuantizaciones menores no incluidas en este paquete.
- Opciones de despliegue: Basalt 0.10.0 o superior (motor principal, con soporte oficial `qwen4exp`); llama.cpp b12973 como alternativa probada con el GGUF original y el drafter MTP de Unsloth. No se mencionan vLLM, TGI ni Ollama para este paquete.
- Latencia y throughput: decodificacion de 265-270 tok/s, prefill de 10K-14K tokens/s, primer token en 0,4 s de mediana con 150K+ tokens de contexto (cifras del autor en el hardware citado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B UD-Q8_K_XL Basalt) | 35B totales / 3B activos | 256K | 270 tok/s decode, 10K-14K tok/s prefill en Basalt | Apache 2.0 | Hugging Face (comunidad) |
| jesdga/Qwen4-35B-A3B-Basalt (NVFP4) | 35B / 3B activos | no disponible | Pack oficial mas pequeno en NVFP4; sin cifras en la informacion | Apache 2.0 (segun repo) | Hugging Face |
| Qwen4-35B-A3B GGUF UD-Q8_K_XL (Unsloth) | 35B / 3B activos | 256K en las pruebas | 94-106 tok/s decode en llama.cpp | Apache 2.0 | Hugging Face |
| NemoChonk Nano 95B A7B (Basalt, mismo autor) | 95B / 7B activos | no disponible | Paquete Basalt de otra familia, sin datos comparativos | no disponible | Hugging Face |

La comparativa con modelos de otros fabricantes de la misma categoria (por ejemplo, MoE de 30-40B con vision) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial de la comunidad: no cuenta con el respaldo de Qwen ni de Unsloth; el autor recomienda el pack NVFP4 oficial para despliegues mas ligeros.
- Requiere Basalt 0.10.0 o superior con el perfil `qwen4exp-40x256.prof`; en versiones anteriores el soporte no era oficial y las cifras de velocidad publicadas proceden de builds antiguas.
- El paquete inicial (2026-12-04) era solo texto; la version con vision (2026-12-07) es un archivo distinto, por lo que hay que verificar el SHA-256 al descargar.
- La cuantizacion Q8_K_XL prioriza fidelidad sobre tamano: 57,4 GiB de archivo y 122,5 GB de repositorio, inviable en una sola GPU de consumo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni tasas de alucinacion; las comprobaciones del autor (4 preguntas cortas y una prueba needle) son verificaciones puntuales, no una evaluacion sistematica.
- Idiomas soportados no documentados en esta ficha; no asumir cobertura multilingue sin verificar la model card del modelo base.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los componentes derivados (checkpoint BF16 de Qwen, GGUF de Unsloth) deben cumplir sus propias condiciones.
- El soporte de tool calling y de agentes no esta documentado formalmente, aunque el uso agentico este probado en las mediciones del autor.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/samurai-hps/Qwen4-35B-A3B-UD-Q8_K_XL-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Pack NVFP4 oficial en Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Notas de version Basalt 0.10.0: https://github.com/jesdga95/basalt/releases/tag/v0.10.0
- Otro paquete del autor (NemoChonk Nano 95B): https://huggingface.co/samurai-hps/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-Basalt
- Otro paquete del autor (Cyber-Frost-35B): https://huggingface.co/samurai-hps/Cyber-Frost-35B-MLfix-v3.1-Basalt
- Video de demostracion: https://huggingface.co/samurai-hps/Qwen4-35B-A3B-UD-Q8_K_XL-Basalt/resolve/main/demo/qwen4-basalt-vs-llamacpp.mp4
