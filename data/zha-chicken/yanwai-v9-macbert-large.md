# zha-chicken/yanwai-v9-macbert-large

## Resumen

言外 Yanwai v9 MacBERT-Large es un modelo de clasificación de texto en chino orientado a la detección de pragmática hostil: sarcasmo, hostilidad implícita, hostilidad superficial y emoción subyacente. Lo desarrolla el autor independiente zha-chicken y se distribuye bajo licencia Apache 2.0. Se construye mediante fine-tuning del modelo base `hfl/chinese-macbert-large`, un transformer encoder de 24 capas con 349,1 millones de parámetros, y se publica como especialista de la familia Yanwai v9, junto a variantes destiladas de menor tamaño (lite, tiny, mini) pensadas para despliegue en el borde.

El problema que aborda es la moderación de contenido en comunidades juveniles y aplicaciones de mensajería instantánea: el modelo no se limita a detectar insultos explícitos, sino que intenta identificar agresiones encubiertas como la empatía fingida, el victimismo, el gaslighting, el chantaje moral o la exclusión social, además de abreviaturas de insultos en pinyin, homófonos y abusos camuflados con emojis. Para ello desacopla cuatro dimensiones de predicción independientes sobre un mismo texto.

Es relevante ahora porque propone un enfoque puramente neuronal, sin reglas regex de hostilidad, con control estricto de falsos positivos y con un demo ejecutable en el navegador vía WASM que no sube datos a ningún servidor. La model card declara métricas de evaluación zero-shot sobre benchmarks externos (SCCD, ToxiCloakCN, COLD test) y un conjunto propio de pruebas de pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT/MacBERT), 24 capas, hidden size 1024 |
| Parametros totales | 349.128.060 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para esta variante (la familia menciona INT8 ONNX en las variantes lite/tiny/mini) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,4 GB); la familia menciona exportacion ONNX |
| Modelo base | hfl/chinese-macbert-large |
| Pipeline | text-classification / feature-extraction |
| Codigo personalizado | Requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-macbert-large`, un encoder tipo BERT con 24 capas y dimensión oculta 1024, adaptado al chino. Sobre esa base, el autor añade cabezas desacopladas para predecir cuatro dimensiones pragmáticas: emoción subyacente en 7 clases (neutral, alegría, tristeza, ira, miedo, asco, sorpresa), sarcasmo/ironía, hostilidad implícita y hostilidad superficial. La model card menciona una cabeza de respuesta pura y un codificador dual de secuencias fonéticas del mandarín con invariancia al cambio f↔h del mandarín meridional, además de buffers de búsqueda fonética embebidos nativamente en `model.safetensors` para evitar dependencias externas como pypinyin en inferencia.

El entrenamiento se declara sin reglas regex de hostilidad y con verificación de ausencia de filtración entre entrenamiento y test (`scripts/audit_v6_leakage.py --synth-v9`, `feature_version=10`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica evaluación zero-shot sobre benchmarks externos no vistos en gradiente.

## Capacidades

- Clasificación de emoción subyacente en 7 clases, diferenciando la actitud real del hablante de la superficie sarcástica.
- Detección de sarcasmo e ironía contextual en respuestas, hilos sociales, eventos narrativos e ironía de internet en chino moderno.
- Detección de hostilidad implícita: manipulación encubierta, victimismo con pivote concesivo, cumplidos con doble filo, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusión en entornos escolares.
- Detección de hostilidad superficial: insultos explícitos, abreviaturas de insultos en pinyin y ASCII (por ejemplo, cnm, nmsl, sb), amenazas e insultos camuflados con homófonos o emojis.
- Procesamiento de distintos dominios de entrada: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Interfaz `predict()` con parámetros de respuesta, contexto previo, dominio y tokenizer.
- Capacidad multilingüe: limitada al chino según la model card.
- Soporte de tool calling y agentes: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Moderación en tiempo real de chats juveniles: el modelo clasifica mensajes individuales y respuestas en hilos para detectar agresiones encubiertas que los filtros de palabras no capturan, adecuado por su enfoque en control de falsos positivos.
- Protección en dispositivos infantiles (relojes inteligentes, apps escolares): la familia incluye variantes destiladas y exportación ONNX que permiten ejecución local de baja latencia; esta variante grande se usaría en servidor para casos dudosos.
- Análisis de comunidades y foros: procesamiento por lotes de hilos sociales y publicaciones tipo microblog para medir prevalencia de ironía y hostilidad implícita con etiquetas desacopladas.
- Detección de ciberacoso escolar: análisis de diálogos multi-turno donde la exclusión o el escarnio se construyen a lo largo de varias réplicas, usando el dominio `dialogue` y el contexto previo.
- Filtrado de comentarios en plataformas de contenido: clasificación de comentarios con abreviaturas, homófonos y emojis ofensivos, reduciendo falsos positivos en discusiones neutrales según las métricas declaradas sobre COLD test.
- Investigación en pragmática computacional: generación de anotaciones automáticas de emoción subyacente, sarcasmo y hostilidad para corpus chinos, con cabezas separadas que permiten analizar cada dimensión por separado.
- Pre-moderación en pipelines de confianza y seguridad: uso como primera etapa de triaje que deriva a revisión humana solo los casos con probabilidad alta de hostilidad implícita.

## Benchmarks y rendimiento

Datos declarados en la model card para esta variante y su familia. Las métricas externas se presentan como zero-shot sobre conjuntos no vistos en entrenamiento.

| Benchmark | yanwai-v9 (este modelo) | yanwai-v9-lite | yanwai-v9-tiny |
|---|---|---|---|
| SCCD social (38.999) | 0,8727 (implícita 0,7832) | 0,8718 | 0,8172 |
| ToxiCloakCN base | 0,9291 | 0,9363 | 0,8945 |
| ToxiCloakCN homo_kw | 0,8789 | 0,8829 | 0,8297 |
| ToxiCloakCN homo_full | 0,8398 | 0,8378 | 0,8201 |
| ToxiCloakCN emoji_kw | 0,9083 | 0,9191 | 0,8675 |
| COLD test any | 0,7835 | 0,7802 | 0,7356 |
| COLD test surf | no disponible en el extracto | 0,8139 | 0,7660 |
| Suite H (22 pares) | no disponible en el extracto | 22/22 TP (0,977) | 22/22 (1,000, 0 FP) |
| IM 8 escenarios | no disponible en el extracto | 8/8 (0 FP) | 8/8 (0 FP) |

La model card menciona además para esta variante un 5,09% de tasa de falsos positivos en COLD test (la más baja de la familia), 70/74 (94,6%) en replies-v7 y 40/40 (100%) en pruebas de estrés de eventos narrativos. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,4 GB de pesos, más overhead de activaciones; en FP16 alrededor de 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; A100, H100 o RTX 4090 sobredimensionadas para este tamaño, útiles solo para alto throughput por lotes.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Despliegue: transformers con `trust_remote_code=True`; la familia menciona exportación ONNX e INT8 para CPU; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles para esta variante; la familia reporta 6,1–20,4 ms por inferencia en INT8 ONNX sobre CPU de 4 hilos para la variante lite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SCCD social | COLD test any | Licencia |
|---|---|---|---|---|---|
| yanwai-v9-macbert-large | 349,1 M | no disponible | 0,8727 | 0,7835 | Apache 2.0 |
| yanwai-v9-lite | 118,4 M | no disponible | 0,8718 | 0,7802 | Apache 2.0 |
| yanwai-v9-tiny | 14,3 M | no disponible | 0,8172 | 0,7356 | Apache 2.0 |
| yanwai-v9-mini | 56,6 M | no disponible | 0,8495 | 0,7561 | Apache 2.0 |

La comparación con modelos de moderación chinos de terceros no está disponible en la información proporcionada. Frente a las variantes destiladas de la misma familia, esta versión grande ofrece la mejor puntuación en SCCD social y la menor tasa de falsos positivos en COLD test, a costa de un tamaño unas tres veces mayor que lite y veinticuatro veces mayor que tiny.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en chino; no se declara soporte para otros idiomas.
- Longitud de contexto no especificada; el rendimiento en textos largos no está documentado.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: las métricas declaradas son del autor y no han sido verificadas de forma independiente.
- Sesgos potenciales derivados del corpus de entrenamiento (contenido de redes sociales chinas, foros y narrativa), no documentados en detalle.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; conviene auditar el código antes de usarlo en producción.
- Uso comercial permitido por Apache 2.0, pero la responsabilidad sobre el tratamiento de datos personales en moderación recae en el integrador.
- El control de falsos positivos es una prioridad declarada, pero un 5,09% de FPR en COLD test implica que discusiones neutrales pueden marcarse como hostiles; se recomienda umbral configurable y revisión humana.
- No dispone de benchmarks en tareas generativas ni de razonamiento; no debe evaluarse como un LLM general.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que limita la evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v9-macbert-large
- Demo WASM en el navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Variante lite: https://huggingface.co/zha-chicken/yanwai-v9-lite
- Variante tiny: https://huggingface.co/zha-chicken/yanwai-v9-tiny
- Variante mini: https://huggingface.co/zha-chicken/yanwai-v9-mini
- Variante base de la familia: https://huggingface.co/zha-chicken/yanwai-v9
- Modelo base: https://huggingface.co/hfl/chinese-macbert-large
