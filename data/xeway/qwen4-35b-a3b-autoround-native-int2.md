# XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2

## Resumen
XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2 es un pack de inferencia "XeWay Native" para el modelo Qwen4-35B-A3B de Qwen, cuantizado a 2 bits mediante AutoRound2 (formato affine group-128). Lo publica el usuario XeWay el 28 de diciembre de 2026 con licencia Apache 2.0 y un tamano de repositorio de 36,6 GB (34,1 GiB). El objetivo es ejecutar un modelo MoE de 35.000 millones de parametros con 3.000 millones activos por token sobre una unica tarjeta Intel Arc (Alchemist o Battlemage), usando el motor XeWay, que expone API compatible con OpenAI y Anthropic.

El pack es autocontenido: incluye pesos, tokenizador, plantilla de chat, torre de vision en formato Qwen3-VL, un drafter MTP propio y la tabla n-gram por capas del modelo. La cuantizacion a 2 bits solo se aplica a los expertos enrutados (40 capas x 256 expertos, 8 activos + 1 compartido por token); las proyecciones densas, la cabeza de salida y la tabla n-gram permanecen en Q8_0, y los tensores pequenos en BF16/F32/F16. El resultado es un peso medio de unos 5,01 bits por parametro con la tabla n-gram incluida y unos 2,97 sin ella.

El modelo soporta hasta 1.048.576 tokens de contexto configurable, lectura de imagenes y video, y decodificacion especulativa mediante el bloque MTP. Su relevancia radica en que permite, con un cuantizado extremo de los expertos, mantener el modelo completo o parte de el en VRAM de GPU de consumo/gama profesional Intel, con los expertos que no caben en RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp) con capas de atencion, GDN, QSA, shared experts, hyper-connections (4 streams) y tabla de n-gram por capas; torre de vision Qwen3-VL |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token; 8 expertos activos + 1 compartido sobre 256 por capa, 40 capas |
| Longitud de contexto | Hasta 1.048.576 tokens (config generada: 131.072; planificador: 256K x 1 en 32 GB) |
| Tipos de cuantizacion | Expertos enrutados: AutoRound2 group-128 (2 bits, 2,25 bpw); proyecciones/head/tabla n-gram: Q8_0 (8,5 bpw); embedding BF16; tensores pequenos BF16/F32/F16; MTP drafter Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | XeWay Native (`xeway-native-auto-round-v1`), no GGUF; ficheros `experts.bin`, `dense.bin`, `ple.bin`, `mtp-rt/`, `vision.safetensors`, `tokenizer/` |

## Arquitectura y entrenamiento
Qwen4-35B-A3B es un modelo Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos por token, con 40 capas y 256 expertos por capa (8 enrutados + 1 compartido por token). Ademas de la atencion habitual, la arquitectura incorpora GDN, QSA, hyper-connections de 4 streams y una tabla de n-gram por capas: Qwen4 busca un embedding por capa indexado por los ultimos tres tokens, hasheado en 8 cabezas de ~10 millones de filas cada una (160.003.584 filas x 128, en total ~20,5B parametros), cuyas filas se suman a la entrada de la capa. Es una tabla de busqueda, no un producto de matrices, y solo se leen unas pocas filas por token.

El pack deriva del checkpoint intermedio `intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound` (revision `98de0d6ff9b8407189f1f2c6d505c1c3243fdb3d`), cuantizacion AutoRound W4A16 de Qwen/Qwen4-35B-A3B. Sobre el, XeWay aplica AutoRound2 (128 codigos afines de 2 bits + escala/sesgo FP16 por cada 128 valores) a todos los expertos enrutados; el resto de tensores provienen del checkpoint con cuantizacion Q8_0 para proyecciones densas, cabeza de salida y tabla n-gram. No hay informacion disponible sobre datos de entrenamiento (tokens, composicion del dataset) ni sobre el proceso de RLHF o DPO del modelo base en la documentacion consultada.

La torre de vision es una Qwen3-VL nativa de 27 bloques, dimension de proyeccion 2048, lineales BF16 y normas/sesgos/embeddings F32 (334 tensores, 902.834.224 B). El drafter MTP corresponde al bloque 40 del propio modelo, con 26 tensores densos y 256 expertos en Q8_0; la decodificacion especulativa con `--spec 4 --draft mtp` verifica los tokens contra la salida del modelo, de modo que la salida greedy es identica con o sin drafting.

## Capacidades
- Generacion de texto y razonamiento multi-paso con un MoE de 35B (3B activos).
- Procesamiento de imagen y texto (`image-text-to-text`) y lectura de video: el servidor muestrea el video en fotogramas con marca temporal.
- Codigo y matematicas: capacidades propias de la familia Qwen4 (sin datos de benchmarks en el pack).
- Conexion a multiples chats simultaneos en el servidor XeWay.
- Decodificacion especulativa nativa con el drafter MTP del propio modelo.
- API compatible con OpenAI y Anthropic en el motor XeWay.
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling / function calling: no documentado en la model card consultada.

