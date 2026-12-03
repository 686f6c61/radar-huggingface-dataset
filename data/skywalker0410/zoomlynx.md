# Skywalker0410/ZoomLynx

## Resumen

ZoomLynx es un agente de razonamiento visual de 4B de parámetros especializado en imágenes de alta resolución, desarrollado por el autor independiente Skywalker0410. El modelo parte de Qwen3-VL-4B-Instruct y se entrena mediante una técnica denominada Selective Zoom Training para aprender cuándo inspeccionar un detalle, dónde mirar y cuándo detenerse. Con una única herramienta de zoom, el agente puede responder desde la imagen completa, ampliar una región para reunir evidencia o abstenerse si la imagen no permite resolver la pregunta.

La relevancia del modelo radica en que aborda un problema clásico de los modelos visión-lenguaje: la pérdida de detalle en imágenes grandes. En lugar de reescalar y comprimir la imagen, ZoomLynx emite peticiones de recorte con coordenadas normalizadas y el cliente devuelve los píxeles de esa región, opcionalmente con superresolución. El checkpoint publicado, ZoomLynx-M2, se entrena con SFT sobre trayectorias que cubren respuestas directas, zooms necesarios, comparaciones entre regiones, recuperación tras un recorte fallido y abstención.

El modelo se distribuye con licencia Apache 2.0, soporta inglés y chino, y se acompaña del conjunto de evaluación Aperture-580, que mide tanto la respuesta final como la calidad de las observaciones que el agente decide realizar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), agente de razonamiento visual con tool calling |
| Parámetros totales | 4.437.815.808 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 9,65 GB en dos shards) |

## Arquitectura y entrenamiento

ZoomLynx-M2 se construye sobre Qwen3-VL-4B-Instruct, un transformer multimodal que procesa imagen y texto. El modelo añade una capa de comportamiento agéntico: emite llamadas a `zoom_and_super_resolve` con un índice de imagen y un bounding box `[x1, y1, x2, y2]` en coordenadas 0–1000 relativas a la vista seleccionada. El ejecutor devuelve un recorte sin pérdida (Raw Crop) y, para regiones pequeñas elegibles, un recorte con superresolución Real-ESRGAN a 2× o 4×. Los detalles factuales, como letras o cifras, deben sustentarse en los píxeles crudos; la vista mejorada sirve de apoyo a la inspección.

El entrenamiento se realiza mediante SFT (Selective Zoom Training) sobre ejemplos que incluyen respuestas directas, zooms necesarios, comparaciones entre regiones, recuperación tras un recorte fallido y abstención. En las trayectorias reparadas se conserva en el contexto la llamada fallida y la imagen que el modelo vio realmente; un profesor continúa desde esa observación y la continuación corregida aporta la supervisión. Cada pregunta admite tres intentos de herramienta, incluidas las llamadas rechazadas. M2 es el punto de partida de dos ramas experimentales posteriores, M3 con DPO y M4 con GSPO.

## Capacidades

- Razonamiento visual sobre imágenes de alta resolución mediante inspección selectiva por regiones.
- Emisión de llamadas a herramienta (`zoom_and_super_resolve`) con bounding boxes normalizados y ejecución en el cliente.
- Percepción activa: decide cuándo ampliar, dónde mirar y cuándo detenerse.
- Recuperación de errores: si un recorte no contiene la evidencia, vuelve a la imagen original y selecciona otra región.
- Abstención explícita con `action: stop` y un motivo, por ejemplo `insufficient_visual_evidence`.
- Comparación de posiciones de objetos y lectura de texto en regiones ampliadas.
- Salida estructurada en un único objeto JSON con `action` (`answer` o `stop`) y campo `answer`; la puntuación lee el contenido de `<answer>…</answer>`.
- Soporte multilingüe de inglés y chino, seleccionable con `--lang en` o `--lang zh`.
- Capacidad de visión con superresolución opcional integrada en el bucle de herramientas.

## Casos de uso

