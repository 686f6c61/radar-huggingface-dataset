# vennyvirtuoso/modernbert-banking77-intent

## Resumen

modernbert-banking77-intent es un modelo de clasificación de texto afinado a partir de answerdotai/ModernBERT-base por el usuario vennyvirtuoso. Su tarea es la clasificación de intenciones en el dominio bancario y de atención al cliente, con 77 clases finas que cubren operaciones como tarjetas, transferencias, disputas o activación de productos financieros. El modelo se entrenó sobre el conjunto de datos PolyAI/banking77 y se publica con licencia Apache 2.0.

Arquitectura ModernBERT (transformer encoder con atención de ventana deslizante y RoPE, sin capa generativa) con aproximadamente 149,7 millones de parámetros. Al ser un encoder de clasificación, no genera texto: produce una etiqueta entre 77 intenciones con una puntuación de confianza. Su relevancia actual radica en que ofrece latencia muy baja y un rendimiento declarado de 95,40 % de accuracy en el split de test, lo que lo hace apto para enrutamiento de consultas en producción.

El modelo está pensado para microservicios de atención al cliente, análisis de transcripciones de call center y chatbots financieros. Su tamaño reducido y su licencia permisiva facilitan el despliegue en infraestructura modesta, incluidas GPU de consumo o incluso CPU con cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, bidireccional, con atención de ventana deslizante y RoPE) |
| Parametros totales | 149.664.077 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ModernBERT-base soporta hasta 8192 tokens, dato del modelo base) |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16/fp16; admite cuantizacion estándar de transformers/ONNX) |
| Idiomas soportados | no disponible (el dataset banking77 es predominantemente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base, un encoder transformer de 149,7 millones de parámetros que incorpora innovaciones como atención con ventana deslizante alternada, embeddings rotatorios (RoPE) y mayor eficiencia en secuencias largas respecto a BERT clásico. Sobre esta base se añade una cabeza de clasificación de 77 clases y se afina de forma supervisada sobre PolyAI/banking77.

Según la model card, el entrenamiento se realizó con precisión mixta (bfloat16/fp16) durante 4 épocas. El autor declara que la evaluación se hizo sobre un split de test con separación por grupos (group-disjoint) para evitar fuga de datos, garantizando así una estimación de generalización fuera de distribución. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un encoder de clasificación). Tampoco se especifican hiperparámetros como learning rate, batch size o scheduler.

## Capacidades

- Clasificación de texto en 77 intenciones bancarias finas (por ejemplo, transfer_fee_charged, activate_my_card, card_swallowed).
- Salida de etiqueta con puntuación de confianza por consulta, apta para umbrales de enrutamiento.
- Procesamiento de consultas de atención al cliente en lenguaje natural, incluidas preguntas con contexto financiero.
- Integración con el pipeline text-classification de Hugging Face transformers.
- Compatibilidad declarada con sentence-transformers, peft y accelerate.
- Despliegue en ONNX Runtime, TorchScript y Triton Inference Server según la model card.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües: no disponibles; el dataset de origen es en inglés.

## Casos de uso

- Enrutamiento automático de tickets de soporte: el modelo clasifica cada consulta entrante en una de las 77 intenciones y la dirige al equipo adecuado; su latencia baja (declarada en torno a 487 muestras por segundo en el test) permite procesar colas grandes en tiempo real.
- Chatbot bancario de primera línea: identifica la intención del usuario en cada turno para seleccionar el flujo de respuesta o el artículo de ayuda correspondiente, sin necesidad de un LLM generativo.
- Análisis de transcripciones de call center: categoriza miles de interacciones para medir volumetría por tipo de consulta (tarjetas, transferencias, disputas) y priorizar mejoras de producto.
- Triaje previo a un modelo generativo: usar el clasificador como primera etapa para decidir si se invoca un LLM mayor, reduciendo coste y latencia en producción.
- Detección de consultas de alto riesgo: identificar intenciones como disputas o cargos no reconocidos para escalarlas a agentes humanos con prioridad.
- Monitorización de calidad y compliance: etiquetar conversaciones para auditar que las respuestas cubren la intención real del cliente y detectar desviaciones.
- Microservicio de clasificación en edge o CPU: al ser un encoder de 150M parámetros, puede servirse en contenedores ligeros sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test oficial de PolyAI/banking77:

| Metrica | Valor |
|---|---|
| test_loss | 0.1813 |
| test_accuracy | 0.9540 |
| test_f1 | 0.9519 |
| test_runtime | 2.0523 |
| test_samples_per_second | 487.2540 |
| test_steps_per_second | 7.7960 |
| epoch | 4.0000 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,3 GB de pesos (150M parámetros × 2 bytes) más activaciones; en fp32, alrededor de 0,6 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100 para lotes grandes; también funciona en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM; incluso en iGPU o CPU con ONNX Runtime.
- Opciones de despliegue: pipeline text-classification de transformers, ONNX Runtime, TorchScript, Triton Inference Server, FastAPI con batching dinámico.
- Latencia y throughput: el autor reporta 487,25 muestras por segundo y 7,80 pasos por segundo en el test; la latencia por muestra no se detalla, pero es coherente con un encoder de este tamaño (del orden de milisegundos en GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Accuracy declarada |
|---|---|---|---|---|---|
| modernbert-banking77-intent | 149,7M | no disponible (base: 8192) | Clasificación 77 intenciones | Apache 2.0 | 95,40 % |
| answerdotai/ModernBERT-base (sin afinar) | 149,7M | 8192 | Base encoder | Apache 2.0 | no disponible |
| BERT-base fine-tuned en banking77 (referencia habitual) | 110M | 512 | Clasificación 77 intenciones | Apache 2.0 | no disponible en la informacion |

No se dispone de datos comparativos verificados con otros checkpoints afinados en banking77 dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre banking77, un dataset en inglés: el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Solo clasifica entre 77 intenciones predefinidas; consultas fuera de ese conjunto recibirán una etiqueta forzada con posible baja confianza.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en consultas ambiguas o con jerga no vista.
- No se documentan sesgos específicos ni evaluación de equidad; conviene auditar el comportamiento por segmentos antes de producción.
- La model card declara evaluación group-disjoint, pero no se publican detalles del split ni del proceso de selección de hiperparámetros.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo es un encoder de clasificación: no debe usarse para generar respuestas ni para tareas de razonamiento o tool calling.
- No se especifican limitaciones de longitud de entrada más allá del máximo del modelo base; secuencias muy largas pueden degradar la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/modernbert-banking77-intent
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/PolyAI/banking77
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Documentación del pipeline de clasificación: https://huggingface.co/docs/transformers/main_classes/pipelines
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- TorchScript: https://pytorch.org/docs/stable/jit.html
- Triton Inference Server: https://github.com/triton-inference-server/server
