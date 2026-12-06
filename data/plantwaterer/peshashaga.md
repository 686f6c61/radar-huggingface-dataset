# plantwaterer/peshashaga

## Resumen

peshashaga es un sistema de respuesta a preguntas de opción múltiple sobre imágenes desarrollado por el usuario plantwaterer. No se trata de un modelo único, sino de una composición de tres piezas: un promedio ponderado de ocho fine-tunes de Qwen/Qwen3.8-27B (almacenado como una actualización de bajo rango de 3,7 GB), una cabeza lineal de 26 vías que produce directamente la respuesta, y un motor de visión OCR basado en PP-OCRv5 de PaddlePaddle que lee el texto de las imágenes antes de pasarlo al modelo de lenguaje.

El modelo resuelve una tarea muy concreta: dada una pregunta con opciones etiquetadas y una o varias imágenes, devolver una probabilidad para cada opción en lugar de generar texto libre. Para ello emplea una disposición de prompt tipo sándwich (pregunta y opciones antes y después de las imágenes), atención bidireccional completa en las capas de atención del modelo base y una cabeza de clasificación que se aplica sobre el estado oculto del último token del prompt.

Es relevante por su enfoque poco habitual: en lugar de decodificar letras, utiliza una cabeza lineal de 26 salidas, y combina OCR externo con un LLM multimodal para tareas de decisión visual. El repositorio tiene 88 descargas y 0 likes, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (capas de atención completa y capas recurrentes Gated DeltaNet) sobre Qwen/Qwen3.8-27B, con cabeza lineal de 26 vías y OCR PP-OCRv5 mobile |
| Parametros totales | No disponible (el modelo base Qwen/Qwen3.8-27B no se copia en el repo; la actualización almacenada ocupa 3,7 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la inferencia se ejecuta en bf16 según la model card) |
| Idiomas soportados | No disponible (el OCR de reconocimiento es el modelo inglés `en_PP-OCRv5_mobile_rec`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`peshashaga_update.safetensors`, `peshashaga_head.safetensors`) más código Python (`peshashaga.py`) |

## Arquitectura y entrenamiento

peshashaga es un promedio ponderado de ocho fine-tunes del modelo base Qwen/Qwen3.8-27B. Las actualizaciones de los ocho fine-tunes se conservan por separado en un único fichero de bajo rango de 3,7 GB, y los pesos del promedio son 0,077, 0,231 y 0,231 para tres de ellos (los entrenados con texto OCR en el prompt); el resto de pesos no se detalla en la información disponible. Sobre el modelo promediado se aplica una cabeza lineal de 26 salidas cuyo resultado sobre el estado oculto del último token del prompt constituye la respuesta; no se decodifica texto ni se usan los logits de las letras.

