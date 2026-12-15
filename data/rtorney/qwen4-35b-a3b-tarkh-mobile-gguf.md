# RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF

## Resumen

`Qwen4-35B-A3B-Tarkh-Mobile-GGUF` es una coleccion de cuantizaciones GGUF del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario RTorney bajo el paraguas del proyecto Tarkh. El objetivo es ejecutar un modelo MoE de 35B parametros (39.401.452.672 parametros totales segun los metadatos del Hub) en dispositivos con recursos muy limitados: telefonos Android de 12-16 GB de RAM sin root y Raspberry Pi 5 de 16 GB, mediante kernels ARM64 `i8mm`, cache LRU de expertos en RAM y aceleracion Vulkan.

El modelo base combina arquitectura MoE con Gated DeltaNet, soporte nativo de vision y decodificacion especulativa mediante MTP/DFlash2. Esta variante GGUF se distribuye en varios ficheros con distintos niveles de poda de expertos (256E sin podar y 96E con un 62,5% de poda), lo que permite elegir entre maxima calidad y maxima velocidad. La licencia es Apache 2.0 y el repositorio ocupa 92,4 GB.

Es relevante porque demuestra inferencia local de un modelo de 35B en hardware movil con velocidades de entre 15 y 32 tokens por segundo, un rango historicamente reservado a GPUs dedicadas. No obstante, el propio autor indica que esta version `v1.3.1` es legacy y recomienda migrar a la release nativa `.tarkh` v2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet (segun la model card) |
| Parametros totales | 39.401.452.672 (metadatos del Hub); etiquetado como 35B-A3B |
| Parametros activos | 3B (inferido de la nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 256K mencionado para la release v2.1; 64K verificado en el fichero 96E-BalREAP de esta release |
| Tipos de cuantizacion | GGUF: IQ4XS-Q4Core-SymQ2-PerBlockPV, BF16-BalREAP-Q4Core-SymQ2-PerBlockPV, Q4Core-Q2-PV |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas fichero `mmproj` para vision) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE hibrido que combina capas de atencion con Gated DeltaNet, una variante de atencion lineal con estado recurrente. Incluye decodificacion especulativa nativa mediante MTP (multi-token prediction) y DFlash2, y soporte nativo de vision con un codificador ViT que en Raspberry Pi 5 procesa una imagen 256x256 en 2,93 segundos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones de RTorney aplican poda de expertos selectiva (de 256 a 96 expertos, un 62,5% de reduccion) y esquemas de cuantizacion mixta por bloques, con una variante "Turbo" orientada a velocidad maxima y una "Unpruned" que conserva el 100% de los expertos.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Razonamiento y resolucion de problemas matematicos (la model card reporta mejoras del 59,7% en tareas de matematicas con `--moe-hot-bias`).
- Generacion de codigo en Python (mejora del 38,2% reportada en pruebas en vivo).
- Salida estructurada JSON con exactitud del 100% en modo `K=8` segun el autor.
- Capacidades de vision mediante el fichero `mmproj` y el codificador ViT integrado.
- Decodificacion especulativa con MTP y DFlash2 para acelerar la generacion.
- Servidor HTTP integrado con sincronizacion de KV cache del prompt.
- Soporte multilingue: la aplicacion Tarkh se distribuye en 16 idiomas, aunque no se detallan los idiomas del modelo en si.

## Casos de uso

- Asistente conversacional offline en telefono Android: con 5,90 GiB de RAM activa en el fichero sin podar y 17,83 tok/s en Galaxy S24 Ultra, el modelo puede mantener conversaciones multi-turno sin conexion a red ni servicios en la nube.
- Generacion de codigo en movilidad: la variante 96E-Turbo alcanza 16,68 tok/s en tareas de Python, suficiente para autocompletado y generacion de scripts en un portatil o telefono.
- Automatizacion de tareas en Raspberry Pi 5: con 15,20 tok/s en CLI y 14,41 tok/s en servidor HTTP, puede actuar como backend de agentes ligeros en un dispositivo de 16 GB de RAM y bajo consumo.
- Procesamiento de documentos con vision: el codificador ViT integrado permite extraer informacion de imagenes (2,93 s por imagen 256x256 en Pi 5), util para digitalizacion de recibos o formularios en local.
- Servidor de inferencia personal con salida JSON: el modo `K=8` con exactitud del 100% permite integrar el modelo en pipelines que requieran respuestas estructuradas, como extraccion de entidades o clasificacion.
- Prototipado de agentes multi-paso: el soporte de MTP y la ventana de contexto de 64K en la variante 96E permiten mantener el estado de tareas largas en un dispositivo sin GPU dedicada.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece tres configuraciones con metricas de calidad (PPL, KLD) y velocidad, util para investigadores que estudien el compromiso entre poda de expertos y rendimiento.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card para `quanta_core v6.3`:

