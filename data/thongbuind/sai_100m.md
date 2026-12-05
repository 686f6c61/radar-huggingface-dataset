# thongbuind/SAI_100M

## Resumen

SAI_100M es un modelo de lenguaje causal de tipo decoder-only desarrollado por el usuario thongbuind, diseñado específicamente para el idioma vietnamita. Con 113.867.520 parámetros, se posiciona como un modelo compacto orientado a generación de texto en vietnamita, entrenado desde cero con una arquitectura transformer moderna que incorpora Grouped Query Attention (GQA), Rotary Positional Embedding (RoPE) y SwiGLU en la red feed-forward. Su tokenizer SentencePiece Unigram con 10.000 tokens está entrenado sobre texto vietnamita en minúsculas con byte fallback.

El modelo resuelve el problema de disponer de un modelo de lenguaje nativo en vietnamita de tamano reducido, adecuado para despliegue en hardware modesto. Frente a modelos multilingües de mayor tamano, SAI_100M ofrece una ventana de contexto de 10.240 tokens, considerablemente amplia para su escala, y un vocabulario optimizado para vietnamita que reduce la fragmentación de tokens en ese idioma.

La relevancia actual del modelo radica en su licencia Apache 2.0, que permite uso comercial sin restricciones, y en su enfoque de entrenamiento en cuatro fases (pretraining, continued pretraining y dos etapas de SFT). No obstante, se trata de un modelo de investigación con solo 198 descargas y 4 likes en el momento de la consulta, sin benchmarks publicados ni documentación sobre el volumen de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE, RMSNorm pre-norm y SwiGLU |
| Parametros totales | 113.867.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10.240 tokens |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 768 |
| Cabezas de query / KV | 12 / 6 |
| Capas | 12 |
| Dimension FFN | 3.072 |
| Vocabulario | 10.000 tokens (SentencePiece Unigram) |
| Version | dev3.0.2 |

## Arquitectura y entrenamiento

SAI_100M es un transformer decoder-only de 12 capas con d_model de 768 y FFN de 3.072. Emplea Grouped Query Attention con 12 cabezas de query y 6 cabezas KV, lo que reduce el tamano del KV cache respecto a atención multi-cabeza convencional. La atención se calcula mediante `scaled_dot_product_attention` de PyTorch, lo que permite seleccionar backend (cuDNN, Flash Attention, memory-efficient o math). Cada bloque decoder sigue un esquema pre-norm con dos ramas residuales: `x = x + Dropout(GQA(RMSNorm(x)))` y `x = x + Dropout(SwiGLU(RMSNorm(x)))`. Todas las capas lineales carecen de bias. La cabeza de lenguaje comparte pesos con la matriz de embedding (weight tying), lo que reduce el número de parámetros.

El entrenamiento se organizó en cuatro fases: pretraining, continued pretraining, SFT1 y SFT2. En pretraining se optimiza la entropía cruzada de next-token sobre la secuencia completa; en las fases SFT se aplica una máscara de pérdida para aprender únicamente sobre los tokens de la respuesta. El pipeline soporta precisión mixta, acumulación de gradientes y `torch.compile`. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo base declarado es el propio `thongbuind/SAI_100M`, lo que sugiere un fine-tuning sobre una versión anterior del mismo modelo.

## Capacidades

- Generación de texto en vietnamita con decodificación mediante beam search (5 beams por defecto), sampling y greedy decoding.
- Conversación multi-turno mediante `generate_response` con soporte de system prompt e historial de conversación.
- Razonamiento de next-token y generación de texto general; no se documentan capacidades específicas de matemáticas o código.
- Soporte de chat template del tokenizer con prefijo para el rol `model`.
- Control de generación mediante custom stop sequences, token constraints, repetition penalty (1.2 por defecto) y no-repeat 3-gram.
- Soporte de `DynamicCache` y padding izquierdo/derecho en forward, y padding izquierdo en generación por lotes.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Generación de contenido editorial en vietnamita: el modelo puede redactar borradores de artículos, descripciones de producto o publicaciones para redes sociales en vietnamita, aprovechando su tokenizer especializado que reduce la fragmentación respecto a modelos multilingües.
- Chatbot de atención al cliente en vietnamita: con 10.240 tokens de contexto y soporte de historial de conversación vía `generate_response`, puede mantener diálogos multi-turno con system prompt para definir el tono y las restricciones del asistente.
- Prototipado e investigación en NLP vietnamita: su tamano de 113M parámetros permite experimentar con fine-tuning, evaluación de tokenizers o estudios de arquitectura en una sola GPU consumer, con licencia Apache 2.0 sin restricciones.
- Generación de texto en entornos con recursos limitados: al caber en GPU de gama baja o incluso CPU, es adecuado para aplicaciones embebidas o servicios con presupuesto de cómputo reducido que requieran generación de texto en vietnamita.
- Resumen y reescritura de documentos vietnamitas: la ventana de 10.240 tokens permite procesar documentos de varias páginas en una sola pasada para tareas de resumen o paráfrasis, aunque la calidad en tareas complejas no está validada por benchmarks.
- Educación y aprendizaje de vietnamita: puede emplearse como generador de ejercicios, ejemplos de frases o respuestas de práctica, con la advertencia de que al ser un modelo de 113M parámetros su fiabilidad factual es limitada.
- Filtrado y clasificación de texto preliminar: integrado en pipelines de preprocesamiento para generar etiquetas, completar frases o normalizar texto vietnamita antes de pasarlo a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (113,87M × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,23 GB para pesos; el KV cache para 10.240 tokens con 12 capas y 6 cabezas KV de dimension 64 es reducido (del orden de decenas de MB).
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU o CPU para inferencia con latencia aceptable en lotes pequenos.
- GPU recomendadas: no requiere GPU de datacenter; A100 o H100 solo tendrían sentido para entrenamiento o fine-tuning a gran escala.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código custom); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF en el repo, llama.cpp requeriría conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo usa beam search de 5 beams por defecto, lo que multiplica el coste de decodificación por 5 respecto a greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAI_100M | 113,9M | 10.240 | Vietnamita | Apache 2.0 | Hugging Face, código custom |
| Qwen2.5-0.5B | 494M | 32.768 | Multilingüe (incluye vietnamita) | Apache 2.0 | Hugging Face, ecosistema amplio |
| SmolLM2-135M | 135M | 8.192 | Inglés principalmente | Apache 2.0 | Hugging Face, GGUF disponible |
| PhoGPT-4B | 4B | 2.048 | Vietnamita | Apache 2.0 | Hugging Face |

La comparativa es orientativa: SAI_100M es el único de la lista entrenado exclusivamente para vietnamita en el rango de 100M parámetros, pero carece de benchmarks publicados que permitan validar su calidad frente a alternativas multilingües de tamano similar como SmolLM2-135M o Qwen2.5-0.5B, que cuentan con evaluaciones públicas y soporte en herramientas de despliegue estándar.

## Limitaciones y advertencias

- No hay benchmarks publicados: no es posible verificar la calidad del modelo en tareas estándar (MMLU, HumanEval, GSM8K) ni compararlo objetivamente con alternativas.
- Modelo de 113M parámetros: la capacidad de razonamiento, conocimiento factual y coherencia en generaciones largas es limitada por el tamano; es propenso a alucinaciones en preguntas factuales.
- Entrenado exclusivamente en vietnamita: no se espera un rendimiento aceptable en castellano ni en otros idiomas, aunque el byte fallback del tokenizer evita tokens desconocidos.
- Requiere `trust_remote_code=True`: el modelo usa código custom en transformers, lo que implica ejecutar código del autor; conviene auditar el código antes de usarlo en producción.
- Dependencias muy específicas: la model card fija versiones concretas (torch 2.9.1, transformers 5.9.0, sentencepiece 0.2.1, safetensors 0.7.0, huggingface_hub 1.27.0), lo que puede generar conflictos de compatibilidad en entornos existentes.
- Funcionalidad limitada del adapter: no soporta retorno de attention, hidden states intermedios ni tipos de cache distintos de `DynamicCache`.
- Licencia Apache 2.0 permite uso comercial, pero al no haber evaluación de sesgos ni de seguridad, el despliegue en producción requiere validación propia.
- Proyecto con muy poca tracción (198 descargas, 4 likes) y versionado `dev3.0.2` con modelo base apuntando a sí mismo: la estabilidad y el mantenimiento futuro no están garantizados.
- No se documenta el volumen ni la composición de los datos de entrenamiento, lo que impide evaluar riesgos de contaminación o sesgos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thongbuind/SAI_100M
- Perfil del autor: https://huggingface.co/thongbuind
- Repositorio de transformers (dependencia): https://github.com/huggingface/transformers
- SentencePiece (tokenizer): https://github.com/google/sentencepiece
- Paper de referencia de RoPE: https://arxiv.org/abs/2104.09864
- Paper de referencia de GQA: https://arxiv.org/abs/2305.13245
- Paper de referencia de SwiGLU: https://arxiv.org/abs/2002.05202
