# XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT3

## Resumen

Qwen3.8-Flash-Next-AutoRound-Native-INT3 es un empaquetado nativo de inferencia local del modelo Qwen3.8-Flash-Next, distribuido por XeWay para su motor de inferencia homónimo orientado a GPUs Intel Arc (Alchemist y Battlemage) con API compatible con OpenAI y Anthropic. El modelo subyacente es un MoE multimodal de tipo imagen-texto-a-texto, con torre de visión Qwen3-VL y un drafter MTP propio para decodificación especulativa.

El paquete se construye a partir de la cuantización AutoRound W4A16 publicada por Intel y aplica una cuantización adicional AutoRound3 a los expertos enrutados: 128 códigos afines de 3 bits más escala y sesgo FP16 por cada 128 valores, lo que da 3,25 bits por peso en los expertos. El resto de matrices se mantiene en Q8_0 (proyecciones, cabeza de salida, tabla n-gram por capas) o en BF16/F32/F16 para tensores pequeños.

Su relevancia radica en que permite ejecutar un modelo de 48 capas, 512 expertos enrutados con 10 activos por token y 262.144 tokens de contexto sobre una sola GPU Intel Arc, con los expertos que no caben en VRAM residiendo en RAM del sistema. No es un formato portable: solo funciona en XeWay, no en llama.cpp ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (imagen-texto-a-texto) con 48 capas, hidden 2560, 512 expertos enrutados y 10 activos por token; bloque de atención con GDN, QSA, indexer y hyper-connections (4 streams) |
| Parametros totales | no disponible |
| Parametros activos | 10 de 512 expertos enrutados por token; total de parámetros activos no disponible |
| Longitud de contexto | hasta 262.144 tokens (`--max-context`); la configuración generada arranca en 131.072 |
| Tipos de cuantizacion | AutoRound3 group-128 afín (3,25 bpw) en expertos enrutados; Q8_0 (8,5 bpw) en proyecciones de atención, GDN, QSA, indexer, shared-expert, cabeza de salida y tabla n-gram por capas; BF16/F32/F16 en router, hyper-connections, normas y tensores pequeños; media de ~4,98 bpw con tabla n-gram y ~3,55 bpw sin ella |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Empaquetado propietario XeWay Native (`xeway-native-auto-round-v1`, arquitectura `qwen4exp`): `dense.bin`, `experts.bin`, `ple.bin`, `mtp-rt/`, `vision.safetensors`, `tokenizer/` y `xeway_model.json`; no hay GGUF ni safetensors estándar del modelo completo |
| Tamano del repo | 113,9 GB (106,1 GiB) |

## Arquitectura y entrenamiento

La arquitectura se describe en la model card como un MoE de 48 capas de tronco, dimensión oculta 2560, 512 expertos enrutados con 10 activos por token y bloques de atención que incluyen GDN (gated delta network), QSA, un indexer y hyper-connections de 4 streams. Se acompaña de una torre de visión en formato Qwen3-VL de 27 bloques y dimensión de proyección 2560, y de una tabla n-gram por capas (`ple.bin`, 320.001.536 filas × 160) almacenada en Q8_0.

El entrenamiento original del modelo base Qwen3.8-Flash-Next no se detalla en la información disponible. La cuantización sí se documenta: los expertos enrutados se almacenan en AutoRound3 (128 códigos afines de 3 bits con escala y sesgo FP16 por cada 128 valores), mientras que las 301 filas de proyección de atención, GDN, QSA, indexer y shared-expert pasan a Q8_0. El drafter MTP correspondiente al bloque 48 conserva sus expertos en Q8_0. El paquete hereda la cuantización de `Intel/Qwen3.8-Flash-Next-W4A16-AutoRound` (revisión `4c67bf686b7f7fd386bae6b07ab59e8ff1d5b897`), que a su vez deriva de `Qwen/Qwen3.8-Flash-Next`.

Una innovación destacable es la decodificación especulativa mediante el propio drafter MTP del modelo (`--spec 4 --draft mtp`), con verificación de los tokens redactados contra la salida del modelo (paridad medida 3/3 en greedy). También se menciona una tabla n-gram por capas que solo lee unas pocas filas por token.

## Capacidades

