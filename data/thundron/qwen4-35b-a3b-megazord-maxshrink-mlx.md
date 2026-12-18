# thundron/Qwen4-35B-A3B-Megazord-MaxShrink-MLX

## Resumen

Qwen4-35B-A3B-Megazord-MaxShrink-MLX es una cuantizacion agresiva del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario thundron. Se trata de un modelo MoE (mixture of experts) de 35.000 millones de parametros totales con unos 3.000 millones activos por token, comprimido de 114 GB en BF16 a aproximadamente 20,7 GB en RAM y 29,1 GB en disco mediante una combinacion de tecnicas: rotacion Walsh-Hadamard, GPTQ calibrado con Hessiano, asignacion de bitrate mixto HERO+w2 y compresion externa de la tabla PLE con HayateQuant a 3,0 bpw.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en equipos con 24 GB de memoria unificada (Apple Silicon) o GPUs de gama alta con 24 GB de VRAM, manteniendo intactos los 256 expertos enrutados y las 40 capas. El modelo conserva capacidades de texto, vision, tool calling y razonamiento, y soporta cinco idiomas: ingles, chino, ruso, italiano y frances.

La cuantizacion esta pensada para el motor `zord_engine`, compatible con Apple Silicon Metal y con Vulkan/Zig en plataformas cruzadas, y expone una API compatible con OpenAI. La licencia heredada del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con capas Gated DeltaNet y Qwen Sparse Attention, Hyper-Connections de 4 flujos, routers y expertos compartidos |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Hadamard-GPTQ HERO+w2 mixed-bitrate (gate_up: Top 128 a 3-bit + Cold 128 a 2-bit; down: Top 128 a 4-bit + Cold 128 a 3-bit, group_size=32); tabla PLE externa en HayateQuant 3,0 bpw (.hple); opcion de cuantizar el tronco denso a 6 u 8 bits en zord_engine |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (bit-packed nativo compatible con `mx.gather_qmm`), con tabla PLE externa en formato `.hple` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 40 capas, de las cuales 30 son Gated DeltaNet y 10 son Qwen Sparse Attention. Incluye Hyper-Connections de 4 flujos, routers y expertos compartidos, y una tabla PLE (probablemente positional/layer embedding) de capa 1 con 20,48B parametros y 40,96 GB en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion aplicada por thundron combina varias tecnicas: rotacion Walsh-Hadamard (ROT64) para incoherencia, GPTQ calibrado con Hessiano (solo H_in, en cuatro dominios unificados), asignacion de bitrate mixto HERO+w2 ponderada por el enrutamiento de expertos, y compresion HayateQuant con rotacion plegada para la tabla PLE externa. La tabla PLE se comprime 5,12x (de 40,96 GB a 8,00 GB) y se carga mediante `os.pread` POSIX sin bloqueo, con decodificacion SIMD en CPU/Zig en menos de 25 microsegundos, ocupando 0 GB de RAM residente. El tronco denso (embeddings, `lm_head`, capas DeltaNet y Sparse Attention, Hyper-Connections, routers y expertos compartidos) permanece en BF16 (5,62 GB). Se conservan los 256/256 expertos enrutados y las 40/40 capas.

## Capacidades

