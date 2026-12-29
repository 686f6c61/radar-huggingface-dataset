# TernaryNet/T-Inkling2-Mini-GGUF

## Resumen

T-Inkling2-Mini-GGUF es una cuantizacion ternaria y de cinco niveles del modelo Inkling-2-Mini de Thinking Machines Lab, distribuida en formato GGUF para su uso con llama.cpp. El modelo base es un transformer de tipo MoE (mixture of experts) con aproximadamente 26.072 millones de parametros totales, disenado para generacion de texto conversacional, razonamiento, vision y uso de herramientas. Esta variante reduce el checkpoint original NVFP4 (unos 20 GB) a 7,78 GB mediante codificacion ternaria y de cinco niveles de los expertos enrutados, con escalas fp16 cada 128 pesos.

La relevancia de esta build radica en que hace viable ejecutar un modelo de mas de 26B parametros con contexto de hasta 1.048.576 tokens en hardware relativamente modesto, manteniendo atencion, embeddings y cabezal de salida en Q5_0. No obstante, requiere un fork especifico de llama.cpp (TernaryNet) con kernels fusionados y tipos de tensor T3_1 y P5_1 que el llama.cpp estandar no soporta. El proyecto se publico en diciembre de 2026 y ha recibido 10.842 descargas hasta la fecha de actualizacion.

La model card documenta con detalle las opciones de despliegue (servidor compatible con API OpenAI, thinking effort configurable, LoopCD, draft head DSpark para decodificacion especulativa y proyector multimodal bf16), lo que la convierte en una ficha operativa mas que en una simple publicacion de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Inkling-2-Mini (transformer con bucle/loop y enrutador) |
| Parametros totales | 26.072.434.176 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (modelo); 98.304 en el ejemplo de arranque |
| Tipos de cuantizacion | Expertos enrutados: T3_1 (ternario, 1,75 bpw) y P5_1 (cinco niveles, 2,50 bpw); atencion, cabeza de salida y embeddings en Q5_0 (5,5 bpw); normas, enrutador, loop y pesos de posicion relativa sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero T-Inkling2-Mini.gguf, 7,78 GB; proyector de vision mmproj BF16, 0,64 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con un bloque de enrutador que selecciona expertos por token. La model card de esta build describe explicitamente pesos de bucle (loop) y de posicion relativa, lo que apunta a un esquema transformer con reutilizacion de bloques (loop) y atencion con posiciones relativas. La cuantizacion se aplica de forma selectiva: aproximadamente la mitad de los expertos enrutados usan codigos ternarios {-1, 0, 1} con una escala fp16 por cada 128 pesos (tipo T3_1, 1,75 bits por peso), y la otra mitad usa codigos de cinco niveles {-2, ..., 2} con la misma rejilla de escalas (tipo P5_1, 2,50 bits por peso). Atencion, cabezal de salida y embeddings se cuantizan en Q5_0 (5,5 bpw), y el resto de tensores (normas, enrutador, loop y posicion relativa) se conservan como en el original.

