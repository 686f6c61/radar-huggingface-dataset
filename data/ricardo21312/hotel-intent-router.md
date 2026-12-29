# Ricardo21312/hotel-intent-router

## Resumen

Hotel Intent Router es un clasificador de intenciones en inglés construido sobre DistilBERT (unos 66,9 millones de parámetros) y afinado por el usuario de Hugging Face Ricardo21312 para enrutar mensajes de huéspedes de hotel hacia una de 23 acciones operativas, como `bring_pets`, `change_hotel_reservation` o `cancellation_fees`. Resuelve el problema previo a cualquier asistente conversacional de reservas: decidir qué intención tiene la petición del usuario antes de ejecutar una acción o invocar otra herramienta.

El modelo se entrenó con 14.519 mensajes, en su mayoría procedentes del dataset público Bitext de hospitality, y se distribuye en formatos safetensors y ONNX con licencia Apache 2.0. Su interés práctico reside en el coste: con cerca de 67 millones de parámetros y entradas truncadas a 64 tokens, se ejecuta en CPU (mediana de 4,9 ms por mensaje en un Apple M4 con ONNX y un solo hilo), lo que lo hace viable como router barato por delante de un LLM.

NO es un modelo de propósito general: es un clasificador de una sola etiqueta sobre 23 clases cerradas, solo inglés, mensajes cortos y con una precisión de 77,7% frente al 99,3% de un LLM de referencia. Se publica con material de evaluación reproducible en un repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (destilado de BERT base, 6 capas) |
| Parametros totales | 66.971.159 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado y evaluado con entradas truncadas a 64 tokens |
| Tipos de cuantizacion | no disponible; se publica versión ONNX (`onnx/distilbert_varied_seed42.onnx`) además del checkpoint PyTorch |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

Datos adicionales del Hub: pipeline `text-classification`, librería `transformers`, tamaño del repositorio 0,5 GB, región `us`, compatible con `text-embeddings-inference` y con endpoints. El dataset de entrenamiento principal es `bitext/Bitext-hospitality-llm-chatbot-training-dataset` (CDLA-Sharing 1.0), y el modelo base es `distilbert/distilbert-base-uncased`.

## Arquitectura y entrenamiento

DistilBERT es un encoder transformer de 6 capas obtenido por destilación de BERT base, que el autor ha afinado para clasificación multi-clase con 23 etiquetas de intención. La entrada se limita a 64 tokens y el modelo produce una única etiqueta por mensaje: no hay generación de texto ni salida estructurada de campos.

El conjunto de entrenamiento consta de 14.519 mensajes: 13.444 provienen del dataset de hospitality de Bitext, fusionados de 25 a 23 intenciones eliminando duplicados casi idénticos, y 1.075 adicionales redactados por IA con mayor variedad de formulación. Los hiperparámetros son 4 épocas, learning rate 2e-5, batch size 32, weight decay 0,01, longitud máxima 64 y semilla 42. Para calibración, los logits se dividen por una temperatura de 1,037 antes de aplicar el umbral de confianza de 0,44; ese reescalado no está aplicado en el ejemplo de `pipeline`.

La innovación destacable es de ingeniería, no de arquitectura: un router ultraligero con umbral de confianza calibrado y una extensa evaluación con intervalos bootstrap de 95% sobre 430 mensajes sintéticos. El baseline TF-IDF + regresión logística alcanza macro-F1 0,517 y 52,1% de accuracy; el fine-tuned alcanza macro-F1 0,773 y 77,7%; un LLM (`google/gemini-3.8-flash`) llega a 0,993 y 99,3%.

## Capacidades

- Clasificación de intención en inglés en 23 clases de dominio hotelero (por ejemplo `bring_pets`, `change_hotel_reservation`, `book_hotel`, `cancellation_fees`, `check_out`).
- Devuelve etiqueta y puntuación de confianza por mensaje.
- Inferencia de baja latencia: mediana de 4,9 ms y p95 de 8,3 ms por mensaje con ONNX en CPU Apple M4 y un hilo.
- Versión ONNX que coincidió con PyTorch en 280 de 280 mensajes de validación.
- No genera texto, no funciona como chatbot ni como modelo instruct, y no ofrece campos estructurados como fecha, número de reserva o número de habitación: solo la etiqueta de intención.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Sin capacidad multilingüe: solo inglés.
- Sin clase "ninguna de las anteriores": toda entrada recibe una de las 23 intenciones.

## Casos de uso

- Enrutado previo a un asistente de reservas: cada mensaje entrante se clasifica en menos de 10 ms y se redirige al flujo o al microservicio correspondiente (`change_hotel_reservation`, `cancellation_fees`, `check_out`). Ahorra invocar un LLM en el caso común y reduce coste por petición.
- Clasificación masiva de tickets y correos históricos de huéspedes para construir etiquetas de intención y métricas de volumen por tipo de consulta, dado que el modelo procesa cientos de mensajes por segundo en CPU.
- Selección de plantilla de respuesta o de base de conocimiento: la intención devuelta indexa un documento de FAQ o plantilla corporativa sin pasar por un modelo generativo.
- Primer filtro en un pipeline de atención al cliente: solo las consultas con confianza superior a un umbral (0,44 tras temperatura) se enrutan automáticamente; el resto se escala a un LLM o a un agente humano.
- Clasificación en dispositivos sin GPU (kioscos de recepción, portátiles, contenedores modestos) gracias al formato ONNX y a la CPU como hardware suficiente.
- Monitorización de calidad y desvíos: el router etiqueta los mensajes de un canal de chat y permite cuadros de mando de intenciones y detección de intenciones emergentes cuando el volumen de una clase crece.
- Aviso importante: en los casos de cancelación o cambio de reserva, el modelo solo puede sugerir la intención; nunca debe ejecutar la acción sin un paso de confirmación.

