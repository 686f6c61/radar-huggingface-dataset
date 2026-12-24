# swiss-ai/Apertus-v1.5-70B-SFT

## Resumen

Apertus-v1.5-70B-SFT es la versión afinada con supervisión (SFT) del modelo Apertus v1.5 de 70B parámetros, desarrollado por Swiss AI. Se trata de un modelo multimodal de tipo image-text-to-text y conversacional, orientado a tareas de generación de lenguaje natural en múltiples idiomas, publicada bajo infraestructura suiza y con especial foco en requisitos de transparencia y apertura propios del proyecto Apertus.

El modelo pertenece a la familia Apertus 1.5, una iniciativa impulsada por Swiss AI, y se distribuye con licencia Apache 2.0, una de las más permisivas del ecosistema, lo que facilita su integración en productos comerciales. Su tamaño de 70B parámetros lo sitúa en la categoría de modelos frontera de peso abierto, compitiendo con la línea de modelos de este rango de parámetros.

Es relevante ahora por dos motivos: primero, la escasez de modelos de 70B con licencia Apache 2.0 y capacidades multimodales plenas; segundo, el contexto cada vez más regulado en Europa, donde la procedencia suiza y el enfoque de gobernanza del proyecto Apertus lo convierten en una opción atractiva para organizaciones con requisitos de cumplimiento normativo. La versión SFT indica que se ha aplicado un ajuste supervisado sobre la base preentrenada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de tipo image-text-to-text; familia Apertus 1.5) |
| Parámetros totales | 70B (según nombre; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (etiquetado como multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Nota: el repositorio ocupa 144,6 GB y está marcado como gated (acceso restringido, requiere aceptar condiciones en Hugging Face).

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta del repositorio image-text-to-text y el identificador de familia apertus1p5. Por el nombre del checkpoint (70B-SFT), se trata de un modelo de 70B parámetros que ha recibido un ajuste supervisado (supervised fine-tuning) tras la fase de preentrenamiento. La etiqueta de pipeline image-text-to-text confirma que acepta imagen y texto como entrada y produce texto, lo que implica un adaptador o torre visual integrada en la arquitectura, pero los detalles concretos no están disponibles.

Según el identificador arXiv:2610.15542 asociado en los metadatos del repositorio, existe un informe técnico publicado, pero su contenido no se incluye en la información proporcionada. Tampoco hay datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF, DPO) ni innovaciones específicas como decodificación especulativa o atención lineal. Esta ficha no especula sobre estas cuestiones.

## Capacidades

- Generación de texto conversacional multi-turno (etiquetas conversational, transformers).
- Inferencia multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Soporte multilingüe: el repositorio incluye la etiqueta multilingual; los idiomas concretos no están detallados.
- Soporte de la librería transformers y compatibilidad con endpoints (endpoints_compatible).
- Capacidades de razonamiento, código, matemáticas o agentes: no disponibles en la información proporcionada.
- Capacidades de tool calling / function calling: no disponibles.
- Capacidades de visión detalladas (OCR, descripción de imágenes, QA visual): no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Clasificación y descripción automática de imágenes en entornos empresariales: el modelo, al aceptar image-text-to-text, permite etiquetar catálogos de producto, activos digitales o contenido descargado y alimentar bases de datos estandarizadas, integrándose vía transformers o endpoints.
- Atención al cliente multimodal: gestión de conversaciones en las que el usuario adjunta capturas o fotos (por ejemplo, incidencias técnicas o documentación) y el modelo produce respuestas y contexto de seguimiento, gracias a la orientación conversacional y la ventana de contexto (longitud no confirmada).
- Asistentes de soporte técnico en soporte de tickets: el modelo puede recibir el texto del ticket y la captura del error para clasificar prioridad, sugerir pasos y redactar borradores de respuesta al cliente en múltiples idiomas.
- Análisis documental con imágenes integradas: revisión de formularios, facturas o extractos escaneados combinando texto y visión, ofreciendo resúmenes y extracción estructurada como base para pipelines de negocio.
- Generación de contenido multilingüe: redacción de copy, traducción asistida y localización de material a partir de instrucciones en lenguaje natural, aprovechando la etiqueta multilingual y el ajuste SFT para respuestas coherentes con instrucciones.
- Prototipado e investigación con licencia permisiva: organizaciones que necesitan un modelo de 70B con Apache 2.0 pueden afinarlo sobre dominios verticales (legal, salud, administración pública) sin las restricciones de uso comercial de licencias tipo research-only.
- Despliegue soberano bajo requisitos europeos: al proceder de Swiss AI con foco de gobernanza del proyecto Apertus, encaja en entornos con requisitos de trazabilidad, transparencia y no sujeción a jurisdicciones externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio referencia el informe arXiv:2610.15542, pero sus métricas no han sido incluidas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa no verificada para un modelo de 70B en precisión completa (FP16), se requerirían del orden de 140 GB de VRAM; en cuantizaciones de 8 bits, alrededor de 70-80 GB; en 4 bits, aproximadamente 35-40 GB. Estos cálculos son orientativos y no proceden del repositorio.
- GPU recomendadas: no disponibles. Para aceleración en FP16 serían necesarias GPUs de clase A100 80 GB (varias) o H100; en cuantización de 4 bits podría caber en configuraciones consumer de gama alta (por ejemplo RTX 4090 24 GB), aunque la viabilidad no ha sido verificada por el autor.
- Opciones de despliegue: el repositorio declara compatibilidad con transformers y endpoints; opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables para esta familia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de su descarga.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado con datos web, caben sesgos típicos de este tipo de corpus, pero no hay evidencia publicada en los datos.
- Riesgo de alucinación: presente en toda la familia de modelos generativos; no hay evaluaciones benchmark disponibles que cuantifiquen este riesgo en Apertus.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada; aunque el tag multilingual está presente, los idiomas concretos y su nivel de soporte no se detallan.
- Licencia: Apache 2.0 permite uso comercial, redistribución y modificación, con obligación de conservar avisos de licencia y sin garantías; no obstante, verificar los términos adicionales impuestos por el acceso gated del repositorio.
- Caveats para producción: no hay datos publicados de latencia, throughput ni estabilidad en ventanas de contexto largas; además, el tamaño del repositorio (144,6 GB) exige infraestructura de almacenamiento y despliegue considerables.
- Sin verificación de parámetros: el repositorio advierte que el recuento de parámetros no está verificado; no inferir tamaño de pesos ni requisitos de VRAM a partir del nombre 70B sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swiss-ai/Apertus-v1.5-70B-SFT
- Informe técnico (referencia arXiv): https://arxiv.org/abs/2610.15542
- Repositorio del proyecto Apertus (Swiss AI): no disponible en la información proporcionada.