El checkpoint de partida es un NVFP4 de unos 20 GB. No hay datos en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. Como innovaciones tecnicas del ecosistema de despliegue destacan: el fork de llama.cpp con kernels fusionados para los formatos ternarios; el modo LoopCD, que contrasta la pasada final del bucle con la primera para reducir el razonamiento un 10-25 % a costa de un 9-14 % mas de latencia y un 12,5 % mas de cache; y el draft head DSpark, un cabeza de borrador cuantizada en Q8_0 (452,9 MB) para decodificacion especulativa, donde el modelo principal verifica las propuestas.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla integrada que no requiere flag adicional en el servidor del fork.
- Razonamiento multi-paso con "thinking effort" configurable mediante el campo `reasoning_effort`: `none`, `minimal`, `low`, `medium`, `high` (por defecto), `xhigh` y `max`. El nivel `none` acorta el razonamiento pero no lo elimina. Las etiquetas think aparecen en el flujo de salida segun el template.
- Llamada a herramientas (tool calling) con respuestas estilo OpenAI, incluidas llamadas en streaming y `tool_choice` "auto" (corregido en la release inkling-v1.2).
- Vision: acepta partes `image_url` en las peticiones usando el proyector unico `mmproj-T-Inkling2-Mini-BF16.gguf`, tensor a tensor identico al de ggml-org.
- Contexto largo de hasta 1.048.576 tokens, con cache dimensionada segun el valor de `-c` que se pase al servidor.
- Uso como agente y cadenas de varias llamadas, con soporte para streaming de tool calls en la release inkling-v1.3.
- Decodificacion especulativa opcional mediante el draft head DSpark (`inkling2mini_dspark_q8_0.gguf`).
- Reduccion del razonamiento (opcional) mediante LoopCD.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto efectivo muy amplio (hasta 1M tokens) y option de razonamiento ajustable (`reasoning_effort`), lo que permite atender hilos largos e historicos extensos sin perder informacion.
- Asistentes de codigo integrados en IDE o CLI: soporta tool calling y streaming de llamadas en la release inkling-v1.3, lo que permite leer ficheros, ejecutar pruebas y editar codigo desde un agente local.
- Analisis de documentos extensos con imagenes (contratos, informes, capturas): combinando el proyector de vision bf16 con una ventana de contexto de 1M tokens se pueden procesar manuales o reportes completos y responder preguntas sobre su contenido.
- Investigacion con razonamiento profundo en local: los niveles `high`, `xhigh` y `max` permiten obtener cadenas de razonamiento extendidas para problemas matematicos o logicos, con la posibilidad de activar LoopCD para acortar el pensamiento en un 10-25 %.
- Despliegue on-premise de un servidor compatible con OpenAI: `llama-server` del fork expone `/v1/chat/completions` en el puerto 9931 (configurable con `--port`), con soporte de tool calls y vision, lo que facilita sustituir APIs cloud por una instancia propia.
- Agentes de automatizacion con llamadas a herramientas encadenadas: el modelo puede decidir que herramienta llamar en cada turno (`tool_choice` auto) y continuar la sesion; conviene ofrecer el mismo conjunto de herramientas en todos los turnos si se ejecuta en releases anteriores a inkling-v1.2.
- Generacion de salidas extensas desde un texto de entrada: la model card advierte que las respuestas en tareas de razonamiento dificil son largas y recomienda reservar al menos 64k tokens de salida.
- Experimentacion con cuantizaciones ternarias: el repo sirve como banco de pruebas para evaluar kernels ternarios en llama.cpp (fork de TernaryNet) frente a cuantizaciones convencionales sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K u otros. Si se documenta el muestreo recomendado para reproducir la evaluacion del autor (temperature 1.0, top-p 1.0, top-k desactivado, min-p 0) y una referencia de velocidad que no se detalla en el texto proporcionado (la card remite a `docs/inkling2.md` del fork).

## Requisitos de hardware

- Huella de pesos: 7,78 GB en GGUF mas, opcionalmente, 0,64 GB del proyector de vision bf16 y 0,45 GB del draft head DSpark Q8_0.
- Cache de contexto: la model card indica que una ranura de 262.144 tokens consume 23,2 GB en una RTX PRO 6000, incluyendo los pesos. En consecuencia, contextos de 1M tokens exigen tarjetas de gama alta con 40 GB o mas (RTX PRO 6000, A100 80GB o similar).
- Consumer GPU: con los 7,78 GB de pesos en cuantizacion T3_1/P5_1 y `-fa on`, el modelo cabe en tarjetas consumer de 12 GB o mas si se limita el contexto (por ejemplo, con `-c 98304` como en el Quickstart). El detalle exacto de ajuste por GPU no esta en la informacion disponible.
- Despliegue: unicamente llama.cpp del fork de TernaryNet (rama `inkling`, release inkling-v1.3-6e98033; solo codigo fuente, sin binarios precompilados). El llama.cpp estandar no puede cargar el fichero por los tipos T3_1 y P5_1. El servidor expone API OpenAI en el puerto 9931 por defecto.
- Compilacion recomendada: `-DGGML_CUDA=ON` en Linux; `-DGGML_METAL=ON` en Mac.
- Lenguajes de despliegue adicionales: `llama-mtmd-cli` con `--mmproj` y `--jinja` para vision.
- Latencia y throughput: la informacion disponible solo cuantifica el impacto relativo de LoopCD (9-14 % de decodificacion mas lenta con temperatura adaptativa al 0,5) y no incluye cifras absolutas de tokens por segundo. No disponible.
- Multiples ranuras: la cache se dimensiona como el total de `-c` dividido por `-np`; el Quickstart recomienda `-np 1` para un unico usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Inkling2-Mini-GGUF | 26.072 M totales | 1.048.576 tokens | T3_1, P5_1, Q5_0 | Apache 2.0 | Hugging Face; requiere fork de llama.cpp |
| Inkling-2-Mini (Thinking Machines) | 26.072 M totales (mismo modelo base) | 1.048.576 tokens | NVFP4 (checkpoint original, ~20 GB) | Apache 2.0 (segun esta build; no confirmado en la info) | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Proyector mmproj-Inkling-2-Mini-BF16 de ggml-org | No aplica (proyector vision) | No aplica | BF16, 0,64 GB | No disponible | Hugging Face; identico al publicado por TernaryNet |

