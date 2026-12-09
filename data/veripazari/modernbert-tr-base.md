# veripazari/modernbert-tr-base

## Resumen

ModernBERT-TR es un codificador (encoder) de tipo masked language model especializado en turco, desarrollado originalmente por el grupo ytu-ce-cosmos y reempaquetado por VeriPazarı. Se basa en la arquitectura ModernBERT, que combina atención global y local para ofrecer una ventana de contexto de 8.192 tokens, muy superior a la de los encoders BERT clásicos limitados a 512. Con 149,4 millones de parámetros, está pensado para tareas de comprensión del lenguaje (clasificación, extracción de entidades, recuperación de información, inferencia) sobre textos largos en turco.

El modelo se entrena desde cero (inicialización aleatoria) con un pipeline por fases que incluye preentrenamiento a 1.024 tokens, extensión de contexto a 8.192 tokens y varias rondas de decaimiento de la tasa de aprendizaje. Su relevancia actual radica en que cubre un hueco práctico: encoders de contexto largo y alto rendimiento para una lengua con menos recursos que el inglés, compitiendo directamente con TabiBERT, BERTurk y mmBERT en conjuntos de evaluación turcos.

La ficha corresponde al repositorio `veripazari/modernbert-tr-base`, una copia archivada y traducida al turco de la documentación original. La licencia Apache-2.0 permite uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención global y local) |
| Parametros totales | 149.378.392 (149,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (formato ONNX y safetensors; cuantizaciones publicadas no especificadas) |
| Idiomas soportados | turco (tr); entrenamiento con mezcla mayoritariamente turca, algo de inglés y código |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

Otros datos tecnicos: 22 capas, anchura oculta de 768, 12 cabezas de atención, anchura de feed-forward GLU de 1.152, tokenizer WordPiece sensible a mayúsculas con 50.008 tokens.

## Arquitectura y entrenamiento

ModernBERT-TR emplea la arquitectura ModernBERT, un encoder transformer que alterna capas de atención global y local para reducir el coste computacional y permitir contextos largos. Incluye feed-forward con compuertas (GLU) de anchura 1.152 y un tokenizer WordPiece sensible a mayúsculas de 50.008 tokens. El modelo se preentrena desde cero con secuencias empaquetadas, enmascaramiento dinámico, precisión BF16 y el optimizador StableAdamW, con un tamaño de lote efectivo de 1,05 millones de tokens.

El entrenamiento se organiza en fases: preentrenamiento a 1.024 tokens con 200.000 millones de tokens (warmup hasta 5e-4 y luego tasa constante, 30 % de enmascaramiento); continuación corta con decaimiento (20.000 millones de tokens, 15 % de máscara); continuación a baja tasa (unos 100.000 millones de tokens a 1e-4, 10 % de máscara); combinación de decaimientos; extensión de contexto a 8.192 tokens con 50.000 millones de tokens a 2e-4 (30 % de máscara); y decaimiento terminal de 20.000 millones de tokens. La mezcla de preentrenamiento a 1k es aproximadamente 81,4 % turco, 8,5 % inglés, 10,0 % código y 0,1 % texto paralelo; la mezcla a 8k añade PDF largos en turco, textos legales y documentos extensos.

## Capacidades

- Relleno de máscaras (fill-mask) y modelado de lenguaje enmascarado en turco.
- Codificación de texto para clasificación de secuencias y etiquetado de tokens (NER, POS, etc.).
- Inferencia de lenguaje natural (NLI) y tareas de pares de frases.
- Recuperación de información y ranking mediante embeddings del encoder.
- Procesamiento de documentos largos gracias a su contexto de 8.192 tokens.
- Evaluado en 28 tareas de TabiBench, TrGLUE y probing lineal con encoder congelado.
- No es un modelo generativo: no soporta tool calling, agentes ni modo thinking.
- Capacidades multilingües limitadas: el entrenamiento incluye algo de inglés y código, pero el foco es el turco.

## Casos de uso

- Clasificación de documentos legales: el contexto de 8.192 tokens permite procesar contratos o sentencias completas sin truncar, asignando categorías o detectando cláusulas.
- Extracción de entidades nombradas (NER) en noticias y textos administrativos turcos: el encoder tokeniza y etiqueta secuencias largas, útil para pipelines de enriquecimiento de datos.
- Búsqueda semántica y recuperación: los embeddings del encoder sirven para construir índices vectoriales y recuperar pasajes relevantes en corpus turcos extensos.
- Análisis de opiniones y moderación de contenido: clasificación de reseñas o comentarios con contexto amplio para captar matices en conversaciones largas.
- Inferencia de lenguaje natural para asistentes de atención al cliente: determinar si una consulta implica una respuesta o contradice una política documentada.
- Procesamiento de PDFs y documentación técnica: al entrenarse con PDF largos en turco, es adecuado para resumir o clasificar informes extensos.
- Detección de similitud entre pares de textos: comparación de versiones de documentos o duplicados en bases de conocimiento.

## Benchmarks y rendimiento

La model card reporta evaluaciones sobre 28 tareas de TabiBench, el protocolo TrGLUE con cinco semillas fijas y probing lineal con encoder congelado (`encoder-fast-eval`). Según el autor, ModernBERT-TR lidera en la evaluación con encoder congelado y ocupa el segundo puesto en TabiBench y TrGLUE. No se proporcionan cifras numéricas concretas en la información disponible, solo rankings relativos frente a TabiBERT, BERTurk y mmBERT.

| Evaluacion | Posicion reportada |
|---|---|
| Encoder congelado (fast-eval) | Lider |
| TabiBench (28 tareas) | Segundo |
| TrGLUE | Segundo |
| Clasificacion, inferencia y retrieval | Lider por capacidad |
| Aceptabilidad | Empate con TabiBERT |

No se han publicado cifras numericas detalladas de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en FP16/BF16 el modelo ocupa aproximadamente 0,3 GB de pesos; en FP32 unos 0,6 GB. Con overhead de activaciones para lotes pequeños, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con 4 GB o más (RTX 3060, RTX 4090, A100, H100). Para lotes grandes y secuencias de 8.192 tokens conviene 16 GB o más.
- Cabe en GPU consumer: sí, incluso en tarjetas de gama baja y en CPU para inferencia puntual.
- Despliegue: transformers (pipeline fill-mask), ONNX Runtime (hay pesos ONNX), vLLM no aplica (no generativo), TGI con soporte de encoders, y exportación a llama.cpp/GGUF no es el flujo habitual para encoders.
- Latencia y throughput: no disponibles en la información proporcionada; el contexto largo incrementa el coste cuadráticamente en capas globales, aunque la atención local de ModernBERT lo mitiga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ModernBERT-TR | 149,4 M | 8.192 | Apache-2.0 | Lider en encoder congelado; segundo en TabiBench y TrGLUE |
| TabiBERT | no disponible | no disponible | no disponible | Empata en aceptabilidad y supera en TabiBench/TrGLUE según el autor |
| BERTurk | no disponible | 512 (BERT clásico) | no disponible | Referencia previa para turco, contexto corto |
| mmBERT | no disponible | no disponible | no disponible | Modelo multilingüe comparado en la evaluación |

Los datos de parámetros, contexto y licencia de los modelos comparables no se detallan en la información disponible.

## Limitaciones y advertencias

- Es un encoder de modelado enmascarado: no genera texto libre ni mantiene conversaciones; no sirve para tareas generativas.
- El foco es el turco; el rendimiento en otros idiomas, incluido el castellano, no está garantizado ni evaluado.
- Riesgo de sesgos heredados del corpus de entrenamiento (mayoritariamente turco, con componentes web, legales y de código).
- Posible alucinación en tareas de relleno de máscaras cuando el contexto es ambiguo; las predicciones deben validarse en producción.
- El repositorio es una copia archivada por un tercero (VeriPazarı); conviene referenciar el repositorio original `ytu-ce-cosmos/modernbert-tr-base` para versiones y soporte.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrece garantía alguna por parte de los autores.
- No se han publicado cifras absolutas de benchmarks, solo rankings; la comparación debe tomarse con cautela.

## Enlaces

- Repositorio Hugging Face (copia): https://huggingface.co/veripazari/modernbert-tr-base
- Repositorio original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Blog de la versión: https://cosmos-ytu.github.io/modernbert-tr/
- Colección de modelos: https://huggingface.co/collections/ytu-ce-cosmos/modernbert-tr
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Paper TabiBench: https://arxiv.org/abs/2512.23065
- Paper TrGLUE: https://arxiv.org/abs/2512.22100
- Herramienta encoder-fast-eval: https://github.com/mrbesher/encoder-fast-eval
- Plataforma VeriPazarı: https://veripazari.com.tr
