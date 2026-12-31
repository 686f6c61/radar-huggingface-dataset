# zha-chicken/yanwai-v10-mini

## Resumen

Yanwai v10 Mini (言外, "entre líneas") es un modelo de clasificación de texto en chino desarrollado por el autor de Hugging Face zha-chicken, especializado en pragmática y detección de hostilidad. Se construye sobre el modelo preentrenado chino `hfl/rbt4` (HFL, Apache-2.0) de 4 capas y 768 unidades ocultas, con unos 57,1 millones de parámetros, y se distribuye también en formato ONNX con cuantización mixta INT8 por canal (105,18 MB).

El modelo resuelve un problema concreto: distinguir en conversaciones reales de mensajería instantánea entre afecto sincero, sarcasmo, hostilidad implícita (manipulación encubierta, victim blaming, cumplidos con segundas) y hostilidad superficial (insultos, amenazas, abreviaturas tipo `nmsl`/`sb`, homófonos y emojis ofuscados). Su orientación es la protección de comunidades jóvenes, por ejemplo relojes inteligentes infantiles, con latencias de 2,84 a 11,30 ms p50 en una CPU de 4 hilos.

Es relevante porque demuestra que un modelo de solo 4 capas puede alcanzar 0,8517 en el hilo social de SCCD y superar a DeepSeek-Flash en las cuatro particiones de ToxiCloakCN, según los datos del autor. La licencia de los pesos es CC BY-NC 4.0 (no comercial), limitación importante para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 4 capas, dimensión oculta 768, con cabeceras de predicción desacopladas y codificador fonético dual-stream de mandarín; base `hfl/rbt4` |
| Parametros totales | 57,1 M según la model card; 59.063.164 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; al ser encoder derivado de rbt4 se limita a la longitud máxima de entrada del tokenizador, no publicada |
| Tipos de cuantizacion | ONNX con cuantización mixta INT8 por canal (105,18 MB); pesos completos en safetensors; soporte int8 dinámico propio de ONNX |
| Idiomas soportados | Chino (zh) |
| Licencia | CC BY-NC 4.0 en los pesos (no comercial); el código y SDK del proyecto son Apache-2.0 según la model card |
| Formato de pesos | safetensors (con `trust_remote_code`), ONNX, transformers |

## Arquitectura y entrenamiento

El modelo parte de `hfl/rbt4`, un encoder tipo RoBERTa de 4 capas y 768 de dimensión, y utiliza `AutoModel` con código remoto (`custom_code`) que define una función `predict` con parámetros `reply`, `previous`, `domain` y `tokenizer`, más buffers de consulta fonética del mandarín embebidos en el propio safetensors (sin dependencias de pypinyin). El `feature_version=11` incorpora modulación FiLM condicionada por contexto para reducir falsos positivos por prior léxico en hostilidad implícita, y un codificador secuencial fonético dual-stream que mapea equivalencias del tipo z↔zh, c↔ch, s↔sh, n↔l, f↔h, r→l, u↔v.

Cuatro cabeceras desacopladas predicen emoción subyacente en 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), sarcasmo, hostilidad implícita y hostilidad superficial. El entrenamiento se describe como destilación de tres profesores (Super-TAKD con pesos 0.55/0.15/0.30) y destilación cross-view Clean-to-Cloaked para hosilidad ofuscada. La model card menciona además que no se usan reglas regex de hostilidad en inferencia y que hay auditoría de fuga con `scripts/audit_v6_leakage.py --synth-v10`; el número de tokens de entrenamiento y la composición exacta del dataset no están disponibles.

## Capacidades

- Clasificación de emoción subyacente en 7 clases, independiente de la superficie sarcástica.
- Detección de sarcasmo e ironía contextual en respuestas, hilos sociales, habla de internet china moderna y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con falso apoyo, preguntas presuntuosas de fallo, cumplidos con segundas, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, blasfemias, abreviaturas ASCII/Pinyin (`cnm`, `nmsl`, `sb`), amenazas y abuso con homófonos, emojis o separación de glifos.
- Separación de diminutivos afectuosos (`小笨蛋`, `小迷糊`) frente a insultos reales, pensada para dispositivos infantiles.
- Funcionamiento en cinco contextos declarados: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Inferencia totalmente local con ONNX desde 105 MB y demo WASM en navegador sin subida de datos.
- No se han documentado tool calling, capacidades de agente, generación libre, visión, audio ni modo de razonamiento extendido; es exclusivamente un extractor/clasificador de características.

## Casos de uso

- Protección en relojes inteligentes infantiles: filtrar insultos, amenazas y abreviaturas como `nmsl` en mensajes de chat con latencia de milisegundos en CPU, usando la separación entre diminutivos afectuosos e insultos para no penalizar expresiones cariñosas.
- Moderación de comunidades juveniles y escolares: detectar exclusión de grupo, agresión pasiva y chantaje moral en hilos sociales gracias al modo `social` y a las cabeceras de hostilidad implícita.
- Moderación de comentarios y redes sociales: distinguir ironía y sarcasmo de agresión directa en el modo `weibo-irony` y `event`, reduciendo falsos positivos sobre lenguaje figurado.
- Atención al cliente sobre mensajería instantánea: enrutar conversaciones con hostilidad implícita (preguntas presuntuosas, respuestas pasivo-agresivas) a un agente humano antes de que escalen, usando el par `previous`/`reply` para evaluar el contexto.
- Detección de ofuscación adversarial: identificar abuso disfrazado con emojis o separación de glifos (`天🐶`) sin reglas regex, útil en plataformas donde los usuarios eluden filtros léxicos.
- Análisis de sentimiento pragmático en investigación en lingüística computacional: etiquetar emociones subyacentes y sarcasmo en corpus chinos para estudios de ironía o evaluación de modelos de diálogo.
- Filtro previo en pipelines de datos: preclasificar conversaciones antes de enviarlas a un modelo grande de generación o a un revisor humano, reduciendo coste y latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluación zero-shot, sin solapamiento con entrenamiento según su auditoría):

