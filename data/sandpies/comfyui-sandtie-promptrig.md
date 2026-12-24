# sandpies/ComfyUI-SandTie-PromptRig

## Resumen

SandTie PromptRig (H3) es un nodo personalizado para ComfyUI que automatiza la escritura de prompts estructurados para la familia de modelos de generación de vídeo MiniMax H3 (también conocida como Hailuo H3). Lo desarrolla el usuario sandpies y se distribuye como repositorio de nodo personalizado bajo licencia MIT, con identificador `sandpies/ComfyUI-SandTie-PromptRig` en Hugging Face y código fuente en GitHub.

El problema que resuelve es concreto: MiniMax H3 exige prompts estrictos de seis campos (`subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape` y `non_diegetic_music`), con enlaces `<Picture N>` / `<Subject N>` / `<Audio N>`, sin negaciones fuera de las etiquetas de diálogo y con una cadencia exacta en formato `MM:SS.mmm`. Escribir eso a mano o encadenar nodos `LoadImage` en cada flujo de trabajo es lento y propenso a errores.

La relevancia actual está en que el nodo se integra directamente en flujos estándar de MiniMax H3 (`Ref2VA`, `T2VA`, `I2VA`, `FL2VA`, `L2VA` y `p-h3-image`) sin modificar los nodos oficiales, y ofrece tres modos de autoría: un ensamblador determinista en CPU con 0 VRAM, un modo con LLM local (LM Studio, nInfer, llama.cpp, vLLM, SGLang, Ollama) y un extractor de ritmo desde vídeo con OpenCV. No es un modelo de pesos: es una herramienta de ingeniería de prompts.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (nodo personalizado de ComfyUI, no un modelo neuronal con pesos propios) |
| Parámetros totales | No disponible (el nodo no incluye pesos de modelo) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible (depende del LLM local opcional que se conecte) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica (código de nodo ComfyUI; sin ficheros de pesos) |
| Modelo base | Comfy-Org/MiniMax-H3 |
| Librería | comfyui |
| Versión de ComfyUI requerida | >= 0.38.0 |
| Versión destacada | 1.3.0 (sincronizada con Hand Tie Clips 5.0) |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura neuronal propia. El nodo envuelve el motor de autoría de prompts de MiniMax H3 procedente del proyecto hermano ComfyUI-Hand-Tie-Clips y lo expone como un único nodo ComfyUI V3 sin dependencias obligatorias de ese proyecto. Incluye sockets `Autogrow` dinámicos que arrancan con `ref_image_1` y se expanden hasta `ref_image_9`, `ref_video_1..3` y `ref_audio_1..3` conforme se conectan nodos, imitando el comportamiento de `MiniMaxH3ReferenceToVideo`.

Ofrece dos modos de cableado seleccionables mediante `wire_mode`. El modo «Prompt Only -> Stock H3 Node» devuelve una cadena `prompt` que se conecta al campo `prompt` de los nodos oficiales, con 0 VRAM. El modo «Direct H3 Conditioning (+ CLIP/VAE)» devuelve `positive` (CONDITIONING) y `latent` (LATENT) nativos para conectar directamente a `BasicGuider` y `SamplerCustomAdvanced`, usando una «Reference Bible» persistente con hasta nueve sujetos (`S1..S9`), escaneo visual de 2,5 MP en caché y ficheros `.wav` de voz asignados una sola vez.

La autoría se apoya en tres mecanismos: un ensamblador determinista de árbol de planos y libro de estado en CPU; un modo con LLM local que produce salida estructurada `<shot_blueprint>` / `<state_ledger_invariants>` con verificación de continuidad de segunda pasada («Double-Knot»); y un extractor de ritmo a 24 FPS con OpenCV que convierte un vídeo de referencia en beats temporizados `[Shot N]`.

## Capacidades

- Generación automática de prompts de seis campos para MiniMax H3, con enlaces de referencia coherentes a `<Picture N>`, `<Subject N>` y `<Audio N>`.
- Ensamblador determinista en CPU («CPU Tie») sin necesidad de LLM y con 0 VRAM.
- Modo con LLM local compatible con LM Studio, nInfer, llama.cpp, vLLM, SGLang, Ollama y servidores basalt propios.
- Verificación de continuidad de segunda pasada («Double-Knot») sobre la salida estructurada del LLM.
- Extracción de ritmo, trayectoria de cámara y cortes de un vídeo `.mp4` mediante OpenCV a 24 FPS, con recorte opcional de puntos de entrada y salida.
- Gestión de reparto persistente mediante Reference Bible (`S1..S9`), con escaneo visual de 2,5 MP en caché y asignación de voz por sujeto.
- 19 dials de dirección en dos niveles: ocho primarios (cámara, luz, estilo, lugar, vestuario, acción, escenario, habla) y once de óptica, etalonaje, danza y audio.
- Dos modos de salida: cadena `prompt` para nodos oficiales o condicionamiento nativo `positive` + `latent`.
- Sin colisiones de nodos, CSS ni rutas HTTP con ComfyUI-Hand-Tie-Clips.
- Descarga automática de escritores locales si están cargados en la misma GPU durante un renderizado, para no desplazar al modelo de vídeo.

## Casos de uso

