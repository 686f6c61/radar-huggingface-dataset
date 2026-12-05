# plantwaterer/peshigigunu

## Resumen

peshigigunu es un modelo de visión-lenguaje especializado en responder preguntas de opción múltiple sobre imágenes, desarrollado por el usuario plantwaterer. No es un modelo entrenado desde cero, sino una fusión (merge) de pesos: parte de Qwen3.8-27B y le suma el delta completo de Rover00/WeMM-Decision más la mitad del delta de plantwaterer/peshashaga, ambos fine-tunes del mismo modelo base. El resultado es un modelo de 27.356 millones de parámetros en bf16 que responde con una probabilidad por cada opción en lugar de generar texto libre.

Su rasgo más distintivo es que no es un único modelo en ejecución, sino un sistema de dos piezas. Por cada petición, un motor OCR (PP-OCRv5 en su variante móvil, unos 20 MB) lee primero el texto de las imágenes y lo inyecta en el prompt como "estado"; después el modelo de 27B procesa imágenes más ese texto y produce una distribución de probabilidad sobre los códigos de respuesta A, B, C, etc., mediante una matriz de lectura (readout) de 255 filas.

Es relevante para quien necesite un componente de decisión visual determinista y evaluable: no decodifica tokens, sino que aplica softmax sobre los logits de las opciones, lo que reduce latencia y variabilidad. Se distribuye bajo licencia Apache-2.0 con pesos en safetensors y requiere Linux x86_64 con GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (capas de atención completa + capas recurrentes Gated DeltaNet), variante Qwen3.5 (`Qwen3_5ForConditionalGeneration`) |
| Parámetros totales | 27.356.728.560 (unos 27,36 mil millones) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (OCR de reconocimiento en inglés: `en_PP-OCRv5_mobile_rec`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model-*.safetensors`, bf16, 54,7 GB) + `readout.safetensors` (fp32) |

## Arquitectura y entrenamiento

El modelo es una fusión aritmética de pesos: Qwen3.8-27B base + 1 × el delta de WeMM-Decision + 0,5 × el delta de peshashaga. Conserva la arquitectura del base, un transformer híbrido con capas de atención completa y capas recurrentes Gated DeltaNet, empaquetado en el layout de `Qwen3_5ForConditionalGeneration` con el `config.json`, tokenizador, procesador y plantilla de chat originales de Qwen3.8-27B. No hay información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset de los fine-tunes originales.

La innovación técnica está en el mecanismo de decisión. En lugar de generar texto, el motor toma el estado oculto del último token del prompt y lo multiplica por las filas del readout correspondientes a los códigos de las opciones de la pregunta, aplicando después un softmax a temperatura 1. El readout es el fichero de WeMM-Decision sin modificar: 255 filas fp32, una por código de respuesta, con similitud coseno de al menos 0,9998 respecto a las filas equivalentes del language-model-head del modelo base. Además, todas las capas de atención completa usan atención bidireccional sobre el prompt (cada token atiende a todos los tokens del prompt), mientras que las capas Gated DeltaNet permanecen causales; la atención se ejecuta sobre PyTorch SDPA.

## Capacidades

- Respuesta a preguntas de opción múltiple sobre imágenes, devolviendo una probabilidad por cada opción en lugar de texto generado.
- Comprensión de texto presente en imágenes mediante OCR previo (PP-OCRv5 móvil, detección más reconocimiento inglés), integrado en el prompt como estado.
- Procesamiento de múltiples imágenes por petición (hasta 60 líneas y 1.200 caracteres de texto OCR por imagen).
- Razonamiento de decisión sobre un "estado" textual más imágenes, con formato de prompt estructurado (sistema + turno de usuario con `State:`, `Question:` y `Options:`).
- Modo de pensamiento desactivado de forma explícita (`enable_thinking=False`), lo que evita cadenas de razonamiento largas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseño es de una sola decisión por petición.
- Capacidades multilingües: no disponible; el reconocimiento OCR incluido es solo en inglés.
- Capacidad especial: redimensionado forzado de cada imagen a entre 589.824 y 1.638.400 píxeles manteniendo el aspecto (las imágenes pequeñas se amplían).

## Casos de uso

- Evaluación automatizada de exámenes visuales: el modelo recibe la imagen de la pregunta y las opciones y devuelve la probabilidad de cada una, lo que permite puntuar con umbral de confianza en lugar de comparar cadenas de texto.
- Moderación de contenido basada en capturas de pantalla: dadas varias categorías de política y una imagen, el sistema OCR extrae el texto y el modelo asigna probabilidad a cada categoría, facilitando umbrales auditables.
- Clasificación de formularios y documentos escaneados: el OCR convierte el documento en estado textual y el modelo elige entre opciones predefinidas (tipo de documento, validez, campos presentes), útil en pipelines de digitalización.
- Control de calidad en líneas de producción: ante una foto de un componente y una lista de posibles defectos, el modelo devuelve la distribución de probabilidad sobre los defectos, integrable en un sistema de alertas con umbral.
- Triaje de imágenes en atención al cliente: con una captura del problema y opciones de categoría (facturación, envío, producto dañado), el modelo decide la ruta sin generar texto libre, lo que simplifica el enrutado.
- Investigación en evaluación multimodal: al no decodificar tokens y exponer probabilidades por opción, sirve como banco de pruebas reproducible para comparar modelos de decisión visual sobre suites públicas como la suite de visión del kit Decision Index.
- Análisis de paneles e interfaces: el OCR lee etiquetas y valores de una captura y el modelo elige entre opciones sobre el estado de la interfaz (por ejemplo, si un formulario está completo o tiene errores).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el merge fue "seleccionado y medido" con el texto OCR en el prompt y que todas las cifras de la tarjeta corresponden al sistema completo (OCR incluido en la latencia), pero no se incluyen valores numéricos de MMLU, HumanEval, GSM8K ni de la suite de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan 54,7 GB, por lo que se necesita al menos una GPU con 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo sin cuantizar; no se documentan variantes cuantizadas.
- GPU recomendadas: A100 80GB o H100 para inferencia en bf16; el motor permite seleccionar GPU con `--option device=cuda:1`, y el OCR se ejecuta en la misma GPU.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) ni de 48 GB en bf16 según el tamaño de los pesos; no se dispone de información sobre cuantización a 8 o 4 bits.
- Opciones de despliegue: el repositorio incluye su propio motor (`peshigigunu.py`) que se ejecuta con `uv run --frozen python -m decision_index vision pipeline`; requiere Linux x86_64, Python 3.12 gestionado por uv, la rueda GPU de PaddlePaddle y PyTorch SDPA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en cifras absolutas; la model card indica que el tiempo de OCR forma parte de cada cifra de latencia y que el sistema procesa una petición con una sola pasada de decisión (sin decodificación autoregresiva), lo que reduce el coste frente a la generación de texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peshigigunu | 27,36B | no disponible | Decisión visual por opción múltiple con OCR integrado | Apache-2.0 | Hugging Face (213 descargas) |
| Qwen/Qwen3.8-27B | 27B (aprox.) | no disponible | Modelo base multimodal de propósito general | no disponible en la información | Hugging Face |
| Rover00/WeMM-Decision | no disponible | no disponible | Fine-tune de decisión sobre Qwen3.8-27B | Apache-2.0 | Hugging Face |
| plantwaterer/peshashaga | no disponible | no disponible | Fine-tune de decisión sobre Qwen3.8-27B | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo depende del OCR: si la imagen no contiene texto legible o el OCR falla, el estado queda vacío (`{}`) y la decisión se basa solo en la imagen y las opciones.
- El reconocimiento OCR incluido es únicamente en inglés (`en_PP-OCRv5_mobile_rec`), lo que limita el uso con imágenes en otros idiomas.
- Los errores de OCR se propagan al prompt; la propia tarjeta advierte que el texto extraído "puede contener errores".
- No genera texto: solo devuelve probabilidades sobre códigos de opción predefinidos (hasta 255 códigos A, B, C, ...), por lo que no sirve para respuestas abiertas.
- El sistema está diseñado para ejecutarse con un prompt y un pipeline concretos (formato "d3", OCR como estado, redimensionado forzado de imágenes); usarlo de otra forma invalida las mediciones del autor.
- Requiere Linux x86_64, uv y una GPU de gran capacidad; no hay soporte documentado para otros entornos ni para cuantización.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al tratarse de un merge de fine-tunes sobre Qwen3.8-27B, hereda los sesgos del modelo base, no documentados aquí.
- Licencia Apache-2.0 permite uso comercial, pero el fichero NOTICE de WeMM-Decision se reproduce en el repositorio y debe conservarse; el OCR (PP-OCRv5) es de PaddlePaddle, también Apache-2.0, y no se copia en el repositorio.
- El repositorio pesa unos 55 GB y la descarga e instalación requieren espacio en disco y tiempo considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plantwaterer/peshigigunu
- Modelo base WeMM-Decision: https://huggingface.co/Rover00/WeMM-Decision/tree/1543fbfcb171c7990607369e4c17329d3a7a6385
- Fine-tune peshashaga: https://huggingface.co/plantwaterer/peshashaga/tree/61320dc8fb90b40af79f0366098d4fb034630838
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Decision Index (kit y motor): https://github.com/apolinario/decision-index
- d3 (Decision 3.0), referencia del formato de prompt: https://huggingface.co/vllm-sr/d3
- PP-OCRv5 (PaddleOCR): https://github.com/PaddlePaddle/PaddleOCR
- Detector OCR móvil: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- Reconocimiento OCR móvil en inglés: https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec
