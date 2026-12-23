# ziouf/NemoChonk-Nano-95B-A7B-Uncensored-Loom

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario ziouf sobre el checkpoint GGUF `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`. No es un modelo entrenado desde cero, sino un empaquetado optimizado para hardware AMD Strix Halo (APU Ryzen AI Max+ 395 / Radeon 8060S, gfx1151) que expone el modelo base con contexto nativo de 1M de tokens, decodificacion especulativa MTP, vision Pixtral, tool calling y una arquitectura MoE con atencion dispersa.

El modelo base es un MoE de Mistral con 95B de parametros totales y 7B activos, orientado a generacion de texto, razonamiento de largo contexto y tareas multimodales imagen-texto. La aportacion concreta de esta ficha es un unico cambio medido en el tamano de chunk de prefill (de 5632 a 6528 tokens), que mejora el throughput de prefill entre un 2,8 % y un 3,4 % en presets de 32k y 128k sin alterar las salidas greedy a nivel de token.

Es relevante ahora porque demuestra que es posible servir un MoE de 95B con contexto de 1M en una APU de consumo con 122 GB de memoria unificada LPDDR5X, con un consumo medido de 133,8 W de mediana y 140,4 W en el percentil 95, lo que abre la inferencia de modelos de gran escala fuera de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (3-stream Wide-Residual, 32-GDP, 8-DSA, 28-Latent-MoE, 512 expertos, top-10 routing) |
| Parametros totales | 95B (segun nombre del modelo) |
| Parametros activos | 7B (segun nombre del modelo) |
| Longitud de contexto | 1M tokens nativo (preset `chat-1m`); presets adicionales `chat-32k`, `chat-128k`, `chat-4x8k` |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (dos shards), MTP en `Q8_0`, proyector multimodal `mmproj-BF16` |
| Idiomas soportados | en, fr, es |
| Licencia | mistral-5-ecosystem-open-weight-license (el campo `license` del README declara `mit`, pero `license_name` y `license_link` apuntan a la licencia de Mistral) |
| Formato de pesos | GGUF (empaquetado como programa Loom `.loom` + `model.json`; el repo contiene programas y metadatos, los pesos se descargan de `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`, revision `25d0e9572ce7fec24a70273d1b1e745f5f052290`) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card es un MoE de Mistral con 512 expertos y routing top-10, atencion dispersa (8-DSA), 32-GDP y 28-Latent-MoE, organizada en tres flujos con residual ancho (3-stream Wide-Residual). El modelo base incluye un modulo de vision Pixtral, lo que habilita la modalidad imagen-texto, y soporta decodificacion especulativa mediante MTP (Multi-Token Prediction) con profundidad de borrador 7 y tope neural adaptativo 5. El contexto nativo es de 1M tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; la model card de esta ficha no los detalla y la informacion proporcionada no los incluye. La innovacion tecnica documentada en este paquete concreto es el ajuste del tamano de chunk de prefill: los kernels de expertos MoE en prefill fragmentan en bandas de 128 filas por experto, de modo que con 512 expertos y top-10 el numero de tokens por experto es `chunk_tokens * 10 / 512`. Un chunk de 5632 tokens promedia unos 110 tokens por experto (7 de 8 bandas WMMA activas, ~6 % de padding), mientras que 6528 promedia ~127,5 tokens por experto, casi sin padding y con una sola lectura de pesos por experto. Se probo tambien `prefill_capacity = 13056`, pero un guard de rango del kernel (`index.assume` exige `max_tokens <= 8192` en `nc_moe_bucket_512_tm128`) lo rechaza, por lo que 6528 es el maximo practico.

## Capacidades

- Generacion de texto y razonamiento de largo contexto, con ventana nativa de 1M tokens.
- Razonamiento con modo thinking controlable mediante `reasoning_effort` (por ejemplo `low`) y `chat_template_kwargs.enable_thinking`.
- Vision imagen-texto mediante proyector Pixtral (`mmproj-BF16`), con pipeline `image-text-to-text`.
- Tool calling / function calling, segun los tags del modelo.
- Decodificacion especulativa MTP con profundidad de borrador 7 y tope adaptativo 5.
- Multilingue en ingles, frances y espanol.
- Atencion dispersa (sparse attention) para sostener contextos largos con coste reducido.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto nativo, el modelo puede ingerir contratos, expedientes o bases de codigo completas en una sola pasada sin troceado ni recuperacion externa, y responder preguntas sobre cualquier parte del documento.
- Asistente de codigo con tool calling: los tags indican soporte de tool calling, por lo que puede integrarse en un bucle de agente que invoque herramientas de compilacion, tests o busqueda en repositorio para tareas multi-paso.
- Procesamiento de imagenes y documentos escaneados: el proyector Pixtral permite extraer informacion de capturas, diagramas o formularios en flujos de digitalizacion, combinando vision y generacion de texto en el mismo modelo.
- Despliegue local en estacion de trabajo Strix Halo: el paquete esta medido en una APU Ryzen AI Max+ 395 con 122 GB de LPDDR5X y ~71 GB de VmSize en `chat-1m` con `--pool_backing=fixed`, lo que permite servir el modelo en local sin GPU dedicada de datacenter.
- Atencion al cliente multilingue: con soporte de en, fr y es y contexto largo, puede gestionar conversaciones multi-turno con historial extenso y documentacion de producto adjunta.
- Generacion aumentada por recuperacion de gran volumen: al admitir prompts de 32k a 128k tokens con throughput de prefill de 2653 a 2850 tok/s en el hardware medido, es viable inyectar muchos fragmentos recuperados por consulta sin cuellos de botella de prefill.
- Evaluacion de agentes multi-paso: el modo de razonamiento configurable (`reasoning_effort`) permite ajustar el coste de inferencia segun la complejidad de la tarea, usando esfuerzo bajo para clasificacion y alto para planificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta mediciones de rendimiento de inferencia en hardware concreto (GEEKOM A9 Mega, Ryzen AI Max+ 395 / Radeon 8060S, gfx1151, 122 GB LPDDR5X, `loom-serve 0.3.0` commit `e2c41a72`, decodificacion greedy, `temperature 0`, thinking desactivado, sin aciertos de prefix-cache):

