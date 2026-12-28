# XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT2

## Resumen

Qwen3.8-Flash-Next-AutoRound-Native-INT2 es un paquete de pesos cuantizados en formato propietario XeWay Native (`xeway-native-auto-round-v1`, arquitectura `qwen4exp`) derivado de `Qwen/Qwen3.8-Flash-Next` a traves de la cuantizacion intermedia `Intel/Qwen3.8-Flash-Next-W4A16-AutoRound`. Lo publica el usuario XeWay y su proposito es ejecutar el modelo multimodal Qwen3.8-Flash-Next en GPU Intel Arc (Alchemist y Battlemage) mediante el motor de inferencia local XeWay, que expone una API compatible con OpenAI y Anthropic.

El modelo subyacente es un transformer MoE de 48 capas con hidden size 2560, 512 expertos enrutados por capa (10 activos por token) y una ventana de contexto de hasta 262.144 tokens. Este pack reduce los expertos enrutados a AutoRound2 con codigos afines de 2 bits y grupo 128 (2,25 bits por peso), mientras mantiene las proyecciones de atencion, GDN, QSA, indexer y expertos compartidos en Q8_0 y los tensores pequenos en BF16/F32/F16. El repositorio ocupa 98,8 GB (92,0 GiB) e incluye torre de vision Qwen3-VL, drafter MTP propio, tabla n-gram por capa y tokenizer.

