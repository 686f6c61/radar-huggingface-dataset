# rasyosef/AfriModernBERT-base

## Resumen

AfriModernBERT-base es un codificador (encoder) de tipo ModernBERT preentrenado desde cero por el desarrollador rasyosef sobre un corpus de aproximadamente 3.000 millones de tokens que cubre 16 lenguas africanas. No es un modelo generativo: se trata de un modelo de enmascaramiento de tokens (masked language modeling) diseñado para producir representaciones contextuales de texto, sirviendo como base para tareas de comprensión (clasificación de secuencias, etiquetado de tokens, extracción de embeddings, etc.).

Su relevancia radica en dos factores. Primero, la escasez de codificadores de calidad para lenguas africanas de bajos recursos: la mayoría de modelos multilingües (XLM-R, mBERT) dedican una fracción mínima de su capacidad a estos idiomas. Segundo, incorpora las innovaciones de ModernBERT (atención local/global alternada, RoPE, GeGLU) con una ventana de contexto nativa de 4.096 tokens, muy superior a los 512 tokens típicos de BERT-base, lo que habilita tareas sobre documentos largos.

Con 131 millones de parámetros totales (unos 81 millones sin contar embeddings) y licencia Apache 2.0, se posiciona como alternativa ligera y de libre uso comercial para pipelines de NLP en lenguas como swahili, hausa, yoruba, amárico o zulú.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (pre-norm, GeGLU, RoPE, atención local/global alternada) |
| Parametros totales | 131 M (~81 M sin embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización int8/fp16 posible vía herramientas estándar, no documentada por el autor) |
| Idiomas soportados | am, ti, om, so, sw, ha, yo, ig, rw, rn, lg, ny, sn, sot, xh, zu (16 lenguas africanas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos técnicos: 16 capas × tamaño oculto 768, 12 cabezas de atención (dimensión por cabeza 64), tamaño de feed-forward 1.152, vocabulario BPE de 65.152 tokens, atención global cada 3 capas y ventana deslizante de 128 tokens en el resto, RoPE con theta 160.000 en capas globales y 10.000 en locales.

## Arquitectura y entrenamiento

AfriModernBERT-base sigue la arquitectura ModernBERT: transformer encoder con normalización pre-norm, activación GeGLU, embeddings rotatorios (RoPE) y un esquema de atención que alterna capas de atención global con capas de atención local de ventana deslizante de 128 tokens. Esta combinación reduce el coste computacional en secuencias largas y permite extender el contexto a 4.096 tokens de forma nativa. El tokenizador BPE (65.152 entradas) se entrenó específicamente sobre la mezcla de preentrenamiento, lo que mejora la eficiencia de tokenización en estas lenguas frente a vocabularios centrados en inglés.

El entrenamiento se realizó en dos fases sobre texto web de los subconjuntos de FineWeb-2 para las 16 lenguas, totalizando unos 3.000 millones de tokens. La fase 1 consistió en 5 épocas con secuencias de 512 tokens, enmascaramiento del 15 % y learning rate pico de 3e-4 con decaimiento lineal. La fase 2, de extensión de contexto, aplicó 3 épocas con secuencias de 4.096 tokens, enmascaramiento del 15 % y learning rate de 1,2e-4 con decaimiento lineal hasta cero. Todo el entrenamiento se ejecutó en una única GPU NVIDIA RTX PRO 6000 Blackwell (96 GB) con precisión mixta bf16 y FlashAttention-2. No se documenta uso de RLHF ni DPO, algo esperable en un modelo de enmascaramiento.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask): predice tokens ocultos en contexto, útil para evaluación intrínseca y para tareas de completado.
- Generación de embeddings contextuales de texto para las 16 lenguas africanas cubiertas.
- Clasificación de secuencias: análisis de sentimiento, detección de tópicos, clasificación de noticias (por ejemplo, sobre MasakhaNEWS).
- Etiquetado de tokens: reconocimiento de entidades nombradas (NER), etiquetado morfosintáctico, chunking.
- Respuesta a preguntas extractiva mediante ajuste fino con cabeza de span prediction.
- Procesamiento de documentos largos gracias a la ventana nativa de 4.096 tokens, sin necesidad de truncar.
- Tokenización eficiente para las lenguas objetivo gracias al vocabulario BPE específico.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma nativa: es un encoder, no un modelo generativo ni un agente.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reconocimiento de entidades nombradas en lenguas africanas: ajuste fino con `AutoModelForTokenClassification` sobre corpus como MasakhaNER 2.0 para extraer nombres de personas, organizaciones y lugares en swahili, hausa, yoruba o amárico, aprovechando el vocabulario específico para reducir la fragmentación de tokens.
- Clasificación de noticias y análisis de medios: ajuste con `AutoModelForSequenceClassification` sobre MasakhaNEWS para categorizar titulares y artículos en 16 lenguas, con contexto suficiente para procesar el cuerpo completo de una noticia sin truncar.
- Búsqueda semántica y recuperación de información multilingüe: uso del encoder para generar embeddings de documentos y consultas en un motor de búsqueda vectorial orientado a contenidos en lenguas africanas de bajos recursos.
- Moderación de contenido y filtrado de texto: clasificación de comentarios o publicaciones en redes sociales para detectar toxicidad o spam, con la ventaja de una licencia Apache 2.0 que permite uso comercial sin restricciones.
- Análisis de sentimiento en atención al cliente: clasificación de reseñas y tickets en swahili, zulú o hausa para enrutamiento automático, con un modelo de 131 M de parámetros que cabe en infraestructura modesta.
- Etiquetado de datos a escala para construcción de corpus: uso del modelo como anotador automático (weak labeling) en pipelines de creación de datasets etiquetados para lenguas con pocos recursos.
- Procesamiento de documentos legales o administrativos largos: la ventana de 4.096 tokens permite clasificar contratos o formularios completos sin segmentación manual, algo inviable con BERT-base de 512 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados en tareas downstream (MasakhaNER 2.0, MasakhaNEWS, SIB-200) están "coming soon" y no se han publicado cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,5 GB de pesos (131 M × 4 bytes); en bf16/fp16, unos 0,26 GB. El repositorio ocupa 6,8 GB porque incluye múltiples artefactos, pero el modelo en sí es muy ligero.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente. Una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden ejecutar inferencia en fp16. Para ajuste fino se recomienda RTX 4090, A100 o H100 si se usan lotes grandes y secuencias de 4.096 tokens.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más.
- Opciones de despliegue: transformers (nativo), con soporte de FlashAttention-2 mediante `attn_implementation="flash_attention_2"`; también es compatible con ONNX Runtime y con despliegue vía TGI o vLLM en modo embedding (no generativo). Ollama y llama.cpp no son adecuados para un encoder de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (16 capas, 768 ocultos), se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AfriModernBERT-base | 131 M | 4.096 | 16 lenguas africanas | Apache 2.0 | Encoder ModernBERT específico para lenguas africanas |
| AfriModernBERT-small | no disponible | no disponible | 16 lenguas africanas | Apache 2.0 | Hermano menor, mismo tokenizador y datos |
| ModernBERT-base (AnswerDotAI) | 149 M | 8.192 | Principalmente inglés | Apache 2.0 | Referencia arquitectónica; no cubre lenguas africanas |
| XLM-R base | 278 M | 512 | 100 idiomas | MIT | Multilingüe pero con cobertura mínima por lengua africana |
| mBERT | 178 M | 512 | 104 idiomas | Apache 2.0 | Multilingüe clásico, contexto corto |

