# XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3

## Resumen

XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3 es un empaquetado cuantizado en formato propietario XeWay Native del modelo Qwen4-35B-A3B de Qwen, un transformer disperso (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, pensado para ejecutarse en una unica GPU Intel Arc (familias Alchemist y Battlemage) mediante el motor de inferencia local XeWay. El paquete ha sido generado por el usuario XeWay a partir de la revision `98de0d6ff9b8407189f1f2c6d505c1c3243fdb3d` de la cuantizacion AutoRound W4A16 `intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound`, y re-cuantiza los expertos enrutados a 3 bits (AutoRound3, grupo de 128 con codigos afines de 3 bits y escala/sesgo FP16, 3,25 bits por peso).

El interes practico reside en que comprime el modelo a 40,6 GB (37,9 GiB) de repo y permite que un unico acelerador Intel Arc de 32 GB aloje todos los expertos enrutados, delegando en RAM del sistema los expertos que no caben cuando la tarjeta es mas pequena. Incluye ademas la torre de vision nativa de Qwen3-VL (entrada de imagen y video), un drafter MTP propio para decodificacion especulativa, la tabla n-gram por capa del modelo (PLE) en `ple.bin` y el tokenizador BPE de Qwen4. El contexto maximo declarado alcanza 1.048.576 tokens y la licencia es Apache 2.0.

Es relevante ahora porque la cuantizacion a 3 bits del camino MoE mantiene los tensores densos criticos en Q8_0 y deja los expertos en codigos afines, reduciendo el peso total sin tocar la ruta densa del modelo, algo que las herramientas habituales (llama.cpp, vLLM) no pueden cargar en este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (transformer con GDN, QSA y hyper-connections de 4 streams), torre de vision Qwen3-VL y drafter MTP; identificador XeWay `qwen4exp` |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); configuracion generada inicial de 131.072; planificador de ajuste propone 256K × 1 en 32 GB |
| Tipos de cuantizacion | Expertos enrutados AutoRound3 grupo-128 (3,25 bpw); proyecciones Q8_0 (8,5 bpw); router, hyper-connections y normas en BF16/F32/F16; tabla n-gram Q8_0; output head Q8_0; embedding BF16; drafter MTP Q8_0; media ~5,59 bpw con tabla n-gram y ~3,89 bpw sin ella |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | XeWay Native (`xeway-native-auto-round-v1`): `dense.bin` + `index.txt` (930 tensores densos), `experts.bin` + `native_experts.txt`, `ple.bin`, `mtp-rt/`, `vision.safetensors`, `tokenizer/`, `xeway_model.json`, `model.meta`; sin GGUF ni safetensors unicos |
| Capa de vision | Qwen3-VL nativa: 334 tensores, 27 bloques, dimension de proyeccion 2048; lineales BF16 y normas/sesgos/embeddings F32 (902.834.224 B) |
| Drafter | Bloque 40 del propio modelo: 26 tensores densos (67.713.024 B) + expertos Q8_0 (256 expertos, 855.638.016 B) |
| Tabla n-gram por capa (PLE) | 160.003.584 filas × 128, Q8_0 (`ple.bin`, 21.760.487.424 B / 20,27 GiB) |
| Exclusiones | No se ha publicado ninguna de arquitectura interna detallada (dims, cabezas, capas explicitas) mas alla de las 40 capas × 256 expertos mencionadas; parametros activos "3B" es dato del autor |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de 35B parametros totales con 3B activos por token, con 40 capas y 256 expertos enrutados por capa (8 activos mas 1 compartido por token) segun la descripcion del paquete. Ademas de la atencion convencional incorpora bloques GDN (gate/linear/dense attention) y QSA (query-side attention), junto con hyper-connections de 4 streams, todas las cuales se conservan en BF16/F32/F16 o Q8_0 segun la capa. El modelo dispone tambien de una tabla n-gram por capa que asigna un embedding en funcion del hash de los ultimos tres tokens en 8 cabezas de ~10 millones de filas cada una, sumando la fila al estado de entrada de la capa; la tabla tiene unos 20,5B parametros pero solo se leen unas pocas filas por token, por lo que el almacenamiento (20,27 GiB en `ple.bin`) puede residir en RAM del sistema (`--ple-io ram`).

