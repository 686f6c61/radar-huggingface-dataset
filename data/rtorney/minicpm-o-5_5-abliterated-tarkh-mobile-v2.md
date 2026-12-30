# RTorney/MiniCPM-o-5_5-Abliterated-Tarkh-Mobile-v2

## Resumen

MiniCPM-o-5_5-Abliterated-Tarkh-Mobile-v2 es una cuantizacion especializada del modelo openbmb/MiniCPM-o-5_5, desarrollada por Ruben Torney (RTorney) para su runtime Tarkh. Se trata de la parte LLM del modelo original: un backbone MoE disperso de 34,66B parametros con 40 capas, 256 expertos enrutados (top-8) y un experto compartido, con un contexto nativo de 262K tokens y una arquitectura hibrida de 30 capas Gated DeltaNet mas 10 capas de atencion completa. El checkpoint reduce el peso original de BF16 (64,56 GiB solo para el LLM) a 9,05 GiB mediante el formato propietario TARKH001 (TVQ) a 2,24 bits por peso.

La particularidad del modelo es la "abliteracion": una ortogonalizacion in-place de los tensores residuales para eliminar la proyeccion de rechazo (95,83% eliminada segun el autor) manteniendo intactos los 256 expertos sin poda. El resultado busca un modelo sin filtros de rechazo que pueda ejecutarse en dispositivos de borde sin GPU (ARM64/Android/iOS/Raspberry Pi 5), algo inusual dado el tamano del backbone.

