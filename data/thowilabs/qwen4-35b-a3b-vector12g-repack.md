# ThowiLabs/Qwen4-35B-A3B-Vector12G-repack

## Resumen

Qwen4-35B-A3B-Vector12G-repack es un empaquetado listo para servir de un modelo MoE de 35.000 millones de parametros (3.000 millones activos) derivado de Qwen/Qwen4-35B-A3B de Alibaba, con licencia Apache 2.0. Lo publica ThowiLabs el 14 de diciembre de 2026 y combina una cuantizacion UD-IQ3_XXS de Unsloth con una ablacion quirurgica de rechazo ("abliterated") realizada sobre 44 tensores densos Q8_0, manteniendo el resto de pesos bit a bit identicos al cuantizado original. El objetivo es ofrecer un modelo con comportamiento de rechazo reducido para investigacion autorizada en ciberseguridad, analisis de vulnerabilidades y CTF.

El paquete incluye dos shards GGUF (28,7 GB en total), un proyector de vision F16 separado, un runtime de llama.cpp b13267 compilado para CUDA 12.8 y un script `serve.sh` que detecta el hardware y ajusta el contexto y el offload. La arquitectura `qwen4exp` emplea un MoE hibrido con 40 capas mas un bloque MTP, 256 expertos con top-8, atencion completa cada cuarta capa y capas SSM recurrentes en el resto, ademas de una tabla PLE de n-gramas de 20,5B en el segundo shard. El contexto nativo es de 1.048.576 tokens, aunque el script lo limita a 262.144 por defecto.

Es relevante porque demuestra un flujo de despliegue reproducible y verificable (hashes SHA-256 por fichero) para modelos MoE de gran tamano en GPUs de consumo, con decodificacion especulativa MTP integrada y soporte multimodal via proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp: MoE hibrido (40 capas + 1 bloque MTP, 256 expertos top-8, atencion completa cada 4 capas, SSM recurrentes en el resto) |
| Parametros totales | 56.376.690.560 (metadatos Hub); ~35B nominales segun el nombre del modelo |
| Parametros activos | ~3B (segun nombre "A3B") |
| Longitud de contexto | 1.048.576 nativa; 262.144 por defecto en `serve.sh`; 32.768 en CPU |
| Tipos de cuantizacion | UD-IQ3_XXS (GGUF, cuantizacion Unsloth Dynamic); KV cache configurable en f16, q8_0 o q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) + mmproj-F16.gguf para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura `qwen4exp`, un transformer hibrido con mezcla de expertos. Consta de 40 capas mas un bloque MTP (multi-token prediction), 256 expertos con enrutamiento top-8 y un patron de atencion mixto: atencion completa cada cuarta capa (10 capas en total) y capas SSM recurrentes con estado de tamano fijo en las restantes. La tabla PLE (probabilistic lookup embeddings) de n-gramas ocupa 20,5B parametros y se almacena en el segundo shard, mapeada en memoria.

La cuantizacion procede de Unsloth (UD-IQ3_XXS) y la ablacion la realiza PabloJuGo con la tecnica Heretic-v3 sobre 44 tensores densos Q8_0, sin modificar el resto de pesos ni la torre de vision. El proyector multimodal `mmproj-F16.gguf` proviene de la publicacion de Unsloth. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO. El bloque MTP viene integrado en el primer shard y llama.cpp lo utiliza como drafter especulativo cuando `LLAMA_MTP=1`.

## Capacidades