La comparativa con XLM-R y mBERT es cualitativa: no hay benchmarks publicados de AfriModernBERT-base que permitan una comparación numérica. La ventaja teórica del modelo es un vocabulario y unos datos de entrenamiento dedicados a las 16 lenguas, frente al reparto de capacidad de los modelos multilingües generalistas.

## Limitaciones y advertencias

- Entrenado únicamente con texto web de FineWeb-2: puede contener errores, sesgos y contenido ofensivo pese al filtrado aplicado.
- No entrenado en inglés ni en lenguas de altos recursos: el texto con cambio de código (code-switching) y las entidades nombradas extranjeras pueden procesarse peor.
- Riesgo de alucinación: al ser un modelo de enmascaramiento, no genera texto libre, pero las predicciones fill-mask pueden ser incorrectas o reflejar sesgos del corpus.
- Cobertura lingüística limitada a las 16 lenguas listadas; no debe usarse con otras lenguas sin validación previa.
- Sin resultados de benchmarks publicados: no es posible evaluar su calidad relativa frente a alternativas sin realizar una evaluación propia.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones de los datos de origen (FineWeb-2) si se redistribuye el modelo.
- Es un encoder, no un modelo generativo: no sirve para tareas de generación de texto, agentes ni tool calling.
- Para producción, requiere ajuste fino específico por tarea; el modelo base solo produce representaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/AfriModernBERT-base
- Modelo hermano: https://huggingface.co/rasyosef/AfriModernBERT-small
- Arquitectura ModernBERT (paper): https://arxiv.org/abs/2412.13663
- Dataset FineWeb-2 (paper): https://arxiv.org/abs/2506.20920
- Dataset FineWeb-2 en Hugging Face: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Modelo de referencia ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
