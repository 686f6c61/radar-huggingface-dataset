# omkar334/beit3-base-patch16-480-vqa

## Resumen

BEiT-3 base fine-tuned para respuesta visual a preguntas (VQA, visual question answering) es una conversión del checkpoint original de Microsoft `beit3_base_patch16_480_vqa.pth` al formato de Transformers. BEiT-3, presentado en el artículo "Image as a Foreign Language: BEiT Pretraining for All Vision and Vision-Language Tasks" (arXiv:2208.10442), es un transformer multiway preentrenado con modelado de datos enmascarados sobre imágenes, texto y pares imagen-texto. Este repositorio concreto contiene la variante base (patch 16, resolución de imagen 480) afinada sobre VQAv2, con 228.106.809 parámetros y un tamaño de repo de 0,9 GB.

El modelo resuelve la tarea de responder preguntas en lenguaje natural sobre una imagen, devolviendo como salida 3129 logits que indexan el vocabulario de respuestas de VQAv2 (fichero original `answer2label.txt`). Es relevante para quien necesite un baseline VQA clásico en el ecosistema Hugging Face sin depender del código original de unilm, y el autor declara paridad numérica verificada frente a la implementación original tanto en CPU como en GPU.

Se trata de un repositorio temporal alojado mientras la integración de BEiT-3 en Transformers (PR huggingface/transformers#22178) está en revisión. Los pesos no están modificados y la licencia original es MIT. El número de descargas es muy bajo (2) y no tiene likes, lo que indica que es un artefacto de conversión más que un modelo ampliamente adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BEiT-3 (Multiway Transformer) |
| Parametros totales | 228.106.809 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (texto de entrada truncado a `max_length=64` en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (conversión desde el `.pth` original de Microsoft) |

## Arquitectura y entrenamiento

BEiT-3 es un Multiway Transformer: una única pila de bloques transformer con subcapas específicas de modalidad (atención multiway) que permite procesar de forma conjunta imágenes, texto y pares imagen-texto dentro de la misma arquitectura. El preentrenamiento se realiza con modelado de datos enmascarados sobre las tres modalidades, lo que el artículo describe como tratar la imagen como un "idioma extranjero". La variante de este repositorio es la base con patch de 16 píxeles y resolución de imagen 480, y ha sido afinada sobre VQAv2 para la tarea de respuesta visual a preguntas.

El checkpoint procede del repositorio oficial de Microsoft (unilm/beit3) y fue convertido al formato de Transformers mediante el script `convert_beit3_original_to_pytorch.py` con tarea `vqa`, tamaño `base` e imagen de 480. El autor afirma haber verificado paridad numérica con la implementación original en CPU y GPU. No se documentan en la información disponible detalles adicionales sobre el número de tokens de entrenamiento, la composición exacta del dataset de afinamiento ni el uso de RLHF o DPO.

## Capacidades

- Respuesta visual a preguntas (VQA): dada una imagen y una pregunta en texto, produce una distribución sobre 3129 respuestas del vocabulario de VQAv2.
- Procesamiento conjunto de imagen y texto mediante el transformer multiway de BEiT-3.
- Clasificación sobre el vocabulario cerrado de respuestas de VQAv2 (no genera texto libre; devuelve logits indexables en `answer2label.txt`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el vocabulario de respuestas y el afinamiento son de VQAv2, en inglés).
- Capacidades especiales (modo thinking, visión, audio): visión e imagen-texto; no se documentan otras.

## Casos de uso

- Baseline de investigación en VQA: sirve como referencia clásica para comparar nuevos modelos de respuesta visual a preguntas sobre VQAv2, ya que reproduce el checkpoint oficial de Microsoft con paridad numérica verificada.
- Evaluación de pipelines de visión-lenguaje: permite validar la integración de BEiT-3 en Transformers (PR #22178) antes de adoptarla en producción, usando un checkpoint conocido y con paridad declarada.
- Prototipado rápido de asistentes de imagen: para experimentos que necesiten responder preguntas cerradas sobre imágenes (por ejemplo, "¿qué están haciendo los gatos?") sin entrenar desde cero.
- Análisis de imágenes en entornos controlados: clasificación de escenas u objetos cuando las respuestas esperadas encajan en el vocabulario de VQAv2.
- Docencia y demostraciones: ejemplo didáctico de un modelo multiway imagen-texto con API estándar de Transformers (`AutoProcessor` + `Beit3ForVisualQuestionAnswering`).
- Investigación en destilación o adaptación: punto de partida para afinar sobre vocabularios de respuesta propios o dominios específicos, dado que los pesos son accesibles y la licencia es permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión sobre VQAv2 ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 228,1 millones de parámetros en fp32, los pesos ocupan aproximadamente 0,9 GB; en fp16, alrededor de 0,45 GB. A ello hay que sumar la activación del codificador visual a resolución 480 y el procesamiento de la imagen.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para inferencia en fp32; una RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas (por ejemplo, RTX 3060 en adelante) e incluso en GPUs de gama baja con suficiente memoria.
- Opciones de despliegue: Transformers con PyTorch (según el ejemplo de la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican de forma nativa a este tipo de modelo VQA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omkar334/beit3-base-patch16-480-vqa | 228.106.809 | no disponible | VQA (VQAv2) | MIT | Hugging Face (repo temporal) |
| Checkpoint original `beit3_base_patch16_480_vqa.pth` (Microsoft unilm) | mismo checkpoint | no disponible | VQA (VQAv2) | MIT | GitHub microsoft/unilm |
| Otros modelos VQA de la familia BEiT-3 (large, etc.) | no disponible en la informacion | no disponible | VQA | MIT | GitHub microsoft/unilm |

No se dispone en la información proporcionada de datos comparativos de rendimiento (métricas VQAv2) frente a alternativas como LLaVA, BLIP-2 u otros modelos de visión-lenguaje, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo devuelve logits sobre un vocabulario cerrado de 3129 respuestas de VQAv2; no genera texto libre ni respuestas fuera de ese conjunto.
- El afinamiento y el vocabulario de respuestas están en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación y de respuestas incorrectas inherente a los modelos VQA afinados sobre un dataset acotado; no se aportan métricas de precisión.
- Repositorio temporal: el autor indica que se aloja mientras se revisa la integración en Transformers (PR #22178), por lo que la ruta o el mantenimiento pueden cambiar.
- Adopción muy baja (2 descargas, 0 likes): no hay evidencia de uso en producción ni validación comunitaria más allá de la paridad numérica declarada por el autor.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar los términos del checkpoint original de Microsoft y del dataset VQAv2.
- No se documentan cuantizaciones ni requisitos de contexto; el ejemplo de uso trunca el texto a 64 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/omkar334/beit3-base-patch16-480-vqa
- Artículo BEiT-3: https://arxiv.org/abs/2208.10442
- Checkpoint original y código: https://github.com/microsoft/unilm/tree/master/beit3#pretrained-models
- PR de integración en Transformers: https://github.com/huggingface/transformers/pull/22178