No se dispone de datos publicados sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base paso por RLHF/DPO o metodos de alineacion. El paquete incluye el drafter MTP (bloque 40) que permite decodificacion especulativa con verificacion contra la salida del modelo (la salida greedy es identica con `--spec 4 --draft mtp` y con `--spec 0`, segun el autor). La torre de vision corresponde a la arquitectura Qwen3-VL y acepta imagenes y video via API (el servidor muestrea el video en frames con marca de tiempo).

## Capacidades

- Generacion de texto en modo chat con protocolo compatible OpenAI y Anthropic segun el motor XeWay.
- Entrada multimodal de imagen y video (imagen-texto-a-texto), con torre de vision Qwen3-VL y muestreo temporal de video en el servidor.
- Razonamiento multi-paso y modo conversacional con multiples chats simultaneos.
- Decodificacion especulativa con el propio drafter MTP para reducir latencia.
- Contexto largo de hasta 1.048.576 tokens (`--max-context`); planificador de ajuste con 256K × 1 en 32 GB.
- Cache KV comprimible con `--kv int8`.
- Sin datos publicados de soporte de tool calling/function calling, agentes, codigo, matematicas o idiomas concretos.

## Casos de uso

- Gestion de conversaciones documentales extensas: con hasta 1.048.576 tokens de contexto y `--kv int8`, el modelo puede ingerir manuales o expedientes largos y mantener el hilo sin truncar; la tabla n-gram y la arquitectura MoE mantienen el coste por token en 3B activos.
- Analisis de imagenes y video en local: la torre Qwen3-VL permite subir capturas, diagramas o video (muestreado en frames con timestamp) a un endpoint compatible OpenAI en la propia tarjeta Intel Arc sin salida a la nube.
- Despliegue de chat multi-sesion en una unica estacion de trabajo: XeWay expone API compatible OpenAI y Anthropic y permite replicas y split por capas, algo util para equipos con varias tarjetas Arc o una sola de 32 GB compartiendo varios chats.
- Asistencia de codigo y razonamiento offline en entornos aislados: al ser Apache 2.0 y correr sobre hardware Intel Arc, es una opcion viable para portatiles o estaciones con Battlemage o Alchemist sin GPU NVIDIA, usando el drafter MTP para bajar la latencia de generacion.
- Investigacion y evaluacion de cuantizacion a 3 bits en MoE: el repositorio publica el SHA-256 de cada archivo, la composicion exacta por tensor y la comparacion INT4/INT3/INT2, lo que sirve como referencia reproducible de calidad y tamano de cuantizacion en modelos de codigos afines.
- Analisis de capturas de pantalla o interfaces en pipelines de automatizacion local: entrada de imagen + chat con protocolo compatible con OpenAI permite integrar el modelo en un flujo de extraccion de informacion visual sobre hardware Intel Arc sin dependencia de vLLM o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta datos de ingenieria (tamanos de archivo, bits por peso, SHA-256 y layouts recomendados) y no incluye metricas como MMLU, HumanEval, GSM8K o ninguna evaluacion comparativa.

## Requisitos de hardware

