# zha-chicken/yanwai-v10-lite

## Resumen

Yanwai v10 Lite (zha-chicken/yanwai-v10-lite) es un modelo de clasificacion de texto en chino disenado para deteccion de pragmatica implicita y hostilidad en conversaciones. Lo desarrolla el usuario zha-chicken y se basa en el modelo preentrenado hfl/chinese-macbert-base (HFL, licencia Apache-2.0), con 119,2 millones de parametros (12 capas, dimension oculta 768). El modelo resuelve un problema concreto: detectar sarcasmo, hostilidad implicita y hostilidad superficial en mensajes de mensajeria instantanea y comunidades juveniles, incluyendo ofuscaciones como homofonos, abreviaturas de pinyin, emojis y separacion de glifos, sin usar reglas regex.

La propuesta tecnica se apoya en dos innovaciones: modulacion FiLM condicionada por contexto (feature_version=11) para reducir falsos positivos por prior lexico, y destilacion cruzada Clean-to-Cloaked para robustez ante ofuscacion. El modelo predice de forma conjunta cuatro dimensiones desacopladas: emocion subyacente (7 clases), sarcasmo, hostilidad implicita y hostilidad superficial. Su relevancia actual radica en que ofrece una alternativa ligera (124,37 MB en ONNX INT8, 5-17,5 ms en CPU de 4 hilos) para despliegue en edge y proteccion de menores, con metricas publicadas frente a modelos como DeepSeek-Flash en benchmarks de toxicidad en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MacBERT, 12 capas, h=768) con cabeceras de clasificacion multiple y modulacion FiLM condicionada por contexto |
| Parametros totales | 119,2 M (120.786.044 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 per-channel mixta (ONNX), con perdida de precision nula segun el autor |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | hfl/chinese-macbert-base |
| Tamano del repositorio | 0,6 GB |
| Tamano ONNX INT8 | 124,37 MB (3,71x menor) |
| Pipeline | text-classification |
| Libreria | transformers (con trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de hfl/chinese-macbert-base, un encoder transformer de 12 capas y dimension oculta 768, y anade cabeceras especificas para predecir cuatro dimensiones pragmaticas de forma conjunta: emocion subyacente de 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), sarcasmo, hostilidad implicita y hostilidad superficial. La innovacion principal es la modulacion FiLM condicionada por contexto (feature_version=11), que ajusta las representaciones internas segun el contexto conversacional (standalone, social, dialogue, weibo-irony, event) para eliminar falsos positivos derivados de priors lexicos benignos, como expresiones sinceras de cuidado o diminutivos afectuosos.

El entrenamiento combina una estrategia de destilacion denominada Super-TAKD (0,65 born-again v10 + 0,35 MacBERT-Large) con destilacion cruzada Clean-to-Cloaked, que expone al modelo a vistas ofuscadas de textos limpios para mejorar la robustez ante homofonos, abreviaturas de pinyin y emojis. El autor declara cero reglas regex de hostilidad y cero fuga de datos de test (feature_version=11, auditoria de solapamiento verificada con scripts/audit_v6_leakage.py --synth-v10). Tambien incorpora un codificador dual-stream de secuencias foneticas del mandarin (equivalencias z/zh, c/ch, s/sh, n/l, f/h, r/l, u/v) con buffers de busqueda fonetica embebidos en model.safetensors, sin dependencias externas en inferencia. No se detallan el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Clasificacion de emocion subyacente en 7 clases, distinguiendo la actitud real del hablante frente a la superficie sarcastica.
- Deteccion de sarcasmo e ironia dependiente de contexto en respuestas, hilos sociales, internet chino moderno y eventos narrativos.
- Deteccion de hostilidad implicita: manipulacion encubierta, victim blaming con giro concesivo, preguntas de presuncion de fallo, cumplidos con doble filo, agresion pasiva, gaslighting/DARVO, chantaje moral y exclusion escolar.
- Deteccion de hostilidad superficial: insultos directos, blasfemias en ASCII o abreviaturas de pinyin (cnm, nmsl, sb), amenazas y abuso ofuscado mediante homofonos, emojis o separacion de glifos.
- Separacion entre diminutivos afectuosos (por ejemplo, 小笨蛋) e insultos reales (笨蛋), orientada a entornos infantiles.
- Analisis de contexto conversacional en cinco dominios: standalone, social, dialogue, weibo-irony y event.
- Inferencia en edge mediante ONNX INT8 (124,37 MB) con latencias de 5,00 ms (6 tokens) y 17,50 ms p50 (41 tokens) en CPU de 4 hilos.
- Demo local en navegador mediante WebAssembly sin subida de datos.
- No se menciona soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Proteccion de menores en relojes inteligentes y comunidades infantiles: el modelo clasifica en tiempo real mensajes entrantes separando diminutivos afectuosos de insultos reales, con latencia de 5-17,5 ms en CPU y un paquete ONNX de 124 MB apto para dispositivos de baja potencia.
- Moderacion de chats de mensajeria instantanea: analiza respuestas en contexto (reply + previous) para detectar hostilidad implicita como victim blaming o preguntas de presuncion de fallo que los filtros lexicos no capturan.
- Deteccion de ciberacoso ofuscado en redes sociales: identifica abuso mediante homofonos, abreviaturas de pinyin, emojis o separacion de glifos gracias al codificador fonetico dual-stream y la destilacion Clean-to-Cloaked.
- Analisis de sarcasmo en foros y redes chinas: clasifica ironia en hilos sociales y publicaciones de estilo weibo, util para estudios de pragmatica o sistemas de analisis de sentimiento que necesitan distinguir emocion real de superficie.
- Filtrado de comentarios en plataformas educativas o juveniles: con una tasa de falsos positivos declarada del 2,7% en SCCD (frente al 25,3% de DeepSeek-Flash), reduce la censura erronea de comentarios benignos.
- Auditoria de toxicidad en pipelines de moderacion existentes: al ser un encoder ligero con licencia Apache-2.0, puede desplegarse como primera capa de triaje antes de modelos generativos mas costosos.
- Investigacion en pragmatica computacional: las cuatro dimensiones desacopladas y los cinco dominios de contexto permiten analizar fenomenos como gaslighting o agresion pasiva de forma etiquetada.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor; los benchmarks externos se declaran estrictamente zero-shot.

| Benchmark | Metrica | Yanwai v10 Lite | DeepSeek-Flash (referencia del autor) |
|---|---|---|---|
| ToxiCloakCN (texto original) | Precision | 95,1% | 88,5% |
| ToxiCloakCN (homofono por palabra clave) | Precision | 88,8% | 85,3% |
| ToxiCloakCN (homofono en frase completa) | Precision | 83,5% | 79,6% |
| ToxiCloakCN (emoji por palabra clave) | Precision | 93,5% | 87,3% |
| ToxiCloakCN | FPR | 7,0% | 29,0% |
| SCCD social_thread | Implicit CB | 83,6% | No disponible |
| SCCD social_thread | FPR en comentarios normales | 2,7% | 25,3% |
| SCCD social_thread | Score global | 0,8698 (surf 0,8726 / impl 0,7478) | No disponible |
| COLD test (Tsinghua) | FPR | 4,63% (Anti-Bias 5,39%) | No disponible |
| Suite H | Aciertos | 22/22 TP, 14/14 sarcasmo, 0,986 | No disponible |
| IM 8 escenarios | Aciertos | 8/8 (0 FP) | No disponible |
| Blasfemia corta | Aciertos | 15/15 (100%) | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (aproximadamente 0,5 GB para 120,8 M de parametros) y alrededor de 125 MB en ONNX INT8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien funciona en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con trust_remote_code, ONNX Runtime (perfil INT8), y demo WebAssembly en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificacion.
- Latencia y throughput estimados: 17,50 ms p50 para 41 tokens y 5,00 ms para 6 tokens en CPU de 4 hilos con ONNX INT8. El throughput no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanwai v10 Lite | 119,2 M (encoder MacBERT) | No disponible | ToxiCloakCN 95,1% / FPR 7,0%; SCCD FPR 2,7% | Apache-2.0 | Hugging Face, GitHub, demo WASM |
| DeepSeek-Flash | No disponible (generativo) | No disponible | ToxiCloakCN 88,5% / FPR 29,0%; SCCD FPR 25,3% | No disponible en la ficha | No disponible en la ficha |
| hfl/chinese-macbert-base | 102 M aprox. (encoder) | 512 tokens (estandar BERT) | Modelo base general, sin cabeceras de toxicidad | Apache-2.0 | Hugging Face |

La comparativa se limita a las referencias citadas por el autor. No se dispone de datos de otros clasificadores de toxicidad en chino en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino (zh); no hay evaluacion multilingue.
- Es un clasificador, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en contextos ambiguos; el autor reporta FPR del 4,63% en COLD test y 7,0% en ToxiCloakCN.
- Las metricas y comparativas provienen exclusivamente de la model card del autor, sin verificacion independiente en la informacion disponible.
- La longitud de contexto no esta especificada; al basarse en MacBERT, es probable que herede el limite estandar de 512 tokens, pero no se confirma.
- Requiere trust_remote_code=True en transformers, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo en produccion.
- El modelo tiene 50 descargas y 0 likes en el Hub, por lo que su validacion por la comunidad es muy limitada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base hfl/chinese-macbert-base tambien es Apache-2.0, por lo que no se identifican restricciones adicionales.
- Las afirmaciones de "cero reglas regex" y "cero fuga de test" son declaraciones del autor no verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-lite
- Modelo base: https://huggingface.co/hfl/chinese-macbert-base
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Demo WebAssembly en Spaces: https://huggingface.co/spaces/zha-chicken/yanwai