## Casos de uso
- Asistente multimodal en escritorio: con la torre Qwen3-VL incluida, el modelo analiza capturas, documentos escaneados y fotogramas de video localmente, sin salida de datos a la nube.
- Atencion al cliente con historial largo: la ventana configurable de hasta 1M tokens (131K por defecto) permite mantener conversaciones multi-turno extensas y contexto de cliente.
- Analisis de video: el servidor muestrea video en fotogramas con marca temporal, lo que sirve para resumenes y preguntas sobre contenido audiovisual.
- Inferencia local en Intel Arc: con ~16,6 GiB de expertos en el pack, cabe en una Arc de 32 GB, y en tarjetas menores los expertos restantes quedan en RAM del sistema; util cuando no hay GPU NVIDIA.
- Compatibilidad con clientes existentes: la API OpenAI/Anthropic de XeWay permite conectar SDKs y frameworks ya existentes (LangChain, clientes OpenAI) sin cambiar el codigo.
- Razonamiento y generacion de codigo en pipelines internos: el modelo de 3B activos por token reduce el coste por token frente a un denso de 35B, y el drafting MTP reduce la latencia en generaciones secuenciales.
- Laboratorio de cuantizacion: el pack sirve para comparar variantes INT2/INT3/INT4 del mismo modelo base en Intel Arc y evaluar el impacto de la cuantizacion a 2 bits.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta medidas de memoria (experto enrutados 16,61 GB en el pack INT4, 36,6 GB de repositorio para INT2) y la descripcion del planificador de contexto, sin cifras de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware
- VRAM: el pack ocupa 36,6 GB (34,1 GiB) en disco; el reparto entre VRAM y RAM se hace por expertos y por tabla n-gram. La tabla n-gram (`ple.bin`, 20,27 GiB) se lee del archivo por defecto y se puede mantener en RAM con `--ple-io ram`.
- GPU recomendada: una Intel Arc (Alchemist o Battlemage) de 32 GB para el pack INT4 (que tiene ~16,61 GB de expertos); para INT2 en tarjetas menores, los expertos que no caben quedan en RAM del sistema.
- No cabe en GPU de consumo NVIDIA (no es compatible con CUDA); no se documenta soporte para RTX 4090, A100 ni H100.
- Despliegue: solo con el motor XeWay (formato propietario `xeway-native-auto-round-v1`); no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Cache KV: opcional en int8 con `--kv int8`.
- Contexto: la config generada parte de 131.072 tokens; el planificador propone 256K x 1 en una tarjeta de 32 GB; maximo 1.048.576.
- Multi-GPU: tensor parallel en dos tarjetas (`xeway set <id> layout tensor` o `xeway halves <id>`), split por capas, replicas y tarjeta auxiliar implementados; la model card no publica cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor / formato |
|---|---|---|---|---|---|
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2 | 35B totales / 3B activos | hasta 1.048.576 | Expertos INT2 (2,25 bpw), resto Q8_0/BF16 | Apache 2.0 | XeWay Native (Intel Arc) |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3 | 35B totales / 3B activos | hasta 1.048.576 (misma base) | Expertos AutoRound3 (3,25 bpw) | Apache 2.0 | XeWay Native; 40,6 GB |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4 | 35B totales / 3B activos | hasta 1.048.576 (misma base) | Expertos AutoRound4 (4,125 bpw) | Apache 2.0 | XeWay Native; 44,2 GB |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B / 3B activos | no disponible | W4A16 AutoRound | no disponible | checkpoint intermedio BF16 PLE |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | BF16 | Apache 2.0 | safetensors |

## Limitaciones y advertencias
- Es un pack propietario de XeWay: no hay pesos GGUF ni shards estandar; solo se puede ejecutar con XeWay, sobre Intel Arc.
- La cuantizacion a 2 bits de los expertos introduce una perdida de calidad no documentada: no hay benchmarks que comparen INT2, INT3 e INT4.
- El pack se construye sobre un checkpoint ya cuantizado por Intel (W4A16); la redundancia de cuantizaciones puede degradar el rendimiento.
- La tabla n-gram de 20,27 GiB se lee por defecto desde disco; sin `--ple-io ram` la latencia de acceso puede verse afectada.
- Las capacidades multilingues, el soporte de tool calling y el comportamiento ante alucinaciones no estan documentados.
- Licencia Apache 2.0: permite uso comercial del pack, pero deben respetarse las condiciones del modelo base y del checkpoint intermedio del que deriva.
- El modelo se publico el 28 de diciembre de 2026 y tiene 0 descargas y 1 like: no hay validacion externa ni reportes de uso en produccion.
- El requisito de memoria del sistema (por la tabla n-gram y expertos en RAM) no esta cuantificado en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2
- Variante INT4: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4
- Variante INT3: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Checkpoint intermedio de Intel: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