- VRAM: el paquete INT3 ocupa 40,6 GB (37,9 GiB) en almacenamiento; segun el autor, una tarjeta Intel Arc de 32 GB puede alojar la ruta densa y todos los expertos enrutados de 16,61 GB en el caso del paquete INT4. En tarjetas mas pequenas los expertos que no caben permanecen en RAM del sistema.
- La tabla n-gram (20,27 GiB) se lee por defecto del archivo; con `--ple-io ram` reside en memoria del sistema, aliviando la VRAM. Solo se leen unas pocas filas por token.
- GPUs objetivo: Intel Arc Alchemist y Battlemage (unica familia soportada por XeWay). No se documenta soporte en NVIDIA, AMD ni Apple Silicon dentro de esta informacion.
- No cabe en GPUs de consumo convencionales de 8/16/24 GB sin recurrir a la ruta de expertos en RAM del sistema.
- Despliegue: exclusivamente mediante el motor XeWay (repositorio `WelcomeToTheWeb/XeWay`), con API compatible OpenAI y Anthropic. No hay soporte en vLLM, llama.cpp ni Ollama: el formato `xeway-native-auto-round-v1` no es GGUF ni safetensors estandar.
- Opciones de paralelismo: dos tarjetas en tensor parallel (`xeway set <id> layout tensor` o `xeway halves <id>`), split por capas, replicas y tarjeta auxiliar.
- Latencia y throughput: no disponible; el autor no publica cifras de tokens por segundo. La decodificacion especulativa con `--spec 4 --draft mtp` se ofrece como mecanismo para reducir latencia, con la garantia de salida greedy identica con y sin drafting.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion disponible | Motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3 | 35B | 3B | Hasta 1.048.576 | AutoRound3 + Q8_0 + BF16/F32 | XeWay (Intel Arc) | Apache 2.0 | Hugging Face (este repo) |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2 | 35B | 3B | Hasta 1.048.576 | AutoRound2 grupo-128, 2,25 bpw (36,6 GB) | XeWay (Intel Arc) | Apache 2.0 | Hugging Face (`XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2`) |
| XeWay/Model-INTx-Autoround | 35B | 3B | No disponible en este paquete; referencia INT4 44,2 GB | AutoRound4 grupo-128, 4,125 bpw | XeWay (Intel Arc) | Apache 2.0 | Hugging Face (`XeWay/Model-INTx-Autoround`) |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B | 3B | No disponible | AutoRound W4A16 | AutoRound / no especificado | Apache 2.0 | Hugging Face |

Las comparaciones con modelos de la misma categoria (otros 35B MoE como Qwen3-30B-A3B o Mixtral) no estan disponibles en la informacion proporcionada; los datos solo permiten comparar dentro de la propia familia de empaquetados XeWay e Intel.

## Limitaciones y advertencias

- La cuantizacion a 3 bits de los expertos enrutados, aunque mantiene los tensores densos en Q8_0 y BF16/F32, introduce perdida de precision frente al modelo base Qwen4-35B-A3B; el autor no publica evaluacion de degradacion.
- Formato propietario: no se puede cargar en llama.cpp, vLLM, TGI, Ollama ni otras herramientas habituales; obliga a usar XeWay y, por tanto, hardware Intel Arc.
- La tabla n-gram de 20,5B parametros consume 20,27 GiB en disco; sin `--ple-io ram` o con tarjetas pequenas, hay que prestar atencion al intercambio con RAM del sistema.
- No hay cifras de benchmarks ni de sesgos publicadas; no se conocen los idiomas soportados ni el alcance de alucinacion o calidad en tareas concretas (codigo, matematicas).
- El modelo solo declara licencia Apache 2.0 en el paquete; las obligaciones concretas de atribucion del modelo base Qwen4-35B-A3B y del checkpoint AutoRound de Intel no se detallan en la informacion disponible.
- El repositorio se ha creado y actualizado el mismo dia (28 de diciembre de 2026), con 0 descargas y 0 likes: no existe validacion de terceros ni evidencia publica de estabilidad.
- El autor afirma que la salida greedy es identica con y sin drafting, pero no se han publicado pruebas reproducibles.
- Al ser un empaquetado de terceros sobre un checkpoint Intel, cualquier regresion de calidad respecto a la revision original `98de0d6ff9b8407189f1f2c6d505c1c3243fdb3d` no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3
- Motor de inferencia XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint AutoRound de Intel: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Variante INT4: https://huggingface.co/XeWay/Model-INTx-Autoround
- Variante INT2: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2
