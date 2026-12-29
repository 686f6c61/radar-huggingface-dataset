# XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4

## Resumen
XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4 es un empaquetado propietario "XeWay Native" del modelo multimodal Qwen4-35B-A3B (Qwen, 35.000 millones de parametros con 3.000 millones activos por token, arquitectura MoE) cuantizado en INT4 mediante AutoRound a partir del checkpoint W4A16 de Intel (intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound). Lo publica el usuario XeWay y esta disenado especificamente para su motor de inferencia local homonimo, orientado a GPU Intel Arc (Alchemist y Battlemage), con API compatible con OpenAI y Anthropic.

El pack agrupa pesos, tokenizador, plantilla de chat, torre de vision Qwen3-VL, el drafter MTP propio del modelo y la tabla n-gram por capa en un unico contenedor de 44,2 GB (41,1 GiB). Su relevancia radica en que permite ejecutar un MoE de 35B con vision y video en una sola tarjeta Intel Arc de 32 GB (los 16,61 GB de expertos enrutados caben integros) y con contexto configurable de hasta 1.048.576 tokens.

No obstante, el modelo no utiliza formatos estandar (no hay GGUF ni safetensors completos para el lenguaje) y no puede ejecutarse con llama.cpp, vLLM u Ollama: requiere obligatoriamente el runtime XeWay. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GDN/QSA, hyper-connections de 4 flujos, router y tabla n-gram por capa (arquitectura interna `qwen4exp`); vision tower Qwen3-VL |
| Parametros totales | 35.000 millones (MoE) mas tabla n-gram de 20.500 millones (~160,0 millones de filas x 128); los ~35.000 millones corresponden al backbone segun el nombre del modelo |
| Parametros activos | 3.000 millones por token (8 expertos enrutados + 1 compartido en cada una de 40 capas x 256 expertos) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); configuracion generada inicial de 131.072 tokens; el planificador de encaje propone 256K x 1 en tarjeta de 32 GB |
| Tipos de cuantizacion | AutoRound4 group-128 (4,125 bits/peso) en expertos; Q8_0 (8,5 bpw) en proyecciones de atencion, GDN, QSA, expertos compartidos, cabeza de salida y tabla n-gram; BF16/FP32/FP16 en tensores pequenos; promedio ~6,09 bpw con tabla n-gram y ~4,69 bpw sin ella; KV cache con opcion `--kv int8` |
| Idiomas soportados | No disponible (la model card no detalla cobertura linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario XeWay Native (`xeway-native-auto-round-v1`): `xeway_model.json`, `model.meta`, `dense.bin` + `index.txt` (930 tensores densos), `experts.bin` + `native_experts.txt`, `ple.bin` (tabla n-gram, 20,27 GiB), `mtp-rt/` (drafter MTP), `vision.safetensors` (torre de vision, 334 tensores, 27 bloques, proyeccion 2048), `tokenizer/` (BPE de Qwen4). No hay GGUF ni shards safetensors del lenguaje |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts: 40 capas con 256 expertos enrutados cada una, de los que se activan 8 mas 1 compartido por token, lo que situa los parametros activos en 3.000 millones. Sobre el backbone MoE se anaden mecanismos tecnicos especificos: atencion GDN y QSA (referenciadas en la model card como "Attention, GDN, QSA"), hyper-connections con 4 flujos, y una tabla de embeddings n-gram por capa (`ple.bin`) que, a partir del hash de los tres ultimos tokens en 8 cabezas de ~10 millones de filas, suma filas a la entrada de cada capa; al ser una tabla de busqueda y no una multiplicacion matricial, solo se leen unas pocas filas por token. La torre de vision es una Qwen3-VL nativa de 27 bloques con dimension de proyeccion 2048.

La cuantizacion es una AutoRound W4A16 (post-entrenamiento) realizada por Intel sobre Qwen/Qwen4-35B-A3B, y reempaquetada por XeWay con calibracion nativa: los expertos enrutados quedan en AutoRound4 (codigos empaquetados de 64 B + escala FP16 por cada 128 valores), y el resto de matrices se guarda en Q8_0 o en la precision original. El pack incluye el propio drafter MTP del modelo (bloque 40, con 26 tensores densos y 256 expertos Q8_0) para decodificacion especulativa: la configuracion generada usa `--spec 4 --draft mtp`, y los tokens especulados se verifican contra la salida real, de modo que la salida greedy es identica con y sin drafting. No se aportan en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades
- Generacion de texto y razonamiento multietapa con hasta 1.048.576 tokens de contexto.
- Entrada multimodal de imagen y video (pipeline `image-text-to-text`); el servidor muestrea el video en fotogramas con marca temporal.
- Decodificacion especulativa nativa mediante el drafter MTP incluido (4 tokens por paso).
- Ejecucion de multiples conversaciones simultaneas segun la model card.
- Capacidad de particionado en dos tarjetas mediante tensor parallel, split por capas, replicas y tarjeta auxiliar.
- API compatible con OpenAI y Anthropic a traves del servidor XeWay.
- Cobertura linguistica y capacidades de tool calling, agentes o codigo: no disponibles en la informacion proporcionada (la model card no las menciona).

## Casos de uso
- Analisis de imagenes en local con GPU Intel: la torre Qwen3-VL incluida en `vision.safetensors` permite el envio de imagenes por API sin servidores externos, util en entornos con requisitos de privacidad o sin conexion.
- Revision de video por fotogramas: el servidor muestrea el video en fotogramas con timestamp, lo que sirve para deteccion de eventos o resumenes de grabaciones de camaras o capturas de pantalla.
- Procesamiento de documentos largos: con 256K-1M de tokens de contexto y `--kv int8` para reducir la cache KV, resulta adecuado para resumir o consultar repositorios de documentos, expedientes o registros extensos en una sola pasada.
- Despliegue local multiplataforma (OpenAI/Anthropic API compatible): permite sustituir llamadas a la nube por un endpoint local en aplicaciones ya escritas contra esos SDK, sin reescribir la capa de integracion.
- Escenarios con dos tarjetas Arc: mediante `xeway halves <id>` o `layout tensor` se puede repartir el modelo entre dos tarjetas, lo que amplia la capacidad para contexto largo o cargas concurrentes.
- Sustitucion de expertos en RAM en tarjetas <32 GB: el motor mantiene en memoria del sistema los expertos que no caben en VRAM, lo que permite ejecutar el modelo en equipos con GPUs Arc de menor capacidad a cambio de latencia.
- Procesamiento por lotes de vision + texto con contexto muy largo en infraestructura on-premise con Arc Pro, como indexado y etiquetado de archivos multimedia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni comparativas numericas de rendimiento.

## Requisitos de hardware
- VRAM: los expertos enrutados suman 16,61 GB; el pack completo ocupa 41,1 GiB en disco, de los cuales 20,27 GiB corresponden a la tabla n-gram `ple.bin`, que puede leerse desde disco o mantenerse en RAM del sistema (`--ple-io ram`), no necesariamente en VRAM.
- GPU: una sola tarjeta Intel Arc de 32 GB (Alchemist o Battlemage) aloja la ruta densa y todos los expertos; en tarjetas menores, los expertos que no caben permanecen en RAM del sistema.
- No cabe en GPU de consumo NVIDIA/AMD: el pack solo lo ejecuta XeWay, orientado a Intel Arc; no hay ruta GGUF para llama.cpp/Ollama ni soporte de vLLM/TGI.
- Opciones de despliegue: exclusivamente XeWay (servidor con API OpenAI/Anthropic), con configuraciones de dos tarjetas (`layout tensor`, `halves`, replicas, helper card).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Cuantizacion |
|---|---|---|---|---|---|
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4 (este) | 35B totales / 3B activos (+20,5B tabla n-gram) | Hasta 1.048.576 | Pack XeWay Native; solo XeWay (Intel Arc) | Apache 2.0 | AutoRound4 en expertos, Q8_0 en resto |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3 | 35B totales / 3B activos | Igual (1.048.576) | Pack XeWay Native; solo XeWay | Apache 2.0 | AutoRound3 group-128 (3,25 bpw); 40,6 GB |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2 | 35B totales / 3B activos | Igual (1.048.576) | Pack XeWay Native; solo XeWay | Apache 2.0 | AutoRound2 group-128 (2,25 bpw); 36,6 GB |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B totales / 3B activos | No disponible | Checkpoint de origen (AutoRound W4A16) | No disponible en la informacion | W4A16 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Pesos originales del modelo base | No disponible en la informacion | BF16 (origen) |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias
- Bloqueo de ecosistema: el pack no contiene pesos GGUF ni shards safetensors del lenguaje; no funciona con llama.cpp, vLLM, Ollama ni TGI, y requiere el runtime XeWay y hardware Intel Arc.
- Huella de disco elevada (44,2 GB / 41,1 GiB), de los que 20,27 GiB son la tabla n-gram `ple.bin`, que se lee parcialmente por token pero debe residir en disco o RAM.
- El KV cache con 1.048.576 tokens de contexto exige configuraciones muy especificas (el planificador propone 256K x 1 en 32 GB) y, previsiblemente, `--kv int8` en tarjetas justas.
- En tarjetas Arc de menos de 32 GB, los expertos que no caben en VRAM provocan trafico a RAM del sistema, con impacto en latencia no cuantificado en la informacion.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en modelos MoE cuantizados a 4 bits puede agravarse en dominios especificos.
- Sesgos conocidos, idiomas soportados y capacidades de tool calling/agentes: no disponibles; la model card no los documenta.
- La licencia del pack es Apache 2.0, pero las obligaciones de la licencia del modelo base Qwen4-35B-A3B y del checkpoint de Intel no se detallan en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- Repositorio recien creado (2026-12-27) y con 0 descargas y 0 likes: sin evidencia de comunidad ni validacion independiente.
- Los archivos se identifican con SHA-256 en `xeway_model.json`, pero no se pubblica informe de calidad de la cuantizacion (perdida de precision frente al BF16).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4
- Variante INT3: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3
- Variante INT2: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2
- Checkpoint de origen (Intel AutoRound W4A16): https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia XeWay: https://github.com/WelcomeToTheWeb/XeWay
