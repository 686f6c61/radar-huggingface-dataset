# tektyman/Qwen4-35B-A3B-DFlash2-Loom-890M

## Resumen

Qwen4-35B-A3B-DFlash2-Loom-890M es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario tektyman para ejecutar el checkpoint GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` de Qwen4-35B-A3B, un modelo de mezcla de expertos de 35.000 millones de parametros totales y 3.000 millones activos. El paquete se ha generado especificamente para la GPU integrada AMD Radeon 890M (arquitectura gfx1150) mediante el flujo de trabajo loom-skills, y anade decodificacion especulativa DFlash de profundidad 7 con un drafter de 890 millones de parametros.

El modelo resuelve un problema concreto de ingenieria: ejecutar un modelo MoE de 35B con vision, tool calling y contexto de un millon de tokens en hardware de consumo AMD con solo 103,85 GB/s de ancho de banda de memoria. Frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina, Loom reporta mejoras de hasta el 33 % en decodificacion de prompt corto y hasta el 229 % en prefill de documentos de 32k tokens.

Su relevancia radica en que demuestra que la inferencia especulativa y un runtime optimizado para gfx1150 permiten servir modelos grandes en iGPU, algo historicamente reservado a GPUs dedicadas. La licencia es MIT y el paquete incluye servidor compatible con la API de OpenAI, tool calling, modo de razonamiento y entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con proyector multimodal para vision |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens nativos; 720.896 tokens por peticion con el limite de memoria del paquete en Radeon 890M |
| Tipos de cuantizacion | GGUF Q4_K_M (checkpoint base); proyector de vision en BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` con `model.json` |
| Drafter de decodificacion especulativa | DFlash2, 890M de parametros, profundidad 7, activado por defecto |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional por token a la vez que mantiene la capacidad de un modelo grande. El paquete no modifica el checkpoint GGUF original: lo envuelve en programas `.loom` generados con loom-skills para el backend hrx-loom 0.3.0 sobre gfx1150. La innovacion principal del paquete es la integracion de decodificacion especulativa DFlash con un drafter dedicado de 890M de parametros y profundidad 7, que propone tokens que el modelo principal verifica en una sola pasada.

Se anade un proyector multimodal BF16 para entrada de imagen, lo que convierte el paquete en un sistema image-text-to-text con vision. El modelo expone modo de razonamiento activado por defecto, con niveles de esfuerzo `low`, `high` y `xhigh` (por defecto `high`), y permite desactivarlo mediante `enable_thinking: false` en los argumentos de la plantilla de chat. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, activado por defecto y configurable con niveles de esfuerzo `low`, `high` y `xhigh`.
- Entrada de imagen mediante partes `image_url` al estilo de OpenAI, con proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Tool calling y function calling con esquema `tools` y `tool_calls` compatible con la API de OpenAI.
- Decodificacion especulativa DFlash activada por defecto con profundidad 7 y drafter de 890M; la tasa de aceptacion medida es del 44 % en la puerta `spec` y del 22 % en decodificacion de prompt corto, 16 % a 2k y 16 % a 32k.
- Servidor HTTP con endpoint `/v1/chat/completions` compatible con OpenAI.
- Concurrencia de hasta 4 peticiones simultaneas.
- Muestreo configurable con `temperature`, `top_p`, `top_k` y `seed`.
- Contexto de 720.896 tokens por peticion en Radeon 890M con un presupuesto de memoria de 71.000.000.000 bytes.
- Sin soporte de audio ni de salida de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 720.896 tokens por peticion en Radeon 890M, lo que permite mantener el historial completo de un cliente sin truncar y con tool calling para consultar sistemas internos.
- Analisis de documentos extensos en local: con 1.048.576 tokens de contexto nativo y un prefill de 1.090 tok/s en documentos de 32k, es adecuado para resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes enteros en un equipo con iGPU AMD.
- Asistente de codigo en estacion de trabajo: el soporte de tool calling y modo thinking con esfuerzo configurable permite integrarlo en editores y pipelines de CI/CD para revision de codigo, generacion de tests y explicacion de errores, ajustando el nivel de razonamiento segun la tarea.
- Agentes multi-paso con vision: la combinacion de entrada de imagen, razonamiento y tool calling permite construir agentes que inspeccionan capturas de pantalla, diagramas o documentos escaneados y ejecutan acciones encadenadas.
- Prototipado de aplicaciones de IA sin GPU dedicada: al caber en una Radeon 890M con 71 GB de presupuesto de memoria, sirve para desarrollar y validar aplicaciones con API compatible OpenAI antes de migrar a hardware mayor.
- Procesamiento por lotes de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de facturas, formularios o tickets escaneados combinando vision y generacion de texto estructurado.
- Servicio local multiusuario ligero: con 4 peticiones concurrentes y servidor integrado, puede atender a un pequeno equipo en red local sin depender de la nube.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI 9 HX 370 con Radeon 890M (gfx1150), CachyOS Linux, hrx-loom 0.3.0, frente a llama.cpp ROCm `llamacpp-rocm/72a780e6` con el mismo GGUF y la misma maquina. Valores medianos de 2 sesiones; Loom con espera activa y DFlash profundidad 7, llama.cpp sin drafting.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 33,7 | +33 % | 84 % |
| Decode tok/s, contexto 2k | 25,2 | +2 % | 74 % |
| Decode tok/s, contexto 32k | 25,2 | +21 % | 74 % |
| Prefill tok/s, documento 1k | 1039,3 | +146 % | 25 % |
| Prefill tok/s, documento 2k | 1122,5 | +157 % | 27 % |
| Prefill tok/s, documento 8k | 1177,7 | +168 % | 30 % |
| Prefill tok/s, documento 16k | 1128,8 | +188 % | 28 % |
| Prefill tok/s, documento 32k | 1090,0 | +229 % | 28 % |
| 4 streams, decode agregado tok/s | no medido | no disponible | no disponible |
| Tokens redactados aceptados | 44 % (puerta `spec`) | no aplica | no aplica |