No se han proporcionado datos de modelos alternativos de otros autores con parametros, contexto y rendimiento comparables, por lo que no se puede establecer una comparativa cuantitativa con terceros (MLU, HumanEval, GSM8K, etc.).

## Limitaciones y advertencias

- Dependencia exclusiva del fork: el GGUF no carga en llama.cpp estandar. Es obligatorio usar la rama `inkling` (release recomendada inkling-v1.3-6e98033) y compilar desde fuente.
- Si no se pasa `-c`, el servidor usa un tamano de cache no determinado; la card insiste en pasar siempre `-c` porque el contexto original es de 1M tokens y la cache se dimensiona segun ese valor.
- En releases anteriores a inkling-v1.2, un `tool_choice` "auto" con herramientas podia terminar en HTTP 500; en versiones anteriores a inkling-v1.3 las llamadas a herramientas en streaming podian perderse.
- En inkling-v1-036fa84, la decodificacion con `-bs` y varias ranuras podia reutilizar un muestreo aleatorio obsoleto y provocar repeticiones; actualizar a v1.1 o desactivar `LLAMA_SCHED_SLOTS=0`.
- LoopCD introduce 9-14 % de latencia extra y 12,5 % mas de cache, a cambio de un 10-25 % de ahorro en razonamiento. Es una opcion, no un valor por defecto.
- Riesgo de respuestas excesivamente largas en tareas de razonamiento dificil: se recomienda reservar al menos 64k tokens de salida.
- El nivel `none` de `reasoning_effort` no elimina el razonamiento, solo lo acorta.
- Muestreo: el Quickstart usa parameteros distintos a los del servidor (temperature 1.0, top-p 1.0, top-k off, min-p 0). Reproducir los benchmarks exige esos valores.
- Los idiomas soportados no estan documentados; no se garantiza un rendimiento multilingue verificado.
- Sesgos conocidos y riesgo de alucinacion: no disponible (no se documentan en la informacion proporcionada).
- Licencia: Apache 2.0 en esta build; para usos comerciales conviene verificar que la licencia del modelo base thinkingmachines/Inkling-2-Mini es compatible (no figura en la informacion disponible).
- Requiere compilacion desde fuente, sin binarios precompilados, lo que incrementa la friccion de despliegue.
- Vision es experimental y se anadio el 24 de diciembre de 2026; requiere proyector bf16 adicional.
- La cuantizacion ternaria y de cinco niveles puede degradar calidad frente al original NVFP4; no se incluyen mediciones de perplexity ni evaluaciones comparativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de llama.cpp (rama `inkling`): https://github.com/TernaryNet/llama.cpp
- Release inkling-v1.3-6e98033: https://github.com/TernaryNet/llama.cpp/releases/tag/inkling-v1.3-6e98033
- Documentacion del fork para Inkling 2: https://github.com/TernaryNet/llama.cpp/blob/inkling/docs/inkling2.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Fichero de compatibilidad de hashes: `MANIFEST.sha256` en el repo del modelo
- Proyector de vision mmproj BF16: `mmproj-T-Inkling2-Mini-BF16.gguf` en el repo del modelo (identico a `mmproj-Inkling-2-Mini-BF16.gguf` de ggml-org)
- Draft head DSpark: `inkling2mini_dspark_q8_0.gguf` en el repo del modelo
