# occ-ai/OCC-4B-MLX-6bit

## Resumen

OCC-4B-MLX-6bit es la variante cuantizada a 6 bits para MLX de OCC-4B, un ajuste fino (fine-tune) de Qwen3.5-4B desarrollado por occ-ai y orientado a tareas de asistente multi-turno y uso de herramientas. El modelo acepta entradas de texto e imagen y genera texto, por lo que se encuadra en la categoría image-text-to-text. Esta versión concreta está pensada para ejecutarse en hardware Apple Silicon mediante la librería MLX y el entorno mlx-vlm.

El modelo cuenta con 4.539.265.536 parámetros totales y un repositorio de 4,1 GB en esta variante de 6 bits. La cuantización se aplica únicamente al modelo de lenguaje mediante cuantización afín con tamaño de grupo 64, mientras que el codificador de visión se mantiene en BF16 en todas las variantes. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos.

Su relevancia radica en ofrecer un modelo multimodal compacto y con capacidades de razonamiento y tool calling, empaquetado para el ecosistema MLX con un servidor compatible con la API de OpenAI. Esto permite desplegar un asistente multimodal en un Mac sin depender de GPUs dedicadas ni de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen3.5-4B con codificador de visión) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (cuantización afín, group size 64) en el modelo de lenguaje; codificador de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

OCC-4B es un fine-tune de Qwen3.5-4B, un modelo multimodal que combina un modelo de lenguaje con un codificador de visión para procesar texto e imágenes y generar texto. La variante aquí descrita aplica cuantización afín de 6 bits con tamaño de grupo 64 exclusivamente al modelo de lenguaje, manteniendo el codificador de visión en BF16, lo que reduce el peso del repositorio a 4,09 GB frente a los 9,08 GB de la versión BF16.

El modelo está ajustado para tareas de asistente multi-turno y uso de herramientas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá de la plantilla de chat, que por defecto opera en modo instruct y permite activar el modo de razonamiento mediante el parámetro `enable_thinking`, devolviendo el razonamiento en el campo `reasoning_content`.

## Capacidades

- Generación de texto e imágenes a texto: acepta entradas multimodales (imagen y texto) y produce respuestas de texto.
- Razonamiento: soporta un modo de pensamiento opcional (etiquetas think) activable por petición, con la traza de razonamiento separada en `reasoning_content`.
- Uso de herramientas (tool calling / function calling): el modelo está ajustado específicamente para tareas de asistente y uso de herramientas.
- Conversación multi-turno: plantilla de chat en modo instruct por defecto.
- Capacidades multilingües: no disponible en la información proporcionada.
- Despliegue con API compatible con OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Asistente conversacional multi-turno en local: el modelo mantiene conversaciones con historial y puede ejecutarse en un Mac mediante mlx-vlm, sin necesidad de GPU dedicada, gracias a su tamaño de 4B y a la cuantización de 6 bits.
- Automatización con tool calling: al estar ajustado para uso de herramientas, puede integrarse en flujos donde el modelo decide qué función invocar (consultas a bases de datos, APIs internas) y encadenar varias llamadas.
- Análisis de imágenes en escritorio: con el codificador de visión en BF16, permite describir o interpretar imágenes enviadas como base64 a través de la API compatible con OpenAI.
- Razonamiento asistido con modo de pensamiento: para tareas que requieren pasos intermedios, se puede activar `enable_thinking` y consumir la traza de razonamiento por separado del resultado final.
- Prototipado rápido de aplicaciones multimodales: el servidor `mlx_vlm.server` expone un endpoint compatible con OpenAI en el puerto 8080, lo que facilita sustituir un backend en la nube por uno local durante el desarrollo.
- Inferencia por línea de comandos: mediante `mlx_vlm.generate` se pueden lanzar consultas puntuales sobre una imagen y un prompt, útil para pruebas y scripts.
- Evaluación de asistentes con herramientas en investigación: al ser un fine-tune específico para tool use, sirve como base para experimentos de agentes y razonamiento multi-paso en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el repositorio de 6 bits ocupa 4,09 GB en safetensors; la inferencia requiere al menos esa cantidad más el overhead del runtime y del contexto. Las variantes alternativas son 3,03 GB (4 bits), 5,14 GB (8 bits) y 9,08 GB (BF16).
- Hardware objetivo: Apple Silicon con MLX; no se especifican modelos de chip concretos.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para esta variante, que está empaquetada para MLX. Para GPUs NVIDIA habría que recurrir al modelo base en otro formato.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; la variante de 4 bits (3,03 GB) es la más ligera.
- Opciones de despliegue: `mlx_vlm.server` (API compatible con OpenAI) y `mlx_vlm.generate` (CLI), con mlx-vlm 0.8.3 o superior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCC-4B-MLX-6bit | 4.539.265.536 | no disponible | Texto + imagen | Apache 2.0 | MLX (Apple Silicon) |
| OCC-4B (base) | no disponible | no disponible | Texto + imagen | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (modelo base) | ~4B | no disponible | Texto + imagen | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un fine-tune de Qwen3.5-4B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación inherente a los modelos generativos; no se aportan métricas de fiabilidad.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de cargas con documentos o historiales largos.
- No se detallan los idiomas soportados; el comportamiento multilingüe no está garantizado.
- Esta variante está empaquetada exclusivamente para MLX y requiere hardware Apple Silicon y mlx-vlm 0.8.3 o superior; no es directamente utilizable en GPUs NVIDIA sin reconvertir.
- El servidor exige el campo `model` en las peticiones y la plantilla de chat opera en modo instruct por defecto; el modo de razonamiento debe activarse explícitamente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-4B antes de un uso comercial en producción.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/occ-ai/OCC-4B-MLX-6bit
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Variante BF16: https://huggingface.co/occ-ai/OCC-4B-MLX-bf16
- Variante 8 bits: https://huggingface.co/occ-ai/OCC-4B-MLX-8bit
- Variante 4 bits: https://huggingface.co/occ-ai/OCC-4B-MLX-4bit
- Informe técnico: https://github.com/optimal-cognitive-core/OCC/blob/main/OCC_Technical_Report.pdf
- Repositorio GitHub: https://github.com/optimal-cognitive-core/OCC
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