El roofline se calcula con 103,85 GB/s de ancho de banda medido y 24 TFLOP/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria compartida estimada: el paquete se sirve con `--memory_bytes=71000000000` (71 GB) en Radeon 890M, que utiliza memoria del sistema compartida con la iGPU.
- GPU objetivo del paquete: AMD Radeon 890M (gfx1150), integrada en AMD Ryzen AI 9 HX 370. Los archivos del paquete son los mismos en cualquier GPU, pero las mediciones y el ajuste corresponden a gfx1150.
- No cabe en GPU de consumo con VRAM dedicada de 8, 12 o 16 GB en la configuracion indicada; el presupuesto de memoria de 71 GB refleja el uso de memoria compartida del sistema.
- Despliegue: hrx-loom 0.3.0 con `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar y `loom-serve` para servir con `--device=amdgpu://?completion_spin_ns=4294967295`.
- Latencia y throughput: decode de 33,7 tok/s con prompt corto y 25,2 tok/s con contexto de 2k o 32k; prefill entre 1039 y 1178 tok/s segun tamano del documento; aceptacion de tokens redactados del 44 % en la puerta `spec`.
- La opcion `completion_spin_ns=4294967295` activa espera activa en CPU mientras hay trabajo en GPU; las mediciones del autor usan esta configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-Loom-890M | 35B totales / 3B activos | 1.048.576 nativo; 720.896 por peticion en 890M | 33,7 tok/s decode, 1039-1178 tok/s prefill en Radeon 890M | MIT | Paquete Loom en Hugging Face |
| Qwen4-35B-A3B (GGUF base, llama.cpp ROCm) | 35B totales / 3B activos | Configurado a 35.024 en la comparativa | Hasta 33 % menos en decode corto y 229 % menos en prefill 32k que Loom | MIT (heredada) | GGUF en Hugging Face |
| Qwen4-35B-A3B-Loom-890M (modelo base del paquete) | 35B totales / 3B activos | no disponible | no disponible | MIT | Paquete Loom en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta ajustado y medido exclusivamente en AMD Radeon 890M (gfx1150); el rendimiento en otras GPU no esta verificado.
- El contexto efectivo por peticion en Radeon 890M es de 720.896 tokens, inferior al contexto nativo de 1.048.576, debido al limite de memoria de 71 GB.
- La tasa de aceptacion del drafter es moderada (44 % en la puerta `spec`, 22 % en decode corto, 16 % a 2k y 32k), por lo que la ganancia de la decodificacion especulativa varia segun la carga.
- El modo de razonamiento esta activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva con `enable_thinking: false`.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad ni resultados de calidad publicados.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo.
- La licencia MIT permite uso comercial, pero el paquete depende de hrx-loom 0.3.0 y de la infraestructura Loom, cuya compatibilidad futura no esta garantizada.
- El modelo base es una cuantizacion Q4_K_M, con la perdida de precision asociada frente a pesos en BF16 o FP8.

## Enlaces

- Hugging Face: https://huggingface.co/tektyman/Qwen4-35B-A3B-DFlash2-Loom-890M
- Modelo base del paquete: https://huggingface.co/tektyman/Qwen4-35B-A3B-Loom-890M
- GGUF original: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/loom-fun/Qwen4-35B-A3B-dflash2-GGUF
- Repositorio hrx-system (Loom): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
