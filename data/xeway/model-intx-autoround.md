# XeWay/Model-INTx-Autoround

## Resumen

XeWay/Model-INTx-Autoround es un paquete de pesos cuantizados en formato XeWay Native (variante `xeway-native-auto-round-v1`, arquitectura `qwen4exp`) del modelo Qwen/Qwen4-35B-A3B, un modelo multimodal de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario XeWay como parte del motor de inferencia local XeWay, orientado a GPU Intel Arc (Alchemist y Battlemage) con API compatible con OpenAI y Anthropic.

El paquete deriva de la cuantizacion AutoRound W4A16 de Intel (`intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound`, revision `98de0d6ff9b8407189f1f2c6d505c1c3243fdb3d`) y almacena los expertos enrutados en AutoRound4 con grupo 128 (4,125 bits por peso), mientras que las proyecciones densas, la cabeza de salida y la tabla n-grama por capas se guardan en Q8_0. El repositorio ocupa 44,2 GB (41,1 GiB) e incluye pesos, tokenizador, plantilla de chat, torre de vision Qwen3-VL, el drafter MTP propio del modelo y la tabla n-grama `ple.bin`.

Su relevancia es practica: permite ejecutar un modelo MoE multimodal de 35B (con 3B activos) en una sola tarjeta Intel Arc de 32 GB, con los expertos que no caben en VRAM alojados en RAM del sistema, soporte de contexto de hasta 1.048.576 tokens y decodificacion especulativa mediante el drafter MTP. El repositorio es de reciente creacion (27 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`) con atencion/GDN/QSA, hyper-connections de 4 flujos, tabla n-grama por capas (PLE) y torre de vision Qwen3-VL |
| Parametros totales | No disponible de forma explicita; el modelo base se denomina Qwen4-35B-A3B (35B). La tabla n-grama anade 20,5B parametros adicionales |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido, sobre 256 expertos por capa y 40 capas) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); la configuracion generada parte de 131.072; el planificador ofrece 256K × 1 en una tarjeta de 32 GB |
| Tipos de cuantizacion | Expertos: AutoRound4 group-128 (4,125 bpw). Proyecciones densas, cabeza de salida y tabla n-grama: Q8_0. Router, hyper-connections y normas: BF16/F32/F16. Embeddings: BF16. Media: ~6,09 bpw con tabla n-grama, ~4,69 bpw sin ella |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | XeWay Native pack (`xeway-native-auto-round-v1`): `xeway_model.json`, `model.meta`, `dense.bin`, `experts.bin`, `ple.bin`, `mtp-rt/`, `vision.safetensors`, `tokenizer/`. No es GGUF ni safetensors distribuido como checkpoint unico; requiere XeWay, no llama.cpp ni vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, de los que se activan 8 mas uno compartido en cada token. Ademas de la atencion convencional incorpora modulos GDN y QSA, hyper-connections de 4 flujos y una tabla n-grama por capas (PLE): Qwen4 busca una embedding por capa a partir del hash de los ultimos tres tokens en 8 cabezas de unos 10 millones de filas cada una, y suma las filas a la entrada de la capa. Esa tabla tiene 160.003.584 filas × 128, suma unos 20,5B de parametros y se almacena en `ple.bin` (20,27 GiB en Q8_0) porque solo se leen unas pocas filas por token y no necesita residir en VRAM.

El paquete incluye el bloque 40 del propio modelo como drafter MTP (`mtp-rt/`, 26 tensores densos y 256 expertos en Q8_0), usado para decodificacion especulativa con `--spec 4`; los tokens redactados se verifican contra la salida del modelo, de modo que la salida greedy es identica con o sin drafting. La torre de vision (`vision.safetensors`) sigue el formato Qwen3-VL: 334 tensores, 27 bloques, dimension de proyeccion 2048, con lineales en BF16 y normas/sesgos/embeddings en F32. El proceso de cuantizacion es AutoRound de Intel en configuracion W4A16 con grupo 128 sobre los expertos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de varios pasos con 3B parametros activos por token.
- Entrada multimodal de imagen y video a traves de la API; el servidor muestrea el video en fotogramas con marca temporal.
- Conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens, 131.072 por defecto).
- Decodificacion especulativa con el drafter MTP propio del modelo (`--spec 4 --draft mtp`), verificada para no alterar la salida greedy.
- Ejecucion de multiples chats simultaneos segun la model card.
- API compatible con OpenAI y Anthropic a traves del servidor XeWay.
- Planificacion de memoria y distribucion en varias tarjetas (tensor parallel con `xeway set <id> layout tensor` o `xeway halves <id>`, layer split, replicas y tarjeta auxiliar).
- KV cache en int8 (`--kv int8`).
- Carga de la tabla n-grama desde fichero o en RAM del sistema (`--ple-io ram`).
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes y texto largo: paginas escaneadas, planos o capturas combinadas con miles de tokens de contexto, aprovechando la torre Qwen3-VL y la ventana configurable de 131.072 tokens.
- Revision de video con marcas temporales: el servidor extrae fotogramas con timestamp y el modelo responde preguntas sobre secuencias completas en una sola tarjeta Arc de 32 GB.
- Despliegue local en estaciones de trabajo con GPU Intel Arc: un unico paquete XeWay Native contiene pesos, tokenizador y plantilla de chat, sin necesidad de convertir a GGUF.
- Servicio de chat con API compatible OpenAI/Anthropic: permite sustituir un endpoint en la nube por uno local manteniendo el contrato de la API, con KV cache en int8 para reducir huella.
- Inferencia de bajo coste con expertos en RAM: en tarjetas de menos de 32 GB se mantienen en VRAM la ruta densa y parte de los expertos (16,61 GB en 32 GB) y el resto en RAM del sistema.
- Escalado a dos tarjetas Arc: con tensor parallel o layer split se reparte el paquete de 44,2 GB para reducir presion de memoria y el trafico a RAM.
- Prototipado de agentes con contexto largo y razonamiento multi-paso: la decodificacion especulativa con MTP acelera la generacion manteniendo la salida greedy verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 44,2 GB (41,1 GiB) en disco. Los expertos suman 16,61 GB y caben integros en una tarjeta Intel Arc de 32 GB junto con la ruta densa. La tabla n-grama `ple.bin` (20,27 GiB) se lee por defecto desde fichero y no necesita residir en VRAM.
- GPU recomendadas: tarjeta Intel Arc de 32 GB (linea Battlemage/Pro) para alojar todos los expertos; tarjetas Arc de menor VRAM funcionan con los expertos restantes en RAM del sistema. Se contempla tensor parallel en dos tarjetas Arc, layer split, replicas y tarjeta auxiliar.
- No se indica compatibilidad con GPU de NVIDIA (A100, H100, RTX 4090) ni AMD; el motor XeWay esta orientado a Intel Arc Alchemist y Battlemage.
- Opciones de despliegue: exclusivamente XeWay (libreria `xeway`, formato `xeway-native-auto-round-v1`). La model card indica explicitamente que no se use llama.cpp ni vLLM.
- Variantes de menor huella en el mismo formato: INT3 (40,6 GB / 37,9 GiB, AutoRound3 3,25 bpw) e INT2 (36,6 GB / 34,1 GiB, AutoRound2 2,25 bpw).
- Planificacion de contexto: el planificador integrado propone 256K × 1 en una tarjeta de 32 GB para este paquete.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Se mencionan mediciones de distintos layouts en la model card, pero no se detallan valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| XeWay/Model-INTx-Autoround | 35B totales, 3B activos (modelo base) | Hasta 1.048.576 | AutoRound4 group-128 en expertos, Q8_0 en proyecciones; pack XeWay Native, 44,2 GB | Apache-2.0 | Requiere XeWay; pensado para Intel Arc |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3 | 35B totales, 3B activos (modelo base) | Hasta 1.048.576 | AutoRound3 group-128, 3,25 bpw; 40,6 GB | No disponible en la informacion | Misma familia, menor huella y menor precision en expertos |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2 | 35B totales, 3B activos (modelo base) | Hasta 1.048.576 | AutoRound2 group-128, 2,25 bpw; 36,6 GB | No disponible en la informacion | Misma familia, menor huella y menor precision |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B totales, 3B activos (modelo base) | No disponible | W4A16 con AutoRound | No disponible en la informacion | Checkpoint fuente de la cuantizacion |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | No disponible | Pesos originales del modelo base | No disponible en la informacion | Modelo base sin cuantizar |

## Limitaciones y advertencias

- El formato es propietario de XeWay (`xeway-native-auto-round-v1`) y no es compatible con GGUF, llama.cpp ni vLLM; la model card indica explicitamente que se ejecute con XeWay.
- El repositorio no tiene descargas ni likes en la fecha de consulta y se creo el 27 de diciembre de 2026: no hay evidencia publica de validacion independiente.
- La comparativa de precision frente al checkpoint original de Intel o al modelo base Qwen4-35B-A3B no se ha publicado en la informacion disponible.
- Riesgo de alucinacion: no se documenta calibracion, evaluacion de fidelidad ni filtros de seguridad; los modelos cuantizados a 4 o 3 bits pueden degradar tareas de razonamiento y matematicas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede asumir un rendimiento uniforme fuera del ingles o el chino.
- Restricciones de licencia: Apache-2.0 en el paquete conforme a la model card, pero la licencia y los terminos del modelo base Qwen4-35B-A3B no se detallan en la informacion proporcionada; conviene verificarlos antes de uso comercial.
- La longitud efectiva de contexto a 1.048.576 tokens depende de memoria disponible para la KV cache; se recomienda `--kv int8` para reducirla.
- La tabla n-grama de 20,27 GiB se lee por defecto desde disco: la latencia de E/S puede afectar el rendimiento si no se usa `--ple-io ram`.
- En tarjetas Intel Arc con menos de 32 GB, los expertos que no caben en VRAM pasan a RAM del sistema, lo que penaliza la latencia.
- La decodificacion especulativa con MTP no cambia la salida greedy, pero su aceleracion real depende de cada layout y GPU, sin cifras publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XeWay/Model-INTx-Autoround
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Checkpoint AutoRound de Intel: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante INT3: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3
- Variante INT2: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2
