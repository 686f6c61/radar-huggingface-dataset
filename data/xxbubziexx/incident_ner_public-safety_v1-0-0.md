# xxbubziexx/incident_NER_public-safety_v1.0.0

## Resumen

`incident_NER_public-safety_v1.0.0` es un modelo de lenguaje encoder-only desarrollado por el usuario `xxbubziexx` como parte de la suite ScanScribe, orientada al procesamiento de inteligencia en el ambito de la seguridad publica. Se trata de un fine-tuning de `answerdotai/ModernBERT-base` con una cabeza multi-tarea que resuelve simultaneamente el reconocimiento de entidades nombradas (NER) y la clasificacion de secuencias de transmisiones de radio, todo ello sobre transcripciones de despachos de policia, bomberos y servicios de emergencia medica (EMS) en ingles.

El modelo aborda un problema concreto: la estructura informativa de las comunicaciones de radio de emergencia es muy heterogenea y los sistemas de ASR generan transcripciones que requieren anotacion semantica posterior. Esta ficha tecnica describe un encoder de 150,21 millones de parametros con una ventana de contexto de 8192 tokens, disenado para ejecutarse en una sola pasada sobre cada transcripcion y producir tanto etiquetas BIO por token como una etiqueta de clase por transmision completa.

Con licencia Apache 2.0, el modelo esta pensado para integrarse aguas abajo de modelos ASR especializados (como `scanscribe-public-safety-radio-v1.0.0`) y ofrece un rendimiento declarado por el autor de 0,9894 de F1 en NER y 0,9978 de exactitud en clasificacion de secuencias sobre una particion de validacion estratificada de un dataset propio. Su relevancia actual radica en la escasez de modelos publicos especificamente ajustados para el dominio de despacho de emergencias y en la eficiencia de un encoder ModernBERT frente a alternativas decoder-only de mayor tamano para tareas de etiquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForMultiTask (encoder transformer con atencion alterna global/local) |
| Parametros totales | 150.210.836 (150,21 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (pesos serializados en float32; no se documentan variantes GGUF, INT8 ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 600.857.928 bytes en float32) |

## Arquitectura y entrenamiento

El modelo se construye sobre `ModernBertModel` con 22 capas, tamano oculto de 768, tamano intermedio de 1152 (activacion GELU) y 12 cabezas de atencion. Emplea un patron de atencion alterna: atencion global completa cada tercera capa (con `rope_theta = 160000.0`) y atencion local de ventana deslizante de 128 tokens en el resto (con `rope_theta = 10000.0`). El vocabulario es de 50.368 tokens con tokenizador BPE a nivel de byte. Sobre el backbone se montan dos cabezas: una cabeza NER (`ModernBertPredictionHead` 768→768 con GELU y LayerNorm, seguida de `Linear(768→13)`) que produce logits BIO para 13 etiquetas, y una cabeza de clasificacion de secuencia con pooling medio enmascarado por atencion seguida de `Linear(768→7)` para 7 clases de transmision.

El entrenamiento conjunto minimiza `loss = ner_loss + 1.0 * seq_loss`, usando `CrossEntropyLoss(ignore_index=-100)` en cada cabeza para enmascarar limpiamente ejemplos con etiquetas parciales. Se realizaron 5 epocas con tasa de aprendizaje 3e-5, scheduler coseno con `warmup_ratio = 0.1`, optimizador AdamW (`adamw_torch`, weight decay 0.01, `max_grad_norm = 1.0`), batch de 8 en entrenamiento y evaluacion, precision `bf16` y semilla 42, con Transformers 5.2.0. No se documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; al tratarse de un encoder de clasificacion, estos ultimos no aplican en sentido estricto.

La innovacion tecnica principal es la doble cabeza multi-tarea que comparte el backbone y permite obtener en una sola pasada tanto la anotacion a nivel de token como la etiqueta a nivel de transmision, evitando dos inferencias separadas. El uso de ModernBERT con atencion local/global alterna reduce el coste cuadratico en secuencias largas de radio, manteniendo capacidad de contexto global cada tres capas.

## Capacidades

- Reconocimiento de entidades nombradas (NER) con 6 tipos de entidad y 13 etiquetas BIO: `UNIT`, `EVT_TYPE`, `LOC`, `ADDRESS`, `TIME` y `STATUS`.
- Clasificacion de secuencias de radio en 7 clases: `DISPATCH_ACKNOWLEDGE`, `DISPATCH_TO_UNIT`, `INITIAL_DISPATCH`, `NOISE_OR_GARBLED`, `UNIT_ACKNOWLEDGE`, `UNIT_TO_DISPATCH` y `UNIT_TO_UNIT`.
- Procesamiento multi-tarea en una sola pasada sobre el mismo texto de entrada.
- Manejo de ejemplos con etiquetas parciales gracias al enmascaramiento con `ignore_index=-100`.
- Contexto de 8192 tokens, adecuado para transcripciones de radio relativamente largas.
- Capacidad de marcar contenido ruidoso o alucinaciones de ASR mediante la clase `NOISE_OR_GARBLED`.
- No soporta tool calling ni function calling (es un encoder de clasificacion, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Anotacion automatica de transcripciones de despacho policial: el modelo etiqueta unidades, tipos de incidente, ubicaciones y estados operativos en cada transcripcion, lo que permite construir bases de datos estructuradas de incidentes a partir de audio ASR sin intervencion manual.
- Filtrado de ruido en pipelines de ASR de radio: la clase `NOISE_OR_GARBLED` permite descartar segmentos estaticos, ininteligibles o alucinaciones del modelo Whisper antes de pasarlos a etapas posteriores de analisis, reduciendo falsos positivos.
- Enrutamiento de transmisiones por tipo de interlocutor: la clasificacion distingue entre trafico despachador-unidad, unidad-despachador y unidad-unidad, lo que facilita la reconstruccion de hilos conversacionales y el analisis de tiempos de respuesta.
- Extraccion de entidades para paneles de situacion en tiempo real: con 8192 tokens de contexto y una sola pasada, el modelo puede procesar ventanas de trafico reciente y alimentar dashboards de emergencias con ubicaciones, unidades y estados actualizados.
- Analisis forense y auditoria de comunicaciones: la combinacion de NER y clasificacion de secuencia permite reconstruir cronologias de incidentes (quien respondio, cuando, desde donde y en que estado) para investigaciones posteriores o revisiones de cumplimiento.
- Generacion de datasets etiquetados para reentrenamiento: el modelo puede usarse como anotador automatico sobre grandes volumenes de transcripciones para producir datos de entrenamiento de otros modelos o para validacion cruzada de anotaciones humanas.
- Integracion en la suite ScanScribe: al ejecutarse aguas abajo del ASR especializado `scanscribe-public-safety-radio-v1.0.0`, completa el pipeline de inteligencia de seguridad publica con la capa de estructura semantica.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre la particion de validacion estratificada del dataset ScanScribe Public Safety Dispatch (metrica no verificada de forma independiente, `verified: false`):

| Tarea | Metrica | Valor |
|---|---|---|
| NER (token-classification) | NER Span F1 | 0,9894 |
| NER (token-classification) | NER Span Precision | 0,9862 |
| NER (token-classification) | NER Span Recall | 0,9926 |
| Clasificacion de secuencia de radio | Sequence Accuracy | 0,9978 |
| Clasificacion de secuencia de radio | Sequence Macro-F1 | 0,9977 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos ni sobre datasets publicos estandar (MMLU, HumanEval, GSM8K u otros), ya que la naturaleza del modelo (encoder de clasificacion de dominio especifico) no los hace aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,6 GB solo para pesos, mas activaciones y memoria del tokenizador; en la practica cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- En cuantizacion INT8 o FP16 la huella se reduce a unos 0,3 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; para despliegues de alto throughput se puede usar A100 o H100, aunque estan sobredimensionadas para 150 M de parametros.
- Cabe en GPU consumer sin problema e incluso puede ejecutarse en CPU con latencias aceptables para procesamiento por lotes.
- Opciones de despliegue: `transformers` (libreria nativa), `vLLM` (soporte limitado para encoders de clasificacion), `TGI` (Text Generation Inference no aplica a clasificacion), `llama.cpp`/`Ollama` no soportan este formato de modelo multi-cabeza directamente; la via recomendada es `transformers` con `pipeline` de token-classification o inferencia directa.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU (cientos de secuencias por segundo en batch), pero no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `incident_NER_public-safety_v1.0.0` | 150,21 M | 8192 | NER + clasificacion de secuencia (dominio seguridad publica) | Apache 2.0 | Hugging Face |
| `answerdotai/ModernBERT-base` (modelo base) | ~149 M | 8192 | Masked LM generalista | Apache 2.0 | Hugging Face |
| `dslim/bert-base-NER` | ~110 M | 512 | NER generalista (CoNLL) | MIT | Hugging Face |
| `Jean-Baptiste/roberta-large-ner-english` | ~355 M | 512 | NER generalista en ingles | MIT | Hugging Face |

La comparacion con modelos NER generalistas es aproximada: `incident_NER_public-safety_v1.0.0` esta especializado en el dominio de despacho de emergencias y anade la cabeza de clasificacion de secuencia, mientras que los alternativos cubren NER generico con contextos mucho menores. No se dispone de resultados comparativos directos sobre el mismo dataset para estos modelos.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- El dominio esta restringido a transcripciones de radio de seguridad publica (policia, bomberos, EMS); su rendimiento fuera de ese dominio no esta documentado y probablemente sea degradado.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`); deben tomarse con cautela.
- El dataset de evaluacion es propio y no publico, lo que impide reproducir las metricas.
- Riesgo de alucinacion en la clasificacion: al ser un encoder discriminativo, el riesgo se manifiesta como falsos positivos o asignaciones erroneas de entidades y clases, especialmente en transcripciones con ruido o errores de ASR.
- La clase `NOISE_OR_GARBLED` puede absorber transmisiones validas si el ASR produce texto degradado, lo que afecta al recall de las demas clases.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos de despacho de seguridad publica puede heredar sesgos presentes en las comunicaciones (por ejemplo, sesgos geograficos o de perfilado).
- Aunque la licencia es Apache 2.0 y permite uso comercial, el uso en produccion requiere validacion propia sobre el dominio concreto y consideracion de las normativas de privacidad aplicables a datos de emergencias.
- No se ofrecen variantes cuantizadas ni formatos alternativos de pesos, lo que limita su despliegue en entornos sin `transformers`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxbubziexx/incident_NER_public-safety_v1.0.0
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo ASR relacionado: https://huggingface.co/xxbubziexx/scanscribe-public-safety-radio-v1.0.0
- Repositorio de la suite ScanScribe: https://github.com/xxbubziexx/NLP-public-safety-suite