- Generacion de texto y razonamiento (el autor reporta un 99,00% en GSM8K sin CoT y un 40,00% en MMLU-Pro en modo directo sin CoT).
- Capacidades de vision (pipeline image-text-to-text).
- Tool calling y function calling.
- Razonamiento multi-paso y soporte de agentes.
- Capacidades multilingues en ingles, chino, ruso, italiano y frances (el autor reporta 100% en pruebas puras en RU, ZH, IT y FR).
- Compatibilidad con API OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/metrics`) a traves de `zord_engine.server`.
- Soporte de cache de prefijo (`--prefix-cache`) en `zord_engine.bench`.
- Ejecucion en Apple Silicon Metal y en Vulkan/Zig multiplataforma.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling y contexto de varios idiomas (en, zh, ru, it, fr), integrándose en un backend compatible con OpenAI sin necesidad de adaptar el codigo existente.
- Generacion de codigo en produccion: al soportar tool calling y function calling, puede integrarse en pipelines de CI/CD para generar parches, revisar cambios o invocar herramientas del entorno.
- Asistentes de razonamiento en local: con 20,7 GB de RAM en Apple Silicon de 24 GB, es viable ejecutar un modelo de 35B MoE en portatiles y estaciones de trabajo sin GPU dedicada, ideal para entornos con requisitos de privacidad.
- Analisis de imagenes y documentos: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados combinando vision y generacion de texto.
- Agentes autonomos multi-paso: la combinacion de razonamiento, tool calling y contexto multilingue permite construir agentes que planifican y ejecutan tareas con llamadas a herramientas externas.
- Despliegue en servidores con GPU de 24 GB: al caber en 24 GB de VRAM, puede servirse con `zord_engine` en GPUs como RTX 4090 o A10 para cargas de inferencia moderadas.
- Evaluacion e investigacion de tecnicas de cuantizacion: el modelo sirve como banco de pruebas para comparar Hadamard-GPTQ, HERO+w2 y HayateQuant frente a BF16 en tareas de razonamiento y multilingues.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K | 99,00% (99/100) | Sin CoT, sin limite de contexto ("uncapped") |
| MMLU-Pro | 40,00% (60/150) | Modo directo sin CoT |
| Multilingue puro (RU/ZH/IT/FR) | 100% | Pruebas puras por idioma |
| HumanEval+ | no disponible | El autor indica que esta en curso (164 tareas) |
| Velocidad de decodificacion | 20,3 tok/s | Segun el autor |
| Velocidad de prefill | 461 tok/s | Segun el autor |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Los datos anteriores provienen de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 20,7 GB en RAM (modelo cuantizado) mas 8,00 GB de la tabla PLE externa en disco, que se lee bajo demanda con `os.pread` y no ocupa RAM residente. El repo ocupa 29,1 GB en disco.
- GPU recomendadas: Apple Silicon con 24 GB de memoria unificada (M-series Pro/Max), GPUs con 24 GB de VRAM (RTX 4090, A10, L4) mediante backend Vulkan/Zig.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y en Apple Silicon de 24 GB; no cabe en GPUs de 16 GB o menos sin reducir mas la cuantizacion.
- Opciones de despliegue: `zord_engine.server` (API compatible con OpenAI), `zord_engine.bench` con cache de prefijo, backend Metal en Apple Silicon y backend Vulkan/Zig multiplataforma. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 20,3 tok/s de decodificacion y 461 tok/s de prefill segun el autor; la decodificacion de la tabla PLE en CPU/Zig SIMD es inferior a 25 microsegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Referencia sin cuantizar; 114 GB | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Megazord-MaxShrink-MLX (este) | 35B totales / 3B activos | no disponible | 99% GSM8K, 40% MMLU-Pro, 20,3 tok/s | Apache 2.0 | Hugging Face (thundron) |
| Otros modelos MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria (por ejemplo, otros MoE de 30-40B o cuantizaciones equivalentes). La unica comparacion directa disponible es frente al modelo base en BF16, del que este checkpoint reduce el uso de memoria aproximadamente 5,5x (de 114 GB a 20,7 GB en RAM).

## Limitaciones y advertencias

- La cuantizacion agresiva (2-4 bits en expertos enrutados) puede degradar tareas que no se han medido, como generacion de codigo (HumanEval+ pendiente) o razonamiento de contexto largo.
- Los benchmarks publicados (GSM8K, MMLU-Pro, multilingue) son del autor y no han sido verificados de forma independiente; las cifras de MMLU-Pro (40%) son bajas en terminos absolutos.
- La tabla PLE externa (`.hple`) debe distribuirse junto con el modelo y cargarse explicitamente con `--hple`; sin ella el modelo no funciona correctamente.
- El motor recomendado (`zord_engine`) es un proyecto de terceros; no se menciona soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad a infraestructuras estandar.
- La longitud de contexto no esta documentada en la informacion disponible.
- El modelo solo soporta cinco idiomas (en, zh, ru, it, fr); no se garantiza el rendimiento en castellano.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion a 2-3 bits en parte de los expertos.
- La licencia Apache 2.0 permite uso comercial, pero las tecnicas de cuantizacion aplicadas (HERO+w2, HayateQuant) deben verificarse por si el autor impone restricciones adicionales no reflejadas en la model card.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-MaxShrink-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencias tecnicas citadas en la model card: QuIP#/QuaRot (rotacion Walsh-Hadamard), Frantar et al. (GPTQ), HERO+w2 (asignacion de bitrate mixto), HayateQuant (compresion `.hple`).
- No se han encontrado en la busqueda web enlaces adicionales a papers, blogs, repositorios o demos.
