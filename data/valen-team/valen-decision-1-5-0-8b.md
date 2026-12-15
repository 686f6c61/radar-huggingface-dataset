# Valen-Team/Valen-Decision-1.5-0.8B

## Resumen

Valen-Decision-1.5-0.8B es un modelo multimodal de clasificación y toma de decisiones estructurada desarrollado por Valen-Team, afinado a partir de Qwen/Qwen3.5-0.8B. A diferencia de un modelo generativo convencional, Valen-Decision está diseñado para recibir texto, imágenes o vídeo junto con un conjunto de preguntas tipadas (predicados, elecciones, puntuaciones y preguntas de grounding con caja delimitadora) y devolver en una sola pasada de inferencia probabilidades, opciones o coordenadas de caja, en lugar de texto libre.

La versión 1.5 introduce dos cambios técnicos destacados: atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding (bbox grounding head) que permite localizar objetos en imagen y vídeo. El modelo se publica en cinco tamaños (0.8B, 2B, 4B, 9B y 27B) y en tres formatos (pesos nativos para Transformers, ONNX y GGUF para el runtime Valen llama.cpp 0.2.0). Con 857 millones de parámetros y licencia Apache 2.0, la variante de 0.8B está pensada para despliegues de baja latencia y hardware modesto.

Su relevancia actual radica en que sustituye pipelines frágiles de "prompt + parseo de JSON" por una interfaz de decisión tipada con salidas numéricas calibradas, lo que simplifica la integración en sistemas de enrutado de tickets, moderación de contenido y etiquetado de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-0.8B, con atención bidireccional por bloques y cabezas de decisión y grounding |
| Parametros totales | 857.464.173 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para el backbone y FP32 para las cabezas de decisión y grounding en pesos nativos; versiones ONNX y GGUF publicadas aparte |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers), ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-0.8B y le añade dos componentes propietarios: atención bidireccional por bloques, que permite que las preguntas de decisión atiendan al contexto completo en lugar de solo a tokens previos, y una cabeza de grounding que devuelve una caja delimitadora por cada pregunta de tipo bbox. La inferencia se realiza con `trust_remote_code=True` y `attn_implementation="sdpa"`, y el modelo expone un método `predict` que acepta dos formatos de protocolo de decisión: SystemOne (usado por Jev) y Decisions (usado por OpenAI).

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. Sí se publica el código de entrenamiento en el repositorio de GitHub de Valen-Team, lo que permite afinar el modelo con datos propios. Existe una referencia a un artículo (arXiv:2612.19976) asociada al modelo, aunque su contenido no está disponible en la información proporcionada.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicate, choice y score, devolviendo probabilidades calibradas en una sola pasada.
- Verificación de requisitos sobre imágenes (por ejemplo, cribado de imágenes de producto) con salida estructurada.
- Localización de objetos mediante preguntas de tipo bbox, con una caja delimitadora por pregunta.
- Identificación de acciones en vídeo, con soporte de entrada de vídeo a través de la librería `av`.
- Salida estructurada tipada (probabilidades, elecciones, puntuaciones y cajas) en lugar de texto libre, lo que elimina la necesidad de parsear JSON.
- Soporte de dos protocolos de decisión: SystemOne (Jev) y Decisions (OpenAI).
- Capacidad multimodal texto-imagen y texto-vídeo en el pipeline `image-text-to-text`.
- No se documenta soporte explícito de tool calling, agentes o modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de preguntas de tipo choice (por ejemplo, "categoría: facturación, técnico, reclamación") y devuelve la distribución de probabilidad sobre cada opción en una sola pasada, lo que permite umbralizar y escalar a un humano cuando la confianza es baja.
- Cribado de imágenes de producto en marketplaces: se envían la imagen y preguntas predicate del tipo "el producto aparece completo", "el fondo es blanco", "hay texto sobreimpreso", y el modelo devuelve probabilidades por requisito, integrándose en un pipeline de validación previo a la publicación.
- Moderación de contenido visual: combinación de preguntas predicate y bbox para detectar y localizar elementos no permitidos en imágenes subidas por usuarios, con salida estructurada apta para registro de auditoría.
- Etiquetado de acciones en vídeo: el modelo procesa fotogramas de vídeo y responde a preguntas de tipo predicate sobre acciones presentes ("la persona abre una puerta"), útil para indexación y búsqueda de archivo audiovisual.
- Control de calidad en inspección industrial: preguntas de tipo score para evaluar el grado de defecto de una pieza fotografiada y preguntas bbox para señalar la región afectada, con umbrales configurables por línea de producción.
- Clasificación de consultas en asistentes conversacionales: integrado como primer eslabón de un pipeline multi-turno, decide la intención del usuario antes de invocar un modelo generativo, reduciendo coste y latencia frente a un LLM grande.
- Anotación asistida para conjuntos de datos: generación automática de etiquetas predicate, choice y bbox sobre imágenes y vídeos para preetiquetar datasets de entrenamiento, con revisión humana posterior.

