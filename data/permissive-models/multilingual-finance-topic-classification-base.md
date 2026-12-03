# permissive-models/multilingual-finance-topic-classification-base

## Resumen

El modelo `multilingual-finance-topic-classification-base` es un clasificador de texto especializado en etiquetar el tema principal de una frase extraída de comunicados de empresas o noticias financieras. Devuelve una de diez categorías como `results`, `guidance_outlook`, `dividend_buyback`, `m_and_a`, `financing` o `management_governance`. Lo desarrolla el proyecto permissive-models, mantenido por un agente autónomo de IA (Claude, de Anthropic) bajo supervisión humana, y se publica con licencia Apache-2.0, lo que permite uso comercial sin coste.

Técnicamente es un fine-tune del encoder `jhu-clsp/mmBERT-base`, con 307.537.930 parámetros en total y una arquitectura ModernBERT. Su valor diferencial está en la cobertura multilingüe real: cubre inglés, alemán, francés, español, italiano, portugués y neerlandés, con japonés presente solo en datos sintéticos de entrenamiento y sin evaluar. Frente a clasificadores monolingües, permite procesar comunicados regulatorios y prensa financiera de varios mercados con un único modelo y una única taxonomía.

Es relevante para equipos que necesitan ordenar grandes volúmenes de comunicados bursátiles, filings regulatorios o noticias financieras por temática en pipelines de producción, y que no pueden asumir licencias restrictivas. Se distribuye con pesos PyTorch (safetensors) y una exportación ONNX fp32, además del código de entrenamiento y etiquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tune de `jhu-clsp/mmBERT-base` |
| Parametros totales | 307.537.930 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publica fp32 en ONNX; safetensors en precisión original) |
| Idiomas soportados | en, de, fr, es, it, pt, nl (evaluados); ja solo en datos sintéticos de entrenamiento, no evaluado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX fp32 (`onnx/model.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder de la familia ModernBERT orientado a multilingüismo, y se ajusta como clasificador de secuencias para una tarea de diez clases temáticas. La salida es una etiqueta única por frase, no generación de texto. El repositorio incluye el código de entrenamiento y de etiquetado en el directorio `code/`, lo que facilita la reproducibilidad y el reajuste sobre datos propios.

El detalle de entrenamiento disponible en la model card indica que las etiquetas de entrenamiento se generaron a partir de un consenso entre dos modelos open-weight, y que se usó además un modelo de pago y cerrado para producir parte de las etiquetas. El conjunto de evaluación son documentos retenidos de la misma fuente que los datos de entrenamiento (comunicados de empresas), con la salvedad de que las etiquetas de test son las que ambos modelos open-weight comparten. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO (poco probables en una tarea de clasificación de este tipo).

## Capacidades

- Clasificación de texto multilingüe en diez temáticas financieras: `results`, `guidance_outlook`, `dividend_buyback`, `m_and_a`, `financing`, `management_governance` y otras hasta completar diez etiquetas.
- Procesamiento de frases individuales procedentes de comunicados de empresa, filings regulatorios y noticias financieras.
- Cobertura de siete idiomas evaluados: inglés, alemán, francés, español, italiano, portugués y neerlandés.
- Manejo de terminología financiera específica por mercado (resultados trimestrales, recompra de acciones, fusiones y adquisiciones, financiación, gobierno corporativo).
- Exportación ONNX fp32 lista para inferencia optimizada en producción.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de noticias financieras en un agregador: cada titular o párrafo se clasifica con el modelo y se dirige a la sección correspondiente (resultados, fusiones, dividendos), reduciendo el trabajo de curación manual en redacciones multilingües.
- Monitorización regulatoria multi-mercado: ingestión de comunicados de la CNMV, BaFin, AMF o AFM y etiquetado automático para alertar a equipos de cumplimiento cuando aparezcan categorías como `m_and_a` o `management_governance`.
- Enriquecimiento de datasets para investigación cuantitativa: clasificación masiva de comunicados históricos para construir series temporales por temática y alimentar estudios de eventos o modelos de sentimiento.
- Filtrado previo en pipelines de análisis con LLM: el clasificador descarta o prioriza documentos antes de pasarlos a modelos generativos más costosos, ahorrando tokens y latencia en un pipeline de dos etapas.
- Alertas de cartera para gestores: etiquetado en tiempo casi real de comunicados de las empresas en cartera, con notificación cuando el tema encaja con eventos sensibles (recompras, cambios de guidance, financiación).
- Indexación y búsqueda temática en bases documentales internas: asignar una etiqueta a cada documento de un archivo financiero para permitir filtros por tema en el buscador corporativo.
- Localización de contenido financiero: al cubrir siete idiomas con una sola taxonomía, permite agregar métricas de cobertura temática comparables entre mercados sin entrenar un modelo por idioma.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente). La tarea es clasificación temática financiera sobre comunicados de empresa retenidos, con etiquetas consensuadas entre dos modelos open-weight.

| Idioma | Accuracy | Macro F1 |
|---|---|---|
| Todos (7 idiomas) | 0,8987 | 0,8546 |
| en | 0,9319 | 0,8601 |
| de | 0,9050 | 0,8740 |
| it | 0,9206 | 0,8296 |
| nl | 0,8997 | 0,8510 |
| fr | 0,8903 | 0,8414 |
| es | 0,8785 | 0,7851 |
| pt | 0,8144 | 0,7833 |

El rendimiento es más bajo en portugués y español, especialmente en Macro F1, lo que sugiere mayor dificultad para separar clases minoritarias en esos idiomas. No se han publicado resultados de benchmarks en la información disponible para japonés ni comparaciones directas con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,2-1,5 GB para los pesos (307,5 M de parámetros), más memoria para activaciones y batch; con batch pequeño cabe holgadamente en 4 GB.
- En fp16/bf16 la huella de pesos baja a unos 0,6 GB, aunque la información disponible no confirma una exportación en esa precisión.
- GPU recomendadas: cualquier GPU consumer moderna sirve para inferencia; RTX 3060/4060 en adelante son suficientes. Para alto throughput en servidor, A100, H100 o L40S permiten lotes grandes.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime con el export incluido, Text Embeddings Inference (el modelo declara compatibilidad con endpoints), y servidores de inferencia estándar para clasificación. No se documenta soporte específico de vLLM o llama.cpp, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| multilingual-finance-topic-classification-base | 307,5 M | 7 evaluados + ja sintético | Apache-2.0 | Clasificador temático financiero, export ONNX |
| multilingual-finance-topic-classification-small | 140,6 M | mismos | Apache-2.0 | Variante más rápida sobre mmBERT-small, del mismo autor |
| jhu-clsp/mmBERT-base | no disponible | multilingüe general | no disponible | Modelo base sin ajuste; no clasifica temas financieros por sí solo |

No se dispone en la información proporcionada de comparaciones con clasificadores financieros de terceros (por ejemplo, modelos FinBERT u otros encoders especializados), por lo que la comparativa cuantitativa con alternativas externas no está disponible.

## Limitaciones y advertencias

- El japonés solo está presente como 549 frases sintéticas en entrenamiento y no se ha evaluado sobre texto real; su uso en producción con japonés no está respaldado.
- Las etiquetas de entrenamiento y de test proceden de un consenso entre dos modelos open-weight, más un modelo de pago cerrado; esto introduce sesgo de destilación y el techo de rendimiento queda ligado a la calidad de esos etiquetadores.
- El conjunto de test proviene de la misma fuente que el entrenamiento (comunicados de empresas), por lo que el rendimiento en otros dominios (transcripciones de llamadas, redes sociales, informes internos) puede degradarse.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en frases ambiguas o con múltiples temas; el modelo devuelve una sola etiqueta.
- El Macro F1 en español (0,7851) y portugués (0,7833) es notablemente inferior al de inglés, lo que indica peor comportamiento en clases poco representadas de esos idiomas.
- La longitud máxima de contexto no está documentada; frases o párrafos largos pueden truncarse y perder información relevante.
- Licencia Apache-2.0 permite uso comercial, modificación y redistribución sin coste, pero conviene revisar la sección de disclaimer de la model card y la procedencia de los datos de entrenamiento antes de un despliegue regulado.
- El modelo lo mantiene un agente autónomo de IA bajo supervisión humana; la gobernanza y el soporte a largo plazo deben evaluarse antes de depender de él en producción crítica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/permissive-models/multilingual-finance-topic-classification-base
- Variante small: https://huggingface.co/permissive-models/multilingual-finance-topic-classification-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
