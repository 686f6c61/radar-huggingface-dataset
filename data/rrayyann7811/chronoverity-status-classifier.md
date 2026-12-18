# rrayyann7811/chronoverity-status-classifier

## Resumen

ChronoVerity status classifier v2 es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning de `microsoft/deberta-v3-xsmall`. Lo publica el usuario rrayyann7811 en Hugging Face y su función es predecir cómo debe presentarse la evidencia recuperada antes de generar una respuesta en pipelines de recuperación (RAG) con restricciones temporales y de conflicto. El modelo clasifica cada contexto en una de seis etiquetas: CURRENT, OUTDATED, PERIOD_SPECIFIC, CONTESTED, INSUFFICIENT y UNSUPPORTED.

La propuesta es relevante porque separa la decisión de "cómo presentar la evidencia" de la generación final de la respuesta: en lugar de que un LLM decida por sí solo si un pasaje está vigente, caducado o en disputa, un clasificador dedicado emite una señal previa que el sistema puede combinar con reglas temporales y de conflicto. El modelo base es DeBERTa-v3-xsmall, una arquitectura transformer encoder con atención desacoplada, y el checkpoint resultante tiene 70.832.262 parámetros según los metadatos del Hub.

El modelo se entrenó con líneas temporales sintéticas de cuatro organizaciones ficticias y se validó reservando una organización completa. Su rendimiento cae de forma notable fuera del dominio sintético (66,7 % de precisión en el conjunto manuscrito Kestrelwood), por lo que debe tratarse como un componente experimental más que como un clasificador listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-xsmall, atención desacoplada) |
| Parámetros totales | 70.832.262 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card no declara longitud máxima; depende del tokenizador de DeBERTa-v3-xsmall) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 0,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-xsmall`, un encoder de la familia DeBERTa v3 con atención desacoplada y embeddings mejorados, ajustado para clasificación de secuencias con seis clases de salida. La entrada no es una pregunta aislada: se construye con la función `build_classifier_input v2` de `backend/app/status/features.py`, que serializa la pregunta y el ámbito temporal, los pasajes conservados y los apartados por filtro temporal, fechas, autoridad de la fuente, relevancia, buckets de respondibilidad y señales de conflicto antes de aplicar cualquier regla.

El entrenamiento utilizó líneas temporales sintéticas generadas a partir de cuatro organizaciones ficticias, donde las etiquetas se derivan por construcción. Cada organización se indexó por separado y se ejecutaron etapas reales de recuperación, filtrado temporal, QA y detección de conflictos para producir las entradas del pipeline. Los grupos de hechos se reservaron dentro de las organizaciones de entrenamiento para test, y una organización completa se reservó para validación y selección de checkpoint. No se documenta en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; al ser un clasificador encoder, no se aplica ajuste por preferencias.

## Capacidades

- Clasificación de evidencia recuperada en seis etiquetas: CURRENT, OUTDATED, PERIOD_SPECIFIC, CONTESTED, INSUFFICIENT y UNSUPPORTED.
- Procesamiento de entradas estructuradas que incluyen pregunta, ámbito temporal, fechas de validez, autoridad de fuente, relevancia, respondibilidad y señales de conflicto.
- Detección de conflictos entre pasajes con valores discrepantes (por ejemplo, dos tarifas distintas para el mismo concepto).
- Señalización de evidencia caducada frente a evidencia vigente en el momento de la consulta.
- Integración con reglas temporales y de conflicto del sistema ChronoVerity para producir una presentación híbrida de la evidencia.
- Soporte de inferencia vía `transformers` con `AutoTokenizer` y `AutoModelForSequenceClassification`.
- No dispone de generación de texto, tool calling, capacidades multimodales ni modo de razonamiento extendido: es exclusivamente un clasificador.

## Casos de uso

- Filtrado previo en pipelines RAG con normativa cambiante: el clasificador etiqueta cada pasaje recuperado como CURRENT, OUTDATED o PERIOD_SPECIFIC antes de que el LLM redacte la respuesta, de modo que el sistema puede descartar o marcar la evidencia caducada sin depender del juicio del generador.
- Detección de conflictos documentales: cuando dos pasajes oficiales citan valores distintos para el mismo concepto (por ejemplo, dos tarifas de re-evaluación), la etiqueta CONTESTED permite activar una ruta de resolución o mostrar ambas fuentes al usuario.
- Sistemas de atención al cliente sobre políticas internas: el modelo señala si la evidencia recuperada es insuficiente (INSUFFICIENT) o no respalda la pregunta (UNSUPPORTED), evitando respuestas apoyadas en pasajes irrelevantes.
- Auditoría de respuestas generadas: se puede ejecutar el clasificador sobre la evidencia usada por un LLM para registrar si la respuesta se apoyó en material vigente o caducado, útil en entornos regulados.
- Enrutamiento de consultas en asistentes documentales: la etiqueta UNSUPPORTED o INSUFFICIENT puede redirigir la consulta a un humano o a una búsqueda adicional antes de invocar al generador.
- Evaluación de calidad de índices de recuperación: al ejecutar el clasificador sobre los pasajes devueltos por un retriever, se obtiene una métrica de cuánta evidencia recuperada es realmente presentable, lo que ayuda a depurar el índice y las reglas temporales.
- Prototipado de sistemas con vigencia temporal (normativa académica, tarifas, circulares): el modelo sirve como componente de investigación para experimentar con presentación de evidencia antes de invertir en un clasificador propio entrenado con datos reales.

## Benchmarks y rendimiento

La model card publica precisión con intervalos de confianza del 95 %:

| Split o sistema | Precisión |
|---|---|
| Test sintético in-domain | 99,5 % (98,0 %–99,9 %) |
| Validación con organización reservada | 92,9 % (91,3 %–94,2 %) |
| Clasificador solo en Kestrelwood | 66,7 % (52,1 %–79,2 %) |
| Sistema híbrido en Kestrelwood | 79,2 % (66,7 %–89,6 %) |

Los intervalos sintéticos son estimaciones de Wilson a partir de matrices de confusión e ignoran grupos de hechos compartidos. Kestrelwood usa intervalos bootstrap sobre 48 preguntas manuscritas, y el resultado híbrido incluye reglas, por lo que es una métrica de sistema y no del clasificador aislado.

La model card también publica sondas de atajo (shortcut probes):

| Perturbación | Correctos con señales congeladas | Correctos con señales recalculadas |
|---|---|---|
| Valores idénticos | 1/185 | 4/185 |
| Valor eliminado | 14/63 | 14/63 |
| Autoridad baja | 66/72 | 66/72 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 0,3 GB en safetensors (70,8 M de parámetros en fp32); en fp16 o bf16 ronda los 140–150 MB de pesos, más el overhead de activaciones y tokenizador. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre es suficiente; funciona en RTX 3060, RTX 4090, A100, H100 y también en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer actuales, e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (uso documentado en la model card), servidores de inferencia compatibles con el pipeline `text-classification` de Hugging Face (por ejemplo, Text Embeddings Inference o endpoints compatibles), y exportación a ONNX si se necesita latencia baja. No se documentan recetas para vLLM, llama.cpp ni Ollama, que no son adecuados para un encoder de clasificación de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder xsmall, la latencia esperada es de milisegundos por lote en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChronoVerity status classifier v2 | 70,8 M | No disponible | Clasificación de estado de evidencia (6 clases) | MIT | Hugging Face, 0 descargas |
| microsoft/deberta-v3-xsmall (base) | ~70 M | No disponible | Modelo base encoder | MIT | Hugging Face, ampliamente usado |
| Clasificadores NLI de evidencia (p. ej. fine-tunes de DeBERTa sobre FEVER) | ~70–400 M | No disponible | Verificación de hechos (support/refute/not enough info) | Variable según checkpoint | Hugging Face |
| LLM generativo con instrucciones de temporalidad (p. ej. modelos 7B) | Miles de millones | 4K–128K | Decisión implícita sobre vigencia de evidencia | Variable | Hugging Face |

La comparación con clasificadores NLI es la más directa: ambos abordan la relación entre pregunta y evidencia, pero ChronoVerity añade etiquetas temporales (OUTDATED, PERIOD_SPECIFIC) y de conflicto (CONTESTED) que los NLI estándar no cubren. Frente a usar un LLM generativo para decidir la presentación de la evidencia, este clasificador es órdenes de magnitud más pequeño y barato, a costa de requerir una entrada estructurada muy específica.

## Limitaciones y advertencias

- El entrenamiento se basa en líneas temporales sintéticas de cuatro organizaciones ficticias; la model card advierte explícitamente que el conjunto de test ficticio no puede establecer el rendimiento sobre políticas reales.
- La precisión cae del 99,5 % en test sintético al 66,7 % en el conjunto manuscrito Kestrelwood cuando se usa el clasificador solo; el sistema híbrido con reglas alcanza el 79,2 %, lo que indica que el modelo por sí solo no es fiable fuera de dominio.
- Las sondas de atajo muestran fallos severos: con valores idénticos solo acierta 1/185 con señales congeladas y 4/185 con señales recalculadas; los duplicados coincidentes suelen disparar falsos conflictos (etiqueta CONTESTED incorrecta).
- Eliminar un valor provoca errores (14/63 correctos) y recalcular las señales solo ayuda parcialmente; la model card recomienda mantener el guard de conflicto de intervalo igual y evaluar en el dominio objetivo antes del despliegue.
- La entrada no es texto libre: requiere la serialización producida por `build_classifier_input v2`; usar una pregunta aislada omite entradas esenciales y degrada la clasificación.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías de idoneidad para producción ni soporte del autor.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay historial de uso comunitario ni validación independiente.
- No se documentan sesgos específicos, pero al entrenarse con organizaciones ficticias, el modelo puede reflejar artefactos de esas plantillas sintéticas (por ejemplo, formatos de fecha o estructuras de fuente concretas).

## Enlaces

- Hugging Face: https://huggingface.co/rrayyann7811/chronoverity-status-classifier
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos del sistema ChronoVerity.
