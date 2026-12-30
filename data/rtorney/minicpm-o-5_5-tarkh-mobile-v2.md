# RTorney/MiniCPM-o-5_5-Tarkh-Mobile-v2

## Resumen

MiniCPM-o 5.5 Tarkh Mobile v2 es una cuantizacion del backbone LLM de `openbmb/MiniCPM-o-5_5` realizada por Ruben Torney (RTorney) para el runtime Tarkh v2.5+. Se trata de un MoE disperso de 34,66B parametros (256 expertos enrutados, top-8, 1 compartido, 40 capas) con 262K de contexto nativo, comprimido a un unico fichero de 9,05 GiB en formato propietario `TARKH001` (TVQ) a 2,24 bits por peso, sin poda de expertos (0%).

El objetivo es ejecutar un LLM de gran tamano en hardware de borde sin GPU: ARM64 (NEON, SDOT, i8mm), x86-64 (AVX2), Android, iOS, macOS, Linux y Raspberry Pi 5 de 16 GB. Frente al checkpoint BF16 oficial del backbone (64,56 GiB) la reduccion es de 7,13x, y de 2,18x frente al GGUF Q4_K_M oficial (19,71 GiB).

Es relevante porque demuestra inferencia de un MoE de ~35B en CPU de placa unica con decodificacion sostenida por encima de 22 tok/s hasta 128K de contexto, mediante tecnicas propias de gestion de KV (`BinKV-Q4`, `MFlashKV-Edge`) y `Prompt-Lookup` sin drafter especulativo. El repo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso hibrido: 30 capas Gated DeltaNet + 10 capas de atencion completa, 40 capas, 256 expertos enrutados (top-8) + 1 experto compartido |
| Parametros totales | 34,66B (backbone LLM); 35,945B en el checkpoint completo con vision/audio/TTS/T2W |
| Parametros activos | No disponible |
| Longitud de contexto | 262K nativo; benchmarks hasta 128K |
| Tipos de cuantizacion | TVQ en formato nativo `TARKH001` (2,24 bpw); el artefacto incluye `BinKV-Q4` para KV cache |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tarkh` (TARKH001/TVQ) + `config.json`; no incluye safetensors ni GGUF |
| Tamano del fichero de pesos | 9,05 GiB (9.718.367.040 bytes), SHA-256 `286d4a4b...eed3267` |
| Sidecar opcional | `MiniCPM-o-5_5-Tarkh-v2.steer` (113 KiB, formato `TSTEER01`, desactivado por defecto) |
| Runtime requerido | Tarkh v2.5+ |
| Repo | 9,7 GB |

## Arquitectura y entrenamiento

El modelo base `openbmb/MiniCPM-o-5_5` combina un backbone LLM MoE de 34,66B parametros con 40 capas, de las cuales 30 son Gated DeltaNet y 10 son atencion completa, mas 256 expertos enrutados con top-8 y un experto compartido. El checkpoint completo de 35,945B incluye ademas componentes de vision, audio, TTS y T2W, pero este artefacto solo cuantiza el backbone de texto. El contexto nativo es de 262K tokens y no requiere shards externos de PLE.

Sobre el entrenamiento original (tokens, composicion del dataset, RLHF/DPO) no hay informacion en la model card. El trabajo de Tarkh consiste exclusivamente en cuantizacion post-entrenamiento al formato nativo `TARKH001` (TVQ) a 2,24 bpw, con prepacking para instrucciones SIMD de ARM64 (NEON/SDOT/i8mm) y x86-64 (AVX2), y sin poda de expertos. Incluye dos innovaciones de inferencia: `Prompt-Lookup` sin drafter especulativo y gestion automatica de KV (`BinKV-Q4` + `MFlashKV-Edge`) que reporta un 100,0% de acierto de cache hasta 128K. El sidecar `.steer` aplica steering conductual sobre 14 de 40 capas con el vector `r1_joint_L28_tail x1.00`, sin modificar los pesos; segun la card reduce la probabilidad de rechazo en 10 sondas de 68,0% a 0,0%, con KL de 0,0411 (P95 = 0,1403) y Top-1 del 97,2% en evaluacion teacher-forced.

## Capacidades

- Generacion de texto autoregresiva con ventana nativa de 262K tokens.
- Razonamiento multi-paso y uso de contexto largo (evaluado hasta 128K en Raspberry Pi 5).
- Cuantizacion con calidad controlada: la card reporta KL de 0,0411 y Top-1 del 97,2% frente al backbone cuantizado de referencia en sondas teacher-forced.
- Decodificacion acelerada por `Prompt-Lookup` sin modelo drafter.
- Gestion de KV en memoria y disco mediante `BinKV-Q4` y `MFlashKV-Edge`.
- Steering conductual opcional en tiempo de ejecucion (`--steer`, `--steer-strength`).
- Multimodalidad solo a traves de STT/TTS locales o del puente `tarkhos-omni` en LAN (24 kHz Token2Wav y flujos de vision); no forma parte de este fichero.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en Raspberry Pi 5: la card reporta 28,94 tok/s de decodificacion sostenida y 22,16 a 64K con `Prompt-Lookup`, lo que permite autocompletado y edicion asistida en un dispositivo de 16 GB sin GPU.
- Edicion sobre repositorios largos en local: con 128K de contexto y 601,3 MiB de KV (con 431,8 MiB de deriva a disco), se pueden cargar varios ficheros y mantener coherencia entre ellos en una maquina de escritorio x86-64.
- Agentes off-line en movil Android o iOS: el formato esta prepacked para NEON/SDOT/i8mm y no necesita GPU, util para asistentes con datos en el dispositivo.
- Procesado de contexto muy largo en borde: 262K nativo permite resumir actas, transcripciones o logs extensos en equipos sin acelerador.
- Busqueda y Q&A sobre documentacion local: con 100% de acierto de cache `MFlashKV-Edge` hasta 128K, se reutiliza el mismo prefijo en consultas repetidas sin recomputar.
- Experimentacion con steering conductual: el sidecar de 113 KiB permite activar o desactivar en caliente un vector sobre 14 capas para probar cambios de comportamiento sin re-cuantizar.
- Inferencia CPU en servidores x86-64 con AVX2: alternativa en entornos sin GPU que necesitan un MoE de ~35B con licencia Apache-2.0.

## Benchmarks y rendimiento

Medidos end-to-end con `quanta_core` v2.5 en Raspberry Pi 5 de 16 GB a 2,40 GHz con sistema operativo de fabrica, ARM64 `DOTPROD + FP16`, `BinKV-Q4` + `MFlashKV-Edge`, sin GPU y con telemetria termica:

| Contexto | Prefill (pp) | Decode sostenido (tg) | Pico de decode | Memoria KV | Acierto MFlashKV | Spill a disco | Temperatura (inicio -> fin) |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0,5K | 47,11 tok/s | 28,94 tok/s | 35,18 tok/s | 50,6 MiB | residente | 0,0 MiB | 63,7 -> 71,9 °C |
| 16K | 43,03 tok/s | 27,33 tok/s | 32,30 tok/s | 144,4 MiB | 100,0% | 0,0 MiB | 64,2 -> 71,9 °C |
| 32K | 38,22 tok/s | 27,22 tok/s | 31,76 tok/s | 286,9 MiB | 100,0% | 0,0 MiB | 64,8 -> 71,9 °C |
| 64K | 42,33 tok/s | 22,16 tok/s | 27,05 tok/s | 571,9 MiB | 100,0% | 0,0 MiB | 64,2 -> 71,9 °C |
| 128K | 35,31 tok/s | 23,36 tok/s | 26,76 tok/s | 601,3 MiB | 100,0% | 431,8 MiB | 64,8 -> 74,1 °C |

Sin drafter especulativo, la decodificacion autoregresiva pura es de 7,14 tok/s. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni BFCL v4; la propia card indica que las evaluaciones cerradas Tier-2 se publican aparte.

| Requisito | Valor |
|---|---|
| Tamano de pesos | 9,05 GiB (9,72 GB) |
| Compresion vs BF16 | 7,13x (-86,0%) |
| Compresion vs GGUF Q4_K_M | 2,18x (-54,1%) |

## Requisitos de hardware

- VRAM/RAM para inferencia: ~9,05 GiB de pesos en CPU, mas KV de 50,6 MiB a 0,5K y 601,3 MiB a 128K (configuracion Raspberry Pi 5).
- Raspberry Pi 5 de 16 GB es el objetivo declarado; la app movil requiere Android 12 GB+ de RAM.
- x86-64 con AVX2 y ARM64 con NEON/SDOT/i8mm: no requiere GPU.
- GPU dedicadas (A100, H100, RTX 4090): la informacion proporcionada no documenta ejecucion en GPU, ya que el formato `.tarkh` esta prepacked para CPU.
- Despliegue: runtime propietario Tarkh v2.5+, en version movil Android, escritorio y Raspberry Pi 5. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 47,11 tok/s de prefill y 28,94 tok/s de decodificacion a 0,5K; 35,31 y 23,36 tok/s a 128K (Raspberry Pi 5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM-o-5_5 (BF16 oficial) | 34,66B LLM / 35,945B total | 262K | 64,56 GiB LLM (66,95 GiB total) | Apache-2.0 | safetensors BF16 |
| MiniCPM-o-5_5 GGUF Q4_K_M oficial | 34,66B LLM | 262K | 19,71 GiB (4,89 bpw) | Apache-2.0 | GGUF |
| MiniCPM-o-5_5 Tarkh Mobile v2 | 34,66B LLM (activos: no disponible) | 262K | 9,05 GiB (2,24 bpw) | Apache-2.0 | `.tarkh` (TARKH001/TVQ) |

Frente a los dos anteriores, la cuantizacion de Tarkh es 7,13x y 2,18x mas pequena respectivamente, pero requiere el runtime Tarkh v2.5+ y no soporta ecosistemas genericos como llama.cpp o vLLM. No hay comparativa publicada de benchmarks frente a esos artefactos en la informacion disponible.

## Limitaciones y advertencias

- Solo cuantiza el backbone LLM de texto, no el resto del multimodal (vision, audio, TTS, T2W); para voz o vision hace falta STT/TTS local o el puente `tarkhos-omni` en LAN.
- Formato `.tarkh` propietario: dependencia obligatoria de Tarkh v2.5+; incompatible con llama.cpp, Ollama, vLLM o TGI.
- No hay datos publicados de benchmarks estandar (MMLU, HumanEval+, GSM8K, BFCL v4) ni evaluaciones Tier-2 de ciclo cerrado frente a BF16 en la info disponible.
- Las cifras de calidad del sidecar `.steer` son teacher-forced sobre 10 sondas; la propia card advierte que no sustituyen a rollouts completos.
- El steering reduce la probabilidad de rechazo de 68,0% a 0,0% en esas sondas, lo que puede aumentar respuestas no filtradas si se activa; viene desactivado por defecto.
- El repositorio tiene 0 descargas y 0 likes, con actualizacion tras la creacion el mismo dia: cuidado en produccion, artefacto muy reciente y poco validado.
- Idiomas soportados no disponibles.
- Bajo consumo de bits (2,24 bpw) implica perdida de precision que la card no cuantifica con benchmarks estandar.
- En 128K se produce spill a disco de 431,8 MiB, con impacto en latencia segun almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/MiniCPM-o-5_5-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Runtime Tarkh: https://github.com/RubenTorney/tarkh
- Web del autor: https://rubentorney.com
