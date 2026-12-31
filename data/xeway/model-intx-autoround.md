# XeWay/Model-INTx-Autoround

## Resumen

XeWay/Model-INTx-Autoround es un pack de pesos en formato propietario XeWay Native (INT4) para Qwen4-35B-A3B, un modelo multimodal de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado originalmente por Qwen y cuantizado con AutoRound por Intel AI. El pack lo publica XeWay, el proyecto de motor de inferencia local para GPUs Intel Arc (Alchemist y Battlemage) con API compatible con OpenAI y Anthropic, y esta construido a partir de la revision `98de0d6ff9b8407189f1f2c6d505c1c3243fdb3d` de `intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound`.

El interes practico del pack es que concentra en 44,2 GB (41,1 GiB) todos los componentes necesarios para ejecutar el modelo en una sola tarjeta Intel Arc de 32 GB: pesos del modelo de lenguaje, torre de vision Qwen3-VL, tokenizer, plantilla de chat, drafter MTP propio y tabla de n-gramas por capa. Los expertos enrutados de las 40 capas (256 expertos por capa, 8 activos mas 1 compartido por token) suman 16,61 GB y caben integros en una tarjeta de 32 GB; en tarjetas menores, los expertos que no caben permanecen en RAM del sistema. Soporta entrada de imagen y video y contexto configurable de hasta 1.048.576 tokens.

Su relevancia reside en que permite inferencia local multimodal de un modelo de 35B con activacion esparcida en hardware consumer de Intel, sin depender de CUDA, y con decodificacion especulativa mediante el drafter MTP del propio modelo. No existe version GGUF ni compatible con llama.cpp o vLLM: el pack solo se ejecuta con XeWay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (arquitectura XeWay `qwen4exp`), con atencion, GDN, QSA, hyper-connections de 4 flujos, tabla PLE de n-gramas por capa y torre de vision Qwen3-VL |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido por token, 40 capas x 256 expertos) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); la configuracion generada parte de 131.072; el planificador de ajuste ofrece 256K x 1 en tarjeta de 32 GB |
| Tipos de cuantizacion | Expertos enrutados AutoRound4 group-128 (64 B codificados + escala FP16 por 128 valores, 4,125 bpw); proyecciones y cabeza de salida Q8_0 (8,5 bpw); router, hyper-connections y normas en BF16/F32/F16; tabla n-grama en Q8_0; embedding BF16; media ponderada de ~6,09 bpw con tabla n-grama y ~4,69 bpw sin ella |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | XeWay Native pack `xeway-native-auto-round-v1` (no GGUF): `dense.bin` + `index.txt` (930 tensores densos), `experts.bin` + `native_experts.txt`, `ple.bin`, `mtp-rt/`, `vision.safetensors`, `tokenizer/`, `model.meta`, `xeway_model.json` |

## Arquitectura y entrenamiento

El pack deriva de Qwen/Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y 3B activos por token. Cada una de las 40 capas contiene 256 expertos enrutados, de los cuales se activan 8 por token, mas un experto compartido. Ademas de las proyecciones de atencion habituales, el modelo incorpora proyecciones GDN y QSA, hyper-connections de 4 flujos y una tabla PLE (per-layer embedding) de n-gramas: Qwen4 consulta un embedding por capa indexado por los ultimos tres tokens, troceados en 8 cabezas de unos 10 millones de filas cada una, y suma la fila recuperada a la entrada de la capa. La tabla tiene 160.003.584 filas x 128 y 20,5B parametros, es una consulta de tabla y no una multiplicacion de matrices, y solo se leen unas pocas filas por token, por lo que no necesita residir en VRAM (`--ple-io ram` la mantiene en RAM del sistema). La torre de vision es una torre nativa en formato Qwen3-VL, con 27 bloques y dimension de proyeccion 2048 (334 tensores).