## Benchmarks y rendimiento

La model card menciona un "Decision Index" como métrica de evaluación y señala que los tamaños mayores obtienen puntuaciones superiores, pero no se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,7 GB en pesos nativos (backbone en BF16 y cabezas en FP32), por lo que la inferencia en BF16 requiere aproximadamente 2-3 GB de VRAM, más el overhead de activaciones y del procesador de imagen/vídeo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM para la variante 0.8B; para los tamaños 2B, 4B, 9B y 27B se requiere VRAM proporcionalmente mayor.
- Cabe en GPU de consumo: sí, la variante 0.8B cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores; la versión GGUF permite además ejecución en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `sdpa`, ONNX Runtime, y el runtime Valen llama.cpp 0.2.0 para los pesos GGUF. También existe una API HTTP gratuita alojada por Valen-Team.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-0.8B | 857 M | no disponible | Decisión multimodal estructurada (predicate, choice, score, bbox) | Apache 2.0 | Hugging Face, ONNX, GGUF, API gratuita |
| Qwen3.5-0.8B (modelo base) | ~0.8 B | no disponible | Generación de texto multimodal | no disponible | Hugging Face |
| Valen-Decision-1.5-2B / 4B / 9B / 27B | 2-27 B | no disponible | Igual que 0.8B, con mayor precisión en Decision Index | Apache 2.0 | Hugging Face, API gratuita |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico frente a alternativas de la misma categoría (clasificadores multimodales estructurados), por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que impide auditar la composición del corpus y los posibles sesgos heredados.
- No se documentan los idiomas soportados; la model card está en inglés y no hay evidencia de cobertura multilingüe.
- No se especifica la longitud de contexto, lo que dificulta planificar entradas largas o vídeos extensos.
- El modelo devuelve probabilidades calibradas, pero no se publican métricas de calibración ni de fiabilidad por tipo de pregunta; en producción conviene definir políticas de incertidumbre y umbrales de rechazo.
- La inferencia requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código remoto antes de ejecutarlo en entornos sensibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- La variante 0.8B obtiene puntuaciones inferiores en el Decision Index que los tamaños mayores; para tareas con requisitos de precisión altos puede ser necesario escalar a 2B o superior.
- El modelo está orientado a decisión estructurada, no a generación de texto libre; usarlo como chatbot generativo no es su caso de uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Versión ONNX: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-ONNX
- Versión GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-GGUF
- Versión 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Versión 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Versión 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Versión 27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Demo web y API gratuita: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Repositorio de código y entrenamiento: https://github.com/Valen-Team/Valen
- Cookbook: https://valen-team.github.io/cookbook/
- Documentación de la API: https://valen-team.github.io/docs/valen/api/
- Documentación de inicio rápido: https://valen-team.github.io/docs/valen/quickstart/
- Referencia arXiv: arXiv:2612.19976 (contenido no disponible)
