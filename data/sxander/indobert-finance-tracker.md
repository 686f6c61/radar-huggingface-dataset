# sxander/indobert-finance-tracker

## Resumen

IndoBERT Finance Tracker es un modelo de clasificación de texto en indonesio desarrollado por el usuario sxander, obtenido mediante fine-tuning del checkpoint `indobenchmark/indobert-base-p1`. Su tarea concreta es clasificar notificaciones de transacciones financieras en siete categorías de gasto: alimentación y bebida, transporte, compras, ocio, facturas, otros y "no es un gasto". Resuelve un problema muy acotado del dominio fintech indonesio: la categorización automática de movimientos bancarios o de billeteras digitales a partir del texto libre de la notificación.

El modelo es un BERT base (124,4 millones de parámetros) con una cabeza de clasificación de siete clases. Se entrenó con una longitud máxima de 64 tokens, batch de 32, learning rate 2e-05 y 4 épocas. El autor reporta una mejora sustancial frente a un sistema basado en reglas previo: 90,09 % de accuracy y 90,11 % de macro-F1 en un conjunto de test de 1120 ejemplos con comercios no vistos en entrenamiento, frente al 47,86 % / 49,42 % del enfoque basado en reglas.

Es relevante como ejemplo de fine-tuning de bajo coste sobre un encoder pequeño para una tarea de producción concreta, con un salto de rendimiento medible y verificable. No obstante, el repositorio no tiene descargas ni likes y la model card es muy escueta, por lo que la mayor parte de los detalles de entrenamiento, composición del dataset y evaluación no están documentados públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer), fine-tune de `indobenchmark/indobert-base-p1` con cabeza de clasificación |
| Parametros totales | 124.446.727 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de IndoBERT base p1, un encoder transformer de tipo BERT entrenado sobre corpus en indonesio, y le añade una cabeza de clasificación de secuencia con siete etiquetas de salida. El fine-tuning se realizó con longitud máxima de 64 tokens, batch size de 32, learning rate 2e-05 y 4 épocas. La model card no detalla el número de ejemplos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas adicionales como balanceo de clases, early stopping o búsqueda de hiperparámetros.

La única indicación de preprocesado es que la entrada debe normalizarse antes de la inferencia: pasar el texto a minúsculas y colapsar espacios redundantes. Esta normalización es parte del contrato de uso del modelo y omitirla degradará el rendimiento. No se documentan innovaciones técnicas adicionales (destilación, decodificación especulativa, atención lineal ni similares); se trata de un fine-tuning estándar de clasificación.

## Capacidades

- Clasificación de texto en indonesio en siete clases de gasto: Makanan & Minuman, Transportasi, Belanja, Hiburan, Tagihan, Lainnya y Bukan Pengeluaran.
- Detección de "no gasto" (Bukan Pengeluaran), útil para filtrar notificaciones que no son transacciones de consumo.
- Procesamiento de textos cortos (hasta 64 tokens), adecuado para notificaciones push, SMS bancarios y descripciones de comercio.
- Generalización a comercios no vistos en entrenamiento, según el conjunto de test reportado por el autor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad monolingüe: solo indonesio.

## Casos de uso

- Categorización automática de notificaciones bancarias: el modelo recibe el texto de la notificación de una app bancaria o billetera digital y devuelve la categoría de gasto, alimentando el dashboard de finanzas personales del usuario.
- Etiquetado de transacciones en apps de gestión de presupuesto: integrado en el backend, asigna categoría a cada movimiento para generar informes mensuales por tipo de gasto.
- Filtrado de notificaciones no financieras: la clase Bukan Pengeluaran permite descartar avisos que no son consumos (promociones, recordatorios, transferencias) antes de registrarlos.
- Conciliación en herramientas de contabilidad personal: clasificación por lotes de extractos exportados para asignar categorías y detectar patrones de gasto.
- Análisis de gasto para entidades financieras: agregación anónima de categorías de consumo para estudios de comportamiento o segmentación de clientes.
- Prototipado rápido de pipelines fintech: al ser un encoder de 124 millones de parámetros, se puede desplegar en una sola GPU o incluso en CPU para pruebas, con un coste de inferencia bajo.
- Normalización de datos de comercios: combinado con un paso de limpieza previo (minúsculas y espacios), clasifica descripciones heterogéneas de comercio de forma consistente.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, sobre un conjunto de test de 1120 ejemplos con comercios no presentes en entrenamiento:

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| Sistema basado en reglas previo | 47,86 % | 49,42 % |
| IndoBERT Finance Tracker | 90,09 % | 90,11 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 (124 millones de parámetros), aproximadamente 0,25 GB en fp16; el tamaño del repo es de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en tarjetas de consumo como GTX 1650, RTX 3060, RTX 4090, así como en A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y también en CPU para inferencia por lotes con throughput aceptable, dado el tamaño reducido.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI), ONNX Runtime, TorchServe; vLLM y llama.cpp no son la vía habitual para un encoder de clasificación de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndoBERT Finance Tracker | 124,4 M | 64 tokens | Clasificación de gastos (7 clases) | no disponible | Hugging Face |
| indobenchmark/indobert-base-p1 | 124,4 M | 512 tokens (BERT base) | Modelo base de lenguaje indonesio | no disponible en la información | Hugging Face |
| Sistema basado en reglas del autor | no aplica | no aplica | Clasificación de gastos | no aplica | Referencia interna del autor |

La comparación con otros modelos de clasificación financiera en indonesio no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrada restringida a 64 tokens: notificaciones o descripciones más largas se truncan y pueden perder información relevante.
- Requiere normalización previa obligatoria (minúsculas y espacios colapsados); sin ella el rendimiento puede degradarse de forma no documentada.
- Solo indonesio: no es utilizable en castellano ni en otros idiomas sin reentrenamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- Dataset de entrenamiento y evaluación no documentados: se desconoce la composición, el balance de clases y el posible sesgo hacia categorías mayoritarias.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en textos ambiguos o con comercios nuevos.
- Sin descargas ni validación externa: los resultados reportados (90,09 % de accuracy) proceden únicamente del autor y no han sido replicados de forma independiente.
- Modelo base con posible licencia heredada de IndoBERT: verificar los términos de `indobenchmark/indobert-base-p1` antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sxander/indobert-finance-tracker
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