La cuantizacion la realiza AutoRound, la tecnica de redondeo de Intel AI sobre el checkpoint `intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound`: los expertos enrutados se almacenan en AutoRound4 group-128 (4,125 bpw), mientras que las 251 filas de proyeccion de atencion, GDN, QSA y del experto compartido se guardan en Q8_0 y los tensores pequenos en BF16/F32/F16. Los expertos del drafter MTP permanecen en Q8_0 en `mtp-rt/`. No se informa en la model card de numero de tokens de entrenamiento, composicion del dataset ni de si hubo RLHF o DPO. Como innovacion de ejecucion, el pack incluye el bloque 40 del propio modelo como drafter MTP (26 tensores densos mas 256 expertos Q8_0) para decodificacion especulativa con `--spec 4 --draft mtp`, cuya salida se verifica contra el modelo, de modo que la generacion greedy no cambia con o sin drafting.

## Capacidades

- Generacion de texto y razonamiento con un modelo de 35B de parametros totales y 3B activos por token.
- Entrada multimodal de imagen y video (pipeline image-text-to-text); el servidor muestrea el video en fotogramas con marca de tiempo.
- Contexto muy extendido, hasta 1.048.576 tokens, con opcion de cache KV en int8 (`--kv int8`).
- Decodificacion especulativa con drafter MTP propio integrado en el pack.
- Ejecucion de multiples conversaciones simultaneas.
- API compatible con OpenAI y Anthropic a traves del servidor XeWay.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (la compatibilidad de API con OpenAI y Anthropic permitiria esquemas de herramientas, pero la model card no lo detalla).
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no informados).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con historial extenso: la ventana de hasta 1.048.576 tokens permite mantener conversaciones multi-turno con documentos o transcripciones largas adjuntas, y multiples chats concurrentes cubren varios usuarios a la vez.
- Analisis de imagen en local: la torre de vision Qwen3-VL permite clasificar, describir o extraer informacion de imagenes sin enviar datos a la nube, relevante en entornos con requisitos de privacidad.
- Revision de video con marcas de tiempo: el servidor muestrea el video en fotogramas con timestamp y el modelo responde preguntas sobre eventos concretos, util para vigilancia, control de calidad o catalogacion de material audiovisual.
- Asistente de programacion en estacion de trabajo con GPU Intel Arc: el modelo de 35B con 3B activos y decodificacion especulativa MTP ofrece generacion de codigo local sobre una unica tarjeta de 32 GB, con API compatible con OpenAI para integrarse en IDE o scripts existentes.
- Despliegue en flotas de equipos con Intel Arc: al no requerir CUDA, el pack permite estandarizar un asistente multimodal en PCs o servidores con Alchemist o Battlemage, usando layouts de division por capas, tensor parallel a dos tarjetas o replicas cuando haga falta.
- Procesamiento de documentos largo con preguntas y respuestas: el contexto de 256K-1M tokens admite ingerir informes, contratos o expedientes completos y hacer preguntas sobre ellos, con la cache KV reducida mediante `--kv int8`.
- Prototipado de agentes y evaluacion de modelos en investigacion: al ser Apache 2.0 y ejecutarse en local, sirve como banco de pruebas de prompts, plantillas de chat y esquemas de herramientas sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tarjeta objetivo: una Intel Arc (Alchemist o Battlemage) de 32 GB. En ese caso caben la ruta densa y los 16,61 GB de expertos del pack INT4; en tarjetas menores, los expertos que no caben se quedan en RAM del sistema.
- VRAM por cuantizacion: el pack INT4 ocupa 44,2 GB (41,1 GiB) en disco, de los cuales 16,61 GB son expertos y 20,27 GiB la tabla PLE, que por defecto se lee del archivo y puede residir en RAM del sistema (`--ple-io ram`). Existen variantes INT3 (40,6 GB / 37,9 GiB) e INT2 (36,6 GB / 34,1 GiB) del mismo modelo en otros repositorios de XeWay.
- Planificador de ajuste: la model card indica que, para este pack, ofrece 256K x 1 en tarjeta de 32 GB; la configuracion generada parte de 131.072 tokens y admite hasta 1.048.576 con `--max-context`.
- Multi-GPU: implementados tensor parallel a dos tarjetas (`xeway set <id> layout tensor` o `xeway halves <id>`), division por capas, replicas y tarjeta auxiliar.
- Despliegue: exclusivamente con el motor XeWay (`library_name: xeway`); no hay pesos GGUF ni metadatos para llama.cpp o vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa (`--spec 4 --draft mtp`) esta activada por defecto en la configuracion generada y puede desactivarse con `--spec 0`.
- Integridad de los archivos: `xeway_model.json` incluye tamano y SHA-256 de cada archivo del pack (`xeway_model.json`: `a7e18ef5...`; `experts.bin`: `3b77b1b0...`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XeWay/Model-INTx-Autoround (este pack) | 35B totales, 3B activos | Hasta 1.048.576 | XeWay Native INT4, solo XeWay en Intel Arc | Apache 2.0 | Hugging Face, repo de 44,2 GB |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3 | 35B totales, 3B activos | Hasta 1.048.576 | XeWay Native INT3 (3,25 bpw expertos), 40,6 GB | Apache 2.0 | Hugging Face |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2 | 35B totales, 3B activos | Hasta 1.048.576 | XeWay Native INT2 (2,25 bpw expertos), 36,6 GB | Apache 2.0 | Hugging Face |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B totales, 3B activos | No disponible | Checkpoint origen AutoRound W4A16 del pack | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | No disponible | Modelo base original | No disponible | Hugging Face |

## Limitaciones y advertencias

- Dependencia total de XeWay: el formato `xeway-native-auto-round-v1` no es GGUF ni safetensors estandar y no se puede cargar en llama.cpp, vLLM, TGI ni Ollama; solo esta soportado por XeWay en GPUs Intel Arc.
- Datos de entrenamiento no publicados: la model card del pack no informa de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni de los datos del modelo base, por lo que no se puede evaluar sesgo por origen de datos.
- Idiomas no declarados: la ficha no lista idiomas soportados; el rendimiento fuera de ingles y chino no esta documentado en la informacion disponible.
- Sin benchmarks publicados: no hay resultados de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales para este pack en la informacion disponible; el impacto real de la cuantizacion INT4 en el rendimiento no esta medido en la model card.
- Efecto de la cuantizacion: los expertos enrutados se cuantizan a 4,125 bpw con AutoRound, una cuantizacion de redondeo extremo a extremo; no se aportan metricas de perdida de calidad frente al checkpoint W4A16 de Intel ni frente al modelo base.
- Alucinacion: como en cualquier modelo de lenguaje, existe riesgo de alucinacion, especialmente en tareas multimodales (imagen y video) y con contextos muy largos; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Restricciones de licencia: la ficha declara Apache 2.0, lo que permite uso comercial, pero la model card no incluye el texto de licencia ni condiciones adicionales; conviene verificar la licencia del modelo base Qwen4-35B-A3B y del checkpoint de Intel antes de uso en produccion.
- Dependencia del checkpoint intermedio: el pack se construyo sobre la revision `98de0d6ff9b8407189f1f2c6d505c1c3243fdb3d` de Intel AI; la licencia y condiciones de ese checkpoint no figuran en la informacion disponible.
- Repositorio recien publicado (creado el 2026-12-27, con 0 descargas y 1 like) y descripcion truncada en algunos puntos de la model card, por lo que falta documentacion sobre requisitos de memoria exactos por tarjeta y sobre el soporte de APIs de herramientas.
- El rendimiento depende del planificador de ajuste de XeWay; los parametros `--max-context`, `--kv int8`, `--spec` y `--ple-io` deben configurarse segun la VRAM disponible, y un contexto de 1M tokens exige mucho mas que una tarjeta de 32 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XeWay/Model-INTx-Autoround
- Variante INT3 del mismo pack: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3
- Variante INT2 del mismo pack: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2
- Checkpoint origen AutoRound de Intel AI: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor XeWay (repositorio GitHub): https://github.com/WelcomeToTheWeb/XeWay
