# Prajakta2812/hallucination-detector-gc-seed44

## Resumen

`Prajakta2812/hallucination-detector-gc-seed44` es un prototipo de investigacion que implementa un detector supervisado de fidelidad (faithfulness) para sistemas de generacion aumentada por recuperacion (RAG). Se trata de un cross-encoder basado en `answerdotai/ModernBERT-base` con una cabeza de clasificacion binaria que recibe una pregunta, el contexto recuperado y una respuesta, y puntua si la respuesta contiene contenido que el contexto no respalda (etiqueta 1 = alucinacion). El modelo procede de un trabajo de fin de master (MSc) y este repositorio concreto contiene una unica ejecucion de entrenamiento: el experimento G+C (datos generales mas clinicos) con semilla 44.

El modelo resuelve un problema acotado pero critico en pipelines RAG: detectar afirmaciones no soportadas por las evidencias recuperadas antes de mostrar la respuesta al usuario. Su relevancia practica radica en que permite anadir una capa de verificacion barata (un encoder de ~150M de parametros) frente a los costes de un LLM juez, y en que se distribuye con configuracion de entrenamiento, metricas y umbral documentados. No obstante, es un prototipo de investigacion, no un dispositivo medico, y sus resultados fuera del ambito clinico son moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT-base con cabeza de clasificacion binaria |
| Parametros totales | no disponible (heredados de ModernBERT-base, ~149M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens con truncado `fit_first` (se recorta primero el final del contexto; la respuesta conserva al menos 384 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other / mixed-see-card (componentes con licencias distintas: Apache 2.0, MIT, CC BY 4.0) |
| Formato de pesos | `best.pt` (state dict de PyTorch para la clase de modelo del repositorio GitHub, no un checkpoint de `transformers`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: concatena pregunta, contexto recuperado y respuesta en una unica secuencia de entrada y produce una puntuacion de clasificacion binaria. El backbone es `answerdotai/ModernBERT-base` (arquitectura encoder con atencion de contexto largo y eficiente), al que se anade una cabeza de clasificacion. El formato de entrada usa truncado `fit_first`: si la fila cabe en 1.024 tokens no se corta nada; en caso contrario se recorta primero el final del contexto y se garantiza que la respuesta conserve al menos 384 tokens.

El entrenamiento se realizo durante 2 epocas sobre una mezcla de datos generales y clinicos: RAGTruth (subconjuntos QA y summary) y HaluEval (general) junto con RAGBench PubMedQA, RAGBench CovidQA y MedHallu (clinico). Se emplearon divisiones por grupos (group-based splits) y se eliminaron del test limpio las filas de validacion y test que compartian pregunta o un pasaje de 8 o mas palabras con los datos clinicos de entrenamiento. La seleccion del checkpoint y del umbral se hizo sobre filas de validacion agrupadas de PubMedQA y CovidQA (nunca MedHallu ni test). Esta semilla (44) obtuvo el mejor PR-AUC de seleccion de las tres semillas G+C (0,5159), con umbral final de 0,10. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion binaria de fidelidad: devuelve una puntuacion que indica si la respuesta contiene contenido no soportado por el contexto (etiqueta 1 = alucinacion).
- Verificacion de respuestas generadas en pipelines RAG, incluyendo dominios clinicos (PubMedQA, CovidQA, MedHallu).
- Procesamiento de entradas compuestas por pregunta + contexto + respuesta en una ventana de 1.024 tokens.
- Soporte de truncado controlado (`fit_first`) para priorizar la respuesta cuando el contexto es demasiado largo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (es un clasificador, no un generador).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Filtrado previo en asistentes RAG clinicos: antes de mostrar una respuesta al profesional sanitario, el detector puntua si la respuesta esta respaldada por los documentos recuperados, permitiendo descartar o marcar respuestas con evidencia insuficiente. Es adecuado por su bajo coste de inferencia frente a un LLM juez, aunque requiere validacion adicional por su caracter de prototipo.
- Control de calidad en pipelines de resumen de historiales o literatura: dado un documento recuperado y un resumen generado, el modelo puede marcar resumenes que introducen afirmaciones no presentes en la fuente.
- Monitorizacion en produccion de sistemas de preguntas y respuestas sobre bases documentales: se puede integrar como paso intermedio que registra la tasa de alucinacion estimada por consulta y activa alertas cuando la puntuacion supera el umbral.
- Evaluacion offline de variantes de prompts o modelos generadores: permite comparar, para un mismo conjunto de contextos recuperados, que configuracion produce menos respuestas no soportadas, usando el detector como metrica automatica de fidelidad.
- Deteccion de respuestas fieles a evidencia erronea como caso de analisis: el modelo no marca como alucinacion una respuesta fiel a un contexto incorrecto, lo que lo hace util para separar errores de recuperacion de errores de generacion en estudios de ablation.
- Prototipado academico y reproduccion de experimentos: el repositorio incluye configuracion, semilla, SHA de git y metricas por fuente, lo que facilita reproducir y extender el estudio en entornos de investigacion.
- Pre-filtrado en sistemas de atencion al cliente con base de conocimiento: se puede usar para marcar respuestas que no estan respaldadas por los articulos recuperados antes de escalar a un humano.

## Benchmarks y rendimiento

Resultados del checkpoint (semilla 44) con umbral 0,10, segun la model card:

| Conjunto de test | PR-AUC | Prevalencia | AUROC | F1 | Filas (alucinadas) |
|---|---|---|---|---|---|
| RAGBench PubMedQA (clean) | 0,539 | 0,28 | 0,746 | 0,540 | 522 (148) |
| RAGBench CovidQA (clean) | 0,317 | 0,19 | 0,551 | 0,235 | 105 (20) |
| MedHallu (clean) | 0,992 | 0,50 | 0,990 | 0,957 | 1.998 (999) |
| RAGTruth (general) | 0,507 | 0,20 | 0,787 | 0,459 | 1.800 (364) |

Estos numeros corresponden a una unica ejecucion (semilla 44); la disertacion reporta media ± desviacion estandar sobre las semillas 42, 43 y 44. El resultado casi perfecto en MedHallu debe interpretarse con cautela: las alucinaciones de entrenamiento y test provienen del mismo pipeline de generacion, por lo que el modelo puede estar aprendiendo el estilo del generador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un ModernBERT-base (~149M de parametros) en precision FP32, el peso ocupa aproximadamente 0,6 GB, coherente con el tamano del repositorio (0,6 GB); en FP16/BF16 rondaria 0,3 GB.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es sobrada para inferencia; tambien es viable en CPU.
- Cabe en GPU consumer: si, por el tamano del backbone.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El uso previsto es cargar el state dict `best.pt` mediante la clase `load_detector` y la funcion `score` del repositorio GitHub `praju2812/hallucination-detector` (tag `submission`), descargando los ficheros con `huggingface_hub`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros detectores de alucinacion en la informacion proporcionada. Como referencia estructural, el modelo se apoya en `answerdotai/ModernBERT-base` (Apache 2.0), pero no se han publicado comparaciones directas con alternativas como LLM-as-a-judge o clasificadores NLI en la model card.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hallucination-detector-gc-seed44 | ~149M (ModernBERT-base) | 1.024 tokens | Clasificacion binaria de fidelidad RAG | other / mixed-see-card | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un prototipo de investigacion de un MSc; no es un dispositivo medico ni debe usarse en entornos clinicos reales.
- Las etiquetas de RAGBench provienen de un anotador LLM, por lo que algunas referencias pueden ser erroneas.
- El test limpio de CovidQA es muy pequeno (20 filas alucinadas), por lo que sus metricas son inciertas.
- MedHallu comparte pipeline de generacion entre entrenamiento y test; las puntuaciones casi perfectas reflejan ese sesgo mas que habilidad clinica real.
- Solo evalua fidelidad al contexto proporcionado: una respuesta fiel a evidencia recuperada incorrecta no se marca como alucinacion.
- La puntuacion no es una probabilidad calibrada; el umbral (0,10) es especifico de esta ejecucion.
- Las entradas de mas de 1.024 tokens se recortan y el texto posterior al corte no se verifica.
- Licencia mixta: los pesos derivan de componentes con licencias distintas (Apache 2.0, MIT, CC BY 4.0); hay que revisar los terminos de cada fuente antes de reutilizarlos, y no hay una licencia unica declarada para uso comercial.
- Solo soporta ingles.
- Los pesos son un state dict para la clase de modelo del repositorio GitHub, no un checkpoint estandar de `transformers`, lo que complica su integracion directa en pipelines habituales.

## Enlaces

- Hugging Face: https://huggingface.co/Prajakta2812/hallucination-detector-gc-seed44
- Repositorio GitHub (codigo, configuracion y resultados): https://github.com/praju2812/hallucination-detector (tag `submission`)
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- RAGTruth: https://github.com/ParticleMedia/RAGTruth
- HaluEval: https://github.com/RUCAIBox/HaluEval
- RAGBench: https://huggingface.co/datasets/rungalileo/ragbench
- MedHallu: https://huggingface.co/datasets/UTAustin-AIHealth/MedHallu
