# VixoStudio/WinVLM-Vela-1.0-GGUF

## Resumen

WinVLM Vela 1.0 es un modelo de vision-lenguaje (VLM) en formato GGUF publicado por VixoStudio, derivado de la base abliterada `mlabonne/gemma-3-4b-it-abliterated` (Gemma 3 4B) y de su proyector de vision oficial. No se ha realizado ningun reentrenamiento de pesos: VixoStudio ha empaquetado y renombrado los pesos cuantizados y el proyector de vision para integrarlos en su linea WinVLM, orientada a dispositivos con recursos limitados (moviles de gama media con 8 GB de RAM).

El modelo admite entrada multimodal (imagen y texto) y esta pensado como "capa de vision" dentro de un flujo de dos etapas: primero describe o transcribe la imagen, y el texto resultante se pasa a una modelo textual de la linea WinLLM. La cuantizacion Q4_K_M del modelo principal ocupa 2,32 GiB y el proyector de vision en F16 ocupa 811,80 MiB, para un total de aproximadamente 3,11 GiB.

Su relevancia actual es limitada: se trata de un empaquetado de terceros de un modelo abliterado sin mejoras de calidad verificadas, con 0 descargas y 0 likes en el momento de la consulta, y con un contexto declarado muy reducido (2048 tokens recomendados, 4096 maximos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3) con torre de vision CLIP y proyector `gemma3`; cuantizacion GGUF para llama.cpp |
| Parametros totales | 4.300.079.472 (~4,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens recomendados; maximo 4096 |
| Tipos de cuantizacion | Q4_K_M para el modelo principal; F16 para el proyector de vision (mmproj); imatrix |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | GGUF (archivo principal `general.architecture=gemma3`, file_type=15; mmproj con `general.architecture=clip`, `clip.projector_type=gemma3`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Gemma 3 4B: un transformer denso de 4,3B parametros deGoogle DeepMind combinado con una torre de vision CLIP y un proyector de tipo `gemma3` (439 tensores). La parte textual fue sometida a "abliteration" por mlabonne para reducir rechazos plantilla, y VixoStudio ha publicado el resultado en GGUF sin modificar los pesos. El proyector de vision proviene del modelo oficial y su SHA-256 coincide byte a byte con el `mmproj-model-f16.gguf` de `ggml-org/gemma-3-4b-it-GGUF` (y de `google/gemma-3-4b-it`), lo que confirma que la abliteracion solo afecto a la parte textual.

No hay datos disponibles sobre composicion del dataset de entrenamiento, numero de tokens, ni sobre si hubo RLHF, DPO o cualquier otro proceso de alineacion posterior en el modelo base. Tecnicamente, el empaquetado se apoya en `libmtmd` (llama.cpp v1.2.0) con `PROJECTOR_TYPE_GEMMA3`, procesamiento de imagenes con los tokens especiales `start_of_image` / `end_of_image` y plantilla de chat `gemma` (`start_of_turn` / `end_of_turn`). Se descarto publicar un proyector Q8_0 porque provocaba cierres anormales de llama.cpp al codificar imagenes en pruebas en PC.

## Capacidades

- Generacion de texto y conversacion multi-turno en el formato de chat de Gemma 3.
- Analisis de imagenes: fotografias, capturas de pantalla, documentos y recibos.
- Descripcion de imagenes y transcripcion de texto visible (OCR segun la model card).
- Flujo multimodal imagen-texto-a-texto (pipeline `image-text-to-text`).
- Modo texto puro sin proyector de vision (llama-cli / llama-server con el mismo archivo principal).
- Reduccion de rechazos plantilla por ser base abliterada (no garantiza ausencia de contenido inapropiado).
- Soporte de servidor HTTP compatible con OpenAI mediante llama-server.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni vision con video.

## Casos de uso

- Clasificacion y descripcion de imagenes en dispositivos moviles de gama media: con 8 GB de RAM y un modelo Q4_K_M de 2,32 GiB, se puede ejecutar localmente con llama.cpp para describir fotos o capturas sin conexion.
- OCR ligero de tickets y recibos: la model card menciona explicitamente recibos y documentos como entradas; el modelo genera el texto reconocido que luego puede pasar a un modelo textual para extraccion de campos.
- Transcripcion de capturas de pantalla en aplicaciones de productividad: al cargar el mmproj F16 y enviar una captura, el modelo transcribe el texto visible; util como paso previo a un indice o resumen.
- Accesibilidad en telefono: descripcion de imagenes para usuarios con discapacidad visual a traves de un servidor llama-server local expuesto por `--port 8080`.
- Prototipado rapido de pipelines VLM con interfaz compatible OpenAI: llama-server con `--jinja` expone una API HTTP que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Evaluacion de modelos abliterados: util como referencia para medir el impacto de la abliteracion en calidad de vision-lenguaje, aprovechando que el proyector coincide con el oficial de Gemma 3 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM recomendada: 8 GB (minimo ~6,5 GB); en dispositivos de 6 GB el autor recomienda WinVLM Glint 1.0 (SmolVLM-500M-Instruct).
- Tamano en disco/memoria: ~3,11 GiB totales (2,32 GiB modelo Q4_K_M + 811,80 MiB mmproj F16).
- GPU: no se detallan GPU especificas; llama.cpp con `-ngl auto` permite descargar capas a GPU compatible con CUDA/Metal/Vulkan.
- Cabe en GPU de consumo gracias a la cuantizacion Q4_K_M, aunque el autor esta orientado a CPUs de moviles; no hay mediciones publicadas de latencia ni throughput.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server` con `--mmproj`, `llama-cli` en modo texto), Ollama no se menciona explicitamente; no se documenta soporte para vLLM ni TGI.
- Contexto: 2048 tokens por defecto (una imagen Gemma 3 ocupa 256 tokens); ampliable a 4096 con `-c 4096` si hay RAM libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WinVLM Vela 1.0 (este) | 4,3B | 2048 (max 4096) | Gemma Terms | GGUF en HF, 0 descargas |
| WinVLM Lumen 1.0 (linea del mismo autor) | ~2,2B (base SmolVLM2-2.2B) | no disponible | no disponible | misma linea WinVLM, para gama media |
| WinVLM Glint 1.0 (linea del mismo autor) | ~0,5B (base SmolVLM-500M-Instruct) | no disponible | no disponible | misma linea WinVLM, para dispositivos de ~2 GB RAM |
| google/gemma-3-4b-it (original) | 4,3B | 128K en la version oficial | Gemma Terms | ampliamente disponible; mayor contexto que esta variante |
| mlabonne/gemma-3-4b-it-abliterated (base) | 4,3B | el de Gemma 3 4B | Gemma Terms | disponible en HF |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo afinado: calidad y comportamiento corresponden a la base Gemma 3 4B abliterada.
- La abliteracion reduce rechazos plantilla pero no garantiza ausencia de contenido inexacto, sesgado o inapropiado.
- Contexto muy limitado (2048 tokens recomendados) frente a los 128K de la variante oficial de Gemma 3 4B.
- Idiomas documentados solo ruso e ingles; no hay soporte declarado para castellano.
- Licencia Gemma Terms of Use: impone condiciones de uso comercial y de redistribucion; revisar el enlace de terminos antes de uso en produccion.
- El proyector Q8_0 no se publica porque provocaba fallos de llama.cpp al codificar imagenes en pruebas en PC.
- Riesgo de alucinacion estandar en tareas OCR y descripcion de imagenes no verificable sin benchmarks publicados.
- Repositorio recien creado (2026-12-29) con 0 descargas y 0 likes; sin validacion comunitaria.
- Requiere `--jinja` si no hay plantilla de chat embebida en el GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/VixoStudio/WinVLM-Vela-1.0-GGUF
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/mlabonne/gemma-3-4b-it-abliterated
- Repositorio GGUF de origen (bartowski): https://huggingface.co/bartowski/mlabonne_gemma-3-4b-it-abliterated-GGUF
- Repositorio oficial GGUF de Gemma 3 4B (ggml-org): https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Modelo oficial Gemma 3 4B: https://huggingface.co/google/gemma-3-4b-it
