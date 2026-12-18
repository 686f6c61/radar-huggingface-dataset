# qwegnai/ERNIE-5.5-Flash-Preview-hq4g32m5-hq8head-shvq15g64-shvq3g64

## Resumen

ERNIE-5.5-Flash-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Baidu, con 280.000 millones de parametros totales y 14.000 millones activos por token. Esta ficha corresponde a una cuantizacion especifica publicada por el usuario qwegnai, empaquetada en el formato propietario QWP1 para el motor de inferencia Qwegn (Swift 6.2 + Metal 4), disenado exclusivamente para Apple Silicon. El paquete comprime el modelo original hasta 77,91 GiB (2,36 bits por parametro) mediante una mezcla de cuantizacion HQ4, HQ8 y SHVQ, e incluye un drafter especulativo DSpark y un indice FlashIndexer.

La relevancia de este paquete radica en que permite ejecutar un modelo de 280B parametros de forma 100% residente en memoria unificada de un Mac de 128 GB, con contexto nativo de 1.048.576 tokens y velocidades de decodificacion de entre 47 y 119 tok/s segun la configuracion. No es un formato portable: solo carga en el motor Qwegn (v0.41.0 minimo, v0.52.0 recomendado) y no es compatible con safetensors, GGUF ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (ernie5_5_moe): 43 capas (37 HCA 128:1 + SWA 128 tokens + 6 MLA-DSA con RoPE desacoplado y FlashIndexer Walsh-Hadamard 64H); 1 capa densa L0 + 42 capas MoE L1-L42 |
| Parametros totales | 280.000 millones |
| Parametros activos | 14.000 millones (top-10 enrutados + 1 experto compartido, 512 expertos enrutados, moe_latent_size=2048) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Mezcla: SHVQ15_G64 (expertos gate_proj/up_proj, 1,75 bpw), SHVQ3_G64 (expertos down_proj, 3,25 bpw), HQ4_G32_M5 (MLP denso, expertos compartidos, proyecciones HCA/MLA, 5,0 bpw), HQ8_G32 (lm_head, 8,5 bpw), BF16 y F32 (embeddings, routers, norms, mHC). Media: 2,36 bits/parametro |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn); no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 43 capas: una capa densa inicial (L0) y 42 capas MoE (L1-L42) con 512 expertos enrutados y un experto compartido de 2048 de dimension intermedia. El enrutamiento usa sigmoide con doble particion top-10 y un mecanismo de 4 flujos Sinkhorn-20 mHC (multi-head compression). La atencion combina 37 capas de Heavily Compressed Attention (HCA) con ratio de compresion 128:1 y ventana deslizante de 128 tokens, junto con 6 capas MLA-DSA con RoPE desacoplado y un FlashIndexer basado en transformada de Walsh-Hadamard de 64 cabezas. La cabeza de salida usa MultiMax lm_head con vocabulario de 201.216 tokens y hidden size de 4096.

El paquete cuantizado anade un drafter especulativo DSpark (dspark.qwp, 4,39 GiB) y un indice FlashIndexer (flashindexer.qwp, 3,00 MiB), junto con un indice QLSA v1 (assets/model.qlsa). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion tecnica destacable del paquete es la cuantizacion esferica con tablas de busqueda (SHVQ) aplicada a los expertos MoE, que permite comprimir a 1,75-3,25 bpw manteniendo fidelidad (36/36 en pruebas de fidelidad, top-1 0,9979).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de razonamiento configurable (`--reasoning low` u `off`).
- Generacion de codigo: 82/100 en Code-100 con razonamiento bajo (46/50 HumanEval, 36/50 MBPP) y 75/100 con razonamiento desactivado.
- Soporte nativo de tool calling mediante `chatv2p3` y llamadas paralelas con etiquetas `<ernie:tool_call>`.
- Capacidades agenticas: 60/88 en evaluacion agentica.
- Contexto largo real de hasta 1M tokens, con recuperacion de 3/3 agujas verbatim entre 16K y 126K tokens.
- Decodificacion especulativa integrada via DSpark con programacion de confianza (`--dspark-confidence-schedule`), alcanzando hasta 7,38 tokens por paso.
- Cache de prefijo caliente con aceleracion de 930,4x (de 7.443 ms a 8 ms).
- Memoria de estado estable con 0 asignaciones dinamicas durante la inferencia.

## Casos de uso

- Analisis de documentos extensos en un Mac: el modelo mantiene 1M tokens de contexto con residencia completa en 128 GB de memoria unificada, lo que permite procesar libros completos, expedientes legales o bases de codigo sin fragmentacion ni recuperacion externa.
- Asistente de codigo local en Apple Silicon: con 82/100 en Code-100 y soporte de tool calling, puede integrarse en flujos de edicion asistida y generacion de tests ejecutandose integramente en el equipo del desarrollador, sin enviar codigo a la nube.
- Atencion al cliente bilingue (en/zh): las conversaciones multi-turno con contexto largo y el modo conversacional nativo permiten gestionar historiales extensos de cliente en un unico contexto sin truncamiento.
- Agentes autonomos multi-paso: el soporte de llamadas a herramientas en paralelo (`<ernie:tool_call>`) y la puntuacion agentica de 60/88 lo hacen adecuado para orquestacion de tareas con varios pasos y uso de APIs externas.
- Generacion aumentada por recuperacion (RAG) de gran escala: el indice FlashIndexer y la atencion comprimida HCA 128:1 permiten indexar y consultar corpus masivos con latencias de prefill estables (1.100-1.170 tok/s entre 4K y 65K tokens).
- Prototipado e investigacion en local: la decodificacion especulativa DSpark (hasta 119,4 tok/s predecibles) y la cache caliente de 8 ms facilitan iteraciones rapidas sobre prompts y evaluaciones sin coste de API.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse 100% en local en un Mac de 128 GB, cumple escenarios donde los datos no pueden salir del dispositivo (sanidad, banca, sector publico).

## Benchmarks y rendimiento

Datos medidos en un Apple M5 Max (Mac17,6, 128 GB de memoria unificada, GPU Apple10 NAX de 40 nucleos, macOS 26.2+) con `--kv-mode q4 --temperature 0 --no-profile`:

| Metrica | Resultado |
|---|---|
| Prefill CLI (4,4K / 17,2K d=0 / 17,2K DSpark) | 1.417,5 tok/s GPU (1.413,6 wall) / 1.168,3 tok/s / 1.115,1 tok/s |
| Decodificacion serial CLI (mtp=0) | 47,43 tok/s (100% repetibilidad SHA-256) |
| Decodificacion DSpark d=7 neural (128 tok) | 95,23 tok/s JSON (92,88 sin perdida) / 60,89 tok/s paired d=7 / 53,17 Code / 45,68 Prose |
| Escalado de prefill llmprobe (514 a 65,6K) | 935 / 1.172 / 1.154 / 1.171 / 1.142 / 1.104 tok/s (1.258,4 unseen, 190 ms TTFT) |
| Escalado de decodificacion llmprobe (514 a 65,6K) | 70,8 / 70,3 / 63,5 / 52,5 / 59,4 / 68,0 tok/s |
| Techo especulativo y cache caliente | 112,7-119,4 tok/s predecibles (7,38 tok/paso) / 930,4x cache caliente (7.443 a 8 ms) |
| Conformidad API / capacidad / fidelidad | 291/291 (100%) / 94,4% (34/36, strong) / 36/36 (100%, top-1 0,9979) |
| Code-100 | 82/100 con `--reasoning low` (46/50 HE, 36/50 MBPP); 75/100 con razonamiento off |
| Core-10 | 10/10 (100%) |
| Recuperacion de 3 agujas (16K / 65K / 126K) | 3/3 (100%) en cada longitud (983,7 / 895,1 / 833,7 tok/s) |
| Admision 1M | Admitido (78,29 GiB plan / 81,46 GiB RAM) |
| Law 28 QA | 9/9 PASS (0 errores) |

No se han publicado resultados de benchmarks comparativos con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: 77,91 GiB de peso en disco (76,37 GiB de arena GPU) mas 4,39 GiB del drafter DSpark; residencia total de 81,46-82,84 GiB de RAM para contexto de 1M.
- GPU recomendadas: Apple M5 Max con 128 GB de memoria unificada (entorno de medida). El requisito minimo implicito es un Mac con al menos 96-128 GB de memoria unificada para contexto largo; no se especifican otros modelos de Apple Silicon.
- No cabe en GPUs consumer de NVIDIA/AMD: el formato QWP1 solo carga en el motor Qwegn para Apple Silicon con Metal 4.
- Opciones de despliegue: exclusivamente el motor Qwegn (v0.41.0 minimo, v0.52.0 recomendado) con Swift 6.2 y Metal 4. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: TTFT de 190 ms a 8,8K; prefill de 1.104-1.417 tok/s; decodificacion de 47,43 tok/s en serial hasta 119,4 tok/s con DSpark; cache caliente de 8 ms.
- Memoria: 0 asignaciones en estado estable durante la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview (paquete Qwegn, este) | 280B total / 14B activos | 1.048.576 | QWP1 (solo Qwegn) | Apache 2.0 | Hugging Face, 59 descargas |
| ERNIE-5.5-Flash-Preview-QWP-Mixed (qwegnai) | 280B total / 14B activos | 1.048.576 | QWP1 (solo Qwegn) | Apache 2.0 | Hugging Face; tronco HQ8_G32, 81,57 GiB, 83/100 Code-100 |
| baidu/ERNIE-5.5-Flash-Preview (original) | 280B total / 14B activos | 1.048.576 | No disponible en la informacion | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de modelos de terceros para comparar rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario QWP1: solo carga en el motor Qwegn (v0.41.0+) sobre Apple Silicon con Metal 4; no es portable a ecosistemas CUDA, ROCm ni a formatos estandar (safetensors, GGUF, MLX).
- Requisito de memoria elevado: 81,46-82,84 GiB de RAM para contexto de 1M, lo que restringe el despliegue a Macs de 128 GB.
- Idiomas limitados a ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento bajo (`--reasoning low`) reduce el rendimiento en codigo (82/100 frente a 83/100 en la variante HQ8) y el razonamiento desactivado lo baja a 75/100.
- El paquete es una cuantizacion agresiva (2,36 bits/parametro de media) con perdida no nula frente al modelo original; la fidelidad medida es 36/36 con top-1 0,9979, pero no se reportan comparativas contra el modelo sin cuantizar.
- Los benchmarks se midieron en un unico entorno (Apple M5 Max, macOS 26.2+); el rendimiento en otros chips Apple Silicon no esta documentado.
- La licencia Apache 2.0 del paquete no exime de verificar las condiciones del modelo base de Baidu para uso comercial en produccion.
- El modelo tiene solo 59 descargas y 1 like en Hugging Face; no hay evidencia de adopcion en produccion ni soporte comunitario amplio.
- Las etiquetas de razonamiento del modelo original (etiquetas think) no se documentan en el paquete cuantizado; el comportamiento del modo de razonamiento puede diferir del modelo base.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Preview-hq4g32m5-hq8head-shvq15g64-shvq3g64
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Variante HQ8_G32 (Track C alternativa): https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Preview-QWP-Mixed
- Motor Qwegn: https://github.com/qwegnai/qwegn