- Generación de texto con razonamiento y modo de pensamiento mediante etiquetas think en la plantilla de chat.
- Procesamiento de imágenes y vídeo: torre Qwen3-VL nativa con visión en CPU dinámica; imágenes a través de la API y vídeo mediante el muestreador de fotogramas del servidor.
- Soporte de tool calling y function calling, con tokens de control propios para `tool_call` y `tool_response`.
- Conversaciones multi-turno con batching en slots del servidor (medido con dos chats concurrentes).
- Contexto largo de hasta 262.144 tokens.
- Cuantización de caché KV a int8 mediante `--kv int8`.
- Decodificación especulativa con drafter MTP integrado.
- Compatibilidad de API con OpenAI y Anthropic a través del motor XeWay.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto y recibir imágenes que el usuario adjunte, procesadas por la torre Qwen3-VL, útil para soporte de producto con capturas o fotos.
- Análisis de vídeo en local: el servidor muestrea fotogramas y los pasa al modelo, lo que permite revisar grabaciones de vigilancia o material de formación sin enviar datos a la nube.
- Asistente de código con tool calling: los tokens de control para `tool_call` y `tool_response` permiten integrar el modelo en flujos de agente que invocan herramientas externas y encadenan varios pasos.
- Despliegue en estaciones de trabajo con GPU Intel Arc: una sola tarjeta Arc B70 con 48-64 GB de RAM del sistema ejecuta el modelo, con los expertos excedentes en RAM, lo que encaja en entornos con hardware Intel y restricciones de nube.
- Documentación técnica con contexto largo: resúmenes y preguntas sobre manuales o repositorios extensos aprovechando la ventana de 131.072 tokens por defecto y la opción de ampliarla a 262.144.
- Investigación en cuantización: el paquete sirve como referencia reproducible para comparar precisión entre las variantes INT2, INT3 e INT4 del mismo modelo base, con SHA-256 documentados de cada fichero.
- Razonamiento con modo think en tareas de análisis: la plantilla de chat incluye etiquetas think para separar la cadena de razonamiento de la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se indican dos datos operativos: la paridad greedy del drafter MTP medida en 3 de 3 casos y la ejecución de dos chats concurrentes en una tarjeta Intel Arc B70, sin cifras de throughput ni latencia.

## Requisitos de hardware

- Tamaño del paquete: 113,9 GB (106,1 GiB), de los cuales la tabla n-gram `ple.bin` ocupa 50,67 GiB.
- VRAM: los expertos que no caben en VRAM se mantienen en RAM del sistema; la model card indica 48-64 GB de RAM como rango práctico para una sola tarjeta.
- GPUs soportadas: Intel Arc Alchemist y Battlemage; las mediciones publicadas son de una tarjeta B70.
- Multi-GPU: el motor admite más tarjetas y reparto de capas, aunque no se publican cifras para esas configuraciones.
- GPU de consumo: sí cabe en Intel Arc de consumo (Alchemist/Battlemage); no se mencionan GPU NVIDIA ni AMD, y el motor XeWay está orientado a Arc.
- Opciones de despliegue: exclusivamente XeWay (con API compatible con OpenAI y Anthropic). No compatible con llama.cpp, vLLM, Ollama ni TGI.
- Gestión de memoria: `--ple-io ram` mantiene la tabla n-gram en RAM del sistema; `--kv int8` reduce la caché KV.
- Latencia y throughput: no disponibles más allá de la ejecución medida con concurrencia 1 y 2 en una B70.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor / disponibilidad |
|---|---|---|---|---|---|
| XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT3 | 48 capas, 512 expertos, 10 activos; total no disponible | 262.144 | AutoRound3 en expertos (3,25 bpw), Q8_0 en proyecciones; ~4,98 bpw medio con n-gram | qwen-community-1.0 | Solo XeWay; 113,9 GB |
| XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT4 | igual base; total no disponible | 262.144 | AutoRound4 group-128 (4,125 bpw) en expertos; Q8_0 en proyecciones | qwen-community-1.0 | Solo XeWay; 127,1 GB |
| XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT2 | igual base; total no disponible | 262.144 | AutoRound2 group-128 (2,25 bpw) en expertos; Q8_0 en proyecciones | qwen-community-1.0 | Solo XeWay; 98,8 GB |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | igual base; total no disponible | no disponible | W4A16 AutoRound | no disponible | Checkpoint del que se deriva este paquete |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento entre las variantes.

## Limitaciones y advertencias

- Formato propietario: el paquete no puede ejecutarse con llama.cpp, vLLM ni Ollama; requiere el motor XeWay, orientado exclusivamente a GPUs Intel Arc.
- Licencia `qwen-community-1.0` (etiquetada como `other`): conviene revisar los términos del enlace de licencia antes de un uso comercial.
- El paquete ocupa 113,9 GB, de los cuales 50,67 GiB corresponden a la tabla n-gram; con expertos en RAM del sistema, 48-64 GB es el rango práctico marcado por el autor, y no se documenta el comportamiento fuera de ese rango.
- Solo una tarjeta B70 y concurrencia 1 y 2 están documentadas en la model card; el rendimiento con más tarjetas o más concurrencia no se cuantifica.
- La cuantización de 3 bits en los expertos puede degradar la precisión frente a INT4 o al modelo en BF16; no se publican evaluaciones que lo cuantifiquen.
- Idiomas soportados no documentados en la información disponible.
- Riesgo de alucinación y sesgos propios de un modelo de lenguaje de su familia; no hay evaluación específica publicada en la información disponible.
- El texto de la model card está truncado en la sección sobre la tabla n-gram, por lo que pueden faltar detalles operativos sobre ese componente.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha, sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT3
- Variante INT4: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT4
- Variante INT2: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint cuantizado de Intel: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
