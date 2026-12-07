# plantwaterer/glires

## Resumen

Glires es un adaptador de decisión visual construido sobre Qwen/Qwen3.8-27B, publicado por el usuario plantwaterer en Hugging Face bajo licencia Apache-2.0. No es un modelo generativo al uso: responde preguntas de elección múltiple sobre imágenes devolviendo una distribución de probabilidad sobre las opciones disponibles, en lugar de decodificar texto libre. Se distribuye como un update de bajo rango (2,3 GB) más una cabeza lineal de 26 vías, y requiere descargar los pesos base de Qwen en una revisión fijada.

El sistema combina dos modelos: un motor OCR (PP-OCRv5 en tamaño mobile, unos 20 MB) que extrae el texto de cada imagen y lo inserta en el prompt, y el modelo base con el adaptador aplicado. La respuesta se obtiene de una única pasada forward en bf16, leyendo la cabeza en fp32 sobre el hidden state del último token del prompt. No hay decodificación de letras ni uso de logits del vocabulario.

Es relevante porque ejemplifica un patrón emergente: adaptar un LLM grande a una tarea de decisión cerrada con evaluación probabilística calibrada, en lugar de generación abierta. El contexto de Qwen3.8-27B y su arquitectura híbrida (atención completa más capas recurrentes Gated DeltaNet) condicionan el diseño del motor, que modifica el patrón de atención para que sea bidireccional en las capas de atención completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bajo rango sobre Qwen3.8-27B (transformer híbrido con capas de atención completa y capas recurrentes Gated DeltaNet) más cabeza lineal de 26 vías |
| Parametros totales | No disponible (el adaptador ocupa 2,3 GB; los pesos base no se incluyen en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | No disponible (inferencia en bf16 para el modelo y fp32 para la cabeza) |
| Idiomas soportados | No disponible (el OCR de reconocimiento incluido es en inglés: `en_PP-OCRv5_mobile_rec`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`glires_update.safetensors`, `glires_head.safetensors`) más script de motor `glires.py` |

## Arquitectura y entrenamiento

Glires es una media ponderada de cinco fine-tunes de Qwen/Qwen3.8-27B. El repositorio guarda los updates de esos cinco fine-tunes por separado (2,3 GB) y una cabeza lineal de 26 salidas cuya lectura sobre el último token del prompt constituye la respuesta. La media se seleccionó y midió con el pipeline OCR activado, de modo que el sistema está pensado para ejecutarse siempre con el texto OCR inyectado en el prompt. Uno de los cinco fine-tunes (peso 0,375 en la media) se entrenó con ese texto presente.

El motor impone dos modificaciones sobre el comportamiento estándar del base. Primero, en las capas de atención completa todos los tokens del prompt atienden a todos los tokens del prompt (atención bidireccional), mientras que las capas recurrentes Gated DeltaNet permanecen causales; el modelo se entrenó así y la atención causal estándar produce respuestas distintas. Segundo, la respuesta no se decodifica: la cabeza lee el hidden state del último token del prompt. El pipeline incluye OCR PP-OCRv5 mobile (detección y reconocimiento en inglés, Apache-2.0, de PaddlePaddle), con detección hasta 960 píxeles en el lado largo, líneas con score de reconocimiento mínimo 0,5, ordenadas en bandas de 12 píxeles y luego de izquierda a derecha, con un máximo de 60 líneas y 1.200 caracteres por imagen. No se han publicado detalles sobre volumen de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas de elección múltiple sobre imágenes, devolviendo una probabilidad por opción en lugar de texto generado.
- Lectura de texto en imágenes mediante OCR integrado (inglés) e incorporación de ese texto al prompt antes de la pregunta.
- Procesamiento de imágenes a resolución nativa hasta 1.638.400 píxeles por imagen (el kit reescala las mayores).
- Soporte de preguntas cuyas opciones están dibujadas en la propia imagen (se omiten las líneas de opciones en el prompt).
- Soporte de prefijos de lectura (read-out prefix) añadidos tras la cabecera del asistente.
- Modo thinking desactivado de forma explícita (`enable_thinking=False`).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido habitual: la salida es una distribución sobre opciones fijas.
- Capacidades multilingües: no disponibles; el reconocimiento OCR incluido es solo en inglés.

## Casos de uso

- Evaluación automática de preguntas visuales de opción múltiple: el modelo devuelve probabilidades por opción, lo que permite medir calibración y confianza además de la respuesta elegida, útil en suites de evaluación de visión.
- Clasificación de documentos escaneados con texto: el OCR extrae el contenido y el adaptador decide entre categorías predefinidas (tipo de documento, presencia de campos, validez), aprovechando que el texto va en el prompt.
- Verificación de capturas de pantalla en control de calidad: dado un pantallazo de una aplicación, decidir entre opciones como "error visible", "estado correcto" o "carga incompleta", con probabilidad asociada para umbralizar revisiones manuales.
- Triaje de imágenes en pipelines de datos: descartar o etiquetar imágenes según una pregunta cerrada (por ejemplo, "¿contiene una persona?") usando la probabilidad como criterio de confianza.
- Asistencia a accesibilidad: responder preguntas cerradas sobre el contenido de una imagen para generar descripciones o alertas, con la ventaja de que el OCR aporta el texto que un modelo puramente visual podría perder.
- Investigación sobre adaptadores de decisión: servir como referencia reproducible de cómo convertir un LLM grande en un clasificador probabilístico de 26 vías mediante media de fine-tunes y cabeza lineal, comparando con enfoques de generación libre.
- Automatización de encuestas o formularios con imagen: decidir entre opciones predefinidas a partir de una fotografía y su texto, devolviendo una distribución que permite detectar casos ambiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; requiere cargar Qwen3.8-27B en bf16 (los pesos base se descargan aparte) más el adaptador de 2,3 GB y la cabeza en fp32, además del OCR (unos 20 MB). El tamaño del base condiciona el requisito, que no se detalla en la información.
- GPU recomendadas: no disponibles de forma explícita; el motor usa PyTorch SDPA y permite seleccionar dispositivo con `--option device=cuda:1`. Por el tamaño del base, se orienta a GPU de datacenter (A100, H100) más que a consumer.
- Cabeza en consumer GPU: no disponible; el base de 27B en bf16 excede la VRAM de las GPU consumer habituales.
- Opciones de despliegue: motor propio `decision_index` con `glires.py`, ejecutado con `uv` y Python 3.12 sobre Linux x86_64. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras; la model card indica que el tiempo de OCR forma parte de toda cifra de latencia, pero no publica valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glires | No disponible (base 27B + adaptador 2,3 GB) | No disponible | Elección múltiple visual con probabilidades | Apache-2.0 | Hugging Face, requiere descargar base y OCR |
| Qwen/Qwen3.8-27B | 27B (según nombre) | No disponible | Generación multimodal general | No disponible en la información | Hugging Face |
| PP-OCRv5 mobile | Unos 20 MB | No aplica | OCR (detección y reconocimiento) | Apache-2.0 | Hugging Face / PaddlePaddle |

No se dispone de datos de benchmarks ni de otros adaptadores de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- El sistema depende de tres componentes no opcionales (texto OCR en el prompt, atención bidireccional en capas completas y cabeza lineal); ejecutarlo de otra forma produce respuestas distintas.
- El OCR incluido reconoce solo inglés; texto en otros idiomas puede degradar la decisión.
- El OCR puede introducir errores en el prompt (la propia model card lo advierte), lo que afecta a preguntas que dependan del texto de la imagen.
- La salida está limitada a 26 opciones; no es un modelo generativo y no produce texto libre.
- Requiere Linux x86_64, `uv` y descarga de pesos base y modelos OCR en revisiones fijadas; no es un despliegue autónomo de un único archivo.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluación en benchmarks; la calibración de las probabilidades no está documentada.
- Licencia Apache-2.0 para los pesos y el código del repositorio, pero los pesos base y el OCR tienen sus propias licencias y deben respetarse por separado.
- El repositorio tiene 60 descargas y 0 likes, sin validación comunitaria amplia; úsese con cautela en producción.

## Enlaces

- Hugging Face: https://huggingface.co/plantwaterer/glires
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Decision Index (kit y motor): https://github.com/apolinario/decision-index
- PP-OCRv5 (PaddleOCR): https://github.com/PaddlePaddle/PaddleOCR
- Modelo OCR de detección: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- Modelo OCR de reconocimiento: https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec
