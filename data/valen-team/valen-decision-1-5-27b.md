# Valen-Team/Valen-Decision-1.5-27B

## Resumen

Valen-Decision-1.5-27B es un modelo de decisión multimodal desarrollado por Valen-Team, afinado a partir de Qwen/Qwen3.8-27B. No es un modelo generativo de texto al uso: su propósito es emitir decisiones estructuradas (probabilidades para preguntas de tipo predicado, elecciones para preguntas de opción múltiple, puntuaciones para preguntas de score y cajas delimitadoras para preguntas de grounding) a partir de entradas de texto, imagen o vídeo, todo en un único forward pass.

La versión 1.5 incorpora atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding con bounding boxes, lo que permite clasificar mensajes de clientes, verificar requisitos sobre imágenes e identificar acciones en vídeos sin necesidad de generar texto intermedio. El modelo se publica en cinco tamaños (0.8B, 2B, 4B, 9B y 27B) y en tres formatos (pesos nativos para Transformers, ONNX y GGUF para el runtime Valen llama.cpp 0.2.0).

Con 26.099.270.173 parámetros y licencia Apache 2.0, la variante de 27B es la más grande de la familia y la que obtiene mayor puntuación en el Decision Index del proyecto. Su relevancia actual radica en que ofrece una alternativa especializada y ligera frente a pipelines de clasificación multimodal basados en LLM generativos con salida parseada, reduciendo latencia y coste computacional al resolver la tarea en una sola pasada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional por bloques y cabezas de decisión y grounding (bbox) |
| Parametros totales | 26.099.270.173 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; se publica versión GGUF para llama.cpp y versión ONNX, sin detallar los niveles de cuantización |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone en BF16, cabezas de decisión y grounding en FP32); también ONNX y GGUF |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.8-27B y añade dos componentes propios: atención bidireccional por bloques y una cabeza de grounding que devuelve una caja delimitadora por cada pregunta de tipo bbox. El resultado es una arquitectura que, en un solo forward pass, produce simultáneamente probabilidades para preguntas de predicado, elecciones para preguntas de opción múltiple, puntuaciones para preguntas de score y coordenadas para preguntas de grounding. Los pesos nativos almacenan el backbone en BF16 y las cabezas de decisión y grounding en FP32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. El código de entrenamiento sí está publicado en el repositorio de GitHub del proyecto, lo que permite afinar el modelo sobre datos propios. El modelo soporta dos formatos de API de decisión: SystemOne (usado por Jev) y Decisions (usado por OpenAI), ambos compatibles con el mismo modelo.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de predicado con probabilidad asociada.
- Verificación de requisitos sobre imágenes (screening de producto, comprobación de atributos visuales).
- Identificación de acciones en vídeos.
- Preguntas de opción múltiple (tipo choice) con selección de alternativa.
- Preguntas de puntuación (tipo score) con valor numérico.
- Grounding visual: devolución de bounding boxes para preguntas de tipo bbox.
- Salida estructurada tipada (image-text-to-typed-output) en una sola pasada.
- Soporte de estado compartido (shared-state) entre preguntas de una misma petición.
- Compatibilidad con dos protocolos de decisión: SystemOne y Decisions.
- Entrada multimodal: texto, imagen y vídeo.
- No se documentan capacidades de generación de texto libre, tool calling ni razonamiento multi-paso más allá del propio protocolo de preguntas.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo evalúa un mensaje de cliente con preguntas de predicado ("¿es una reclamación de facturación?", "¿requiere escalado?") y devuelve probabilidades que alimentan un enrutador determinista, sin necesidad de generar texto ni parsear salidas.
- Screening de imágenes de producto: se envían imágenes junto con preguntas de predicado y grounding para verificar que el producto cumple requisitos (fondo blanco, producto centrado, ausencia de elementos prohibidos) y obtener la caja delimitadora del objeto principal.
- Moderación de contenido visual: clasificación de imágenes o fotogramas de vídeo con preguntas de opción múltiple para asignar categorías de riesgo en una sola pasada.
- Etiquetado de vídeo: identificación de acciones presentes en un clip mediante preguntas de predicado y score, útil para indexación de archivos audiovisuales.
- Control de calidad en e-commerce: verificación automática de que las fotos subidas por vendedores cumplen las guías de estilo, usando preguntas de score para medir el grado de cumplimiento.
- Sistemas de decisión con estado compartido: en flujos con varias preguntas relacionadas sobre la misma entrada, el modo shared-state evita recalcular el backbone y reduce la latencia total.
- Fine-tuning sobre datos propios: el código de entrenamiento publicado permite adaptar el modelo a dominios específicos (seguros, sanidad, industria) manteniendo la interfaz de decisión estructurada.

## Benchmarks y rendimiento

La model card menciona un "Decision Index" como métrica propia del proyecto y señala que los tamaños mayores obtienen puntuaciones superiores, pero no se han publicado en la información disponible los valores numéricos del Decision Index ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta variante de 27B.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 52,2 GB, lo que corresponde a pesos en BF16 (backbone) más cabezas en FP32. En BF16 se necesitan aproximadamente 52 GB de VRAM; con cuantización GGUF de 8 bits el requisito bajaría a unos 26-28 GB, y con 4 bits a unos 13-15 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas en la model card).
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 sin cuantizar; A100 40 GB o L40S 48 GB para cuantización de 8 bits; RTX 4090 24 GB para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) usando la versión GGUF cuantizada a 4 bits; en GPUs de 16 GB no cabe con los datos disponibles.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `attn_implementation="sdpa"` (requiere torch, torchvision, transformers, pillow y av); ONNX Runtime mediante la versión ONNX publicada; runtime Valen llama.cpp 0.2.0 mediante la versión GGUF; API HTTP gratuita para los tamaños 0.8B, 2B y 4B (el 27B no está en la API gratuita).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-27B | 26,1B | no disponible | Decisión multimodal estructurada (predicado, choice, score, bbox) | Apache 2.0 | Pesos en HF (safetensors, ONNX, GGUF) |
| Valen-Decision-1.5-9B | no disponible | no disponible | Igual que el 27B | Apache 2.0 | Pesos en HF |
| Valen-Decision-1.5-4B | no disponible | no disponible | Igual que el 27B | Apache 2.0 | Pesos en HF y API gratuita |
| Qwen/Qwen3.8-27B | no disponible | no disponible | LLM multimodal generativo (modelo base) | no disponible en la información proporcionada | Pesos en HF |

La comparativa con otros modelos de decisión multimodal de terceros no está disponible en la información proporcionada. Dentro de la propia familia Valen, el 27B es la variante de mayor tamaño y mayor puntuación en el Decision Index, a cambio de mayores requisitos de memoria y cómputo.

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, por lo que no es posible auditar la composición del dataset ni los sesgos potenciales.
- Riesgo de alucinación en las probabilidades y cajas devueltas: al ser un modelo de decisión, puede asignar confianza alta a predicados incorrectos o generar bounding boxes imprecisas; se recomienda establecer umbrales de confianza y políticas de incertidumbre en producción.
- No se especifican los idiomas soportados; la model card no documenta cobertura multilingüe, por lo que el uso en idiomas distintos del inglés debe validarse empíricamente.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas (mensajes extensos o vídeos de larga duración).
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código remoto antes de ejecutarlo en entornos de producción.
- La API gratuita solo sirve los tamaños 0.8B, 2B y 4B; el 27B exige despliegue propio con los requisitos de hardware indicados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B, cuya licencia no se detalla en la información proporcionada.
- El formato de salida es específico del protocolo Valen (SystemOne o Decisions); integrarlo en pipelines existentes requiere adaptar el parseo de respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Versión ONNX: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-ONNX
- Versión GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-GGUF
- Variante 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Variante 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Variante 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Variante 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Repositorio de código y entrenamiento: https://github.com/Valen-Team/Valen
- Demo web y API gratuita: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Cookbook: https://valen-team.github.io/cookbook/
- Documentación de la API: https://valen-team.github.io/docs/valen/api/
- Documentación de inicio rápido: https://valen-team.github.io/docs/valen/quickstart/
- Paper referenciado: arxiv:2612.19976
- Documentación de SystemOne (Jev): https://docs.typesafe.ai/api/system-one
- Documentación de Decisions (OpenAI): https://developers.openai.com/api/docs/guides/decisions
