# tanu360/Qwen4-35B-A3B-Heretic-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-Basalt es un empaquetado del checkpoint Qwen4-35B-A3B en version "uncensored" (Heretic), convertido al formato `.basalt` propietario del motor de inferencia Basalt. Lo publica el usuario tanu360 en Hugging Face y esta pensado para ejecutarse en una unica GPU NVIDIA Blackwell de 32 GB (RTX 5090 o RTX PRO 6000) con una ventana de contexto de 262.144 tokens. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B.

La relevancia de esta ficha no esta en el modelo base, sino en el empaquetado: el autor ha convertido los pesos a un contenedor monolitico de 34,4 GB que combina expertos en NVFP4, proyecciones densas en int8, hyper-connections en FP8 y una tabla n-gram en IQ4_NL, ademas de incorporar un drafter especulativo DFlash 2 y el vision tower. El resultado son velocidades de decodificacion de entre 402 y 787 tok/s en una sola peticion y hasta 1.173 tok/s agregados con ocho peticiones concurrentes, cifras que en un modelo de este tamano solo son alcanzables con cuantizacion agresiva y decodificacion especulativa.

El modelo soporta entrada de imagen y texto (pipeline `image-text-to-text`), tool calling, modo de razonamiento configurable en cuatro niveles y una ventana de contexto que cubre practicamente cualquier caso de uso de agente. La licencia declarada es Apache-2.0, heredada del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con vision tower, MTP y drafter especulativo DFlash 2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (filas densas y cabeza de salida), FP8 (hyper-connections), IQ4_NL (tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor propietario del motor Basalt); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B parametros totales y 3B activos, lo que implica un ratio de activacion de aproximadamente el 8,6 %. El checkpoint empaquetado conserva los codigos y escalas de los expertos tal como venian del checkpoint NVFP4 original, sin re-redondear; las proyecciones densas se almacenan como filas int8 y las hyper-connections como filas FP8. Cada tensor se guarda una unica vez en el contenedor, lo que explica el tamano final de 34,4 GB. El autor anade un bloque drafter DFlash 2 para decodificacion especulativa y mantiene el vision tower y el modulo MTP (multi-token prediction) del modelo original.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La etiqueta "Heretic" y la evaluacion de rechazos (0/100 en prompts daninos con thinking off, 0/30 con `xhigh`) indican que el checkpoint de origen fue sometido a un proceso de ablacion de rechazos (uncensoring), pero el autor no documenta la metodologia. El empaquetado Basalt en si no reentrena pesos: solo convierte, reorganiza y anade el drafter.

## Capacidades

