# Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed-V2

## Resumen

Qwen3.5-4B-MTPLX-Optimized-Speed-V2 es una cuantizacion optimizada para Apple Silicon del modelo Qwen/Qwen3.5-4B, publicada por el usuario Youssofal en formato MTPLX. El modelo base, de 4.000 millones de parametros, cubre conversacion, programacion y vision (pipeline image-text-to-text), con una ventana de contexto de 262.144 tokens y un cabezal de borrador (draft head) propio para decodificacion especulativa.

El pack ocupa 4,52 GB en disco y aplica cuantizacion mixta: atencion en 8 bits y tabla de palabras y capas feed-forward en 6 bits, con grupos de 64 y rotacion Hadamard previa al redondeo para reducir la perdida de precision. Las convoluciones, las normas y el tower de vision (297 tensores) permanecen en 16 bits, y el cabezal de borrador en 4 bits.

Su relevancia radica en que permite ejecutar un modelo de 4B con vision, tool calling y contexto largo de forma local en Macs con Apple Silicon (M3, M4 y M5) desde 8-16 GB de memoria, con decodificacion especulativa verificada por el modelo completo y una fidelidad respecto al BF16 original de 0,0029 de divergencia KL media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con cabezal de borrador integrado para multi-token prediction; no se detalla si es denso o MoE |
| Parametros totales | 4.000 millones (modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (limitada por memoria: 16.384 en 8 GB, 122.880 en 16 GB, 172.032 en 18 GB, 262.144 en 24 GB o mas) |
| Tipos de cuantizacion | Mixta: atencion 8 bits, embedding y feed-forward 6 bits (grupos de 64, rotacion Hadamard), convoluciones/normas/vision tower 16 bits, draft head 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mtplx, orientada a MLX en Apple Silicon) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros con ventana de contexto de 262.144 tokens y un cabezal de borrador propio. Sobre esa base, el pack aplica cuantizacion post-entrenamiento en precision mixta: la atencion se redondea a 8 bits; la tabla de palabras y las capas feed-forward a 6 bits en grupos de 64, tras aplicar una transformada de Hadamard que dispersa los valores atipicos antes del redondeo; y convoluciones, normas y el tower de vision completo (297 tensores) se mantienen en 16 bits. El cabezal de borrador se cuantiza a 4 bits.

La decodificacion especulativa se realiza con multi-token prediction: MTPLX genera hasta tres tokens de borrador por adelantado y el modelo completo verifica cada token con la regla exacta de rechazo, de modo que las respuestas conservan la distribucion del modelo original. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO; esos detalles corresponden al modelo base y no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno con gestion incremental del contexto ya leido.
- Razonamiento y resolucion de problemas en prosa y matematicas.
- Generacion y edicion de codigo (el autor cita evaluaciones sobre Rust).
- Comprension de imagenes: capturas de pantalla, diagramas y fotografias (pipeline image-text-to-text).
- Tool calling y function calling.
- Integracion con agentes de programacion: Claude Code, Codex, OpenCode, Pi y Hermes.
- Decodificacion especulativa con verificacion exacta de cada token borrador.
- Servidor local con APIs compatibles con OpenAI y Anthropic en 127.0.0.1:8000.
- Modo de muestreo por defecto de Qwen: temperatura 0,6, top-p 0,95, top-k 20.

## Casos de uso

- Asistente de programacion local en Mac: con tool calling y compatibilidad directa con Claude Code, Codex, OpenCode, Pi y Hermes, el modelo puede actuar como backend de un agente de codigo que lee ficheros, ejecuta comandos y edita proyectos sin salir del equipo.
- Revisión de codigo en pipelines de CI/CD: el modelo puede analizar diffs y sugerir correcciones desde un servidor local expuesto por la API compatible con OpenAI, evitando enviar codigo propietario a servicios en la nube.
- Analisis de capturas de pantalla y diagramas: el tower de vision en 16 bits permite interpretar imagenes (interfaces, esquemas de arquitectura, fotos) dentro de conversaciones de soporte o documentacion tecnica.
- Atencion al cliente automatizada: las conversaciones multi-turno con contexto de hasta 262.144 tokens en equipos de 24 GB o mas permiten mantener historiales largos y recuperar informacion de mensajes previos sin reenviar todo el contexto.
- Prototipado de agentes multi-paso en local: sobre un MacBook Pro con M5 Max el pack alcanza 212 tokens/s en una respuesta de codigo de 3.552 tokens con MTPLX 3.1, lo que hace viable la iteracion rapida en tareas de razonamiento encadenado.
- Despliegue en entornos con restricciones de conectividad o privacidad: al ejecutarse integramente en Apple Silicon desde 8 GB de memoria, el modelo permite asistencia de chat y codigo en equipos aislados sin GPU dedicada.
- Automatizacion de tareas documentales y extraccion estructurada: el tool calling permite encadenar extraccion de datos de imagenes y texto y devolver resultados a sistemas locales mediante la API HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica, sin embargo, una evaluacion de fidelidad frente a Qwen/Qwen3.5-4B en BF16 sobre 10.240 puntos de prosa, matematicas, Rust y tool calls:

| Pack | Tamano de descarga | Redondeo | Divergencia KL media | Misma primera palabra (top-1) |
|---|---:|---|---:|---:|
| Optimized Speed | 3,23 GB | 4 bits | 0,0803 | 86,6% |
| Optimized Speed V2 | 4,52 GB | 6 y 8 bits | 0,0029 | 96,8% |
| Optimized Quality | 5,24 GB | 8 bits | 0,0013 | 98,2% |

Rendimiento de decodificacion medido por el autor en un MacBook Pro con M5 Max y 128 GB: 212 tokens/s con MTPLX 3.1 y 139 tokens/s con MTPLX 3.0.1, midiendo una misma respuesta de codigo de 3.552 tokens.

## Requisitos de hardware

- Plataforma: macOS 14 o posterior sobre Apple Silicon (M3, M4 y M5; el autor indica que funciona en M1 y M2 con los packs FP16).
- Memoria: 4,52 GB de descarga; el autor lo indica como ejecutable con 16 GB o mas y como ajuste apurado en 8 GB. El contexto maximo planificado por MTPLX segun memoria es de 16.384 tokens en 8 GB, 122.880 en 16 GB, 172.032 en 18 GB y 262.144 en 24 GB o mas.
- No se distribuye para GPU NVIDIA ni AMD; no hay equivalente CUDA en este pack.
- Opciones de despliegue: aplicacion MTPLX (mtplx.com), CLI `mtplx start` y `mtplx serve` (APIs OpenAI y Anthropic en 127.0.0.1:8000), instalacion via `brew install youssofal/mtplx/mtplx` o `pip install mtplx`. El autor indica que el pack esta hecho para MTPLX y no ha sido probado en otros programas MLX.
- Latencia y throughput: 212 tokens/s en M5 Max con 128 GB (MTPLX 3.1); no se han publicado mediciones para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / redondeo | Licencia | Fuente |
|---|---|---|---|---|---|
| Qwen3.5-4B-MTPLX-Optimized-Speed-V2 | 4.000 millones | 262.144 | safetensors MLX, 6/8 bits | Apache 2.0 | este pack, 4,52 GB |
| Qwen3.5-4B-MTPLX-Optimized-Speed | 4.000 millones | 262.144 | safetensors MLX, 4 bits | Apache 2.0 | Youssofal, 3,23 GB, KL 0,0803 |
| Qwen3.5-4B-MTPLX-Optimized-Quality | 4.000 millones | 262.144 | safetensors MLX, 8 bits | Apache 2.0 | Youssofal, 5,24 GB, KL 0,0013 |
| Qwen3.5-4B-MTPLX-Optimized-Speed-V2-FP16 | 4.000 millones | 262.144 | safetensors MLX, FP16 | Apache 2.0 | Youssofal, para M1/M2 |
| Qwen/Qwen3.5-4B (original) | 4.000 millones | 262.144 | safetensors BF16 | Apache 2.0 | Huawei/Qwen, referencia de calidad |

No se dispone de datos comparativos frente a modelos de otros proveedores en la informacion disponible.

## Limitaciones y advertencias

- Dependencia de plataforma: el pack esta orientado exclusivamente a Apple Silicon con la libreria MTPLX; el autor declara no haberlo probado en otros programas MLX ni en GPU NVIDIA/AMD.
- Presion de memoria: el pack V2 ocupa 4,52 GB y solo deja un contexto de 16.384 tokens en equipos de 8 GB; para contexto largo se requieren 24 GB o mas.
- Fidelidad imperfecta: la divergencia KL media frente a BF16 es de 0,0029 y la coincidencia top-1 es del 96,8%, por lo que existe una pequena deriva respecto al modelo original.
- Contexto practico inferior al nominal: aunque el modelo base soporta 262.144 tokens, el planificador de MTPLX limita el contexto real segun la memoria disponible del equipo.
- Sesgos, alucinaciones e idiomas: no existen datos publicados sobre sesgos, tasas de alucinacion ni lista de idiomas soportados en la informacion disponible; conviene validar el comportamiento en el dominio de uso.
- Versionado de herramienta: las mediciones de velocidad citadas varian entre MTPLX 3.0.1 (139 tokens/s) y 3.1 (212 tokens/s), y se exige MTPLX 3.1 o posterior y macOS 14 o posterior.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales indicadas por el autor, pero la informacion de entrenamiento del modelo base no se documenta en esta ficha.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed-V2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Aplicacion y documentacion de MTPLX: https://mtplx.com
- Pack Optimized Speed (4 bits): https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed
- Pack Optimized Quality (8 bits): https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Quality
- Pack Optimized Speed V2 FP16: https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed-V2-FP16
- Pack Qwen3.5-9B FP16: https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16
- Pack MiMo V2.6 Qwen 9B: https://huggingface.co/Youssofal/MiMo-V2.6-Qwen-9B-MTPLX-Optimized-Speed
- Catalogo de packs MTPLX del autor: https://huggingface.co/Youssofal
