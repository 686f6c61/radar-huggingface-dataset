# qwegnai/ERNIE-5.5-Flash-Preview-hq4g32m5-hq8head-shvq15g64-shvq3g64

## Resumen

ERNIE-5.5-Flash-Preview es un modelo de lenguaje de tipo Mixture-of-Experts desarrollado por Baidu, con 280.000 millones de parametros totales y 14.000 millones activados por token. Esta ficha describe una cuantizacion especifica publicada por el usuario qwegnai bajo el identificador `qwegnai/ERNIE-5.5-Flash-Preview-hq4g32m5-hq8head-shvq15g64-shvq3g64`, un empaquetado de pesos nativo para el motor de inferencia Qwegn (Swift 6.2 + Metal 4) orientado a Apple Silicon. No se trata del modelo original en safetensors ni en GGUF, sino de un contenedor propietario `QWP1` que solo carga en Qwegn v0.41.0 o superior.

El pack comprime el modelo base hasta 77,91 GiB (76,37 GiB de arena GPU, 2,36 bits por parametro) mediante una mezcla de cuantizacion HQ4, HQ8 y SHVQ (Spherical Hadamard Vector Quantization) sobre las proyecciones densas, la cabeza de salida y los expertos enrutados del MoE. Incluye ademas un borrador especulativo DSpark y un indice FlashIndexer para decodificacion especulativa y atencion dispersa. El objetivo declarado es ejecutar el modelo al 100 % residente en un Mac de 128 GB de memoria unificada.

La relevancia actual radica en que demuestra la viabilidad de servir un MoE de 280B en hardware de consumo de gama alta (Apple M5 Max) con velocidades de prefill superiores a 1.500 tok/s y decodificacion especulativa de hasta 110,6 tok/s, algo reservado habitualmente a clusters con GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ernie5_5_moe` (transformer MoE con HCA, MLA-DSA y SWA) |
| Parametros totales | 280 B |
| Parametros activos | 14 B por token |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | HQ4_G32_M5, HQ8_G32, SHVQ15_G64, SHVQ3_G64, BF16, F32 (2,36 bits/parametro efectivos) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `QWP1` (`model.qwp`, `dspark.qwp`, `flashindexer.qwp`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura `ernie5_5_moe` de 43 capas: 37 capas con Heavily Compressed Attention (HCA 128:1) combinadas con sliding window attention de 128 tokens, y 6 capas con MLA-DSA de RoPE desacoplado que incorporan un FlashIndexer de 64 cabezas con transformada de Walsh-Hadamard. La capa 0 es densa y las capas 1 a 42 son MoE con 512 expertos enrutados, seleccion top-10 con sigmoid de doble particion y un experto compartido de 2048 de dimension intermedia (`moe_latent_size=2048`). El modelo cuenta con 4096 dimensiones ocultas, vocabulario de 201.216 tokens, un esquema de 4 flujos Sinkhorn-20 mHC y una cabeza de salida MultiMax. Soporta nativamente el formato de chat `chatv2p3` y llamadas a herramientas paralelas mediante `<ernie:tool_call>`.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original de Baidu. La innovacion tecnica destacable de este empaquetado es la cuantizacion mixta por clase de tensor: los expertos enrutados `gate_proj` y `up_proj` usan SHVQ15_G64 (1,75 bpw con tabla esferica), los `down_proj` usan SHVQ3_G64 (3,25 bpw), las proyecciones densas y de atencion usan HQ4_G32_M5 (5,0 bpw) y la cabeza de salida usa HQ8_G32 (8,5 bpw). Se incluye un borrador especulativo DSpark (`dspark.qwp`, 4,39 GiB) que permite decodificacion especulativa con 7,11 tokens por paso y un factor de aceleracion de 3,47x.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso con modo de razonamiento configurable (`--reasoning low`, `--reasoning off`).
- Generacion de codigo: 78/100 en Code-100 con razonamiento bajo (45/50 HumanEval, 33/50 MBPP).
- Llamada a herramientas y function calling nativo mediante `<ernie:tool_call>` en paralelo.
- Soporte de agentes y razonamiento multi-paso a traves del formato de chat `chatv2p3`.
- Contexto largo nativo de 1.048.576 tokens, con recuperacion verbatim verificada en 16K (3/3 needles).
- Decodificacion especulativa integrada mediante el borrador DSpark.
- Capacidades multilingues limitadas a ingles y chino.
- No se menciona soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles y chino: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana nativa, lo que permite adjuntar historiales completos o documentacion de producto sin truncar.
- Generacion de codigo en produccion: con soporte de tool calling paralelo y un rendimiento de 78/100 en Code-100, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests, aunque conviene validar la salida dado el riesgo de alucinacion.
- Asistentes agenticos de escritorio en Apple Silicon: al ejecutarse 100 % residente en un Mac de 128 GB con 0 asignaciones en estado estacionario, es adecuado para agentes locales que requieren privacidad y baja latencia sin depender de la nube.
- Analisis de documentos extensos: la ventana de 1M tokens y la recuperacion verbatim verificada en 16K permiten resumir o extraer informacion de contratos, informes o bases de codigo completas en una sola pasada.
- Servidores de inferencia locales para equipos pequenos: con prefill de 1.544,9 tok/s a 4K y decodificacion especulativa de hasta 110,6 tok/s, puede servir a varios usuarios concurrentes en un unico Mac Studio o MacBook de gama alta.
- Prototipado rapido de aplicaciones LLM: la conformidad de API del 291/291 y la fidelidad del 36/36 facilitan la validacion de integraciones antes de migrar a hardware dedicado.
- Traduccion tecnica ingles-chino: el soporte bilingue nativo y el contexto largo permiten traducir documentacion extensa manteniendo coherencia terminologica.

## Benchmarks y rendimiento

Resultados medidos en un Apple M5 Max (`Mac17,6`, 128 GB de memoria unificada, GPU Apple10 NAX de 40 nucleos, macOS 26.2+) con `--kv-mode q4 --temperature 0 --no-profile`:

| Metrica | Resultado |
|---|---|
| Prefill CLI 4K (4.087 tok) | 1.544,9 tok/s GPU (1.540,9 wall) |
| Prefill CLI 16K | 1.259,9 tok/s |
| Prefill CLI 16K con DSpark | 1.165,5 tok/s |
| Decodificacion serial CLI (`mtp=0`) | 43,28–44,78 tok/s |
| Decodificacion DSpark d=7 JSON (128 tok) | 89,48 tok/s (5,77 tok/ronda con `--moe-spec-budget 36`, 74,83 sin perdida) |
| Decodificacion DSpark Code | 63,92 tok/s |
| Decodificacion DSpark Prose | 62,65 tok/s |
| Prefill `llmprobe` (513 a 65,6K) | 962 a 1.111 tok/s (mediana 1.252,5 tok/s a 8.775 tok, TTFT 203 ms) |
| Decodificacion `llmprobe` (513 a 65,6K) | 53,4 a 60,9 tok/s |
| Pico especulativo `llmprobe` | 110,6 tok/s (7,11 tok/paso, 3,47x) |
| Cache de prefijo caliente | 38x (de 1.140 a 30 ms) |
| Conformidad de API `llmprobe --full` | 291/291 (100 %) |
| Fidelidad | 36/36 (100 %), top-1 medio 0,998, 3/3 determinismo |
| Code-100 (`--reasoning low`) | 78/100 (HumanEval 45/50, MBPP 33/50) |
| Code-100 (`--reasoning off`) | 75/100 |
| Needles verbatim 16K | 3/3 (100 %) |
| QA de servidor y multi-turno | 9/9 PASS (0 errores, 0 asignaciones en estado estacionario) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 77,91 GiB de pesos en disco (76,37 GiB de arena GPU); residencia CLI de 77,11–77,24 GiB en contextos cortos y 82,06–82,30 GiB en 4K–16K.
- Hardware de referencia: Apple M5 Max con 128 GB de memoria unificada y GPU Apple10 NAX de 40 nucleos; el pack esta disenado para ejecutarse 100 % residente en 128 GB.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, RTX 5090 con 32 GB) ni en Apple Silicon con menos de 96–128 GB.
- Opciones de despliegue: exclusivamente el motor Qwegn v0.41.0 o superior (Swift 6.2 + Metal 4); no es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: TTFT de 203 ms a 8.775 tokens; prefill de 1.544,9 tok/s a 4K; decodificacion de 43,28–44,78 tok/s en serial y hasta 110,6 tok/s con DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview (este pack) | 280 B | 14 B | 1.048.576 | Apache 2.0 | QWP1 (Qwegn) | Apple Silicon 128 GB |
| ERNIE-5.5-Flash-Preview-QWP-Mixed (qwegnai) | 280 B | 14 B | 1.048.576 | Apache 2.0 | QWP1 (Qwegn) | Apple Silicon 128 GB; tronco HQ8, 81,57 GiB, 81–83/100 Code-100 |
| baidu/ERNIE-5.5-Flash-Preview (original) | 280 B | 14 B | 1.048.576 | Apache 2.0 | safetensors (presumible) | No disponible en esta informacion |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte documentado de castellano ni de otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos; los benchmarks de codigo (78/100) y fidelidad (36/36) no garantizan correccion en dominios no evaluados.
- El formato `QWP1` es propietario y solo carga en Qwegn v0.41.0 o superior; no es portable a otros runtimes ni convertible a GGUF o safetensors con las herramientas descritas.
- Requiere hardware Apple Silicon con 128 GB de memoria unificada; no es desplegable en GPUs NVIDIA, AMD ni en Macs con menos memoria.
- La licencia Apache 2.0 permite uso comercial, pero el empaquetado depende del motor Qwegn, cuya licencia y condiciones no se detallan en la informacion disponible.
- El rendimiento medido corresponde a un unico hardware de referencia (M5 Max); en equipos inferiores las cifras pueden degradarse significativamente.
- La cuantizacion agresiva (2,36 bits/parametro) puede introducir perdida de precision frente al modelo original; el autor reporta 75–78/100 en Code-100, inferior a la variante HQ8 (81–83/100).
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Hugging Face del pack: https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Preview-hq4g32m5-hq8head-shvq15g64-shvq3g64
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Variante HQ8 (Track C alternativa): https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Preview-QWP-Mixed
- Motor Qwegn: https://github.com/qwegnai/qwegn