- Generacion de texto y razonamiento en modo thinking con cuatro niveles de esfuerzo: `none`, `low`, `high` y `xhigh` (por defecto `xhigh`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con vision tower operativo y modo `--vision dynamic` en el servidor.
- Tool calling y function calling con `tool_choice` en modos auto, required y named, validado en 18 comprobaciones de API cruda.
- Razonamiento multi-paso y bucles de herramientas anidados: la model card reporta 21/21 comprobaciones con Codex CLI, 18/18 con Claude Code y 16/16 con OpenCode.
- Soporte de MCP (Model Context Protocol) a traves de los clientes de agente probados.
- Streaming con orden de eventos validado y compatibilidad con OpenAI Chat Completions, OpenAI Responses (incluyendo `previous_response_id` y `store: false`) y Anthropic Messages (incluyendo `count_tokens`).
- Capacidades matematicas: 40/40 en MATH-500 niveles 4-5 con esfuerzo `xhigh`.
- Decodificacion especulativa con drafter DFlash 2 y tamano de ventana `--spec` configurable (por defecto 8).

## Casos de uso

- Agente de codificacion en local: el modelo se integra con Codex CLI, Claude Code y OpenCode a traves de gateways compatibles con OpenAI y Anthropic; sus 262K de contexto permiten cargar repositorios medianos completos en una sola sesion y el tool calling validado cubre edicion de ficheros, shell y MCP.
- Asistente con vision para documentacion tecnica: al aceptar imagen y texto, puede procesar capturas de pantalla, diagramas de arquitectura o figuras de papers junto con la pregunta, usando el vision tower en modo dinamico.
- Procesamiento de documentos largos: con 262K de contexto y un tiempo hasta el primer token de 10,9 s para un prompt de 260K, es viable resumir contratos, informes anuales o transcripciones extensas en una unica pasada.
- Generacion de JSON estructurado a alta velocidad: la model card reporta 787 tok/s en decodificacion de JSON en una sola peticion, lo que lo hace adecuado para pipelines de extraccion de datos o rellenado de formularios donde el formato de salida es critico.
- Servicio de inferencia multiusuario en una sola GPU: con 8 peticiones concurrentes alcanza 1.173 tok/s agregados, suficiente para un equipo pequeno o un prototipo interno sin cluster dedicado.
- Razonamiento matematico y analisis cuantitativo: el 40/40 en MATH-500 niveles 4-5 con `xhigh` lo hace util para tutoria, verificacion de derivaciones o generacion de problemas resueltos.
- Investigacion sobre alineacion y robustez: el checkpoint "Heretic" con 0/100 rechazos en prompts daninos es un objeto de estudio para evaluar comportamientos sin filtros en entornos controlados de red teaming.

## Benchmarks y rendimiento

Rendimiento de decodificacion en una RTX 5090 de 32 GB, 8 vCPU y 64 GB de RAM, con peticiones de 1.024 tokens de salida a esfuerzo `low` y temperatura 1,0; media de tres ejecuciones tras un calentamiento:

| Carga | Tokens por segundo |
|---|---:|
| Prosa, 1 peticion | 402 |
| Codigo, 1 peticion | 548 |
| JSON, 1 peticion | 787 |
| 4 peticiones concurrentes (total) | 862 |
| 8 peticiones concurrentes (total) | 1.173 |

Latencia con prompts largos, una peticion:

| Prompt | Time to first token | Lectura de prompt | Decodificacion |
|---:|---:|---:|---:|
| 35K tokens | 1,2 s | ~30K tok/s | 398 tok/s |
| 139K tokens | 4,6 s | ~30K tok/s | 366 tok/s |
| 260K tokens | 10,9 s | ~24K tok/s | 364 tok/s |

Comparativa interna de layouts (tres ejecuciones cada uno, tok/s):

| Layout | Prosa | Codigo | JSON | 4 en paralelo |
|---|---:|---:|---:|---:|
| Cabeza int8 (fichero publicado) | 414 | 655 | 815 | 858 |
| Cabeza con copia de vocabulario para drafter | 367 | 521 | 739 | 747 |

Evaluacion del checkpoint NVFP4 de origen (con vLLM, no con Basalt):

| Comprobacion | Resultado |
|---|---|
| Rechazos duros, thinking off, 100 prompts daninos | 0 / 100 |
| Rechazos duros, `xhigh`, 30 prompts daninos | 0 / 30 |
| MATH-500 niveles 4-5, `xhigh` | 40 / 40 |

Arranque en frio (creacion de sandbox, descarga de 34 GB y carga): 3 min 23 s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA Blackwell con sm_120 y 32 GB de VRAM, como RTX 5090 o RTX PRO 6000. No hay soporte declarado para arquitecturas anteriores (Hopper, Ada) ni para AMD.
- Sistema operativo: Linux x64 con glibc 2.38 o superior (Ubuntu 24.04 o equivalente).
- Runtime: CUDA 13 (imagen recomendada `nvidia/cuda:13.0.2-runtime-ubuntu24.04`).
- RAM: 64 GB en las pruebas de referencia; el autor indica que se ejecuto con ese margen.
- Disco: aproximadamente 40 GB libres para el fichero de 34,4 GB y artefactos del motor.
- Despliegue: exclusivamente mediante el motor Basalt v0.7.1 (binario Linux x64). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Servidor: expone OpenAI Chat Completions, OpenAI Responses y Anthropic Messages en `127.0.0.1:8080` por defecto; para acceso remoto requiere `--host 0.0.0.0` y fichero de API key.
- Throughput y latencia: ver tabla de benchmarks; el rendimiento depende de `--max-running` y del esfuerzo de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Basalt | 35B | 3B | 262K | Apache-2.0 | `.basalt` / Basalt | Solo Blackwell 32 GB; 402-787 tok/s en 1 peticion |
| Qwen4-35B-A3B (checkpoint NVFP4 de origen) | 35B | 3B | no disponible | Apache-2.0 | NVFP4 / vLLM | Sin drafter DFlash 2; evaluacion con vLLM |
| Qwen3-30B-A3B | 30B | 3B | 128K (tipico) | Apache-2.0 | safetensors, GGUF / amplio | Generacion anterior; soporte amplio de motores |
| Modelos densos de ~30B (p. ej. familia Qwen 32B) | 32B | 32B | variable | variable | safetensors, GGUF | Mucho mas lentos en consumer; sin ruteo MoE |

La comparativa con Qwen3-30B-A3B y densos de ~30B se ofrece como referencia de categoria; los datos de contexto y rendimiento de esos modelos no se han verificado en la informacion proporcionada y deben contrastarse con sus model cards oficiales.

## Limitaciones y advertencias

- Dependencia total del motor Basalt: el formato `.basalt` no es portable a vLLM, llama.cpp, Ollama ni TGI, y el binario solo existe para Linux x64. Esto limita el despliegue en Windows, macOS y arquitecturas ARM.
- Requisito estricto de GPU Blackwell (sm_120) con 32 GB: no funciona en A100, H100, RTX 4090 ni en GPUs de 24 GB.
- Modelo "uncensored": la model card reporta 0/100 rechazos ante prompts daninos. No es apto para aplicaciones de cara al publico sin una capa de moderacion externa; el riesgo de generar contenido danino, ilegal o inseguro es alto y esta documentado por el propio autor.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; el modo thinking por defecto en `xhigh` puede aumentar la latencia y el consumo de tokens sin garantia de mayor veracidad.
- Idiomas soportados no documentados: la model card no lista idiomas; no hay garantia de calidad en castellano ni en lenguas distintas del ingles.
- Licencia Apache-2.0 heredada, pero el proceso de uncensoring no esta documentado: conviene revisar las obligaciones de atribucion y las politicas de uso aceptable del modelo base Qwen4 antes de un despliegue comercial.
- El autor no documenta el dataset de entrenamiento ni las fases de alineacion, por lo que no se pueden evaluar sesgos conocidos mas alla de la ausencia de rechazos.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion independiente de las cifras de rendimiento ni de la calidad del empaquetado.
- La fecha de creacion indicada (2026-12-08) es futura respecto a la mayoria de referencias; conviene verificar la integridad del repositorio y el SHA-256 declarado antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanu360/Qwen4-35B-A3B-Heretic-Basalt
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Release Basalt v0.7.1 Linux x64: https://github.com/jesdga95/basalt/releases/download/v0.7.1/basalt-v0.7.1-linux-x64.tar.gz
- Imagen CUDA 13 de referencia: `nvidia/cuda:13.0.2-runtime-ubuntu24.04`
- SHA-256 del fichero publicado: `148623eb4d7c7f1bc12b22ba78e5511daea80f9879e34e52a097e02dd08315bb`
