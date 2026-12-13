# tomo-o/llm-jp-4.1-8b-thinking-p150

## Resumen
`tomo-o/llm-jp-4.1-8b-thinking-p150` es un paquete de despliegue publicado por el usuario tomo-o que empaqueta los pesos del modelo `llm-jp/llm-jp-4.1-8b-thinking` (LLM-jp-4.1 8B, variante con modo thinking) para ejecutarse sobre una unica tarjeta Tenstorrent Blackhole P150 mediante vLLM y el plugin vLLM de Tenstorrent. No se trata de un modelo nuevo entrenado desde cero, sino de un contenedor reproducible que fija los pesos en el commit `7c19bc90e49b717381e4f474ee95964c05217a28` y anade configuracion de servidor, parser de razonamiento y parser de tool calling.

El modelo subyacente es un decoder-only denso de 8B parametros con arquitectura estilo Llama y un vocabulario de 196.608 tokens, orientado a chat y razonamiento en japones. El paquete expone una ventana de contexto de 65.536 tokens con hasta 32 secuencias concurrentes y una cache KV de 133.120 tokens. El estado declarado por el autor es "experimental community bring-up", es decir, una puesta en marcha comunitaria no validada como producto estable.

Su relevancia actual es doble: por un lado, permite evaluar aceleradores Tenstorrent (no GPU) con un stack OpenAI-compatible; por otro, documenta con detalle el rendimiento real por usuario y agregado en funcion de la longitud de prompt, algo poco habitual en fichas de modelos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, estilo Llama |
| Parametros totales | 8B (aproximado, segun nombre del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (uso principal declarado); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos del modelo base descargados desde Hugging Face; el paquete se distribuye como imagen Docker con plugin vLLM |
| Vocabulario | 196.608 tokens |
| Hardware objetivo | 1 chip Tenstorrent Blackhole P150 (perfil p150a) |
| Concurrencia maxima | 32 secuencias |
| Cache KV | 133.120 tokens |
| Servidor | OpenAI API compatible (chat completions, completions, /v1/models) en puerto 20000 |

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only denso de aproximadamente 8B parametros con vocabulario de 196.608 tokens, segun la model card del paquete. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base `llm-jp/llm-jp-4.1-8b-thinking`. Tampoco se documentan innovaciones de atencion (atencion lineal, SSM, hibridos) ni decodificacion especulativa.

La innovacion relevante de este paquete es de infraestructura: integra vLLM 0.26.0 con el plugin de Tenstorrent sobre un chip Blackhole P150, con muestreo de tokens en el dispositivo en modo `decode_only`, parser de razonamiento `llmjp4` que separa el texto de pensamiento del contenido final, y parser de tool calling `llmjp4`. El razonamiento se devuelve en `choices[0].message.reasoning` y la respuesta final en `content`. La compilacion de kernels en el primer arranque tarda varios minutos.

## Capacidades
- Generacion de texto y razonamiento en japones, con modo thinking separado del contenido final mediante etiquetas think.
- Tool calling mediante `--tool-call-parser llmjp4`: una peticion con `tools` devuelve `tool_calls` y `finish_reason: tool_calls`.
- Servidor compatible con la API de OpenAI (chat completions, completions y listado de modelos).
- Soporte de hasta 32 peticiones concurrentes con prompts prellenados de uno en uno.
- Contexto largo de hasta 65.536 tokens, con degradacion documentada a partir de aproximadamente 32k tokens.
- Capacidades multilingues: solo se declara japones como idioma de uso; el resto no esta disponible.
- No soporta entrada multimodal (declarado fuera de alcance).
- El forzado de tool call (`tool_choice: "required"` con herramienta nombrada) se acepta pero no restringe la salida.

## Casos de uso
- Chat y razonamiento en japones sobre hardware Tenstorrent: despliegue de un asistente conversacional para un unico usuario o hasta 32 concurrentes en una P150, adecuado para entornos donde no se dispone de GPU NVIDIA pero si de aceleradores Blackhole.
- Evaluacion de la pila vLLM + plugin Tenstorrent: el paquete sirve como banco de pruebas reproducible para medir latencia y throughput reales del stack antes de comprometerse con hardware.
- Razonamiento matematico en japones: con un 94,7% en GSM8K y un 86,8% en MGSM-ja en modo greedy, es util para tutoria o resolucion asistida de problemas numericos en ese idioma.
- Procesamiento de documentos largos en japones: con prompts de hasta unos 32k tokens estables, permite resumir o extraer informacion de contratos, informes o transcripciones extensas.
- Integracion en pipelines con function calling: al devolver `tool_calls` estructurados, puede conectarse a orquestadores que ejecuten busquedas, consultas a bases de datos o llamadas a APIs internas.
- Prototipado de agentes multi-paso: el modo thinking separado en `reasoning` facilita el registro y la auditoria de la traza de razonamiento en flujos con varias etapas.
- Despliegue en local o en el borde con requisitos de soberania de datos: al ejecutarse en una unica tarjeta y con pesos Apache 2.0, encaja en escenarios donde los datos no pueden salir de la instalacion.

## Benchmarks y rendimiento
Precision medida con la imagen del paquete el 2026-11-11, greedy, `max_tokens` 4.096 y 32 peticiones concurrentes:

| Benchmark | Resultado | Muestra |
|---|---|---|
| GSM8K | 94,7% | 1.249 de 1.319 preguntas |
| MGSM-ja | 86,8% | 217 de 250 preguntas |

Rendimiento en una P150 (p150a) en invitado KVM sobre host Xeon Gold 6444Y, vLLM 0.26.0, streaming, temperatura 0:

| Entrada / salida | Usuarios | Tiempo al primer token | Decodificacion por usuario | Salida total |
|---|---:|---:|---:|---:|
| 128 / 128 | 1 | 0,22 s | 52,9 tok/s | 49 tok/s |
| 128 / 128 | 32 | 4,2 s | 50,0 tok/s | 611 tok/s |
| 1.024 / 128 | 1 | 0,37 s | 42,7 tok/s | 38 tok/s |
| 1.024 / 128 | 32 | 8,1 s | 39,5 tok/s | 362 tok/s |
| 4.096 / 512 | 1 | 1,7 s | 24,6 tok/s | 23 tok/s |
| 4.096 / 512 | 32 | 43,1 s | 17,0 tok/s | 202 tok/s |
| 16.384 / 256 | 1 | 6,6 s | 9,7 tok/s | 7,8 tok/s |
| 32.768 / 256 | 1 | 17,9 s | 5,3 tok/s | 3,9 tok/s |
| 64.000 / 256 | 1 | 49,8 s | 2,9 tok/s | 1,8 tok/s |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware
- Acelerador: una unica tarjeta Tenstorrent Blackhole P150 (perfil p150a). No hay perfiles P150x2 ni P150x4.
- VRAM: no aplica en el sentido convencional; el modelo se ejecuta en la memoria del chip Blackhole. El tamano del repositorio es de 3,9 GB, pero los pesos se descargan aparte desde el modelo base.
- GPU: no compatible con NVIDIA ni AMD; requiere el plugin vLLM de Tenstorrent.
- Consumer GPU: no aplica a este paquete; el modelo base podria ejecutarse en GPU, pero el paquete esta fijado a P150.
- Despliegue: CLI `tt` (`uv tool install tenstorrent`, `tt model pull`, `tt serve`) o `tt-model pull` / `tt-model serve`. Servidor OpenAI-compatible en el puerto 20000 o el siguiente libre.
- Primer arranque: compilacion de kernels de varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Latencia y throughput: ver tabla de benchmarks. Con prompts de hasta 1k tokens, la velocidad de decodificacion por usuario con 32 usuarios esta dentro de aproximadamente un 8% de la velocidad con un solo usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| llm-jp-4.1-8b-thinking-p150 | 8B denso | 65.536 | Apache 2.0 | 1x Blackhole P150 | Paquete de despliegue experimental; GSM8K 94,7%, MGSM-ja 86,8% |
| llm-jp/llm-jp-4.1-8b-thinking | 8B denso | no disponible | Apache 2.0 | GPU (vLLM) | Modelo base; el paquete fija sus pesos en un commit concreto |
| llm-jp/llm-jp-4-vl-9b | no disponible | no disponible | no disponible | no disponible | Modelo multimodal de la misma familia, citado como origen del prompt de ejemplo |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias
- Hardware unico: solo funciona en una P150 (p150a); no hay perfiles multi-chip.
- Estado experimental: el autor lo etiqueta como "experimental community bring-up", sin garantias de estabilidad para produccion.
- Capacidad: la cache KV de 133.120 tokens limita a unas 28 secuencias de 4.608 tokens o 32 de 4.160; las peticiones adicionales esperan y esa espera se refleja en el tiempo al primer token.
- Prompts largos: la probabilidad de que aparezca la cabecera de razonamiento al inicio de la salida cae al crecer el prompt. Hasta unos 32k tokens es estable; a partir de unos 50k puede sustituirse por otros tokens y el parser devuelve `reasoning` y `content` vacios. A 64.000 tokens solo llegan dos fragmentos de salida.
- Prellenado secuencial: los prompts se prellenan de uno en uno, lo que penaliza cargas con muchos prompts largos simultaneos.
- Tool calling no forzable: `tool_choice: "required"` y una herramienta nombrada se aceptan pero no restringen la salida.
- Sin multimodal: la entrada de imagen, audio o video esta fuera de alcance.
- Idiomas: solo se declara japones; el rendimiento en castellano no esta documentado.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser un modelo de 8B con modo thinking, cabe esperar errores en razonamientos largos y en tareas fuera del japones.
- Licencia: Apache 2.0 permite uso comercial, pero el paquete depende de vLLM y del plugin de Tenstorrent, cuyas condiciones deben revisarse por separado.
- Dependencia de version: el comportamiento descrito corresponde a vLLM 0.26.0; en esa version el texto de pensamiento aparece en `choices[0].message.reasoning` y no existe el campo `reasoning_content`.

## Enlaces
- Paquete en Hugging Face: https://huggingface.co/tomo-o/llm-jp-4.1-8b-thinking-p150
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Modelo multimodal de la familia citado en la model card: https://huggingface.co/llm-jp/llm-jp-4-vl-9b
- Herramienta de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