La arquitectura del modelo base combina capas de atención completa con capas recurrentes Gated DeltaNet. En las capas de atención completa, todos los tokens del prompt atienden a todos los tokens del prompt (atención bidireccional), mientras que las capas recurrentes permanecen causales. El motor registra la función de atención en la interfaz de transformers y la ejecuta sobre PyTorch SDPA. El sistema incorpora además un OCR PP-OCRv5 en tamaño mobile (detección `PP-OCRv5_mobile_det` y reconocimiento inglés `en_PP-OCRv5_mobile_rec`, unos 20 MB en total) que lee cada imagen a su tamaño original, con el detector trabajando hasta 960 píxeles en el lado largo, conserva líneas con puntuación de reconocimiento de al menos 0,5, las ordena de arriba abajo en bandas de 12 píxeles y de izquierda a derecha, con un máximo de 60 líneas y 1.200 caracteres por imagen. No se detalla el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Respuesta a preguntas de opción múltiple sobre imágenes, devolviendo una distribución de probabilidad sobre las opciones etiquetadas (A, B, ...) hasta 26 vías.
- Lectura de texto en imágenes mediante OCR integrado (PP-OCRv5 mobile), con el texto incorporado al prompt tras las imágenes.
- Procesamiento de múltiples imágenes por petición, con el texto OCR de cada una etiquetado por índice.
- Toma de decisiones visuales: comparación de objetos, atributos, posiciones relativas y otras cuestiones de elección múltiple.
- Soporte de prompt con plantilla de chat del modelo base y disposición sándwich (pregunta y opciones antes y después de las imágenes).
- Capacidades multilingües: no disponibles (el reconocimiento OCR incluido es específicamente inglés).
- No se menciona soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Evaluación automatizada de comprensión visual: el modelo puede emplearse como componente de un banco de pruebas que mide la capacidad de un LLM multimodal para elegir la respuesta correcta entre varias opciones sobre una imagen, devolviendo probabilidades calibradas en lugar de texto libre.
- Clasificación de documentos escaneados: gracias al OCR integrado, puede responder preguntas de elección múltiple sobre formularios, facturas o tickets, usando el texto extraído como contexto adicional al prompt.
- Control de calidad en líneas de inspección: dado un par de imágenes de producto, el modelo puede decidir qué opción describe mejor el defecto o la categoría, con una cabeza de 26 salidas que cubre etiquetas predefinidas.
- Asistencia a personas con discapacidad visual: el sistema puede responder preguntas de elección múltiple sobre el entorno (por ejemplo, qué objeto está más cerca) usando la imagen de una cámara y devolviendo la opción más probable.
- Moderación de contenido visual: clasificación de imágenes en categorías predefinidas mediante preguntas de opción múltiple, aprovechando la salida probabilística para fijar umbrales de decisión.
- Investigación en alineación y evaluación de modelos: el diseño de promedio de fine-tunes y cabeza lineal permite estudiar cómo se combinan especializaciones y cómo se comporta la atención bidireccional en tareas de decisión.
- Automatización de encuestas y tests visuales: integración en pipelines que presentan una imagen y varias respuestas posibles, registrando la distribución de probabilidad para análisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen/Qwen3.8-27B se ejecuta en bf16 sobre `cuda:0` según la model card, lo que requiere una GPU con memoria suficiente para el modelo base completo más el OCR (unos 20 MB adicionales).
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU compatible con PaddlePaddle GPU y PyTorch SDPA en bf16.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el motor propio `decision_index` con el engine `peshashaga:Engine`, instalado mediante `uv` en Linux x86_64; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que el tiempo de OCR forma parte de cada cifra de latencia, pero no proporciona valores.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (respuesta a preguntas de opción múltiple sobre imágenes con cabeza de clasificación).

## Limitaciones y advertencias

- El sistema depende de cuatro componentes no opcionales (disposición sándwich del prompt, texto OCR en el prompt, atención bidireccional en las capas de atención completa y la cabeza lineal); usar el modelo base con atención causal estándar produce respuestas distintas.
- El OCR incluido es el modelo de reconocimiento inglés (`en_PP-OCRv5_mobile_rec`), por lo que el texto en otros idiomas puede no reconocerse correctamente.
- El texto OCR puede contener errores y se incorpora al prompt tal cual; la model card advierte explícitamente de esta posibilidad.
- Solo se conservan líneas con puntuación de reconocimiento de al menos 0,5 y se truncan a 60 líneas y 1.200 caracteres por imagen, lo que puede perder información en imágenes con mucho texto.
- El modelo base no se incluye en el repositorio: se descarga desde el Hub en una revisión fijada, lo que introduce dependencia de red y de disponibilidad del repositorio de Qwen.
- El motor requiere Linux x86_64 y `uv`, y descarga la wheel GPU de PaddlePaddle; no se documenta soporte para otros sistemas operativos.
- No se detallan sesgos conocidos, riesgos de alucinación específicos ni restricciones adicionales de licencia más allá de Apache-2.0.
- El repositorio tiene muy poca tracción (88 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la validación comunitaria es limitada.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/plantwaterer/peshashaga)
- [Modelo base Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Decision Index (repositorio del motor)](https://github.com/apolinario/decision-index)
- [PaddleOCR (PP-OCRv5)](https://github.com/PaddlePaddle/PaddleOCR)
- [PP-OCRv5 mobile det](https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det)
- [en_PP-OCRv5_mobile_rec](https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec)
