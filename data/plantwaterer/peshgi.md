# plantwaterer/peshgi

## Resumen

peshgi (𒉾𒄑𒄀) es un adaptador de tipo low-rank publicado por el usuario plantwaterer sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo independiente: el repositorio contiene únicamente un update de bajo rango de 3,3 GB (`peshgi_update.safetensors`) y una cabeza lineal de 26 vías (`peshgi_head.safetensors`), mientras que los pesos base se descargan en tiempo de ejecución desde el repositorio de Qwen en una revisión fijada. El sistema resultante responde preguntas de elección múltiple sobre imágenes devolviendo una probabilidad para cada opción, sin decodificar texto.

La peculiaridad arquitectónica es que se trata de un sistema de dos modelos: en cada petición un OCR (PP-OCRv5 en su variante mobile, unos 20 MB en total, de PaddlePaddle) lee las imágenes y el texto extraído se inyecta en el prompt antes de la pregunta. Además, el adaptador es una media ponderada de siete fine-tunes distintos del modelo base, con pesos 0,1 y 0,3 asignados a dos de ellos que fueron entrenados con el texto OCR en el prompt.

Es relevante para quienes necesitan un clasificador visual de elección múltiple con salida calibrada (probabilidades por opción) en lugar de generación libre, con la ventaja de que la licencia Apache-2.0 permite uso comercial. La atención es no causal en las capas de atención completa del modelo base, un detalle crítico: con atención causal estándar el modelo da respuestas distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (capas de atención completa + capas recurrentes Gated DeltaNet) del base Qwen3.8-27B, con adaptador low-rank y cabeza lineal de 26 vías |
| Parametros totales | No disponible (el adaptador ocupa 3,3 GB; los pesos base no se incluyen en el repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia en bf16 para el base, cabeza en fp32) |
| Idiomas soportados | No disponible (el OCR de reconocimiento es `en_PP-OCRv5_mobile_rec`, orientado a inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (update y cabeza); los pesos base se descargan desde el Hub en la revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida en la que conviven capas de atención completa con capas recurrentes Gated DeltaNet. Sobre ese base, peshgi aplica un update de bajo rango obtenido como media ponderada de siete fine-tunes, más una cabeza lineal de 26 salidas que se aplica sobre el estado oculto del último token del prompt. No hay decodificación: la respuesta es directamente la salida de la cabeza, y los logits de las letras no se utilizan.

El entrenamiento incorpora dos elementos no opcionales. Primero, el texto OCR se antepone al prompt con el prefijo `Text found in the image by OCR (may contain errors):`, con líneas ordenadas de arriba abajo en bandas de 12 píxeles y luego de izquierda a derecha, hasta 60 líneas y 1.200 caracteres por imagen. Segundo, la atención en las capas de atención completa es bidireccional (cada token atiende a todos los tokens del prompt), mientras que las capas Gated DeltaNet permanecen causales; el motor registra esta función de atención en la interfaz de transformers y la ejecuta sobre PyTorch SDPA. El pensamiento está desactivado (`enable_thinking=False`).

## Capacidades

- Respuesta a preguntas de elección múltiple sobre imágenes, con una probabilidad asociada a cada opción (hasta 26 vías en la cabeza).
- Lectura de texto en imágenes mediante OCR integrado (PP-OCRv5 mobile, detección y reconocimiento en inglés), con filtrado por puntuación de reconocimiento mínima de 0,5.
- Procesamiento de imágenes a resolución nativa hasta 1.638.400 píxeles por imagen (límite del banco de pruebas; el límite del procesador base se eleva a ese valor).
- Soporte de múltiples imágenes por petición, con el texto OCR de cada una etiquetado como `[image 1]`, `[image 2]`, etc.
- Modo de opciones dibujadas en la imagen: cuando la fila lo indica, las líneas de opciones se omiten del prompt.
- Soporte de prefijo de lectura (read-out prefix) añadido tras la cabecera del asistente.
- No dispone de generación de texto libre, tool calling, razonamiento multi-paso ni capacidades de agente según la información disponible.

## Casos de uso

- Clasificación visual de documentos: el sistema lee el texto de un escaneo con el OCR y devuelve la probabilidad de cada categoría documental (factura, contrato, recibo, etc.), aprovechando la salida calibrada por opción en lugar de una etiqueta única.
- Control de calidad en líneas de producción: dada una imagen de una pieza, responder preguntas de elección múltiple sobre su estado (correcta, defectuosa, requiere revisión) con probabilidades que permiten fijar umbrales de rechazo automático.
- Moderación de contenido visual: clasificar imágenes en categorías predefinidas con una distribución de probabilidad que facilita la revisión humana de los casos limítrofes (probabilidad máxima baja).
- Asistencia a la accesibilidad: responder preguntas de elección múltiple sobre el contenido de una imagen (por ejemplo, qué objeto está más cerca de la cámara) para sistemas de descripción asistida.
- Evaluación de modelos en suites de visión: el propio repositorio está diseñado para ejecutarse sobre el banco de pruebas público `decision-index suite rebuild --vision`, por lo que sirve como motor evaluable en comparativas de razonamiento visual.
- Triaje de imágenes médicas o técnicas con texto: al combinar OCR y clasificación visual, puede extraer el texto de un informe o etiqueta y responder preguntas de elección múltiple sobre su contenido en un solo paso.
- Enrutamiento en pipelines multimodales: usar la distribución de probabilidad de la cabeza para decidir si una imagen necesita procesamiento adicional (por ejemplo, derivar a un modelo generativo cuando la confianza es baja).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la media de fine-tunes fue seleccionada y medida con el texto OCR en el prompt, y que todas las cifras de la tarjeta corresponden al sistema de dos modelos juntos, pero no se incluyen valores numéricos de MMLU, HumanEval, GSM8K ni de suites de visión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 3,3 GB y los pesos base de Qwen3.8-27B se cargan en bf16, por lo que se requiere una GPU con memoria suficiente para el modelo base completo más el OCR (unos 20 MB adicionales).
- GPU recomendadas: no disponibles en la información proporcionada; el motor permite seleccionar dispositivo con `--option device=cuda:1`, lo que sugiere soporte multi-GPU.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño real del base Qwen3.8-27B, que no se especifica.
- Opciones de despliegue: el motor propio `decision_index` (paquete `peshgi.py`) con `uv`, PyTorch SDPA y PaddlePaddle GPU wheel; requiere Linux x86_64 y `uv`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras; la model card indica que el tiempo de OCR forma parte de cada cifra de latencia, pero no publica valores.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoría (clasificadores visuales de elección múltiple o adaptadores sobre Qwen3.8-27B) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo no es autónomo: requiere descargar los pesos base de Qwen y los dos modelos OCR de PaddlePaddle en revisiones fijadas; sin ellos el adaptador no funciona.
- La atención no causal es obligatoria: con atención causal estándar el modelo produce respuestas distintas, lo que impide usarlo con pilas de inferencia convencionales sin adaptación.
- El OCR puede introducir errores en el prompt (la propia tarjeta advierte "may contain errors"); textos con baja puntuación de reconocimiento se descartan, lo que puede eliminar información relevante.
- El reconocimiento OCR es en inglés (`en_PP-OCRv5_mobile_rec`), lo que limita el uso con imágenes en otros idiomas.
- Solo responde elección múltiple con hasta 26 opciones; no genera texto libre ni admite tool calling.
- El pensamiento está desactivado, por lo que no hay razonamiento explícito multi-paso.
- Riesgo de alucinación en la clasificación: al no decodificar texto, la salida es una distribución de probabilidad que puede ser plana o errónea sin señal de abstención.
- La licencia Apache-2.0 permite uso comercial, pero las licencias de los componentes descargados (Qwen y PaddlePaddle) deben verificarse por separado.
- Requiere Linux x86_64, `uv` y una GPU; no se documenta soporte para CPU ni para otros sistemas operativos.
- El repositorio tiene 71 descargas y 0 likes, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/plantwaterer/peshgi
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Decision Index (motor de visión): https://github.com/apolinario/decision-index
- PP-OCRv5 (PaddleOCR): https://github.com/PaddlePaddle/PaddleOCR
- Modelo OCR de detección: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- Modelo OCR de reconocimiento: https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec
