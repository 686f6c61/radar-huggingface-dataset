# tencent/WeMM-Video-2B-GGUF

## Resumen

WeMM-Video-2B-GGUF es la versión cuantizada en formato GGUF (receta Q4_K_M) del modelo multimodal WeMM-Video-2B, desarrollado por Tencent. Se trata de un modelo bilingüe chino-inglés orientado a la comprensión y el razonamiento conjunto de audio y vídeo: acepta texto, imágenes, audio y vídeo como entrada y genera respuestas en texto. La relevancia de este repositorio concreto radica en que empaqueta el modelo en tres ficheros GGUF (modelo de lenguaje, codificador visual y codificador de audio) para su ejecución en el runtime nativo de WeMM, lo que facilita el despliegue en entornos con recursos limitados.

El modelo base emplea una arquitectura de tipo `qwen3_5` (según los tags del repositorio) con aproximadamente 1.070 millones de parámetros reales en el checkpoint de safetensors, aunque la nomenclatura comercial del modelo lo etiqueta como "2B". Incorpora codificadores separados para visión y audio junto con proyectores que alinean esas modalidades con el espacio del modelo de lenguaje.

La versión GGUF está pensada para el runtime nativo de WeMM-Video (con soporte de offload a CUDA) y no para los runners GGUF convencionales como llama.cpp u Ollama, dado que el pipeline es `video-text-to-text` con código personalizado. Su licencia Apache 2.0 y su tamaño compacto lo hacen atractivo para prototipado de aplicaciones de análisis audiovisual en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoder de visión, encoder de audio y proyectores; familia `qwen3_5` (según tags) |
| Parametros totales | 1.070.382.088 (safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (tensores seleccionados de atención y entrada/salida en BF16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres ficheros: `language.gguf`, `mmproj.gguf`, `audio.gguf`) |

## Arquitectura y entrenamiento

WeMM-Video es una familia multimodal que combina un modelo de lenguaje con codificadores especializados para visión y audio. En el bundle GGUF, el modelo de lenguaje, el tokenizador y la plantilla de chat se empaquetan en `language.gguf` (2,34 GiB), el codificador visual y su proyector en `mmproj.gguf` (0,62 GiB), y el codificador de audio y su proyector en `audio.gguf` (1,99 GiB). La receta Q4_K_M mantiene ciertos tensores de atención y de entrada/salida en BF16 para preservar precisión; el alcance exacto se documenta en `scope.json` y `manifest.json` del repositorio.

El modelo soporta dos modos de decodificación: "Thinking" (razonamiento explícito) e "Instruct" (respuesta directa), cada uno con parámetros de muestreo recomendados distintos según la modalidad de entrada (vídeo silencioso, vídeo con audio, imagen, texto o audio solo). No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El informe técnico asociado es arXiv:2611.26409.

## Capacidades

- Comprensión de vídeo: descripción de escenas y eventos a partir de fotogramas, con control del número máximo de fotogramas (`--max-frames`).
- Comprensión audiovisual conjunta: procesamiento simultáneo de fotogramas y banda sonora original (`--video-audio`) para tareas como describir la escena y resumir el habla.
- Comprensión de imágenes: descripción y análisis de contenido visual.
- Comprensión de audio: transcripción de habla y análisis de contenido sonoro.
- Razonamiento multimodal en modo "Thinking" con decodificación de cadena de pensamiento.
- Generación de texto y razonamiento puro en modo texto.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo "Thinking" habilita razonamiento interno, pero no se documenta orquestación de agentes.

## Casos de uso

- Análisis de reuniones grabadas en vídeo: el modelo puede recibir los fotogramas y la pista de audio de una reunión y generar un resumen de lo tratado y de lo dicho, gracias al modo `--video-audio` que combina ambas modalidades.
- Transcripción y descripción de material de archivo: digitalización de grabaciones históricas o documentales donde se necesita tanto la descripción visual como la transcripción del habla (por ejemplo, el ejemplo de la model card con el vídeo del Apolo 11).
- Moderación de contenido audiovisual: análisis de vídeos subidos por usuarios para describir escenas y detectar contenido relevante, ejecutándose en local con el runtime nativo sin enviar datos a servicios externos.
- Asistencia a personas con discapacidad visual: descripción en tiempo casi real de escenas de vídeo o imágenes mediante `--video` o `--image`, con la ventaja de un modelo de tamaño reducido que puede ejecutarse en hardware modesto.
- Procesamiento de audio para accesibilidad: transcripción de grabaciones de voz o podcasts en inglés o chino usando `--audio`, con la posibilidad de encadenar la salida a otros sistemas de texto.
- Prototipado e investigación en comprensión audiovisual: al ser un modelo compacto (~1B parámetros reales) con licencia Apache 2.0, sirve como base para experimentos académicos y para fine-tuning sobre dominios específicos sin restricciones de uso comercial.
- Análisis de contenido educativo o divulgativo en vídeo: resumen automático de clases o tutoriales combinando la descripción visual y la transcripción del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para WeMM-Video-2B en la información disponible. La model card remite a los resultados de evaluación de WeMM-Video-35B-A3B para la comparativa del informe técnico, pero no incluye cifras propias de este modelo.

## Requisitos de hardware

- Tamaño total del bundle GGUF: aproximadamente 4,95 GiB (2,34 + 0,62 + 1,99 GiB), más overhead del runtime.
- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del bundle, cabría en GPUs consumer con 8 GB o más si se carga todo en memoria, aunque el runtime nativo permite offload a CUDA y ejecución en CPU.
- El runtime nativo dispone de una instalación CPU (`native/install-cpu/bin`) y soporte de offload a CUDA según la guía del repositorio.
- GPUs recomendadas: no disponible en la información proporcionada.
- Opciones de despliegue: runtime nativo de WeMM-Video (`native/run_hf.py`), que descarga los tres componentes desde el Hub. No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoría (comprensión audiovisual de ~1-2B parámetros). La model card solo referencia la variante mayor WeMM-Video-35B-A3B de la misma familia.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| WeMM-Video-2B-GGUF | ~1,07B (safetensors) | no disponible | Apache 2.0 | GGUF |
| WeMM-Video-35B-A3B | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible en esta ficha |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en descripciones de escenas ambiguas o audio con ruido.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo base en BF16, aunque se protegen tensores seleccionados de atención y entrada/salida.
- El bundle requiere el runtime nativo de WeMM-Video; no es directamente utilizable en llama.cpp, Ollama u otros runners GGUF estándar, lo que limita la portabilidad.
- Es necesario mantener los tres ficheros GGUF (`language.gguf`, `mmproj.gguf`, `audio.gguf`) en la misma revisión del Hub para evitar incompatibilidades.
- Licencia Apache 2.0 permite uso comercial, pero los componentes de terceros incluidos siguen sujetos a sus propios términos, detallados en el LICENSE del repositorio de GitHub.
- No se documentan sesgos específicos del modelo en la información disponible.
- Longitud de contexto no documentada, lo que dificulta planificar tareas con entradas audiovisuales largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tencent/WeMM-Video-2B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Video-2B
- Colección WeMM-Video en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Guía del runtime nativo: https://github.com/Tencent/WeMM-Video/blob/main/native/README.md
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
- Evaluación de WeMM-Video-35B-A3B: https://huggingface.co/tencent/WeMM-Video-35BA3B#evaluation
