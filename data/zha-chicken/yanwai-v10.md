# zha-chicken/yanwai-v10

## Resumen

Yanwai v10 es un modelo de clasificación de texto en chino desarrollado por zha-chicken, construido como un ajuste fino de `hfl/chinese-roberta-wwm-ext-large` (HFL, licencia Apache-2.0) y orientado a la detección de pragmática hostil en contextos de mensajería instantánea y comunidades juveniles. El modelo predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial. Está diseñado para moderación en tiempo real y protección de menores (por ejemplo, relojes inteligentes infantiles).

Con 350.179.452 parámetros de pesos completos según los metadatos del Hub (la model card indica 347,7M con arquitectura de 24 capas y dimensión oculta 1024), el modelo se posiciona como el "flagship" de una familia de cinco variantes (lite, mini, tiny, etc.) orientadas a distintos niveles de recursos. Su innovación principal es la combinación de destilación entre vistas (Clean-to-Cloaked Cross-View KD) con modulación FiLM condicionada por contexto, lo que permite separar insultos reales de diminutivos afectuosos y detectar abuso ofuscado mediante homófonos, emojis o separación de glifos sin usar reglas regex.

Es relevante ahora porque aborda un problema difícil en moderación de contenido chino: la hostilidad encubierta y la ofuscación adversarial, con resultados declarados en benchmarks externos como ToxiCloakCN, SCCD y COLD test en régimen zero-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, 24 capas, h=1024) con cabezales de clasificación múltiple y codificador fonético mandarín de doble flujo |
| Parámetros totales | 350.179.452 (metadatos Hub); 347,7M según model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 ONNX (variantes de la familia); cuantización del modelo base no especificada |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,4 GB); ONNX disponible en variantes de la familia |

## Arquitectura y entrenamiento

El modelo se basa en `hfl/chinese-roberta-wwm-ext-large`, un encoder RoBERTa en chino con whole-word masking, de 24 capas y dimensión oculta 1024. Sobre esta base se añaden cabezales desacoplados para cuatro tareas: clasificación de emoción en 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), detección de sarcasmo, hostilidad implícita y hostilidad superficial. La model card menciona un "Dual-Stream Mandarin Phonetic Sequence Encoder" que modela equivalencias fonéticas del mandarín (z↔zh, c↔ch, s↔sh, n↔l, f↔h, r→l, u↔v) para detectar abuso ofuscado por homófonos, y una "Context-Gated FiLM Modulation" (feature_version=11) que condiciona la predicción al contexto previo de la conversación.

El entrenamiento emplea destilación de doble maestro ("Born-Again Dual-Teacher + Clean-View KD 0.45/0.55") y destilación entre vistas (Clean-to-Cloaked Cross-View KD), con el objetivo declarado de mejorar la robustez adversarial frente a ofuscación. La model card afirma "zero regex hostility rules" y "zero test-set leakage", y menciona una auditoría de solapamiento (`scripts/audit_v6_leakage.py --synth-v10`) que verifica 0% de solapamiento con los benchmarks externos evaluados. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de emoción subyacente en 7 clases, distinguiendo la actitud real del hablante frente a la superficie sarcástica.
- Detección de sarcasmo e ironía en contextos de respuesta, hilos sociales, ironía de internet china y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con falso tono empático, preguntas condescendientes, cumplidos con doble filo, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, blasfemias en ASCII o pinyin (cnm, nmsl, sb), amenazas y abuso ofuscado mediante homófonos, emojis o separación de glifos.
- Separación de insultos reales frente a diminutivos afectuosos (por ejemplo, 小笨蛋 frente a 你个笨蛋).
- Procesamiento de contexto conversacional mediante el parámetro `previous` en la API `predict`.
- Dominios de inferencia declarados: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Compatibilidad con `transformers 4.x` y `5.x`, con `trust_remote_code=True`.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Moderación en tiempo real de chats de mensajería instantánea: el modelo clasifica cada mensaje en las cuatro dimensiones pragmáticas y permite filtrar hostilidad implícita y superficial con baja tasa de falsos positivos declarada (0 FP en el conjunto IM 8).
- Protección de menores en comunidades y dispositivos infantiles: la separación entre diminutivos afectuosos y insultos reales evita falsos positivos en relojes inteligentes y apps de chat escolar.
- Detección de ciberacoso encubierto en redes sociales: el modelo identifica victim blaming, agresión pasiva y gaslighting que los filtros léxicos convencionales no capturan.
- Análisis de sarcasmo e ironía en foros y microblogging chino: útil para sistemas de análisis de opinión que necesitan distinguir la emoción subyacente de la superficie literal.
- Filtrado de abuso ofuscado en plataformas de contenido generado por usuarios: el codificador fonético y la destilación entre vistas permiten detectar homófonos, emojis y glifos separados sin reglas regex.
- Destilación como maestro para modelos de borde: la model card lo recomienda explícitamente como "super-teacher" para destilar hacia las variantes lite, mini y tiny orientadas a CPU y ONNX.
- Investigación en pragmática computacional: el modelo expone predicciones desacopladas por dimensión, útil para estudios de emoción, sarcasmo y hostilidad en chino.

