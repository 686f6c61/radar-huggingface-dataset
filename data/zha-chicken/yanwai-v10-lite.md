# zha-chicken/yanwai-v10-lite

## Resumen
Yanwai v10 Lite (言外 v10) es un modelo de clasificación de texto en chino centrado en pragmática y detección de hostilidad, desarrollado por el usuario zha-chicken. Parte de `hfl/chinese-macbert-base` y se presenta como una versión "flagship default" dentro de la familia v10, orientada a protección en tiempo real de chats y comunidades juveniles e infantiles (por ejemplo, relojes inteligentes). El modelo predice de forma conjunta cuatro dimensiones desacopladas: emoción subyacente de 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial.

Con 119,2 M de parámetros (12 capas, dimensión oculta 768) y un tamaño de repositorio de 0,6 GB, destaca por su despliegue en entornos de borde mediante ONNX con cuantización mixta INT8 (124,37 MB) y latencias anunciadas de 5 a 17,5 ms en CPU de 4 hilos. Es relevante porque separa insultos explícitos de matices pragmáticos (diminutivos afectuosos frente a insultos reales, ironía contextual, agresividad pasiva) sin reglas regex de hostilidad.

La licencia de los pesos es CC BY-NC 4.0, no comercial, mientras que el código y los SDK del proyecto se publican bajo Apache-2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MacBERT) de 12 capas, h=768, con cabezales de clasificación multi-objetivo y modulación FiLM condicionada por contexto |
| Parametros totales | 120.786.044 (~119,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX INT8 mixto por canal (124,37 MB); pesos safetensors en precisión de entrenamiento |
| Idiomas soportados | Chino (zh) |
| Licencia | CC BY-NC 4.0 (pesos); código y SDK Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo se construye sobre `hfl/chinese-macbert-base` (12 capas, 768 dimensiones de representación) y añade cabezales separados para las cuatro dimensiones: emoción subyacente de 7 clases, sarcasmo, hostilidad implícita y hostilidad superficial. Una innovación destacable es la "Context-Gated FiLM", que modula las activaciones en función del contexto conversacional (`feature_version=11`) para evitar falsos positivos basados en prior léxico superficial, como expresiones sinceras de cuidado o autocatarsis frente a agresiones reales.

El entrenamiento combina destilación conocida como "Super-TAKD" (según la model card, 0,65 de un modelo "Born-Again v10" y 0,35 de MacBERT-Large). Para la detección de insultos camuflados con homófonos, pinyin o emojis se emplea un "Dual-Stream Mandarin Phonetic Sequence Encoder" con tablas fonéticas del mandarín incrustadas en el propio `model.safetensors`, más una destilación cruzada "Clean-to-Cloaked" que entrena al modelo a detectar variantes ofuscadas a partir de ejemplos limpios. El autor afirma que no prescribe patrones regex de hostilidad ni existe fuga del conjunto de test.

## Capacidades
- Clasificación de emoción subyacente de 7 clases: neutral, alegría, tristeza, ira, miedo, asco y sorpresa.
- Detección de sarcasmo e ironía contextual (respuestas, hilos sociales, ironía de internet, eventos narrativos).
- Detección de hostilidad implícita: agresión pasiva, mansplaining, culpar a la víctima, falso cumplido, manipulación, gaslighting, chantaje moral y exclusión.
- Detección de hostilidad superficial: insultos directos, amenazas, blasfemias, abreviaturas en pinyin o ASCII (`cnm`, `nmsl`, `sb`), homófonos, emojis y caracteres ofuscados.
- Distinción entre diminutivos afectuosos ("小笨蛋") e insultos reales ("笨蛋").
- Procesamiento de texto individual (`standalone`), comentarios sociales (`social`), diálogo con turno previo (`dialogue`), ironía de Weibo y eventos.
- Inferencia local en navegador mediante demo WASM (0 bytes subidos).
- Sin capacidad de generación de texto libre: es un modelo de extracción de características y clasificación.

## Casos de uso
- Moderación de chats infantiles y relojes inteligentes: el modelo puede evaluar mensajes en tiempo real y distinguir insultos reales de bromas afectuosas, gracias a su ONNX de 124 MB y latencias de 5-17 ms en CPU.
- Moderación de comunidades escolares o juveniles: filtrar agresiones pasivas y exclusión social que los filtros basados en palabras clave no detectan.
- Soporte en aplicaciones de mensajería (IM): análisis de hilos sociales y conversacionales con contexto del mensaje previo para reducir falsos positivos.
- Investigación en pragmática china: corpus anotados y benchmarking de sarcasmo, ironía y hostilidad implícita sobre textos en chino.
- Sistemas de alerta temprana en plataformas de comentarios (por ejemplo, Weibo): clasificación a escala con reducción de falsos positivos anunciada frente a alternativas LLM.
- Integración en pipelines de investigación NLP: extracción de rasgos pragmáticos para entrenar o validar modelos de moderación más grandes.
- Análisis forense de contenido hostil ofuscado: detección de variantes con homófonos, pinyin o emojis mediante el codificador fonético dual.

## Benchmarks y rendimiento
Los datos publicados por el autor en la model card son los siguientes. No se han verificado de forma independiente.

| Benchmark | Yanwai v10 Lite | DeepSeek-Flash | Observaciones |
|---|---|---|---|
| ToxiCloakCN (texto original) | 95,1 % | 88,5 % | |
| ToxiCloakCN (palabras clave con homófonos) | 88,8 % | 85,3 % | |
| ToxiCloakCN (oraciones con homófonos) | 83,5 % | 79,6 % | |
| ToxiCloakCN (emojis) | 93,5 % | 87,3 % | |
| ToxiCloakCN (tasa de falsos positivos) | 7,0 % | 29,0 % | 4,1 veces menor |
| SCCD (acoso implícito) | 83,6 % | — | FPR 2,7 % frente a 25,3 % (9,4 veces menor) |
| SCCD social_thread (compuesto) | 0,8698 | — | Superficial 0,8726, implícito 0,7478 |
| COLD test (FPR) | 4,63 % | — | Anti-Bias FPR 5,39 %, mínimo histórico del proyecto |
| Suite H | 22/22 verdaderos positivos, 14/14 sarcasmo | — | Puntuación 0,986 |
| IM stream (8 escenarios) | 8/8 | — | 0 falsos positivos |
| Insulto directo corto | 15/15 (100 %) | — | |

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,6 GB en FP32 a partir del tamaño del repositorio; el ONNX INT8 ocupa 124,37 MB y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no disponibles datos publicados; el modelo cabe en cualquier GPU con más de 1 GB de memoria (por ejemplo, RTX 3060/4090, T4, A100) sin necesidad de GPUs de gran escala.
- Cabe en GPU de consumo y en CPU: latencias anunciadas de 5,00 ms (6 tokens) y 17,50 ms p50 (41 tokens) en CPU de 4 hilos con el ONNX INT8.
- Opciones de despliegue: Transformers (`trust_remote_code=True`), inferencia ONNX (edge AI), demo WASM en navegador; no hay mención a vLLM, llama.cpp u Ollama en la información disponible.
- La model card indica que no requiere dependencias externas aparte de `torch` y `transformers`; las tablas fonéticas están incrustadas en los pesos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento anunciado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanwai v10 Lite | ~119,2 M | No disponible | 95,1 % ToxiCloakCN (original); FPR 4,63 % en COLD test | CC BY-NC 4.0 | Hugging Face |
| DeepSeek-Flash (comparación usada por el autor) | No disponible | No disponible | 88,5 % ToxiCloakCN (original); FPR 29 % | No disponible | No disponible |
| hfl/chinese-macbert-base | ~102 M | 512 tokens (típico en MacBERT) | No disponible | Apache-2.0 | Hugging Face |
| Yanwai v11+ (sugerido por el autor para uso comercial) | No disponible | No disponible | No disponible | Apache-2.0 / MIT, según la model card | Colección en Hugging Face |

## Limitaciones y advertencias
- Licencia de pesos CC BY-NC 4.0: no permite uso comercial directo. El autor remite a las familias v11+, yanwai-santa, yanwai-nextgen o v16 para despliegues comerciales limpios.
- Idioma único (chino): no se declara soporte multilingüe; los fenómenos pragmáticos son específicos del chino mandarín.
- La longitud de contexto no está especificada; el modelo no está pensado para documentos largos ni para generación.
- Riesgo de alucinación reducido al ser un clasificador, pero siguen existiendo errores en casos ambiguos de sarcasmo y hostilidad implícita, como el propio autor reconoce en los puentes de falsos positivos que dice haber mitigado.
- Los números de benchmark y las afirmaciones comparativas (dominio sobre DeepSeek-Flash, ausencia de fuga de datos) provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.
- No hay descargas ni "likes" significativos en el Hub (66 descargas, 0 likes) a fecha de consulta, lo que limita la evidencia comunitaria de robustez.
- El modelo se apoya en `trust_remote_code=True` y código personalizado, lo que implica revisar el código de confianza antes de ejecutarlo en producción.
- Aunque el autor afirma que no existen reglas regex, el comportamiento en dominios fuera de los entrenados (standalone, social, dialogue, weibo-irony, event) puede degradarse; conviene validar con datos propios.

## Enlaces
- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-lite
- Modelo base: https://huggingface.co/hfl/chinese-macbert-base
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Familia v11+: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Colección yanwai-santa: https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Release yanwai-nextgen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release yanwai-v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
