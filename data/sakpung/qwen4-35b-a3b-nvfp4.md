# sakpung/Qwen4-35B-A3B-NVFP4

## Resumen

SAKPUNG Qwen4-35B-A3B-NVFP4 es una distribución cuantizada en NVFP4 del modelo MoE Qwen4-35B-A3B (35 000 millones de parámetros totales, 3 000 millones activos), publicada por el usuario sakpung. Empaqueta los pesos del modelo en un formato propietario `.sakp` con cuantización FP4 E2M1 para los expertos enrutados y escalas FP8 E4M3, junto con el tronco no-MoE en `Q8_32`, y añade borradores de decodificación especulativa DFlash-2 y una cabeza MTP nativa para acelerar la generación.

El objetivo declarado es maximizar la latencia de un solo usuario (`c=1`) y el rendimiento en alta concurrencia (`c=1..64`) sobre GPU NVIDIA de consumo, desde RTX 3060 Ti de 8 GB hasta RTX 5090 de 32 GB, manteniendo los 10 240 expertos enrutados residentes en VRAM en las configuraciones de gama alta. La arquitectura base combina 40 capas, 256 expertos enrutados con top-8, dimensión oculta 2048, Gated DeltaNet, atención QSA dispersa y tablas PLE Engram.

Es relevante porque demuestra una vía práctica de servir un MoE de 35B en hardware de consumo con throughputs medidos de hasta 1 079,7 tok/s en salida estructurada y más de 5 600 tok/s agregados con 64 peticiones concurrentes, algo que normalmente exigiría GPUs de centro de datos. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, atencion QSA dispersa y PLE Engram; 40 capas, 256 expertos enrutados top-8, hidden 2048 |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base, sufijo A3B) |
| Longitud de contexto | 128K verificado en GPU de 8 GB (prefill 137,9 tok/s con 256 GB de RAM de host y AVX-512); no se detalla el máximo nominal |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas FP8 E4M3) en expertos MoE; tronco no-MoE en Q8_32; PLE en FP8 E4M3 (`qwen4.ple8`) o 4 bits simétrico (`qwen4.ple4`, PLE4-S32) |
| Idiomas soportados | Inglés (en), coreano (ko), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.sakp` (formato propietario de la librería `sakpung`), más `tokenizer.json`, `config.json`, `generation_config.json`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados con activación top-8, dimensión oculta de 2048. Incorpora mecanismos híbridos: Gated DeltaNet (atención lineal con estado recurrente), atención QSA dispersa y tablas PLE Engram (tablas de embedding de memoria de gran tamaño). Esta distribución no reentrena el modelo: cuantiza los pesos del MoE a NVFP4 con escalas FP8 y mantiene el tronco en Q8_32.

Sobre el modelo cuantizado se añaden dos mecanismos de decodificación especulativa: DFlash-2, un borrador destilado sobre trayectorias del objetivo NVFP4 (versión general y versión especializada en coreano), y una cabeza MTP nativa de Qwen4 empaquetada para GPUs de baja VRAM. El repositorio también incluye un perfil de prioridad de expertos calientes (`40×256`) para offloading en GPUs de 8–16 GB, un perfil de uso de expertos para MTP y una máscara opcional de supresión de caracteres CJK. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ni sobre el proceso de cuantización más allá de los formatos empleados.

## Capacidades

- Generación de texto en inglés, coreano y chino, con soporte multilingüe adicional.
- Razonamiento y generación de código, con rendimiento medido específicamente en tareas de coding (`coding256`) y salida estructurada JSON.
- Decodificación especulativa con DFlash-2 y MTP nativo, con tasas de aceptación altas en salida estructurada (hasta 1 079,7 tok/s en pico).
- Alta concurrencia con caché de prefijo compartido: 16/16 aciertos de prefijo compartido en el test de 16 peticiones concurrentes.
- Contexto largo: 128K verificado en GPU de 8 GB con offload a RAM de host.
- No se menciona soporte de tool calling, function calling, uso de agentes, visión ni audio en la información disponible.

## Casos de uso

- Servicio de generación estructurada en producción: el pico de 1 079,7 tok/s con DFlash-2 en salida JSON lo hace adecuado para APIs que devuelven objetos estructurados (extracción de datos, rellenado de formularios, clasificación con esquema), donde la aceptación del borrador especulativo es máxima.
- Asistente de código en estación de trabajo: con 692,6 tok/s en generación de código en una RTX 5090 y 530,6 tok/s en una RTX 4090, puede alimentar autocompletado y generación de funciones en IDE con latencia interactiva.
- Atención al cliente automatizada multilingüe: cubre inglés, coreano y chino con 446,3 tok/s en chat en inglés y 341,4 tok/s en coreano, y soporta 128K de contexto para conversaciones multi-turno con historial largo.
- Servidor de inferencia de alta concurrencia: con 64 peticiones concurrentes alcanza 5 608,5 tok/s agregados en salida estructurada y 4 724,7 tok/s en código en una sola RTX 5090, suficiente para equipos pequeños o despliegues internos.
- Despliegue en hardware de consumo de gama media: en una RTX 5080 de 16 GB mantiene 131,7 tok/s en código (183,7 con MTP) y en una GPU de 8 GB alcanza 98 tok/s con offload y 128K de contexto, útil para prototipado y desarrollo local.
- Procesamiento de documentos largos en coreano o chino: la combinación de contexto de 128K, borrador DFlash-2 específico para coreano y máscara CJK opcional permite resumir y extraer información de documentos extensos en esos idiomas.
- Evaluación de cuantización NVFP4: el repositorio incluye checksums SHA-256 y perfiles de expertos, lo que lo convierte en una referencia para medir el impacto de FP4 en un MoE de 35B frente a otras precisiones.

## Benchmarks y rendimiento

Rendimiento medido en una RTX 5090 de 32 GB con límite de potencia de 400 W y 0 % de offload (21,28 GiB de pesos en VRAM, 10 240 expertos residentes):

| Carga de trabajo (c=1) | Decode (tok/s) | Notas |
|---|---:|---|
| Autoregresivo puro (DFlash-2 desactivado) | 200,7 (plano) / 178,6 (NVFP4) | Línea base E[τ]=1,000; 5,4× de aceleración pico con DFlash-2 |
| Salida estructurada / JSON (pico) | 1 079,7 | Alta aceptabilidad del borrador DFlash-2 |
| Código (generación de 256 tokens) | 692,6 (motor) / 612,6 (media de 5 prompts) | 630,3 tok/s en HTTP SSE extremo a extremo |
| Chat general (inglés) | 446,3 | Prompts conversacionales con DFlash-2 |
| Coreano | 341,4 | Borrador `dflash2-nvfp4-ko.sakp` |

Rendimiento por gama de GPU de consumo (c=1):

| GPU | Modo | Decode típico (tok/s) | Pico | Notas |
|---|---|---:|---:|---|
| RTX 5090 (32 GB, 400 W) | NVFP4 puro + DFlash-2 | Código 692,6 · Chat 446,3 · KO 341,4 | 1 079,7 | 0 % offload, 10 240 expertos en VRAM |
| RTX 4090 (24 GB, 300 W) | NVFP4 puro + DFlash-2 | Código 530,6 · Chat 300,5 · KO 264,2 | 593,5 | 0 % offload, pico de 24,48 GiB |
| RTX 5080 (16 GB, 280 W) | Offload NVFP4 + DFlash-2 / MTP | Código 131,7 (183,7 MTP) · Chat 105,7 | 260,7 | Pico de 14,0 GiB de VRAM |
| GPU de 12 GB (clase RTX 4070) | Offload + MTP nativo | 126–134 | — | Usa `qwen4-mtp-native.sakp` y perfil `40×256` |
| GPU de 8 GB (RTX 3060 Ti / 4060) | Offload + MTP nativo | 98 (corto) | — | 128K de contexto verificado; prefill 137,9 tok/s |

Concurrencia en RTX 5090 (400 W, 0 % offload):

| Concurrencia | Motor agregado (tok/s) | HTTP SSE (tok/s) | VRAM pico / notas |
|---|---:|---:|---|
| c=8 | 4 105,1 | 1 587,4 (coding256) | Paridad determinista 6/6 |
| c=16 | 4 479,0 | Test B en frío 3,08 s / en caliente 0,27 s | 16/16 aciertos de prefijo compartido, TTFT de 50–53 ms |
| c=32 | Estructurado 5 057,3 · Código 4 383,6 | Estructurado 3 732,9 · Código 3 615,1 | 26,53 / 31,84 GiB, TTFT de 215 ms |
| c=64 | Estructurado 5 608,5 · Código 4 724,7 | Código 4 444,3 · Estructurado 4 307,5 | 28,85 / 31,84 GiB, 2,99 GiB libres, cold_experts=0 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: pesos principales `qwen4-35b-a3b-nvfp4.sakp` de 19,73 GiB, más tabla PLE de 19,07 GiB (`qwen4.ple8`, FP8) o 10,73 GiB (`qwen4.ple4`, 4 bits), más borrador DFlash-2 de 401 MiB y cabeza MTP de 485,3 MiB.
- GPU recomendadas: RTX 5090 (32 GB, 400 W) y RTX 4090 (24 GB, 300 W) para ejecución sin offload con los 10 240 expertos en VRAM; RTX 5080 (16 GB) y GPUs de 12 GB y 8 GB (RTX 4070, RTX 3060 Ti, RTX 4060) con offload y MTP.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con offload a RAM de host (256 GB de RAM y AVX-512 recomendados para contexto de 128K).
- Opciones de despliegue: runtime propio de la librería `sakpung` con soporte CUDA; el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI, y el formato `.sakp` no es estándar.
- Latencia y throughput: TTFT de 50–53 ms con c=16 y prefijo compartido, 215 ms con c=32; throughput de 98 tok/s en 8 GB hasta 1 079,7 tok/s pico en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAKPUNG Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | 128K verificado | Hasta 1 079,7 tok/s c=1 y 5 608,5 tok/s agregados c=64 en RTX 5090 | Apache 2.0 | Hugging Face, formato `.sakp` propietario |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en la información | No disponible en la información | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face |

La información disponible solo permite comparar con los modelos de los que deriva; no se ofrecen datos de benchmarks ni de rendimiento de esos modelos base en la model card.

## Limitaciones y advertencias

- El formato `.sakp` es propietario de la librería `sakpung`; no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión, y no se documenta herramienta de conversión.
- Los pesos NVFP4 y el tronco Q8_32 implican pérdida de precisión frente al modelo base en FP16/BF16; no se publican evaluaciones de calidad (perplejidad, benchmarks) que cuantifiquen la degradación.
- El rendimiento medido corresponde a una RTX 5090 con límite de 400 W y 0 % de offload; en GPUs de 8–16 GB el throughput cae a 98–183 tok/s y depende de la RAM de host y de AVX-512.
- La tabla PLE debe elegirse según la RAM del host: `qwen4.ple8` requiere 64 GB o más; con 32 GB hay que usar `qwen4.ple4`, de menor precisión.
- El borrador DFlash-2 específico para coreano es opcional y solo acelera ese idioma; la máscara CJK puede suprimir caracteres en flujos coreanos si se configura mal.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería `sakpung` no es estándar, lo que limita la validación independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` por las atribuciones de los modelos base y de RadixArk.

## Enlaces

- Hugging Face: https://huggingface.co/sakpung/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo NVFP4 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo DFlash2 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Sitio del autor: https://sakpung.com
