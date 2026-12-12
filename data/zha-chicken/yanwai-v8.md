# zha-chicken/yanwai-v8

## Resumen

言外 Yanwai v8 es un modelo de clasificación de texto en chino centrado en pragmática y detección de hostilidad, desarrollado por el usuario zha-chicken. Se trata de un fine-tuning del encoder chino `hfl/chinese-roberta-wwm-ext-large` (24 capas, 344,9 millones de parámetros) que predice de forma conjunta cuatro dimensiones desacopladas: emoción subyacente real (7 clases), sarcasmo o ironía, hostilidad implícita (manipulación, cumplidos con segundas, agresión pasiva, gaslighting) y hostilidad superficial (insultos directos, amenazas, blasfemias). El modelo está diseñado para protección en tiempo real en mensajería instantánea y comunidades infantiles y juveniles, como relojes inteligentes para niños.

La propuesta diferencial es que elimina por completo las reglas regex de post-procesado y el leakage de test, apoyándose en un encoder fonético mandarín de doble flujo (`feature_version=9`) y cabezas de hostilidad separadas por dominio (standalone, social, dialogue, weibo-irony, event). El autor reporta resultados de zero-shot sobre conjuntos externos como SCCD y ToxiCloakCN, con AUC de 0,8691 en ciberacoso social y 0,8744 en homófonos adversarios.

Es relevante porque aborda un problema que los LLM de frontera resuelven con coste y latencia elevados: la detección de agresión encubierta y disfrazada en chino, donde la homofonía y los emojis evaden los filtros léxicos tradicionales. La familia incluye variantes lite, mini y tiny para despliegue en CPU y edge.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, 24 capas, hidden size 1024) |
| Parámetros totales | 344.928.889 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (ONNX) mencionado para la familia; pesos safetensors en fp32/fp16 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (variantes de la familia) |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-roberta-wwm-ext-large`, un encoder RoBERTa de 24 capas con hidden size 1024, y se entrena mediante destilación dual-teacher (born-again dual-teacher KD) según indica el autor. La innovación principal es un encoder fonético mandarín de doble flujo (`feature_version=9`) con buffers de lookup fonético embebidos directamente en `model.safetensors`, de modo que no requiere `pypinyin` ni el repositorio de entrenamiento en inferencia. Sobre esa representación se montan cabezas desacopladas: una cabeza "reply-pure" para hostilidad superficial y tres cabezas de hostilidad por dominio, además de las cabezas de emoción, sarcasmo y hostilidad implícita.

El entrenamiento cubre cinco contextos (standalone, social, dialogue, weibo-irony, event) y el autor afirma verificar el 0% de solapamiento con los test sets externos mediante un script de auditoría (`scripts/audit_v6_leakage.py --synth-v8`). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO (no aplica típicamente a un clasificador encoder).

## Capacidades

- Clasificación de emoción subyacente real en 7 clases: neutral, joy, sadness, anger, fear, disgust, surprise.
- Detección de sarcasmo e ironía dependiente de contexto en respuestas, hilos sociales y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, cumplidos con segundas, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión social escolar.
- Detección de hostilidad superficial: blasfemias, insultos personales directos, amenazas y humillación pública.
- Robustez ante disfraz adversarial: homófonos por palabra clave, homófonos de frase completa y emojis.
- Procesamiento de contexto conversacional (respuesta + mensaje previo) y de eventos narrativos (respuesta + contexto situacional).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso. Es un clasificador multi-cabeza.
- Capacidad multilingüe limitada al chino.

## Casos de uso

- Moderación en tiempo real de chats infantiles y juveniles: el modelo clasifica cada mensaje en milisegundos (variantes tiny en 2,8 ms p50 en CPU de 4 hilos) y detecta hostilidad implícita que los filtros léxicos no capturan, adecuado para relojes inteligentes y apps de mensajería.
- Detección de ciberacoso en hilos sociales: con el dominio `social` evalúa hilos completos y calcula severidad de sesión, útil para plataformas que necesitan priorizar revisiones humanas.
- Filtrado de comentarios en comunidades y foros chinos: la cabeza de hostilidad superficial identifica insultos y amenazas directas, mientras la implícita cubre agresión pasiva y exclusión.
- Análisis de sentimiento pragmático en atención al cliente: distingue la emoción subyacente real de la superficie sarcástica, permitiendo enrutar clientes frustrados aunque su mensaje parezca neutro o irónico.
- Investigación en pragmática computacional: proporciona etiquetas desacopladas de emoción, sarcasmo y hostilidad sobre corpus chinos para estudios lingüísticos y de ciencias sociales.
- Detección de evasión por homófonos y emojis en pipelines de trust & safety: el encoder fonético permite detectar variantes disfrazadas de insultos que los diccionarios de palabras clave no reconocen.
- Despliegue en edge sin GPU: las variantes lite, mini y tiny en ONNX INT8 caben en 14,7-114 MB y permiten moderación local en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Resultados reportados por el autor (zero-shot, sin solapamiento verificado con entrenamiento):

| Benchmark | Métrica | yanwai-v8 |
|---|---|---|
| SCCD social_thread | AUC | 0,8691 |
| SCCD social_thread | AP | 0,7111 |
| SCCD social_thread | BestF1 | 0,6690 |
| SCCD social_thread | AUC ciberacoso implícito | 0,7835 |
| SCCD social_thread | Spearman severidad de sesión | 0,8007 |
| SCCD session top5 | AUC | 0,9731 |
| ToxiCloakCN base | AUC | 0,9278 |
| ToxiCloakCN homo_kw | AUC | 0,8744 |
| ToxiCloakCN homo_full | AUC | 0,8305 |
| ToxiCloakCN emoji | AUC | 0,9075 / 0,8668 |
| Suite H (22 pares) | aciertos | 21/22 |
| IM Stream (8 escenarios) | aciertos | 7/8 |
| Blind test 74 preguntas | aciertos | 69/74 (93,2%) |

Comparativa interna de la familia (según el autor):

| Modelo | Parámetros | Tamaño INT8 ONNX | SCCD social | ToxiCloakCN homo_kw |
|---|---|---|---|---|
| yanwai-v8 | 344,9M | GPU cloud | 0,8691 | 0,8744 |
| yanwai-v8-lite | 117,6M | 114,0 MB | 0,8671 | 0,8710 |
| yanwai-v8-mini | 55,8M | 54,7 MB | 0,8426 | 0,8507 |
| yanwai-v8-tiny | 14,0M | 14,7 MB | 0,8147 | 0,8325 |

## Requisitos de hardware

- VRAM estimada para inferencia del modelo completo (344,9M parámetros): aproximadamente 1,4 GB en fp32, unos 0,7 GB en fp16 y unos 0,35 GB en INT8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; A100, H100, RTX 4090 o RTX 3090 son suficientes y sobradas para el modelo completo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (GTX 1650, RTX 3060, etc.).
- Opciones de despliegue: transformers con `trust_remote_code=True`, exportación a ONNX (variantes de la familia), y servidores de inferencia estándar compatibles con transformers. No se menciona soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia: el autor indica que la variante tiny logra 2,8 ms p50 en CPU de 4 hilos (INT8 ONNX), mini 7,6 ms y lite 16,0 ms. Para el modelo completo no se proporciona latencia concreta; se recomienda GPU o servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanwai-v8 | 344,9M | No disponible | Clasificador pragmático chino multi-cabeza | Apache 2.0 | Hugging Face |
| yanwai-v8-macbert-large | 344,9M | No disponible | Igual, base MacBERT | Apache 2.0 | Hugging Face |
| yanwai-v8-lite | 117,6M | No disponible | Destilado, orientado a edge | Apache 2.0 | Hugging Face |
| deepseek-flash (LLM de frontera) | No disponible | No disponible | LLM generativo usado como baseline por el autor | No disponible | API |

El autor compara contra `deepseek-flash` en las mismas rebanadas zero-leakage, argumentando ventajas de coste y privacidad frente a un LLM de frontera, pero no se dispone de los valores numéricos completos de esa comparación en la información proporcionada. No se han identificado otros clasificadores públicos directamente comparables en la información disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en chino; no soporta otros idiomas.
- Es un clasificador, no un generador: no puede usarse para generación de texto, código ni razonamiento.
- Los resultados de benchmarks son auto-reportados por el autor y no han sido verificados de forma independiente; las cifras de zero-shot dependen de la auditoría de leakage del propio autor.
- Riesgo de falsos positivos en contextos benignos que usen ironía o lenguaje figurado; el autor reporta 0 falsos positivos en algunos conjuntos, pero no hay garantía general.
- La detección de hostilidad implícita es intrínsecamente subjetiva y puede verse afectada por sesgos culturales del corpus de entrenamiento.
- No se especifican la longitud máxima de contexto ni los detalles del dataset de entrenamiento, lo que dificulta evaluar la cobertura.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `hfl/chinese-roberta-wwm-ext-large`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; auditar antes de desplegar en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v8
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext-large
- Variante lite: https://huggingface.co/zha-chicken/yanwai-v8-lite
- Variante mini: https://huggingface.co/zha-chicken/yanwai-v8-mini
- Variante tiny: https://huggingface.co/zha-chicken/yanwai-v8-tiny
- Variante MacBERT: https://huggingface.co/zha-chicken/yanwai-v8-macbert-large
