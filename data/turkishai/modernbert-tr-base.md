# turkishai/modernbert-tr-base

## Resumen

ModernBERT-TR Base es un codificador de lenguaje enmascarado (masked language model) de 149,4 millones de parámetros especializado en turco, publicado por turkishai como réplica de pesos del modelo original de ytu-ce-cosmos. Se basa en la arquitectura ModernBERT, con atención alterna global y local, y amplía la ventana de contexto hasta 8.192 tokens, muy por encima de los 512 tokens típicos de los BERT clásicos.

El modelo resuelve tareas de comprensión del lenguaje en turco mediante fine-tuning: clasificación, inferencia entre pares, recuperación de información y aceptabilidad gramatical. Su relevancia radica en combinar una arquitectura moderna con un tokenizador WordPiece con distinción de mayúsculas de 50.008 tokens y un preentrenamiento de 200.000 millones de tokens con una mezcla predominantemente turca (81,4 %).

Esta ficha describe la copia de turkishai, que conserva los pesos originales de ytu-ce-cosmos/modernbert-tr-base y añade ejemplos y material divulgativo; la atribución corresponde al trabajo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención alterna global y local) |
| Parámetros totales | 149,4 millones (149.378.392 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | No disponible (pesos publicados en safetensors y ONNX; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento

ModernBERT-TR sigue la arquitectura ModernBERT con 22 capas, anchura oculta de 768, 12 cabezas de atención y anchura de feed-forward GLU de 1.152. Emplea atención alterna global y local, lo que permite procesar contextos de 8.192 tokens con un coste computacional contenido. El tokenizador es WordPiece con distinción de mayúsculas y 50.008 tokens.

El preentrenamiento parte de inicialización aleatoria con secuencias empaquetadas, enmascaramiento dinámico, BF16 y StableAdamW, con un tamaño de lote efectivo de 1,05 millones de tokens. Fase de 1k: 200.000 millones de tokens a longitud 1.024, con calentamiento de 6.000 millones de tokens hasta una tasa de 5e-4 y enmascaramiento de 0,30; después, una fase de decaimiento corto de 20.000 millones de tokens con enmascaramiento de 0,15 y una continuación de baja tasa (100.000 millones de tokens a 1e-4, enmascaramiento de 0,10). La extensión a 8k añade 50.000 millones de tokens a longitud 8.192 con tasa constante de 2e-4, seguidos de 20.000 millones de tokens de decaimiento terminal con enmascaramiento de 0,10. La mezcla de 1k es aproximadamente 81,4 % turco, 8,5 % inglés, 10,0 % código y 0,1 % texto paralelo; la mezcla de 8k incorpora fuentes turcas de formato largo (PDF, textos legales y documentos extensos). No se documenta uso de RLHF ni DPO en la información disponible.

## Capacidades

- Predicción de tokens enmascarados (fill-mask) con contexto bidireccional.
- Comprensión de texto en turco para clasificación, inferencia entre pares (NLI) y recuperación.
- Evaluación de aceptabilidad gramatical (TrCOLA).
- Procesamiento de documentos largos de hasta 8.192 tokens.
- Extracción de representaciones para linear probing con el encoder congelado.
- Soporte de inferencia mediante ONNX además de PyTorch.
- No dispone de generación autorregresiva, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Clasificación de textos turcos en producción: ajustando una capa de clasificación sobre las representaciones del modelo se pueden etiquetar reseñas, noticias o tickets con 8.192 tokens de contexto para documentos largos.
- Análisis de contratos y textos legales en turco: la inclusión de fuentes legales en la mezcla de 8k y la ventana extendida permiten procesar cláusulas y expedientes completos sin truncar.
- Recuperación de información y búsqueda semántica: las representaciones del encoder son adecuadas para indexar pasajes turcos y para tareas de retrieval evaluadas en TabiBench.
- Corrección y evaluación gramatical asistida: permite puntuar la aceptabilidad de oraciones turcas, útil en herramientas de edición o filtrado de corpus.
- Completado de huecos en sistemas de educación lingüística: el pipeline fill-mask sirve para generar ejercicios de predicción de palabras en contexto.
- Filtrado de datos para entrenamiento de modelos en turco: la clasificación de calidad y la detección de textos incoherentes sobre corpus extensos se benefician de la ventana de 8.192 tokens.
- Despliegue ligero en entornos con recursos limitados: con 149,4 millones de parámetros y exportación ONNX, puede ejecutarse en CPU para tareas de clasificación por lotes.

## Benchmarks y rendimiento

La model card incluye comparaciones cualitativas (gráficas) frente a TabiBERT, BERTurk y mmBERT en 28 tareas de TabiBench, el protocolo TrGLUE de cinco semillas y una evaluación congelada con encoder-fast-eval, pero no proporciona cifras numéricas en el texto disponible.

| Evaluación | Resultado de ModernBERT-TR |
|---|---|
| TabiBench (28 tareas, fine-tuning) | Segundo puesto entre los modelos comparados (sin cifras numéricas disponibles) |
| TrGLUE (protocolo de cinco semillas) | Segundo puesto entre los modelos comparados (sin cifras numéricas disponibles) |
| encoder-fast-eval (encoder congelado, linear probing) | Primer puesto entre los modelos comparados (sin cifras numéricas disponibles) |
| Ranking medio por capacidad (47 tareas) | Lidera clasificación, inferencia entre pares y recuperación; empata con TabiBERT en aceptabilidad (sin cifras numéricas disponibles) |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,3 GB solo para los pesos; con activaciones en contexto de 8.192 tokens, el uso puede superar ligeramente 1 GB.
- VRAM estimada en FP32: aproximadamente 0,6 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); para lotes grandes, A10, L4 o A100.
- Cabe en GPU de consumo: sí, en modelos como GTX 1650 (4 GB), RTX 3050 (8 GB) o superiores.
- Opciones de despliegue: transformers (pipeline fill-mask), ONNX Runtime, TGI; llama.cpp y Ollama no aplican al no existir pesos GGUF documentados. vLLM no es la ruta habitual para encoders de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-TR (itu-ce-cosmos/turkishai) | 149,4 M | 8.192 tokens | Lidera encoder congelado; segundo en TabiBench y TrGLUE | Apache 2.0 | Hugging Face |
| TabiBERT | No disponible | No disponible | Segundo en el grupo; empata en aceptabilidad | No disponible | No disponible |
| BERTurk | No disponible | No disponible | Por detrás en las tres evaluaciones | No disponible | No disponible |
| mmBERT | No disponible | No disponible | Por detrás en las tres evaluaciones | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo exclusivamente de comprensión: no genera texto de forma autorregresiva y no sirve para tareas generativas.
- Entrenado principalmente en turco (81,4 %); el rendimiento en otros idiomas no está garantizado pese a incluir algo de inglés y código.
- Es un modelo réplica de pesos: los resultados de evaluación proceden del trabajo original de ytu-ce-cosmos y deben atribuirse a dicho trabajo.
- Sin datos numéricos de benchmarks en esta ficha, la comparación con alternativas se basa únicamente en las afirmaciones cualitativas de la model card.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y la nota de licencia.
- Riesgo de sesgo inherente a los corpus de preentrenamiento turcos; no se documentan auditorías de sesgo disponibles.
- Enmascaramiento durante el preentrenamiento con tasas variables (0,10 a 0,30); el rendimiento en tareas fuera de distribución no está caracterizado.
- Repositorio de 2,2 GB: incluye revisiones adicionales (1k-no-decay, 1k-decay, 8k-no-decay) que deben seleccionarse con cuidado según el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/modernbert-tr-base
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Revisión original citada: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base/tree/d16b9da8f7dc0eadf8946255ee5f38042bdf59c2
- Blog de publicación: https://cosmos-ytu.github.io/modernbert-tr/
- Colección de modelos: https://huggingface.co/collections/ytu-ce-cosmos/modernbert-tr
- Artículo ModernBERT: https://arxiv.org/abs/2412.13663
- Artículo TabiBench: https://arxiv.org/abs/2512.23065
- Artículo TrGLUE: https://arxiv.org/abs/2512.22100
- Repositorio encoder-fast-eval: https://github.com/mrbesher/encoder-fast-eval
- Dataset TrCOLA: https://huggingface.co/datasets/turkish-nlp-suite/TrCOLA
- Tarjeta interactiva: https://turkishai-blog.static.hf.space/kartlar/modernbert-tr-base.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