Es relevante porque combina tres tendencias actuales: cuantizacion agresiva sub-3 bits por peso con empaquetado especifico por ISA (NEON, SDOT, i8mm, AVX2), modelos MoE de contexto muy largo y despliegue en hardware consumer sin acelerador grafico. No obstante, carece de benchmarks cerrados publicados contra el modelo BF16 oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas de atencion completa, 40 capas totales, 256 expertos enrutados (top-8) + 1 compartido |
| Parametros totales | 34,66B (LLM backbone); 35,945B incluyendo vision/audio/TTS/T2W en el checkpoint upstream completo |
| Parametros activos | No disponible (top-8 de 256 expertos + 1 compartido; el numero exacto de parametros activos no se detalla) |
| Longitud de contexto | 262K tokens nativos |
| Tipos de cuantizacion | TARKH001 / TVQ a 2,24 bits por peso (formato propietario); el modelo base dispone de GGUF Q4_K_M oficial (4,89 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tarkh` (TARKH001/TVQ) + sidecar `.steer` (TSTEER01); config.json |

## Arquitectura y entrenamiento

El backbone es un MoE disperso derivado de openbmb/MiniCPM-o-5_5 en BF16 oficial, sin poda de expertos (0% de expertos podados, los 256 expertos enrutados intactos en las 40 capas). La arquitectura alterna 30 capas Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas de atencion completa, una combinacion pensada para reducir el coste de atencion en contextos largos manteniendo calidad en recuperacion exacta. El contexto nativo es de 262K tokens y no requiere shard PLE externo.

El entrenamiento y la alineacion original corresponden al modelo openbmb/MiniCPM-o-5_5; no se han detallado en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La modificacion del autor consiste en una ortogonalizacion in-place de rechazo denominada ALM-TVQ aplicada durante la cuantizacion: se han modificado 5.676 tensores de proyeccion residual en 22 capas (fuerza 1.25), dejando 15.420 tensores bit-exactos (queries/keys de atencion, routers, norms, embeddings y capas no tocadas). El respaldo es el sidecar `.steer` (113 KiB), que alcanza una deriva de logit KL = 0.0411 (P95 = 0.1403) y Top-1 del 97,2% en teacher-forcing de un paso, reduciendo la probabilidad de rechazo en 10 sondas de 68,0% a 0,0%.

## Capacidades

- Generacion de texto autoregresiva en el backbone LLM; las capacidades de vision, audio, TTS y text-to-audio del modelo original no estan incluidas en este repositorio (serian del checkpoint completo, no de la parte LLM cuantizada).
- Razonamiento multicapa y contexto largo de hasta 262K tokens nativos, gestionado con un mecanismo propio de la arquitectura hibrida (DeltaNet + atencion completa).
- Sin filtros de rechazo: la ortogonalizacion elimina en gran medida las respuestas de negativa, orientada a casos de uso "sin censura".
- Ejecucion en CPU sin GPU en ARM64 (NEON, SDOT, i8mm), x86-64 (AVX2), Android, iOS, macOS, Linux y Raspberry Pi 5 de 16 GB, con empaquetado especifico por arquitectura.
- Soporte de KV cache cuantizada (BinKV-Q4) y MFlashKV-Edge con volcado a disco para contextos extendidos.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni integracion de agentes (el autor indica que las capacidades cerradas tipo BFCL v4 estan pendientes de evaluar).
- Proteccion anti-bucles de 3 capas integrada en el runtime Tarkh v2.5+ (no en los pesos).

## Casos de uso

- Asistente local sin filtros en Raspberry Pi 5 de 16 GB: con 9,05 GiB de pesos y cardinalidad de contexto completa, se puede ejecutar en CPU sin GPU; el autor reporta 28,94 tok/s a 0,5K de contexto y 23,36 tok/s a 128K en Tarkh, adecuado para un asistente personal offline con conversaciones largas.
- Procesamiento de documentos extensos en dispositivo: los 262K de contexto nativo permiten analizar manuales o codigo completo en un movil Android 12 GB+ RAM, evitando fragmentar el input y perder referencias cruzadas.
- Generacion de codigo asistida en IDE local: el runtime Tarkh incorpora un prompt `codeedit` y decodificacion con Prompt-Lookup; la cuantizacion a 2,24 bpw permite mantener un modelo de 34,66B cargado en un portatil sin GPU dedicada.
- Escenarios de redaccion y analisis con requisitos de "sin rechazo": por su ortogonalizacion de rechazo, encaja en tareas de contenido sensible o creativo donde los modelos alineados suelen negarse, aunque con las advertencias legales correspondientes.
- Despliegue en entornos con restricciones de memoria: el checkpoint pesa 2,18 veces menos que el GGUF Q4_K_M oficial, lo que permite cargar el modelo en dispositivos donde Q4_K_M no cabe, como telefonos de gama alta con 12 GB de RAM.
- Inferencia x86-64 a gran contexto en servidores sin GPU: con AVX2 y MFlashKV (volcado de 431,8 MiB a disco a 128K segun el autor), puede servir como backend de bajo coste para aplicaciones de chat o analisis con cargas moderadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor hace constar expresamente que el KL y Top-1 reportados son medidas de deriva en teacher-forcing de un paso y que los benchmarks cerrados (BFCL v4, HumanEval+, GSM8K) frente al BF16 oficial estan pendientes.

| Metrica | Valor | Contexto |
|---|---|---|
| Repack cosine medio | 0,997745 (min 0,994165) | Fidelidad de cuantizacion frente al checkpoint stock |
| Proyeccion de rechazo eliminada | 95,83% | Auditoria de abliteracion |
| KL teacher-forcing (1 paso) | 0,0411 (P95 0,1403) | Sidecar `.steer` frente a stock |
| Top-1 teacher-forcing | 97,2% | Sidecar `.steer` frente a stock |
| Probabilidad de rechazo (10 sondas) | 68,0% -> 0,0% | Sidecar `.steer` |
| Throughput Raspberry Pi 5 (0,5K) | pp 47,11 / tg 28,94 tok/s | quanta_core v2.5, BinKV-Q4 |
| Throughput Raspberry Pi 5 (128K) | pp 35,31 / tg 23,36 tok/s | MFlashKV hit 100%, spill 431,8 MiB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 9,05 GiB para los pesos; KV cache segun el autor de 50,6 MiB a 0,5K y 431,8 MiB de volcado a 128K con MFlashKV. El autor recomienda 12 GB+ de RAM en Android y 16 GB en Raspberry Pi 5.
- GPU recomendadas: no se especifican; el caso de uso principal es CPU. El formato esta prepacked para ARM64 (NEON/SDOT/i8mm) y x86-64 (AVX2), no para CUDA.
- Cabe en GPU consumer: no disponible (no hay kernels CUDA documentados).
- Opciones de despliegue: exclusivamente el runtime Tarkh (quanta_core v2.5+), con apps para Android, escritorio y CLI en Raspberry Pi 5. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.tarkh` es propietario.
- Latencia y throughput estimados: solo datos de Raspberry Pi 5 16 GB a 2,40 GHz con prompt `codeedit` y Prompt-Lookup activado: 47,11 tok/s de prefill y 28,94 tok/s de decode a 0,5K; 35,31 y 23,36 tok/s a 128K. En prompts abiertos sin drafter especulativo el autor mide 7,14 tok/s en decode autoregresivo puro.

## Comparativa con modelos similares

No se dispone de comparativas de rendimiento frente a modelos equivalentes; la siguiente tabla recoge solo datos de tamano y licencia de las variantes del mismo modelo conocidas por la informacion proporcionada.

| Modelo | Parametros (LLM) | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM-o-5_5 (oficial BF16) | 34,66B | 262K | BF16 (16 bpw) | Apache-2.0 | safetensors (16 shards) |
| GGUF Q4_K_M oficial | 34,66B | 262K | Q4_K_M (4,89 bpw) | Apache-2.0 | GGUF |
| MiniCPM-o-5_5-Tarkh-Mobile-v2 (stock) | 34,66B | 262K | TARKH001/TVQ (2,24 bpw) | Apache-2.0 | .tarkh |
| Este modelo (Abliterated Tarkh Mobile v2) | 34,66B | 262K | TARKH001/TVQ + ALM-TVQ (2,24 bpw) | Apache-2.0 | .tarkh + .steer |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion; la ortogonalizacion de rechazo puede alterar comportamientos de seguridad de forma no medida en tareas reales.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de calidad cerrada (HumanEval+, GSM8K, BFCL) publicados contra el BF16 oficial.
- Contexto e idiomas: el contexto nativo es de 262K, pero los idiomas soportados no estan documentados; el comportamiento multilingue no ha sido validado.
- Restricciones de licencia: licencia Apache-2.0 tanto del modelo base como de la modificacion, por lo que el uso comercial esta permitido; sin embargo, la naturaleza "uncensored" de los pesos puede incumplir politicas de terceros o requisitos regulatorios segun la jurisdiccion.
- Formato propietario: los pesos `.tarkh` solo funcionan con el runtime Tarkh; no son convertibles a GGUF ni ejecutables con vLLM, llama.cpp u Ollama segun la informacion disponible.
- Cuantizacion a 2,24 bpw: el autor no ha publicado la perdida de calidad derivada de la cuantizacion agresiva, solo la fidelidad de repack (cosine 0,997745), que no mide capacidad.
- Aviso del autor: las metricas de deriva de logit son de un solo paso y no sustituyen una evaluacion cerrada.
- No aplicar el sidecar `.steer` sobre los pesos ya abliterados: la documentacion advierte de no duplicar el efecto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el mismo dia, sin comunidad que valide resultados.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/MiniCPM-o-5_5-Abliterated-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Variante stock de Tarkh Mobile v2: https://huggingface.co/RTorney/MiniCPM-o-5_5-Tarkh-Mobile-v2
- Repositorio del runtime Tarkh: https://github.com/RubenTorney/tarkh
- Web del autor: https://rubentorney.com