- Inspección de documentos y carteles: el agente amplía la región del texto y lee caracteres pequeños que se perderían al reescalar la imagen completa, apoyándose en el recorte crudo para los detalles factuales.
- Verificación de lecturas de contadores o etiquetas: ante una imagen de producto o panel, el modelo localiza la zona relevante y solicita un zoom para confirmar cifras antes de responder.
- Comparación visual entre regiones: para preguntas del tipo "¿qué objeto está más a la izquierda?", el agente recorta ambas zonas y contrasta posiciones con evidencia explícita.
- Control de calidad en pipelines de anotación: integrado como trabajador por lotes, el modelo puede abstenerse cuando la imagen no resuelve la pregunta, reduciendo etiquetas erróneas.
- Asistentes de accesibilidad: descripción y respuesta a preguntas sobre imágenes complejas, con trazabilidad de qué regiones se inspeccionaron y por qué.
- Automatización de soporte con evidencia visual: en flujos donde el usuario adjunta una captura, el agente amplía la zona conflictiva y devuelve una respuesta estructurada en JSON fácil de consumir por un backend.
- Evaluación de sistemas de percepción activa: sirve como referencia reproducible junto a Aperture-580 para medir tanto respuestas como decisiones de observación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos publicados en BF16 con un total de 9,65 GB en dos shards; se requiere un acelerador con soporte BF16.
- Entorno de referencia: Linux, Python 3.10 y Transformers 4.57.1 con el procesador, chat template y prompts incluidos.
- VRAM estimada para inferencia en BF16: no disponible de forma oficial; por el tamaño de pesos, se necesita holgura adicional para el procesador de visión y el contexto.
- GPU recomendadas: no disponible. El runner de referencia se ejecuta en un único dispositivo CUDA.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: ejecución local con Transformers mediante el runner incluido; el repositorio incluye código de inferencia, entrenamiento y evaluación, además de soporte para trabajadores por lotes. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZoomLynx-M2 | 4,44B | no disponible | Agente visual con zoom selectivo y abstención | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Qwen3-VL-4B-Instruct | 4B (aprox.) | no disponible | Modelo base visión-lenguaje | según modelo base | Hugging Face |
| Alternativas de razonamiento visual de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con el modelo base y con otros agentes visuales no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo se declaran inglés y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- El modelo puede abstenerse (`stop`) cuando considera que la evidencia visual es insuficiente; en producción esto debe gestionarse como un resultado válido, no como un error.
- Cada pregunta admite un máximo de tres intentos de herramienta, incluidas las llamadas rechazadas, lo que limita la profundidad de la exploración.
- Los detalles factuales deben validarse contra el recorte crudo; la superresolución con Real-ESRGAN puede introducir artefactos no fiables para lectura de texto.
- Riesgo de alucinación en preguntas que requieren detalles no visibles o ambiguos, aunque el entrenamiento incluye abstención.
- Sesgos específicos no documentados en la información disponible.
- La licencia Apache 2.0 cubre los pesos y el código del proyecto, pero el modelo base y los pesos de superresolución descargados por separado mantienen sus avisos originales; conviene revisarlos antes de uso comercial.
- El modelo depende de un cliente que ejecute los recortes y devuelva los píxeles; sin ese ejecutor, el bucle agéntico no funciona.
- No se documentan límites de longitud de contexto ni comportamiento con imágenes de tamaño extremo.

## Enlaces

- Hugging Face: https://huggingface.co/Skywalker0410/ZoomLynx
- Dataset Aperture-580: https://huggingface.co/datasets/Skywalker0410/Aperture-580
- ModelScope: https://www.modelscope.ai/models/Skywalker0410/ZoomLynx
- ModelScope Aperture-580: https://www.modelscope.ai/models/Skywalker0410/Aperture-580
- Página del proyecto: https://skywalker-yqz.github.io/ZoomLynx/
- Repositorio GitHub: https://github.com/Skywalker-yqz/ZoomLynx
- Paper arXiv: https://arxiv.org/abs/2611.40816
- PDF del paper: https://arxiv.org/pdf/2611.40816
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
