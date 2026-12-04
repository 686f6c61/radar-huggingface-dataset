# omkar334/beit3-base-patch16-224

## Resumen

BEiT-3 base (patch16-224) es un backbone multimodal preentrenado por Microsoft Research y distribuido en este repositorio por el usuario omkar334 como conversión del checkpoint original `beit3_base_patch16_224.pth` al formato Transformers. Se trata de un Multiway Transformer entrenado con modelado de datos enmascarados sobre imágenes, texto y pares imagen-texto, lo que le permite servir tanto como extractor de características visuales como de codificador conjunto imagen-texto.

El modelo resuelve el problema de disponer de una representación unificada para tareas de visión y visión-lenguaje sin necesidad de cabezales específicos por tarea: el backbone produce embeddings que pueden alimentar clasificación de imágenes, retrieval multimodal, VQA o grounding tras un ajuste fino. Su relevancia actual radica en que es una de las primeras integraciones de BEiT-3 en el ecosistema Transformers, lo que facilita su uso con `AutoProcessor` y `Beit3Model` en lugar de requerir el código original de unilm.

Con 220.984.320 parámetros, arquitectura base (12 capas, dimensión 768, parches de 16x16 sobre imágenes de 224x224) y licencia MIT, es un modelo ligero para estándares multimodales actuales, pensado como punto de partida para fine-tuning más que como modelo generativo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiway Transformer (BEiT-3), vision-language |
| Parametros totales | 220.984.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (texto con `max_length` configurable en el processor; el ejemplo usa 64 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (entrenamiento multimodal imagen-texto, sin lista de idiomas declarada) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BEiT-3 emplea un Multiway Transformer: un tronco compartido con módulos específicos por modalidad que permiten atender de forma separada a tokens visuales, tokens de texto y pares imagen-texto dentro de la misma pila de capas. El preentrenamiento combina modelado enmascarado sobre imágenes (predicción de tokens visuales discretos), sobre texto y sobre pares imagen-texto, lo que unifica las tareas de visión, lenguaje y visión-lenguaje bajo un mismo objetivo.

Esta versión corresponde a la configuración base con parches de 16x16 e imágenes de 224x224, convertida desde el checkpoint original de Microsoft mediante `convert_beit3_original_to_pytorch.py` (tarea `pretrain`, tamaño `base`). El autor declara paridad numérica verificada con la implementación original en CPU y GPU. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un backbone de este tipo).

## Capacidades

- Extracción de características visuales a partir de imágenes (pipeline `feature-extraction`).
- Codificación conjunta imagen-texto: el forward devuelve una secuencia combinada de tokens de imagen y tokens de texto.
- Base para tareas de retrieval imagen-texto y texto-imagen tras ajuste fino.
- Punto de partida para clasificación de imágenes, VQA, captioning y grounding multimodal mediante cabezales específicos.
- Procesamiento integrado con `AutoProcessor` (redimensionado, normalización y tokenización de texto).
- No incluye generación de texto autoregresiva, tool calling, function calling ni capacidades de agente en este checkpoint.
- No se declaran capacidades de audio, thinking mode ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda multimodal en catálogos: usar los embeddings conjuntos imagen-texto para indexar productos por imagen y recuperarlos mediante consultas en lenguaje natural, aprovechando que el modelo codifica ambas modalidades en un espacio común.
- Moderación de contenido visual: fine-tuning de una cabeza de clasificación sobre el backbone para etiquetar imágenes en pipelines de revisión, con un coste de inferencia bajo gracias a sus 221M de parámetros.
- Sistemas de accesibilidad: generar descripciones o etiquetas de imágenes como paso previo a un modelo generativo, usando BEiT-3 como encoder visual en una arquitectura encoder-decoder.
- Deduplicación y clustering de imágenes: extraer embeddings del backbone y agrupar por similitud coseno en pipelines de limpieza de datasets; el tamaño del modelo permite procesar lotes grandes en una sola GPU.
- Investigación en visión-lenguaje: reproducir experimentos de BEiT-3 con la API de Transformers en lugar del código original de unilm, útil para ablaciones sobre el tronco multiway.
- Preentrenamiento de dominio: inicializar un modelo con estos pesos y continuar el preentrenamiento en dominios específicos (médico, satelital, industrial) donde el dataset etiquetado es escaso.
- Extracción de features para clasificadores ligeros: congelar el backbone y entrenar solo una cabeza lineal sobre embeddings de imagen, un patrón habitual cuando el presupuesto de cómputo es limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación y el repositorio no reporta comparaciones con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,9 GB solo para pesos, más activaciones; cómodo en cualquier GPU con 4 GB o más.
- VRAM estimada en fp16/bf16: aproximadamente 0,45 GB para pesos, más memoria de activaciones y del processor.
- GPU recomendadas: cualquier GPU moderna; A100/H100 sobredimensionadas para este tamaño, RTX 4090, RTX 3090, RTX 4080, RTX 3060 (12 GB) y T4 son suficientes.
- Cabe en GPU de consumo: sí, en todas las GPU con al menos 4 GB de VRAM en fp16; también en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con PyTorch (ruta oficial de la model card); vLLM y TGI no aplican de forma estándar porque el modelo no es generativo; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera procesamiento por lotes en milisegundos por imagen en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEiT-3 base (este repo) | 221M | imagen 224x224, texto configurable | vision-language backbone | MIT | Hugging Face (conversion no oficial) |
| CLIP ViT-B/32 | ~151M | imagen 224x224, texto 77 tokens | retrieval imagen-texto | MIT | Hugging Face (oficial OpenAI) |
| SigLIP base patch16-224 | ~203M | imagen 224x224, texto configurable | retrieval imagen-texto | Apache 2.0 | Hugging Face (oficial Google) |
| BLIP base | ~224M | imagen 224x224, texto generativo | captioning/VQA | BSD-3 | Hugging Face (oficial Salesforce) |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada; las cifras de parámetros de los alternativas son aproximadas y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Es un backbone de preentrenamiento, no un modelo listo para tareas finales: requiere cabezales o fine-tuning para clasificación, VQA o captioning.
- No genera texto de forma nativa; no debe usarse como modelo de chat ni de razonamiento.
- Repositorio no oficial: la model card indica que es un hogar temporal mientras se revisa la integración en Transformers (PR huggingface/transformers#22178); la ruta y el mantenimiento pueden cambiar.
- Solo 21 descargas y 0 likes en el momento de la ficha, sin validación comunitaria amplia.
- No se declaran idiomas soportados ni sesgos conocidos; al entrenarse sobre pares imagen-texto web, es probable que herede sesgos de ese corpus, aunque no hay documentación al respecto.
- Riesgo de alucinación no aplica directamente al no ser generativo, pero los embeddings pueden producir recuperaciones erróneas en dominios alejados de los datos de preentrenamiento.
- Licencia MIT permite uso comercial, pero conviene verificar los términos del checkpoint original de Microsoft en el repositorio unilm.
- No hay variantes cuantizadas publicadas ni soporte documentado en vLLM, TGI o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/omkar334/beit3-base-patch16-224
- Paper BEiT-3: https://arxiv.org/abs/2208.10442
- Repositorio original de Microsoft unilm (BEiT-3): https://github.com/microsoft/unilm/tree/master/beit3#pretrained-models
- PR de integración en Transformers: https://github.com/huggingface/transformers/pull/22178
