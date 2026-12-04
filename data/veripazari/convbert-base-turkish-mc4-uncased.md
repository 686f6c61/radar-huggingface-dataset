# veripazari/convbert-base-turkish-mc4-uncased

## Resumen

ConvBERT base en turco (variante uncased) es un modelo de lenguaje de tipo encoder puro, especializado en representaciones contextuales del turco. Fue desarrollado originalmente por Stefan Schweter dentro del proyecto BERTurk (organización dbmdz) y esta ficha corresponde a una re-subida de archivo realizada por el usuario `veripazari`, que preserva la documentacion, licencia y metadatos originales. El modelo no es generativo: es un encoder BERT-like pensado para tareas de comprension (clasificacion, NER, extraccion de respuestas, similitud semantica).

La innovacion frente a BERT estandar es el uso de atencion por convolution (span-based dynamic convolution) combinada con self-attention, lo que reduce el coste computacional de la atencion y mejora la eficiencia sin aumentar el numero de parametros de forma significativa. Con 106.816.136 parametros (~107 M), se situa en la misma clase de tamano que BERT-base.

Su relevancia actual es la de un backbone linguistico solido y ligero para turco, con un corpus de preentrenamiento grande (242 GB filtrados, 31.240 millones de tokens de mC4 turco) y una ventana de 512 tokens. Es util como base para fine-tuning en produccion cuando se necesita un encoder rapido y de bajo coste para turco, aunque no compite en tareas generativas ni de razonamiento abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvBERT (encoder transformer con atencion por convolucion dinamica de span) |
| Parametros totales | 106.816.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors y formato TensorFlow; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

ConvBERT sustituye parte de las cabezas de self-attention por convoluciones dinamicas basadas en span, lo que captura dependencias locales de forma mas eficiente y reduce el numero de parametros dedicados a atencion global. El modelo mantiene el esquema de encoder bidireccional de BERT con vocabulario original de 32.000 tokens (no se creo uno nuevo especifico para turco), lo que implica que el tokenizador es multilingue y puede fragmentar palabras turcas en mas subtokens de lo ideal.

El preentrenamiento se realizo sobre la parte turca del corpus mC4 de AI2, tras filtrar documentos con codificacion defectuosa, quedando 242 GB y 31.240.963.926 tokens. Se entreno durante 1 millon de pasos con longitud de secuencia fija de 512 en un TPU v3-32. La model card no detalla el objetivo exacto de preentrenamiento (MLM y posiblemente otras tareas), ni si hubo fases de ajuste con RLHF o DPO (en un encoder no aplica). No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de la propia convolucion dinamica de ConvBERT.

## Capacidades

- Generacion de representaciones contextuales del turco para tareas de comprension (no genera texto de forma autoregresiva).
- Clasificacion de secuencias: analisis de sentimiento, deteccion de toxicidad, clasificacion de temas.
- Etiquetado a nivel de token: NER, POS tagging, chunking.
- Question answering extractivo sobre contexto (SQuAD-style) en turco.
- Similitud semantica y sentence embeddings tras pooling y fine-tuning.
- No soporta tool calling ni function calling (no es un modelo instruido ni generativo).
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- Capacidades multilingues limitadas: aunque el vocabulario es multilingue, el entrenamiento es exclusivamente en turco.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de tickets de soporte en turco: fine-tuning sobre el encoder para asignar categoria y prioridad; su ventana de 512 tokens cubre la mayoria de descripciones de incidencia y el coste de inferencia es bajo.
- Extraccion de entidades en textos turcos (nombres de persona, organizacion, lugar): fine-tuning con un cabezal token-classification; util para anonimizacion y enriquecimiento de datos en pipelines de documentos.
- Busqueda semantica en turco: generar embeddings de frases mediante pooling sobre las representaciones del encoder y usar similitud coseno en un indice vectorial para recuperacion de documentos.
- Moderacion de contenido en foros y redes turcas: clasificador binario o multiclase de toxicidad entrenado sobre el encoder, con throughput alto en CPU o GPU consumer.
- Question answering extractivo en bases de conocimiento turcas: dado un contexto y una pregunta, localizar el span de respuesta; adecuado para asistentes de documentacion interna.
- Deduplicacion y clustering de textos turcos: calcular embeddings y agrupar documentos similares en corpus de gran tamano, aprovechando el bajo coste por inferencia del modelo.
- Base para destilacion o modelos mas pequenos: al ser un encoder de ~107 M de parametros, sirve como teacher en destilacion hacia modelos turcos mas ligeros para despliegue en dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,43 GB de pesos; con overhead de activaciones para batch pequeno, alrededor de 1-2 GB.
- VRAM estimada en fp16/bf16: ~0,21 GB de pesos; inferencia viable en GPUs con 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o T4/L4 para produccion; A100/H100 no son necesarias salvo para fine-tuning con batches grandes.
- Cabe en GPU consumer: si, incluidas GTX 1650 o superiores con 4 GB.
- Opciones de despliegue: PyTorch/Transformers, TensorFlow, ONNX Runtime, TorchScript, vLLM (soporte limitado para encoders), TGI (no orientado a encoders), llama.cpp/Ollama (no aplica, no hay GGUF publicado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera del orden de milisegundos por secuencia de 128-512 tokens en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| veripazari/convbert-base-turkish-mc4-uncased | ~107 M | 512 | Turco | MIT | Re-subida de dbmdz/convbert-base-turkish-mc4-uncased |
| dbmdz/bert-base-turkish-cased | ~110 M | 512 | Turco | MIT | BERT base original de BERTurk, cased |
| dbmdz/electra-base-turkish-mc4-cased-discriminator | ~110 M | 512 | Turco | MIT | ELECTRA base, mismo corpus mC4 |
| dbmdz/distilbert-base-turkish-cased | ~66 M | 512 | Turco | MIT | Version destilada, menor coste |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para cuantificar diferencias de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Modelo solo para turco: el rendimiento en otros idiomas, aunque el vocabulario sea multilingue, no esta garantizado.
- No es generativo: no debe usarse para chatbots, resumen abstractivo ni generacion de codigo.
- Ventana de 512 tokens: textos mas largos requieren truncado o chunking, con perdida de contexto.
- Tokenizador multilingue de 32k: puede fragmentar agresivamente palabras turcas, incrementando el numero de tokens y el coste.
- Riesgo de sesgos presente en mC4 (corpus web): puede reflejar estereotipos y sesgos de genero, etnia o religion presentes en el corpus.
- Riesgo de alucinacion bajo en tareas extractivas, pero los clasificadores fine-tuned pueden sobreconfiar en entradas fuera de distribucion.
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribucion al autor original (Stefan Schweter / dbmdz) y revisar la procedencia de la re-subida.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria en esta copia; se recomienda usar el repositorio original de dbmdz para produccion.
- No se documentan pesos cuantizados oficiales (GGUF, ONNX); cualquier cuantizacion debe generarse y validarse por el usuario.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/veripazari/convbert-base-turkish-mc4-uncased
- Modelo original: https://huggingface.co/dbmdz/convbert-base-turkish-mc4-uncased
- Repositorio BERTurk: https://github.com/stefan-it/turkish-bert
- Corpus mC4 (AI2): https://github.com/allenai/allennlp/discussions/5265
- DOI del proyecto BERTurk: https://doi.org/10.5281/zenodo.3770924
- Plataforma de la re-subida: https://veripazari.com.tr
