# raahemnabeel/qwen3-coder-30b-a3b

## Resumen

qwen3-coder-30b-a3b es un paquete de despliegue publicado por el usuario raahemnabeel en Hugging Face que empaqueta el modelo Qwen/Qwen3-Coder-30B-A3B-Instruct para su ejecución sobre hardware Tenstorrent Blackhole (aceleradores p150 y p300). No se trata de un modelo entrenado desde cero ni de un fine-tune: los pesos son exactamente los del checkpoint oficial de Qwen, fijados en la revisión `b2cff646eb4bb1d68355c01b18ae02e7cf42d120`, y lo que aporta el repositorio es una receta de serving completa con plugin de vLLM, perfiles de despliegue y kernels optimizados.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 30 000 millones de parámetros totales y 3000 millones activos, 128 expertos con enrutamiento top-8 y 48 capas, orientado a programación agéntica con soporte de tool calling. La innovación del paquete es la sustitución de la fase de decodificación MoE por kernels fusionados procedentes de la fusión Ornith-1.5-35B-A3B, en forma de paralelismo por experto, lo que permite servir de 1 a 32 usuarios concurrentes con los mismos pesos y la misma receta de serving.

Es relevante para quienes operan infraestructura Tenstorrent y quieren servir un modelo de código de 30B con 256 000 tokens de contexto sin GPUs convencionales, así como para investigadores interesados en el rendimiento de kernels MoE fusionados sobre aceleradores Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 48 capas, 128 expertos, top-8 |
| Parametros totales | 30B |
| Parametros activos | 3B |
| Longitud de contexto | 256 000 tokens (perfiles p300, p300x2, p150x2, p150x4); 98 304 tokens (perfil p150) |
| Tipos de cuantizacion | Expertos enrutados en bfp4; router con acumulacion FP32; cache KV en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Pesos del checkpoint Qwen originales, descargados en el arranque; layout DRAM bfp4 para expertos en el bundle |
| Hardware | Tenstorrent Blackhole: p150, p150x2, p150x4, p300, p300x2 |
| Concurrencia maxima | 32 secuencias (todos los perfiles) |
| Prefijo caching | Si |
| Tamano del repo | 4.0 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas, 128 expertos y enrutamiento top-8, con 30B parámetros totales y 3B activos por token. El paquete no documenta el proceso de entrenamiento del checkpoint original (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada. El checkpoint se referencia por hash de revisión, lo que garantiza reproducibilidad del peso servido.

La contribución técnica del paquete está en la fase de decodificación. Por cada capa de decodificación y por cada die, tres operaciones sustituyen a la cadena de router replicada, las dos matmuls dispersas dinámicas, el SwiGLU, los pesos de enrutamiento y la suma de expertos (además del camino ordenado por experto a partir de 4 filas). La primera operación fusiona la proyección del router (acumulación FP32) con el top-8 global y el softmax, y cada die conserva los expertos seleccionados que caen en su ventana (32 expertos por die en cuatro dies, 64 por die en dos, los 128 en uno). La segunda fusiona gate/up con SwiGLU y la tercera fusiona down con la suma ponderada, leyendo los pesos de cada experto local en su sitio desde el layout DRAM bfp4 existente, sin copia ni recuantización, para cualquier anchura de decodificación entre 1 y 32 filas. Los expertos de varios usuarios se agrupan en una unión por die, de modo que cada columna de pesos se lee una sola vez para todas las filas; un die sin expertos seleccionados escribe una parcial cero y el all-reduce existente suma los dies.

En numérica, se mantienen los pesos de experto bfp4 y los logits del router en FP32 del bundle v1. La operación de ruta fusionada acumula los logits en un orden distinto y sus matmuls de experto acumulan en FP32, por lo que un octavo experto casi empatado puede elegirse de forma diferente y los últimos bits de la salida de un experto pueden variar. La fase de prefill (MoE ordenado por experto) no cambia.

## Capacidades

- Generación de texto y código con soporte de tool calling mediante el parser `qwen3_coder`: una petición con `tools` devuelve `tool_calls` y `finish_reason: tool_calls`.
- Programación agéntica: el modelo base está orientado a flujos de agente con llamadas a herramientas y razonamiento multi-paso.
- API compatible con OpenAI en `/v1` (chat completions, completions y `/v1/models`), lo que permite conectar cualquier cliente OpenAI.
- Contexto largo de hasta 256 000 tokens en los perfiles de dos y cuatro dies, adecuado para repositorios completos o conversaciones extensas.
- Servicio multi-usuario con hasta 32 secuencias concurrentes y prefix caching.
- Generación greedy por defecto (temperatura 0); los parámetros de muestreo por petición se aplican.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente de código en IDE: el modelo puede autocompletar y explicar código con un contexto de hasta 256 000 tokens, suficiente para incluir varios ficheros de un repositorio en la misma ventana y mantener coherencia entre módulos.
- Agente de refactorización multi-fichero: gracias al tool calling y al contexto largo, el agente puede leer ficheros, aplicar parches y ejecutar pruebas en cadena dentro de un mismo flujo de razonamiento multi-paso.
- Automatización de revisión de código en CI/CD: integrado como servicio OpenAI-compatible en el puerto 20000, puede recibir diffs y devolver comentarios estructurados o llamadas a herramientas de linting en pipelines automatizados.
- Generación de pruebas unitarias: el modelo recibe el código fuente y la descripción de la interfaz y produce tests; el soporte de tool calling permite invocar el runner de pruebas y corregir fallos de forma iterativa.
- Atención a desarrolladores en documentación técnica: con 32 secuencias concurrentes y prefix caching, puede atender consultas multi-turno sobre documentación de API reutilizando el prefijo del manual entre usuarios.
- Migración de código entre lenguajes o frameworks: el contexto largo permite pasar el fichero origen completo junto con las convenciones del destino y obtener una traducción coherente, con verificación mediante ejecución de tests.
- Despliegue en infraestructura Tenstorrent: útil en entornos que ya disponen de aceleradores Blackhole p150 o p300 y quieren servir un modelo de código de 30B sin añadir GPUs, eligiendo el perfil según el número de dies disponibles.

## Benchmarks y rendimiento

La model card menciona una evaluación de precisión comparando el bundle v1 con el actual sobre p300x2 mediante lm-evaluation-harness 0.4.9 a temperatura 0, con conjuntos completos, 8 peticiones en vuelo y semilla 42, pero la tabla de resultados está truncada en la información proporcionada y no incluye cifras.

| Evaluacion | v1 | Actual |
|---|---|---|
| Resultados | no disponible (tabla truncada) | no disponible (tabla truncada) |

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- No se sirve sobre GPU: requiere hardware Tenstorrent Blackhole (p150, p150x2, p150x4, p300 o p300x2). No hay estimación de VRAM porque el despliegue no usa GPUs.
- Perfil `p300` (por defecto) o `p150x2`: dos dies, 64 expertos por die, contexto de 256 000 tokens, 32 secuencias.
- Perfil `p300x2` o `p150x4`: cuatro dies, 32 expertos por die, contexto de 256 000 tokens; es el perfil más rápido.
- Perfil `p150`: un solo die con los 128 expertos, contexto de 98 304 tokens (la cache KV bf16 ocupa 96 KiB por token en un die), sin fabric.
- Despliegue mediante `tt serve raahemnabeel/qwen3-coder-30b-a3b` (Tenstorrent CLI, instalable con `uv tool install tenstorrent`) o `tt-model serve raahemnabeel/qwen3-coder-30b-a3b`; requiere Docker.
- El primer arranque compila kernels para el dispositivo, lo que tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- El servidor escucha en el puerto 20000 (o el siguiente libre) con API compatible con OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-coder-30b-a3b (este paquete) | 30B | 3B | 256 000 (98 304 en p150) | no disponible | Hugging Face, requiere hardware Tenstorrent |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30B | 3B | no disponible en la informacion | no disponible | Hugging Face, pesos oficiales |
| Ornith-1.5-35B-A3B (origen de los kernels fusionados) | 35B | no disponible | no disponible | no disponible | Hugging Face (raahemnabeel/ornith-1.5-35b-a3b) |

La comparación con alternativas de la misma categoría en GPU no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; antes de un uso comercial debe verificarse la licencia del checkpoint base Qwen/Qwen3-Coder-30B-A3B-Instruct y la del propio paquete.
- El paquete está atado a hardware Tenstorrent Blackhole; no es desplegable en GPU convencional ni en CPU con esta receta.
- El perfil `p150` reduce el contexto a 98 304 tokens frente a los 256 000 de los perfiles de dos y cuatro dies.
- El perfil `p150x2` no se ha ejecutado en hardware según la model card, aunque comparte la malla (1,2) idéntica con `p300`.
- La decodificación fusionada altera el orden de acumulación de los logits del router y acumula las matmuls de experto en FP32, por lo que un octavo experto casi empatado puede seleccionarse de forma distinta y los últimos bits de la salida pueden diferir respecto al bundle v1.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validación comunitaria.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas del modelo base en la información proporcionada.
- El primer arranque requiere compilación de kernels y varios minutos de espera, lo que complica el escalado elástico.
- La tabla de evaluación de precisión está truncada en la información disponible; no se puede confirmar la equivalencia de calidad con v1 a partir de los datos publicados.

## Enlaces

- Repositorio del paquete: https://huggingface.co/raahemnabeel/qwen3-coder-30b-a3b
- Bundle v1: https://huggingface.co/raahemnabeel/qwen3-coder-30b-a3b-v1
- Fusión Ornith-1.5-35B-A3B (kernels MoE fusionados): https://huggingface.co/raahemnabeel/ornith-1.5-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