## Benchmarks y rendimiento

Evaluación del autor sobre un test sintético principal de 430 mensajes (intervalos bootstrap de 95%):

| Router | Macro-F1 | Accuracy |
|---|---|---|
| TF-IDF + regresión logística (baseline) | 0,517 (0,463–0,554) | 52,1% |
| This model | 0,773 (0,731–0,808) | 77,7% |
| LLM (`google/gemini-3.8-flash`) | 0,993 (0,984–1,000) | 99,3% |

Otros datos publicados: cinco semillas de entrenamiento con macro-F1 medio de 0,773 y desviación estándar de 0,017 (se publica la semilla 42); en el split de test propio de Bitext se alcanza 99,8% de accuracy, pero el baseline también obtiene 98,1%, por lo que el autor lo considera solo una comprobación de sensatez. Las intenciones más débiles por F1 son `book_hotel` (0,50), `cancellation_fees` (0,58) y `check_out` (0,61). El umbral de 0,44 detectó solo 27 de 100 mensajes fuera de dominio (16 a 27 en las cinco semillas, media 21) y rechazó 9,8% de los mensajes válidos.

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal; 66,97 M de parámetros en fp32 ocupan del orden de 268 MB de pesos, y el repo completo pesa 0,5 GB.
- GPU: no se publican requisitos de GPU; con 64 tokens de entrada y una sola etiqueta, cualquier GPU consumer (GTX 1060 o superior, RTX 3090/4090) ejecuta la inferencia sin cuello de botella. No está documentado el rendimiento en A100 o H100.
- Cabe sin dificultad en GPU consumer e incluso en CPU sin GPU.
- Opciones de despliegue: `transformers` con `pipeline`, ONNX Runtime (versión incluida en `onnx/`), servicio mediante `text-embeddings-inference` y endpoints compatibles, y despliegue estándar en vLLM, llama.cpp, Ollama o TGI no aplica porque es un clasificador de encoder, no un modelo generativo.
- Latencia medida: mediana 4,9 ms y p95 8,3 ms por mensaje (ONNX, un hilo, CPU Apple M4). Throughput agregado no publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hotel-intent-router | 66,97 M | 64 tokens (entrada entrenada) | Macro-F1 0,773; accuracy 77,7% | Apache 2.0 | Hub, PyTorch y ONNX |
| TF-IDF + regresión logística (baseline del autor) | no aplica | sin límite práctico | Macro-F1 0,517; accuracy 52,1% | no especificada | Reproducible desde el repo |
| `google/gemini-3.8-flash` (LLM evaluado como referencia) | no disponible | no disponible | Macro-F1 0,993; accuracy 99,3% | servicio propietario | API vía proveedor |
| distilbert-base-uncased (modelo base) | 66 M aprox. | 512 tokens estándar en BERT | Clasificación de intención hotelera no especializada: no disponible | Apache 2.0 | Hub |

La comparación clave es coste frente a precisión: el LLM supera al clasificador en 21,6 puntos de accuracy, mientras que el clasificador reduce la latencia a milisegundos y elimina la dependencia de una API. No se dispone de otros routers de intención hotelera comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión limitada: falla en 22% de los mensajes del test principal y su macro-F1 es 0,22 puntos inferior al del LLM de referencia; las clases `book_hotel` (F1 0,50), `cancellation_fees` (0,58) y `check_out` (0,61) son las más débiles.
- Sin clase fuera de dominio: toda entrada recibe una de las 23 etiquetas. Un umbral de 0,44 solo detectó 27 de 100 mensajes ajenos al dominio (media de 21 en cinco semillas) y rechazó 9,8% de mensajes válidos; conviene revisar el umbral según el coste de los falsos positivos.
- La calibración de temperatura (1,037) no se aplica en el pipeline de `transformers` de ejemplo; si se usa el umbral, hay que aplicarla manualmente sobre los logits.
- Test sintético: los 430 mensajes y sus etiquetas los escribió Claude, y el modelo no se ha probado con mensajes reales de huéspedes. Los tres routers se beneficiaron de las definiciones de intención de la guía utilizada para generar el test, y parte de los datos de entrenamiento también derivó de esa guía.
- Solo inglés y mensajes cortos: se entrenó y evaluó con truncado a 64 tokens; hay que usar `truncation=True, max_length=64` para reproducir el comportamiento esperado. El modelo base soporta 512 tokens, pero el afinado se hizo con 64.
- Riesgo de alucinación de categoría: el modelo siempre asigna una intención aunque el texto no corresponda a ninguna.
- Restricción operativa: no debe cancelar ni modificar una reserva sin confirmación explícita del usuario.
- Licencia Apache 2.0 permite uso comercial; el dataset Bitext de entrenamiento está bajo CDLA-Sharing 1.0, conviene revisar las condiciones de compartición de datos derivados en el repositorio del autor.
- Despliegue y adopción mínimos: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin revisión independiente más allá de la evaluación del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Ricardo21312/hotel-intent-router
- Repositorio con código, datos y evaluación completa: https://github.com/ricardoo022/hotel-intent-router
- Dataset de entrenamiento principal: https://huggingface.co/datasets/bitext/Bitext-hospitality-llm-chatbot-training-dataset
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Versión ONNX dentro del repositorio: `onnx/distilbert_varied_seed42.onnx`