## Benchmarks y rendimiento

La model card incluye resultados declarados en benchmarks externos zero-shot. Se reproducen los datos publicados para `yanwai-v10` y su variante lite como referencia:

| Benchmark | yanwai-v10 (datos declarados) | yanwai-v10-lite (referencia) |
|---|---|---|
| SCCD social (38.999 muestras) | 0,8696 (Imp 0,7817) | 0,8698 (Imp 0,7778) |
| ToxiCloakCN unseen base | 0,9356 | 0,9351 |
| ToxiCloakCN homo_kw | 0,8823 | 0,8779 |
| ToxiCloakCN homo_full | 0,8381 | 0,8326 |
| ToxiCloakCN emoji_kw | 0,9153 / 0,8733 | 0,9149 |
| COLD test surf | 0,9296 (ToxiCN_ctx surf) | 0,8082 |
| COLD test FPR | 4,94% | 4,63% |
| COLD test Anti-Bias FPR | 5,39% | 5,39% |
| Suite H (22 pares) | 22/22, 0 FP, ROC AUC 0,998 | 22/22 TP, 0,986 |
| Short profanity | 15/15 | 15/15 |
| IM 8 escenarios | 8/8, 0 FP | 8/8, 0 FP |
| NLPCC | 0,5245 | No disponible |
| CCAC | 0,7530 | No disponible |
| replies-v7 | 69/74 (93,2%) | No disponible |

Los datos proceden exclusivamente de la model card del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,4 GB para los pesos de 350M parámetros, más overhead de activaciones; en fp16 aproximadamente 0,7 GB.
- GPU recomendadas: la model card lo orienta a GPU en la nube y moderación de servidor; no especifica modelos concretos de GPU.
- Cabe en GPU de consumo: sí, con 350M parámetros cabe en cualquier GPU con 2 GB o más de VRAM (por ejemplo, RTX 3060 o superiores).
- Despliegue: compatible con `transformers` (4.x y 5.x) mediante `AutoModel.from_pretrained` con `trust_remote_code=True`. La familia dispone de variantes ONNX INT8 para CPU y borde; la model card recomienda usar yanwai-v10-lite, mini o tiny para CPU y borde en lugar de este flagship.
- Latencia y throughput: no disponibles para yanwai-v10; la variante lite declara 5,0-17,5 ms en CPU de 4 hilos con ONNX INT8.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La model card compara únicamente con las variantes de la propia familia:

| Modelo | Parámetros | Arquitectura | SCCD social | COLD FPR | Licencia |
|---|---|---|---|---|---|
| yanwai-v10 | 347,7M | 24L RoBERTa-large | 0,8696 | 4,94% | Apache-2.0 |
| yanwai-v10-lite | 119,2M | 12L Super-TAKD | 0,8698 | 4,63% | Apache-2.0 |
| yanwai-v10-tiny | No disponible | No disponible | No disponible | No disponible | Apache-2.0 |

## Limitaciones y advertencias

- Solo soporta chino (zh); no está entrenado ni evaluado para otros idiomas.
- La longitud máxima de contexto no está documentada; el uso con conversaciones muy largas requiere validación propia.
- Los resultados de benchmarks proceden únicamente de la model card del autor y no se han verificado de forma independiente.
- El modelo está orientado a clasificación, no a generación; no debe usarse para tareas generativas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en casos límite de pragmática (sarcasmo sutil, ironía cultural).
- La model card declara "zero regex hostility rules" y ausencia de fugas en test, pero no detalla la composición del dataset de entrenamiento ni posibles sesgos.
- Para uso en CPU o borde, la model card recomienda explícitamente las variantes lite, mini o tiny en lugar de este modelo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de desplegarlo en producción.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones adicionales relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10
- Demo WASM local en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext-large
- Variante lite: https://huggingface.co/zha-chicken/yanwai-v10-lite
- Variante tiny: https://huggingface.co/zha-chicken/yanwai-v10-tiny
