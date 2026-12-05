# Tamkimd/tamev-small-modernbert

## Resumen

TAMEV-Small-ModernBERT es un modelo de decisión y enrutamiento para sistemas con LLM desarrollado por Tamkimd. No genera texto: recibe un estado (por ejemplo, una consulta de usuario) y una lista de opciones candidatas (un menú de herramientas, una cola de atención, un catálogo de intenciones o una rúbrica) y devuelve probabilidades calibradas sobre esas opciones en una sola pasada hacia delante. Está construido sobre el backbone Alibaba-NLP/gte-modernbert-base mediante fine-tuning y cuenta con 149.407.488 parámetros publicados.

El modelo resuelve el problema de la selección tipada de opciones en arquitecturas de agentes: en lugar de pedir a un LLM que elija entre K alternativas mediante generación de texto (coste alto, latencia variable y sin calibración), TAMEV devuelve una distribución de probabilidad sobre las opciones con temperatura escalada, lo que permite umbrales fiables y guardarraíles deterministas. Soporta tres tipos de pregunta en la misma llamada: `choice` (una de K), `noul` (sí/no) y `score` (ordinal sobre una rúbrica).

Es relevante por su eficiencia: 60,82 ms de mediana y 14 llamadas por segundo en un solo hilo de CPU, con deriva nula (bit-exact) ante la permutación del orden de las opciones. Se distribuye con licencia Apache 2.0 y formatos safetensors, ONNX, ONNX INT8, MLX, TorchScript y MPS, lo que lo hace apto para inferencia offline y en dispositivos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con cabeza pointer para selección de opciones; invariante a permutación |
| Parametros totales | 149.407.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX INT8; MLX; TorchScript; MPS (Metal); safetensors en precisión completa |
| Idiomas soportados | inglés (entrenamiento principal); etiqueta multilingual declarada, sin detalle de cobertura |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, ONNX INT8, MLX, TorchScript |

## Arquitectura y entrenamiento

El modelo parte de Alibaba-NLP/gte-modernbert-base, un encoder ModernBERT, y añade una cabeza pointer que puntúa cada opción candidata de forma independiente del orden en que se presenten. La clase de opciones no está fijada en los pesos: las opciones se pasan como argumento en cada llamada, lo que permite reutilizar el mismo modelo con catálogos de herramientas o intenciones distintos sin reentrenar. La fusión del backbone y la cabeza pointer ya está incluida en `model.safetensors`.

El fine-tuning se realizó sobre diez datasets públicos de clasificación y NLI: banking77, boolq, ag_news, multi_nli, sst5, yelp_review_full, trec, dbpedia_14, amazon_reviews_multi_en e imdb. El conjunto de evaluación retenido contiene 19.999 ítems equilibrados de decisión tipada, con comprobaciones de fuga por coincidencia exacta a cero frente a los splits de entrenamiento, validación y calibración. La calibración de probabilidades se aborda con temperature scaling, y se reportan métricas de calibración (ECE, Brier, NLL) junto a la precisión. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Selección tipada de opciones: `choice` (una entre K), `noul` (sí/no) y `score` (ordinal sobre rúbrica) en una misma llamada.
- Enrutamiento de intenciones y de consultas a colas o catálogos de servicio.
- Gating de tool calling: decidir si se invoca una herramienta y cuál, con probabilidad calibrada.
- Enrutamiento de agentes y selección de playbooks de resolución.
- Guardarraíles de seguridad con umbrales basados en probabilidad calibrada.
- Invariante a permutación: el resultado no cambia al reordenar las opciones (0 flips en 159.992 pares).
- Inferencia en CPU, Apple Silicon (MPS/Metal), móvil y edge mediante ONNX y ONNX INT8.
- Interfaz `predict_decision` (alias `decide`) y cliente tipado `TypeSafeDirectClient` del paquete `tamev`.
- No genera texto libre; su salida es una distribución de probabilidad sobre opciones.

## Casos de uso