| Fichero | RAM activa | Poda | Calidad | Galaxy S24 Ultra (12 GB) | Raspberry Pi 5 (16 GB) |
|---|---|---|---|---|---|
| 256E-Unpruned-IQ4XS-v2 | 5,90 GiB | 0% (256E) | 8,9/10 | 17,83 tok/s B=1; 16,30 Exact JSON; 31,29 pp256 | 15,20 CLI; 14,41 Live SSE |
| 96E-BF16-BalREAP | 4,54 GiB | 62,5% (96E) | PPL EN 12,29; ML-6 15,31 | 18,8-20,9 tok/s B=1; 15,0 tok/s a 64K; 39,4 pp256 | no disponible |
| 96E-Turbo-Q4Core-Q2 | 4,74 GiB | 62,5% (96E) | PPL 12,78; KLD 0,850 | 67,02 pp128; 32,34 CLI MTP; 25,73 Live DF2; 22,32 Live MTP | 13,10 tok/s (3,53 GiB RAM) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son mediciones de velocidad y calidad interna del autor, no comparables con benchmarks academicos.

## Requisitos de hardware

- VRAM/RAM estimada: entre 3,53 GiB (96E-Turbo en Pi 5) y 5,90 GiB de RAM activa (256E-Unpruned en S24 Ultra); el fichero completo en disco ocupa 10,10 GiB (96E) o 15,42 GiB (256E).
- GPU recomendadas: no se mencionan GPU dedicadas; el diseno apunta a SoC moviles ARM64 (Snapdragon 8 Gen 3 del Galaxy S24 Ultra) y Cortex-A76 de Raspberry Pi 5.
- Cabe en GPU consumer: no disponible; el enfoque es CPU/GPU integrada con Vulkan.
- Opciones de despliegue: llama.cpp con backend Vulkan (`--vk-lock`), aplicacion Tarkh v1.3.1 (APK ARM64 de 19,68 MB, escritorio Rust de 700 KB, Pi 5 nativo), servidor HTTP integrado con SSE.
- Latencia y throughput: TTFT de 0,14-0,32 s segun configuracion; throughput de 13,10 a 67,02 tok/s segun dispositivo y fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Tarkh-Mobile-GGUF (este) | 39,4B totales, MoE A3B | 64K verificado (256K en v2) | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B-Tarkh-v2 (RTorney) | 39,4B totales, MoE A3B | 256K | Apache 2.0 | Hugging Face, formato `.tarkh` nativo |
| Qwen/Qwen4-35B-A3B (base) | 39,4B totales, MoE A3B | no disponible | Apache 2.0 | Hugging Face, safetensors |
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF | 15B totales, MoE A2.5B | no disponible | no disponible | Hugging Face, GGUF |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada. Frente a la version base, esta release anade cuantizacion GGUF, poda de expertos y kernels optimizados para ARM64; frente a la v2 del mismo autor, la v1.3.1 es mas lenta (hasta 2x segun el autor) y conserva el fichero `mmproj` de vision.

## Limitaciones y advertencias

- Version legacy: el autor recomienda explicitamente no usar los GGUF podados 96E en instalaciones nuevas y migrar a la release `.tarkh` v2.1.
- La poda del 62,5% de expertos en las variantes 96E degrada la calidad (PPL de 12,78 frente a 8,9/10 en la variante sin podar).
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al ser un modelo de 35B con 3B activos, la capacidad de razonamiento profundo es limitada en comparacion con modelos densos de mayor tamano.
- Idiomas soportados no documentados en la model card; la aplicacion Tarkh soporta 16 idiomas, pero no se garantiza que el modelo los domine por igual.
- Las metricas de rendimiento son mediciones del autor en hardware concreto (Galaxy S24 Ultra, Raspberry Pi 5) y no han sido replicadas de forma independiente.
- El repositorio ocupa 92,4 GB, lo que exige espacio en disco considerable aunque solo se descargue un fichero.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las condiciones de la aplicacion Tarkh deben verificarse por separado.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Release v2 nativa: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-v2
- Aplicacion Tarkh (releases): https://github.com/RubenTorney/tarkh/releases/latest
- Repositorio GitHub: https://github.com/RubenTorney/tarkh
- Guia de la aplicacion: https://github.com/RubenTorney/tarkh/blob/main/docs/APP-GUIDE.md
- Servidor USB-C: https://github.com/RubenTorney/tarkh/blob/main/docs/USB-COMPUTE-SERVER.md
- Guia de benchmarks moviles: https://rubentorney.com/blog/en/ia-locale-smartphone-tarkh-limites-materiel.html
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Nanbeige4.3-3B Tarkh Boost: https://huggingface.co/RTorney/Nanbeige4.3-3B-Tarkh-Boost-GGUF
- Tarkh-Agent-Mobile: https://huggingface.co/RTorney/Tarkh-Agent-Mobile-GGUF
- MiniCPM5-15B-A2.5B: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Inkling-2-Mini: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