| Metrica | Este paquete | Aceptacion |
|---|---:|---:|
| Decode tok/s, prompt corto (300 tokens, greedy) | 68,22 | no disponible |
| Consumo mediano | 133,8 W | no disponible |
| Consumo p95 | 140,4 W | no disponible |
| Reloj mediano | 2,53 GHz | no disponible |

Comparativa A/B de prefill (mediana de 2 muestras por sesion, 2 sesiones por brazo, orden ABBA):

| Preset / prompt | Upstream (Main #11) | Este paquete (6528) | Delta |
|---|---:|---:|---:|
| `chat-32k`, prompt 32k | 2756,5 tok/s | 2850,6 tok/s | +3,4 % |
| `chat-128k`, prompt 128k | 2581,9 tok/s | 2653,1 tok/s | +2,8 % |
| `chat-1m`, prompt 32k | 2820,9 tok/s | 2847,3 tok/s | +0,9 % |
| `chat-1m`, prompt 8k | 2875,8 tok/s | 2863,4 tok/s | -0,4 % (empate) |

Las salidas greedy de 16 tokens sobre prompts de 8k y 16k tokens son bit-identicas a las de upstream Main #11, lo que confirma que el cambio de chunk no altera la numerica del modelo.

## Requisitos de hardware

- Memoria: el paquete esta medido con `--pool_backing=fixed` en `chat-1m` con ~71 GB de VmSize en Linux; el repositorio ocupa 59,1 GB (pesos GGUF `UD-Q4_K_XL` en dos shards, MTP `Q8_0` y `mmproj-BF16`).
- Hardware de referencia: APU AMD Ryzen AI Max+ 395 con grafica Radeon 8060S (gfx1151) y 122 GB de LPDDR5X, sin limite de potencia artificial.
- GPU dedicadas: no se han publicado mediciones en A100, H100 ni RTX 4090 en la informacion disponible. Por el volumen de pesos (~59 GB en Q4_K_XL), no cabe en GPUs de consumo de 24 GB como la RTX 4090 en una sola tarjeta.
- Opciones de despliegue: `loom-serve` (libreria `hrx-loom`, version 0.3.0) con backend `amdgpu://` y la opcion `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU; tambien mediante Lemonade (`lemonade pull ziouf/NemoChonk-Nano-95B-A7B-Loom`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decode de 68,22 tok/s en prompt corto y prefill de 2653 a 2850 tok/s segun preset y longitud de prompt, en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-Loom (este) | 95B totales / 7B activos | 1M nativo | 68,22 tok/s decode, 2653-2850 tok/s prefill en Strix Halo | mistral-5-ecosystem-open-weight-license | Hugging Face, 44 descargas, 0 likes |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF (base) | 95B totales / 7B activos | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom (upstream Main #11) | 95B totales / 7B activos | 1M nativo | prefill 2756,5 tok/s en `chat-32k` (32k prompt) | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es ambigua en la propia model card: el campo `license` declara `mit`, pero `license_name` es `mistral-5-ecosystem-open-weight-license` con enlace a la licencia de Mistral. Para uso comercial debe verificarse cual prevalece antes de desplegar.
- El nombre incluye "Uncensored", lo que sugiere un ajuste para reducir rechazos; no se documenta el proceso de ajuste ni sus efectos sobre sesgos o seguridad, por lo que en produccion conviene anadir capas de moderacion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- El paquete esta optimizado y medido exclusivamente para AMD Strix Halo (gfx1151) con `loom-serve`; no hay datos de funcionamiento en otras GPU ni en backends estandar como vLLM o llama.cpp.
- El repositorio no contiene los pesos: solo programas `.loom` y metadatos; los pesos se descargan de `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` en la revision fijada, lo que introduce una dependencia externa.
- El contexto de 1M exige ~71 GB de VmSize con `--pool_backing=fixed`, lo que limita el despliegue a maquinas con memoria unificada o VRAM muy abundante.
- El soporte multilingue declarado se limita a en, fr y es; no hay datos de calidad por idioma.
- El modelo tiene 44 descargas y 0 likes en Hugging Face, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/ziouf/NemoChonk-Nano-95B-A7B-Uncensored-Loom
- Modelo base GGUF: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Upstream Loom: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom
- Licencia Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio Loom: https://github.com/ROCm/hrx-system
- Lemonade: https://lemonade-server.ai/docs/guide/install/