- Enrutamiento de incidencias en atención al cliente: dado el texto de la reclamación y un catálogo de colas (verificación de viaje, disputa por fraude, sustitución de tarjeta, cita en sucursal), el modelo devuelve la cola más probable con confianza calibrada, lo que permite derivar automáticamente y escalar a humano por debajo de un umbral.
- Gating de tool calling en agentes: antes de ejecutar una herramienta costosa, el modelo decide entre las herramientas disponibles y descarta llamadas con baja probabilidad, reduciendo ejecuciones innecesarias en pipelines de agentes.
- Clasificación de intenciones en asistentes conversacionales: con un catálogo de intenciones definido en tiempo de ejecución, se obtiene la intención dominante y las tres principales, útil para desambiguación y respuestas de aclaración.
- Triaje de urgencia con rúbrica ordinal: la pregunta `score` permite puntuar la urgencia de un caso (rutina, elevada, crítica) y priorizar colas de soporte o incidentes.
- Guardarraíles de contenido y seguridad: preguntas `noul` (sí/no) con probabilidad calibrada para decidir si una petición debe bloquearse o revisarse, integrable como paso previo a un LLM generativo.
- Inferencia offline en edge: con ONNX INT8 y 60,82 ms p50 en un hilo de CPU, puede desplegarse en dispositivos sin GPU para enrutamiento local en aplicaciones móviles o entornos air-gapped.
- Evaluación automática de respuestas: usar la modalidad `score` para puntuar candidatos de un LLM contra una rúbrica ordinal en pipelines de evaluación o reranking.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Top-1 accuracy (n=19.999) | 84,07 % (IC 95 %: 83,55–84,54 %) |
| Top-3 accuracy | 98,94 % |
| Expected Calibration Error (ECE) | 0,0378 (IC 95 %: 0,0338–0,0427) |
| Brier score | 0,2313 |
| NLL | 0,4932 |
| Latencia mediana (p50) | 60,82 ms en un solo hilo de CPU |
| Latencia p95 | 123,29 ms |
| Throughput | 14 llamadas/s en un solo hilo de CPU |
| Deriva por permutación de opciones | 0,0 (bit-exact), 159.992 pares, 0 flips |

El conjunto de evaluación es un held-out propio de decisión tipada equilibrada, no un benchmark estándar de la comunidad, por lo que los resultados no son directamente comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 149,4 M de parámetros; en fp32 ocupa aproximadamente 0,6 GB de pesos, y en ONNX INT8 alrededor de 0,15 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con al menos 1-2 GB de memoria libre es suficiente (RTX 3060, RTX 4090, A100, H100).
- Consumer GPU: sí, en todas las GPU consumer actuales e incluso en Apple Silicon vía MPS/Metal y en dispositivos móviles vía ONNX.
- Opciones de despliegue: transformers con `trust_remote_code=True`, ONNX Runtime (incluido INT8), MLX, TorchScript, MPS. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, orientados a modelos generativos.
- Latencia y throughput: 60,82 ms p50 y 123,29 ms p95 con 14 llamadas/s en un solo hilo de CPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAMEV-Small-ModernBERT | 149,4 M | no disponible | Decisión tipada sobre opciones, calibrada | Apache 2.0 | Hugging Face |
| Alibaba-NLP/gte-modernbert-base | no disponible | no disponible | Embeddings de texto (modelo base) | no disponible | Hugging Face |
| Clasificadores SetFit sobre ModernBERT | variable | no disponible | Clasificación multietiqueta fija | variable | Hugging Face |

La información disponible no incluye comparaciones directas con alternativas de enrutamiento basadas en LLM (por ejemplo, routers generativos) ni con modelos de decisión equivalentes; no se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- El modelo no genera texto: solo puntúa opciones proporcionadas; no sirve para tareas generativas.
- El entrenamiento se centra en inglés; la etiqueta multilingual no detalla la cobertura real, por lo que el rendimiento en castellano no está verificado.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; el conjunto de evaluación es propio y no estándar.
- La longitud de contexto no está documentada, lo que limita la planificación para estados largos.
- Riesgo de alucinación de etiqueta: si las opciones no cubren la intención real, el modelo puede asignar alta probabilidad a una opción incorrecta; se recomienda umbral de confianza y fallback.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código remoto antes de usarlo en producción.
- El paquete `tamev` no está publicado en PyPI; debe instalarse desde el repositorio.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar avisos de atribución y revisar las licencias de los datasets de entrenamiento.
- La calibración puede degradarse si la distribución de opciones en producción difiere de la del entrenamiento; conviene recalibrar con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/Tamkimd/tamev-small-modernbert
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Licencia: https://huggingface.co/Tamkimd/tamev-small-modernbert/resolve/main/LICENSE
- Banner: https://huggingface.co/Tamkimd/tamev-small-modernbert/resolve/main/banner.png