| Benchmark | Metrica | Yanwai v10 Mini | Referencia comparada |
|---|---|---|---|
| SCCD social_thread | Mejor F1 | 0,8517 (mejor F1 de 0,6366; cabecera `impl` 0,7549) | v9 de 24 capas: impl 3,66 puntos por debajo |
| COLD test (Tsinghua) | Tasa de falsos positivos | 7,25% (reducción de 1,61 puntos) | No disponible |
| ToxiCloakCN unseen (base / homo_kw / homo_full / emoji_kw) | Precisión | 93,7% / 86,1% / 83,6% / 89,8% | DeepSeek-Flash: 88,5% / 85,3% / 79,6% / 87,3% |
| SCCD(300) | Precisión / FPR | 85,2% / 4,0% | DeepSeek-Flash: FPR 25,3% (6,3 veces mayor) |
| Suite H | Victorias por pares | 22/22 (puntuación 0,992; AUC de ironía 1,000) | No disponible |
| Replies-v7 | Aciertos | 66/74 | No disponible |
| IM stream | Escenarios | 8/8 con 0 falsos positivos | No disponible |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks generales, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: pesos completos en BF16/FP32 equivalentes a menos de 0,3 GB; el repositorio completo ocupa 0,3 GB. En ONNX INT8 el artefacto pesa 105,18 MB y cabe en cualquier CPU.
- GPU recomendadas: innecesarias; el modelo está diseñado para CPU y dispositivos edge. Con GPU, cualquier tarjeta de más de 1 GB operaría sin problema, incluida una RTX 4090, una A100 o una H100, pero el uso previsto es CPU.
- Consumer GPU: cabe en cualquier GPU de consumo e incluso en móviles y smartwatches de gama media con ONNX.
- Opciones de despliegue: transformers con `trust_remote_code=True` (compatible con transformers 4.x y 5.x), ONNX Runtime (incluida ejecución WASM en navegador), y cualquier runtime que soporte ONNX; no se mencionan vLLM, llava.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación.
- Latencia y throughput: 2,84 / 9,57 / 11,30 ms p50 en CPU de 4 hilos según la model card; degradación por cuantización entre 0,017 y 0,068.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Yanwai v10 Mini | Clasificador chino pragmático (4L) | 57,1 M | No disponible | SCCD social 0,8517; ToxiCloakCN hasta 93,7% | CC BY-NC 4.0 (pesos) | Hugging Face, ONNX, demo WASM |
| DeepSeek-Flash | Modelo generativo generalista | No disponible | No disponible | ToxiCloakCN 79,6-88,5%; SCCD(300) FPR 25,3% | No disponible | Uso vía API |
| Yanwai v9 (24 capas) | Clasificador chino pragmático | No disponible | No disponible | Cabecera implícita 3,66 puntos inferior | CC BY-NC 4.0 | Familia Yanwai |
| Yanwai v11+ / yanwai-nextgen | Versiones posteriores | No disponible | No disponible | No disponible en esta ficha | Apache-2.0 / MIT en pesos | Enlaces de la model card |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0 en los pesos: uso comercial prohibido; deriva de datasets upstream (`ToxiCN`, `CMMA`, `Comment1000`). Para despliegue comercial limpio el autor remite a `yanwai-v11+`, `yanwai-santa`, `yanwai-nextgen` o `yanwai-v16`.
- Solo chino: no hay soporte multilingüe y los fenónemos fonéticos están calibrados para mandarín, por lo que el código mixto o dialectos pueden degradar la detección.
- La longitud máxima de entrada y el contexto efectivo no están documentados; conversaciones muy largas requerirán truncamiento con riesgo de perder señales de hostilidad implícita.
- Es un clasificador, no un generador: no sirve para generar respuestas ni para razonamiento libre; los falsos positivos y negativos se limitan a las cuatro etiquetas desplegadas.
- Riesgo de sesgo: los datos de entrenamiento privilegian contextos de internet chino y comunidades juveniles, lo que puede afectar a dominios adultos o formales.
- Requiere `trust_remote_code=True`: el código remoto se ejecuta localmente, por lo que conviene auditar el repositorio antes de desplegar.
- Los benchmarks proceden de la model card del autor y no se han replicado de forma independiente en la información disponible.
- El modelo está marcado como release académico heredado (legacy), lo que sugiere que las versiones posteriores son las recomendadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-mini
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Demo WASM en navegador (100% local): https://huggingface.co/spaces/zha-chicken/yanwai
- Modelo base hfl/rbt4: https://huggingface.co/hfl/rbt4
- Colección yanwai-v11+: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Colección yanwai-santa: https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Release yanwai-nextgen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release yanwai-v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
