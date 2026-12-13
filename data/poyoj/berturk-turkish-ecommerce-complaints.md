# Poyoj/berturk-turkish-ecommerce-complaints

## Resumen

El modelo `Poyoj/berturk-turkish-ecommerce-complaints` es un modelo de clasificación de texto basado en la arquitectura BERT, publicado en Hugging Face por el usuario Poyoj. Por su identificador y su pipeline declarado (`text-classification`), está orientado a la detección y categorización de quejas o reclamaciones en el ámbito del comercio electrónico en turco. El modelo cuenta con 110.620.420 parámetros, un tamaño coherente con un BERT-base multilingüe o con el modelo BERTurk (BERT entrenado específicamente para turco), aunque la model card no confirma explícitamente el checkpoint de partida.

La relevancia de este modelo radica en su especialización de dominio: frente a modelos de propósito general, un clasificador afinado sobre quejas de comercio electrónico permite automatizar la triage de reclamaciones, la priorización de casos y el enrutamiento a equipos de atención al cliente en un mercado, el turco, con menos recursos de PLN que el inglés. Sin embargo, la información publicada es muy escasa: la model card es la plantilla automática de Hugging Face sin cumplimentar, y no se declaran licencia, idiomas, datos de entrenamiento ni métricas de evaluación.

Se trata, por tanto, de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad. Cualquier evaluación rigurosa de su calidad requerirá pruebas propias sobre datos representativos del dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only), según tag `bert` |
| Parametros totales | 110.620.420 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los BERT-base suelen soportar 512 tokens, pero no se confirma) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización dinámica estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (por el nombre, presumiblemente turco) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-only de tipo BERT, tal como indica el tag `bert` y el pipeline `text-classification`. El recuento de 110,6 millones de parámetros es consistente con un BERT-base (aproximadamente 110 millones en la configuración estándar). El tag `arxiv:1910.09700` hace referencia al artículo de Lacoste et al. sobre el impacto ambiental del aprendizaje automático, citado en la plantilla de la model card, y no a un paper del propio modelo.

No hay información pública sobre los datos de entrenamiento: ni el número de ejemplos, ni la composición del dataset de quejas de comercio electrónico, ni si se aplicó aumento de datos, balanceo de clases o validación cruzada. Tampoco se documenta si hubo ajuste fino desde BERTurk, desde BERT multilingual o desde otro checkpoint, ni los hiperparámetros empleados (tasa de aprendizaje, épocas, tamaño de lote). La model card indica explícitamente `[More Information Needed]` en todas las secciones de detalles de entrenamiento y evaluación.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado a asignar una etiqueta a un texto de entrada (presumiblemente categorías de queja o reclamación).
- Especialización de dominio: por el identificador, está ajustado para quejas de comercio electrónico en turco.
- Extracción de embeddings: al ser un encoder BERT, puede emplearse para generar representaciones vectoriales de texto (`text-embeddings-inference` aparece entre los tags).
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse en la infraestructura de Inference Endpoints de Hugging Face.
- Generación de texto: no soportada (no es un modelo causal).
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso o agentes: no soportado.
- Multilingüismo: no confirmado; el nombre sugiere uso en turco.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Triage automático de reclamaciones: clasificar cada queja entrante en categorías (envío, producto defectuoso, reembolso, atención al cliente) para enrutarla al equipo adecuado y reducir el tiempo de primera respuesta.
- Priorización de casos urgentes: detectar quejas con lenguaje de escalado (fraude, cargos duplicados) para que un agente humano las revise antes, usando la probabilidad de la etiqueta como señal de confianza.
- Monitorización de reputación en marketplaces: procesar en lote reseñas y mensajes de compradores turcos para agregar volúmenes de quejas por categoría y detectar picos anómalos.
- Enrutamiento en centros de contacto: integrar el clasificador en un sistema de ticketing (Zendesk, Freshdesk) para etiquetar automáticamente los tickets en turco y asignarlos por cola.
- Análisis de causa raíz: agrupar quejas por etiqueta y cruzar con datos de pedidos para identificar qué productos o transportistas generan más incidencias.
- Filtrado previo en pipelines de moderación: descartar o marcar mensajes que no son quejas reales (spam, consultas generales) antes de pasarlos a un modelo generativo más costoso.
- Extracción de embeddings para búsqueda semántica: usar el encoder para indexar quejas históricas y permitir búsquedas por similitud semántica en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (accuracy, F1, precision, recall) ni conjuntos de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp32 (110,6 M de parámetros × 4 bytes); unos 0,22 GB en fp16; en torno a 0,12 GB con cuantización int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior cubre holgadamente la inferencia. Para lotes grandes, una A10G o L4 es adecuada.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (incluidas GTX 1650 o superiores).
- Opciones de despliegue: `transformers` con pipeline de clasificación, Text Embeddings Inference (TEI) para embeddings, Hugging Face Inference Endpoints (tag `endpoints_compatible`), ONNX Runtime para CPU, y exportación a TorchScript.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un BERT-base en una GPU moderna se espera un throughput de cientos a miles de secuencias por segundo con lotes, pero no hay datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Poyoj/berturk-turkish-ecommerce-complaints | 110,6 M | no disponible | no disponible | Hugging Face, 0 descargas |
| BERTurk (dbmdz/bert-base-turkish-cased) | ~110 M | 512 tokens | MIT | Hugging Face, ampliamente usado |
| BERT multilingual base (bert-base-multilingual-cased) | ~178 M | 512 tokens | Apache 2.0 | Hugging Face, muy usado |
| XLM-RoBERTa base | ~278 M | 512 tokens | MIT | Hugging Face, muy usado |

No se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa con estas alternativas. La comparación se limita a parámetros, contexto y licencia. La ventaja diferencial del modelo de Poyoj sería su ajuste específico al dominio de quejas de comercio electrónico en turco, pero no hay evidencia publicada que lo respalde.

## Limitaciones y advertencias

- Model card sin cumplimentar: no hay información sobre datos, entrenamiento, evaluación ni uso previsto, lo que impide validar su calidad.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; en producción conviene contactar con el autor o asumir el riesgo legal.
- Idiomas no confirmados: aunque el nombre sugiere turco, no se documenta el alcance lingüístico ni el comportamiento con texto mixto.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de clasificaciones erróneas o sobreconfiadas en categorías poco representadas.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos por producto, región o tipo de cliente.
- Sin validación comunitaria: cero descargas y cero likes implican ausencia de pruebas independientes.
- Sin métricas de evaluación: no se puede estimar la precisión esperada en producción.
- Contexto máximo no confirmado: si se hereda de BERT-base, sería de 512 tokens, insuficiente para quejas largas o hilos de conversación.
- Fecha de creación futura en los metadatos (2026): posible indicio de datos inconsistentes o de un repositorio de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/Poyoj/berturk-turkish-ecommerce-complaints
- Artículo citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact#compute