Su relevancia es acotada pero tecnica: permite ejecutar un MoE de contexto ultra largo en una unica tarjeta Intel Arc manteniendo en RAM del sistema los expertos que no caben en VRAM, algo que no cubren llama.cpp ni vLLM para este formato. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`) con atencion, GDN, QSA, indexer, hyper-connections de 4 flujos y torre de vision Qwen3-VL |
| Parametros totales | no disponible (512 expertos enrutados por capa x 48 capas; tamano de repo 98,8 GB) |
| Parametros activos | 10 expertos activos por token de 512 enrutados |
| Longitud de contexto | Hasta 262.144 tokens (`--max-context`); configuracion generada por defecto 131.072 |
| Tipos de cuantizacion | AutoRound2 group-128 (2,25 bpw) en expertos enrutados; Q8_0 en proyecciones, head y tabla n-gram; BF16/F32/F16 en tensores pequenos |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | XeWay Native (`xeway-native-auto-round-v1`): `dense.bin`, `experts.bin`, `ple.bin`, `mtp-rt/`, `vision.safetensors`, `xeway_model.json`; sin GGUF ni safetensors de pesos completos |

## Arquitectura y entrenamiento

El modelo base combina atencion con capas GDN, QSA, un indexer y hyper-connections de 4 flujos, descritas en el pack como matrices cuantizadas a Q8_0. Cada una de las 48 capas del tronco dispone de 512 expertos enrutados con 10 activos por token, mas matrices de expertos compartidos. El pack anade una tabla n-gram por capa (`ple.bin`, 320.001.536 filas x 160, Q8_0, 50,67 GiB) de la que solo se leen unas pocas filas por token, y un drafter MTP propio en `mtp-rt/` que corresponde al bloque 48 del modelo (26 tensores densos mas 512 expertos en Q8_0).

La cuantizacion se construye en dos pasos: Intel publico `Intel/Qwen3.8-Flash-Next-W4A16-AutoRound` (revision `4c67bf686b7f7fd386bae6b07ab59e8ff1d5b897`), y XeWay la re-cuantiza a AutoRound2 con 128 codigos afines de 2 bits y escala/sesgo FP16 por cada 128 valores para los expertos. El promedio de bits por peso sobre el modelo de lenguaje es de aproximadamente 4,3 incluyendo la tabla n-gram y de 2,59 sin ella. No constan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en formato chat con plantilla Qwen y modo de razonamiento mediante etiquetas think, con IDs de control propios del checkpoint.
- Tool calling y function calling con los tokens de control `<tool_call>`, `</tool_call>`, `<tool_response>` y `</tool_response>`.
- Entrada multimodal de imagen y texto a traves de la torre de vision Qwen3-VL (27 bloques, dimension de proyeccion 2560) y de un muestreador de fotogramas para video en el servidor.
- Contexto largo de hasta 262.144 tokens con cache KV opcionalmente cuantizada en int8 (`--kv int8`).
- Decodificacion especulativa con el drafter MTP del propio modelo (`--spec 4 --draft mtp`), con verificacion de los tokens propuestos; la paridad en salida greedy medida es 3/3.
- Concurrencia mediante ranuras de batching en el motor XeWay, con medidas a 1 y 2 conversaciones.
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede recibir un PDF escaneado o un informe con graficos y razonar sobre el conjunto gracias a la ventana de 262.144 tokens y a la torre de vision.
- Atencion al cliente multimodal en local: el motor expone API compatible con OpenAI y Anthropic, de modo que un servicio existente puede apuntar a XeWay sin reescribir el cliente y procesar tickets con capturas de pantalla.
- Inspeccion de video: el muestreador de fotogramas del servidor permite alimentar el modelo con secuencias de video para clasificacion, resumen o deteccion de eventos en entornos sin acceso a la nube.
- Despliegue en estacion de trabajo con Intel Arc: el reparto de expertos entre VRAM y RAM del sistema permite mantener el modelo residente en una sola tarjeta B70 con 48-64 GB de RAM como rango practico.
- Agentes con tool calling: los tokens de control de herramientas estan mapeados a los IDs del checkpoint, lo que permite ciclos multi-paso de llamada a funciones sobre infraestructura local.
- Generacion asistida con decodificacion especulativa: el drafter MTP reduce el coste por token en el mismo hardware sin alterar la salida greedy, util para tareas de autocompletado o extraccion estructurada.
- Evaluacion e investigación de cuantizacion: el pack conserva la separacion por tensores y los SHA-256 por archivo en `xeway_model.json`, lo que permite reproducir comparativas entre las variantes INT2, INT3 e INT4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones del motor XeWay en una tarjeta Intel Arc B70 a concurrencia 1 y 2, sin cifras de tok/s en el material proporcionado, y una paridad de decodificacion especulativa de 3 de 3 casos frente a salida greedy.

## Requisitos de hardware

- Tamano del pack: 98,8 GB (92,0 GiB), de los cuales 50,67 GiB corresponden a `ple.bin`.
- Memoria: el motor mantiene en RAM del sistema los expertos que no caben en VRAM; el rango practico para una tarjeta es de 48 a 64 GB de RAM.
- GPU objetivo: Intel Arc Alchemist y Battlemage; las mediciones publicadas son de una Arc B70.
- Escalado: el motor soporta varias tarjetas y division por capas, aunque no se detallan configuraciones equivalentes en VRAM para GPU NVIDIA.
- Opciones de despliegue: exclusivamente XeWay (`xeway-native-auto-round-v1`); no hay GGUF ni metadatos para llama.cpp, vLLM u Ollama.
- Latencia y throughput: no disponibles; solo se indica concurrency 1 y 2 en B70.
- Reduccion de memoria: `--kv int8` para la cache KV y `--ple-io ram` (o `xeway set <id> ple ram`) para mantener la tabla n-gram en RAM.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Expertos | Contexto | Licencia |
|---|---|---|---|---|---|
| XeWay Native INT2 (este repo) | XeWay Native | 98,8 GB (92,0 GiB) | AutoRound2 group-128, 2,25 bpw | 262.144 tokens | qwen-community-1.0 |
| XeWay Native INT3 | XeWay Native | 113,9 GB (106,1 GiB) | AutoRound3 group-128, 3,25 bpw | 262.144 tokens | qwen-community-1.0 |
| XeWay Native INT4 | XeWay Native | 127,1 GB (118,4 GiB) | AutoRound4 group-128, 4,125 bpw | 262.144 tokens | qwen-community-1.0 |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | checkpoint origen | no disponible | W4A16 | no disponible | no disponible |
| Qwen/Qwen3.8-Flash-Next | checkpoint original | no disponible | no disponible | no disponible | qwen-community-1.0 |

Las tres variantes XeWay comparten proyecciones Q8_0, head Q8_0, embedding BF16 y drafter MTP Q8_0; la unica diferencia es la precision de los expertos enrutados. La version INT2 es la que menor huella de disco y, presumiblemente, menor memoria necesita, a costa de una precision de 2 bits en los expertos.

## Limitaciones y advertencias

- La cuantizacion a 2 bits en los expertos enrutados es agresiva; no se han publicado evaluaciones de calidad frente a la version W4A16 o INT4, por lo que la perdida de precision es desconocida.
- El formato es propietario de XeWay: no es ejecutable con llama.cpp, vLLM, TGI ni Ollama. La portabilidad y la longevidad del formato dependen del mantenimiento del motor.
- El repositorio no declara idiomas soportados.
- No se publican benchmarks, y el unico hardware medido es una Arc B70 con concurrencia 1 y 2.
- El estado del repositorio en la fecha de consulta es 0 descargas y 0 likes, sin evidencia de adopcion externa.
- La licencia qwen-community-1.0 impone terminos comunitarios; hay que revisar el texto en el enlace de licencia del modelo base antes de uso comercial.
- La model card incluye un identificador de tabla INT4 como "(this repository)" en una fila de comparacion, lo que puede resultar confuso al identificar la variante de este pack.
- El campo `library_name: xeway` requiere una instalacion reciente del motor; el servicio depende de `xeway_model.json` para validar tamanos y SHA-256 de cada archivo.
- La decodificacion especulativa solo esta verificada en 3 de 3 casos en salida greedy; el comportamiento con muestreo no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT2
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Cuantizacion origen: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Variante INT3: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT3
- Variante INT4: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT4