- Generacion de texto conversacional y razonamiento, con control de esfuerzo de razonamiento por peticion (`reasoning_effort: off|low|high|xhigh` y `enable_thinking: false` en `chat_template_kwargs`).
- Capacidad multimodal de vision a traves del proyector `mmproj-F16.gguf` (puede desactivarse con `LLAMA_MMPROJ=0`).
- Decodificacion especulativa mediante el bloque MTP integrado, que acelera la generacion en llama.cpp.
- Comportamiento de rechazo reducido en prompts tecnicos de seguridad, orientado a investigacion autorizada.
- API compatible con OpenAI en `/v1` y UI web en `/` servida por `llama-server`.
- Soporte de contexto largo (hasta 262.144 tokens en configuracion por defecto; 1.048.576 nativo).
- No se especifica explicitamente soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion autorizada en ciberseguridad: el modelo ha sido ablacionado para reducir rechazos en prompts tecnicos de seguridad, lo que permite analizar tecnicas de explotacion y vectores de ataque en entornos de laboratorio controlados.
- Red-team engineering y pruebas de penetracion: puede asistir en la generacion de payloads, analisis de trafico y revision de configuraciones en ejercicios autorizados, con la ventaja de un contexto de 262.144 tokens para volcar logs extensos.
- Analisis de vulnerabilidades sobre codigo fuente: la ventana de contexto permite cargar repositorios completos o ficheros de gran tamano y razonar sobre ellos en una sola pasada.
- Retos CTF: el control de esfuerzo de razonamiento (`reasoning_effort: high|xhigh`) permite activar cadenas de pensamiento largas para problemas de reversing, criptografia o forense.
- Despliegue en hardware modesto: la cuantizacion UD-IQ3_XXS con offload selectivo de expertos MoE a CPU permite ejecutar el modelo en GPUs de 11-16 GiB (tier B) con contexto de 262.144 tokens, util para entornos de investigacion sin acceso a A100/H100.
- Asistente multimodal en local: con el proyector de vision activo puede describir capturas de pantalla, diagramas de red o interfaces en un flujo de analisis de seguridad, sin enviar datos a servicios externos.
- Servidor compatible con OpenAI para integracion en pipelines internos: `llama-server` expone `/v1`, lo que permite sustituir llamadas a APIs comerciales en herramientas de analisis ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: tier A con 20 GiB o mas de VRAM total (por ejemplo 2x T4, L4 o A100); tier B con una GPU de 11-16 GiB (RTX 3060 12 GB, T4) usando cache de expertos en GPU de 6-8 GiB y expertos MoE en CPU; tier C sin GPU (solo CPU, muy lento).
- RAM recomendada: 24 GiB (el shard PLE de 11,52 GB se mapea en memoria; con menos RAM funciona paginando desde disco).
- GPU recomendadas: A100, L4, 2x T4 para tier A; RTX 3060 12 GB o T4 para tier B.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB (tier B) con offload parcial de expertos a CPU.
- Opciones de despliegue: llama.cpp b13077 o superior (el runtime incluido es b13267 compilado para CUDA 12.8, requiere glibc 2.38+, por ejemplo Ubuntu 24.04); `serve.sh` arranca `llama-server` con MTP y proyector de vision; API OpenAI-compatible en `/v1`.
- Latencia y throughput estimados: no disponible. El script calcula el contexto segun la formula `CTX = (TOTAL_VRAM - MODEL_MIB - RESERVE) * 1 MiB / KV`, con `RESERVE` = 2.048 MiB, tope 262.144 y suelo 8.192; el coste KV por token es de 30.720 bytes en f16, 16.320 en q8_0 y 8.640 en q4_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThowiLabs/Qwen4-35B-A3B-Vector12G-repack | ~35B totales, ~3B activos (56,4B en metadatos Hub) | 1.048.576 nativo, 262.144 por defecto | Apache 2.0 | GGUF en Hugging Face, runtime llama.cpp incluido |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | 1.048.576 nativo | Apache 2.0 | Pesos originales en Hugging Face |
| PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF | ~35B totales, ~3B activos | 262.144 | Apache 2.0 | GGUF ablacionado en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | ~35B totales, ~3B activos | 1.048.576 nativo | Apache 2.0 | GGUF cuantizado en Hugging Face |

El repack de ThowiLabs se diferencia de los anteriores por incluir runtime de llama.cpp, script de arranque con deteccion de hardware, proyector de vision y hashes verificables, a cambio de fijar la cuantizacion en UD-IQ3_XXS.

## Limitaciones y advertencias

- Modelo ablacionado: presenta rechazos reducidos de forma intencionada en prompts tecnicos de seguridad. No debe desplegarse sin filtros a usuarios finales no confiables.
- Riesgo de alucinacion: no se han publicado evaluaciones; como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente en contexto largo.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingue.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad del uso de un modelo sin filtros de rechazo recae en el desplegador.
- Requiere llama.cpp b13077 o superior; versiones anteriores fallan con `unknown pre-tokenizer type: 'qwen4'`.
- El contexto maximo efectivo depende de la VRAM disponible; en tier C (solo CPU) se limita a 32.768 tokens y el rendimiento es muy bajo.
- El shard PLE de 11,52 GB necesita mapearse en memoria; con menos de 24 GiB de RAM el rendimiento se degrada por paginacion a disco.
- La ablacion solo afecta a 44 tensores densos Q8_0; no se garantiza que el comportamiento de rechazo sea uniforme en todos los dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThowiLabs/Qwen4-35B-A3B-Vector12G-repack
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizado ablacionado de origen: https://huggingface.co/PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF
- Cuantizados de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
