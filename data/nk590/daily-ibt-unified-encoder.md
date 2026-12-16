# NK590/daily-ibt-unified-encoder

## Resumen

NK590/daily-ibt-unified-encoder es un paquete de dos modelos ONNX cuantizados en INT8 publicados por el usuario NK590 bajo licencia Apache 2.0. El componente principal es un encoder de tareas unificadas basado en google/electra-base-discriminator (105,41 MiB en pesos INT8) que produce logits para seis tareas de clasificacion: email_fulfills, position, reason, example, reply e interview_fulfills. El segundo componente es un detector de errores gramaticales a nivel de token (GEC) basado en google/electra-small-discriminator (13,41 MiB en INT8).

El paquete incluye un vocabulario WordPiece uncased compartido (vocab.txt, 231.508 bytes) y un fichero JSON (unified_task_encoder.json, esquema 4) con umbrales calibrados y hashes. El pipeline declarado en Hugging Face es text-classification y el unico idioma soportado es ingles. El repositorio ocupa 0,1 GB en total.

Su relevancia es limitada pero especifica: ofrece un pipeline compacto y desplegable en ONNX Runtime para evaluacion de respuestas tipo TOEFL iBT (clasificacion de cumplimiento de tareas de escritura y entrevista) y deteccion de errores gramaticales, con un modelo base de ~110M de parametros cuantizado a INT8 que puede ejecutarse en CPU. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ELECTRA, discriminador) |
| Parametros totales | ~110M (electra-base-discriminator) + ~14M (electra-small-discriminator); no se detalla el total exacto en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weight-only INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (unified_task_encoder.onnx, writing_grammar_gec.onnx), vocab.txt, JSON de configuracion |

## Arquitectura y entrenamiento

El modelo principal es un ELECTRA-base-discriminator (transformer encoder con atencion bidireccional) adaptado como cabezal multi-tarea: produce seis conjuntos de logits (email_fulfills, position, reason, example, reply, interview_fulfills) sobre una misma representacion. El segundo modelo es un ELECTRA-small-discriminator con cabezal de clasificacion a nivel de token para deteccion de errores gramaticales (GEC). Ambos estan exportados a ONNX y cuantizados en INT8 con cuantizacion weight-only.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o ajuste supervisado. Tampoco describe innovaciones tecnicas adicionales. El fichero unified_task_encoder.json (esquema 4) contiene umbrales calibrados y hashes, lo que sugiere una etapa de calibracion de umbrales por tarea, pero no se detalla el procedimiento.

## Capacidades

- Clasificacion multi-tarea de cumplimiento: seis salidas de logits para tareas de escritura y entrevista tipo TOEFL iBT (email_fulfills, position, reason, example, reply, interview_fulfills).
- Deteccion de errores gramaticales a nivel de token (GEC) mediante writing_grammar_gec.onnx.
- Clasificacion de texto en ingles (pipeline text-classification).
- Inferencia en ONNX Runtime con pesos INT8, apta para CPU.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Evaluacion automatica de respuestas de escritura TOEFL iBT: el encoder unificado clasifica si una respuesta cumple requisitos de email, posicion, razon, ejemplo y respuesta, usando los logits y umbrales calibrados del JSON.
- Correccion gramatical asistida en textos de estudiantes: writing_grammar_gec.onnx marca tokens con errores gramaticales para resaltar y sugerir correcciones en una interfaz de aprendizaje.
- Preprocesado en pipelines de evaluacion de idiomas: el paquete puede integrarse como etapa de puntuacion previa a un corrector o a un modelo generativo que reescriba el texto.
- Clasificacion de cumplimiento de tareas de entrevista: el logit interview_fulfills permite filtrar respuestas que no abordan la pregunta antes de un analisis mas profundo.
- Despliegue en entornos con recursos limitados: al ser ONNX INT8 y ~119 MiB en pesos, puede ejecutarse en CPU en servidores sin GPU para tareas de clasificacion de bajo coste.
- Filtrado de datos para entrenamiento: usar el detector GEC y los clasificadores de cumplimiento para limpiar y etiquetar corpus de respuestas de estudiantes en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el modelo base INT8 ocupa ~105 MiB y el GEC ~13 MiB en memoria.
- GPU recomendadas: no disponible; cualquier GPU con soporte ONNX Runtime es suficiente, pero no se especifican modelos.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque el modelo esta pensado para CPU por su tamano.
- Opciones de despliegue: ONNX Runtime (formato nativo), y potencialmente conversiones a otros runtimes ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NK590/daily-ibt-unified-encoder | ~110M + ~14M (INT8) | no disponible | Clasificacion multi-tarea TOEFL + GEC | Apache 2.0 | Hugging Face (0 descargas) |
| google/electra-base-discriminator | ~110M | 512 tokens (estandar ELECTRA) | Encoder base | Apache 2.0 | Hugging Face |
| google/electra-small-discriminator | ~14M | 512 tokens (estandar ELECTRA) | Encoder base | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos base de los que deriva, ya que no se han identificado alternativas publicas equivalentes para clasificacion multi-tarea TOEFL iBT en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- No se documentan datos de entrenamiento, composicion del dataset ni evaluacion, por lo que el riesgo de sesgos y de alucinacion en las clasificaciones no puede cuantificarse.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni evaluacion publicada de rendimiento.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en produccion ni mantenimiento.
- La longitud de contexto no esta documentada; no se debe asumir la ventana estandar de ELECTRA sin verificacion.
- Los umbrales calibrados del JSON son especificos del esquema 4; cambios en el preprocesado o en el vocabulario pueden invalidarlos.
- El modelo es un clasificador, no un generador: no produce texto ni correcciones, solo logits y etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/NK590/daily-ibt-unified-encoder
- Modelo base: https://huggingface.co/google/electra-base-discriminator
- Modelo base GEC: https://huggingface.co/google/electra-small-discriminator