- Generación de vídeo con referencias múltiples (`Ref2VA`): el modo Direct H3 Conditioning permite usar la Reference Bible con hasta nueve sujetos sin construir árboles de `LoadImage` en cada flujo, lo que acelera la iteración sobre un reparto fijo.
- Flujos de texto a vídeo e imagen a vídeo (`T2VA`, `I2VA`, `FL2VA`): el modo «Prompt Only» se conecta directamente al campo `prompt` de los nodos oficiales de MiniMax H3 sin añadir VRAM ni tocar el grafo principal.
- Producción de vídeo con plazos ajustados: el ensamblador «CPU Tie» genera prompts válidos de forma determinista e instantánea sin LLM, útil cuando no hay GPU libre o se necesita reproducibilidad exacta entre ejecuciones.
- Creación de vídeo con continuidad narrativa entre planos: el libro de estado y los micro-beats cronometrados (`5-15 s`) mantienen vestuario, orientación y cámara entre planos, lo que reduce la deriva visual en secuencias largas.
- Replicación de estilo a partir de material existente: el extractor «Video -> Beats» convierte un `.mp4` en beats temporizados con cadencia de movimiento, trayectoria de cámara y cortes, y se reutiliza como plantilla de ritmo para nuevos renders.
- Prototipado con agentes locales: el modo «Quick Tie» invoca un servidor OpenAI-compatible local con contexto visual de 2,5 MP y salida estructurada, lo que permite integrar el nodo en pipelines de generación asistida por LLM sin salida a servicios en la nube.
- Automatización de campañas con reparto y voz fijos: los ficheros `.wav` de voz se asignan una vez en la Reference Bible y se reutilizan en todos los renders, lo que simplifica audio y diálogo en series cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modo «CPU Tie» funciona con 0 VRAM y no necesita GPU; el coste es despreciable frente a cualquier modelo neuronal.
- El modo «Prompt Only» no añade VRAM al grafo de MiniMax H3, ya que solo produce una cadena `prompt`.
- El modo «Direct H3 Conditioning» requiere cargar CLIP y VAE del modelo base MiniMax H3, con el coste de memoria que ello implique (no detallado en la información disponible).
- El modo con LLM local depende del servidor que se conecte: LM Studio, nInfer, llama.cpp, vLLM, SGLang, Ollama o basalt propio. La VRAM necesaria es la del modelo LLM elegido, no del nodo.
- El nodo evita cargar un escritor local en la misma GPU durante un renderizado activo, lo que protege la memoria del modelo de vídeo.
- El extractor «Video -> Beats» ejecuta OpenCV en CPU a 24 FPS; no requiere GPU.
- No se dispone de cifras de latencia o throughput específicas del nodo en la información proporcionada.
- ComfyUI debe estar en la versión 0.38.0 o superior.

## Comparativa con modelos similares

| Herramienta | Tipo | Función | Dependencias | Licencia |
|---|---|---|---|---|
| SandTie PromptRig (H3) | Nodo ComfyUI | Ensamblado de prompts MiniMax H3 y condicionamiento directo | Ninguna obligatoria (opcional: LLM local) | MIT |
| ComfyUI-Hand-Tie-Clips | Nodo ComfyUI | Motor de cadena multi-hop completo | Ecosistema Hand Tie Clips | No disponible en la información |
| Nodos oficiales de MiniMax H3 (`MiniMaxH3ReferenceToVideo`, `ImageToVideo`) | Nodos ComfyUI | Inferencia del modelo de vídeo | Modelo base MiniMax H3 | No disponible en la información |

No se dispone de comparativas de rendimiento entre estas herramientas en la información proporcionada. La diferencia funcional es que SandTie PromptRig automatiza la redacción y el cableado de prompts, mientras que los nodos oficiales consumen esos prompts y ejecutan la inferencia.

## Limitaciones y advertencias

- No es un modelo generativo: no produce vídeo ni texto por sí mismo. El rendimiento real depende por completo de MiniMax H3 (y del LLM local si se usa).
- El modo con LLM local exige un servidor OpenAI-compatible configurado manualmente (URL, modelo y ruta del servidor); no funciona sin uno de los backends listados.
- La Reference Bible asume un reparto de hasta nueve sujetos (`S1..S9`); repartos más grandes requerirían estrategias alternativas no descritas.
- El escaneo visual de 2,5 MP está orientado a referencia e identidad; la información disponible no aclara su resolución efectiva para detalles finos.
- El requisito de ComfyUI >= 0.38.0 puede bloquear entornos con versiones anteriores en producción.
- En el modo de escritor local, si el modelo LLM ocupa la misma GPU que el modelo de vídeo, el nodo mitiga la carga durante el renderizado, pero la gestión de memoria sigue dependiendo de la configuración del usuario.
- No se han publicado datos de idiomas soportados ni de evaluación de calidad de los prompts generados.
- Las etiquetas del modelo base (`hailuo-h3`, `minimax-h3`) indican que el nodo está atado a una versión concreta de la familia H3; cambios de esquema en versiones futuras de MiniMax H3 pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/ComfyUI-SandTie-PromptRig
- Repositorio en GitHub: https://github.com/sandpies/ComfyUI-SandTie-PromptRig
- Proyecto relacionado ComfyUI-Hand-Tie-Clips: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
- Modelo base Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
