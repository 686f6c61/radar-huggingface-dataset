# nhminh107/Qwen3-8B-ViBioMIR

## Resumen

Qwen3-8B-ViBioMIR es un ajuste fino (fine-tuning) del modelo Qwen3-8B de Alibaba, publicado por el usuario nhminh107 en Hugging Face. Se trata de un modelo de generacion de texto orientado al dominio biomedico en vietnamita, entrenado sobre el corpus ViBioMIR Biomedical Corpus para una tarea concreta: completar oraciones ausentes en pasajes cortos, bien escribiendo la frase que falta, bien eligiendo la oracion original entre tres opciones.

El modelo parte de la arquitectura Qwen3-8B (transformer denso de 8.190.735.360 parametros) y se ha obtenido fusionando un adaptador LoRA (ViBioMIR v1) sobre el modelo base. El repositorio distribuye los pesos completos en FP16, en cinco ficheros SafeTensors que ocupan aproximadamente 16,4 GB.

Su relevancia es limitada y muy especifica: no es un modelo generalista ni un asistente medico, sino un checkpoint experimental para investigacion no comercial que demuestra que el ajuste fino en una tarea de reconstruccion de texto biomedico mejora la clasificacion de relaciones NLI medicas en vietnamita (MedNLI), con un incremento de precision del 56,89% al 71,10% en el conjunto de test. No tiene descargas ni likes en el momento de la consulta y su licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repositorio solo distribuye FP16) |
| Idiomas soportados | Vietnamita (vi); el modelo base Qwen3-8B soporta multilingue, pero el ajuste se ha realizado en vietnamita |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (FP16, 5 ficheros, ~16,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B: un transformer denso de aproximadamente 8,19 mil millones de parametros. Sobre este modelo base se aplico un adaptador LoRA (ViBioMIR v1) que posteriormente se fusiono en los pesos del modelo original, por lo que el repositorio contiene el checkpoint completo en FP16 y no requiere cargar el adaptador por separado (hacerlo aplicaria la actualizacion dos veces).

El entrenamiento se construyo a partir del ViBioMIR Biomedical Corpus, un corpus biomedico multilingue sin etiquetas de idioma por pasaje. El pipeline escaneo 4.444.739 pasajes en 25 shards y selecciono 4.096 ejemplos mediante filtros de diacriticos y palabras comunes del vietnamita; todos los ejemplos pasaron el filtro sin necesidad de traduccion automatica. Se limito a un pasaje de tres oraciones por documento, se eliminaron duplicados y se descartaron pasajes con ocho palabras consecutivas compartidas con premisas o hipotesis del conjunto de test. La tarea de entrenamiento fue mixta: en la mitad de los ejemplos el modelo debia escribir la oracion ausente y en la otra mitad elegir la oracion original entre tres opciones (formato A/B/C).

No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en vietnamita, con enfasis en dominio biomedico y medico.
- Reconstruccion de oraciones ausentes en pasajes cortos (tarea principal de entrenamiento).
- Clasificacion de relaciones NLI medicas en formato de opcion multiple A/B/C (entailment, contradiction, neutral).
- Razonamiento de tipo conversacional: el modelo base Qwen3-8B soporta modo de razonamiento con etiquetas think, aunque la evaluacion publicada se realizo con thinking desactivado.
- Soporte de plantilla de chat (apply_chat_template) con generacion de prompt de asistente.
- Capacidades heredadas de Qwen3-8B (codigo, matematicas, tool calling, agentes) no estan verificadas tras el ajuste y no se documentan en la informacion disponible.
- Capacidades multilingues: el modelo base es multilingue, pero el ajuste se ha realizado exclusivamente en vietnamita y no hay evaluacion en otros idiomas.

## Casos de uso

- Reconstruccion de texto biomedico incompleto: el modelo puede completar oraciones ausentes en resumenes de estudios, fichas clinicas o pasajes de literatura biomedica en vietnamita, tarea para la que fue entrenado explicitamente.
- Clasificacion NLI de notas clinicas: dado un bano clinico y una afirmacion, el modelo puede clasificar si la afirmacion se infiere, contradice o no esta respaldada por la nota, con un 71,10% de precision en el conjunto de test de MedNLI vietnamita.
- Anotacion asistida de corpus biomedicos: util para prellenar huecos en pasajes extraidos de corpus multilingues antes de una revision humana, reduciendo el trabajo manual de curacion de datos.
- Investigacion en procesamiento de lenguaje biomedico en vietnamita: punto de partida para experimentos de fine-tuning adicional, evaluacion de tecnicas de reconstruccion de texto o comparacion de adaptadores LoRA en dominio medico.
- Generacion de datos sinteticos de entrenamiento: el modelo puede proponer completaciones plausibles de pasajes biomedicos que luego se filtran y validan para ampliar datasets de dominio.
- Evaluacion de robustez de modelos medicos: al comparar el checkpoint fusionado con Qwen3-8B base se puede medir el efecto del ajuste en tareas de clasificacion clinica y detectar sesgos introducidos por el corpus de entrenamiento.
- Prototipado de asistentes de lectura de literatura biomedica: integrado en un pipeline que recupera pasajes y pide al modelo completar o clasificar afirmaciones, siempre con supervision humana dado el riesgo de alucinacion.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden al conjunto de test de Vietnamese MedNLI (1.422 ejemplos), evaluados con prompt en vietnamita, thinking desactivado y seleccion del primer token de respuesta entre A, B y C por logit maximo. Las puntuaciones corresponden al adaptador LoRA antes de la fusion; el checkpoint fusionado no se ha reevaluado con el benchmark completo.

| Modelo | Accuracy | Macro F1 | Aciertos sobre 1.422 |
|---|---:|---:|---:|
| Qwen3-8B (base) | 56,89% | 53,05% | 809 |
| Qwen3-8B con ViBioMIR LoRA v1 | 71,10% | 71,05% | 1.011 |

Desglose de aciertos por etiqueta (474 ejemplos por clase):

| Etiqueta | Antes | Despues | Cambio |
|---|---:|---:|---:|
| Entailment | 388 | 416 | +28 |
| Contradiction | 84 | 289 | +205 |
| Neutral | 337 | 306 | -31 |

En total, el modelo corrigio 246 errores previos y fallo en 44 respuestas que antes acertaba. La mejora se concentra en la deteccion de contradicciones, mientras que empeora la identificacion de casos sin informacion suficiente (neutral). El autor advierte que la mitad de los ejemplos de entrenamiento usaban el mismo formato A/B/C que el benchmark, por lo que parte de la ganancia podria deberse a familiaridad con el formato.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 16,38 GB (15,26 GiB) solo para los pesos, mas memoria para la cache KV y computaciones intermedias; prompts largos y batches grandes incrementan el consumo.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o cualquier GPU con al menos 24 GB de VRAM para FP16 con batches pequenos.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16 con margen ajustado; en GPUs de 16 GB requeriria cuantizacion, no distribuida en el repositorio.
- Opciones de despliegue: Transformers (probado con transformers==4.57.3 y accelerate==1.11.0), text-generation-inference (tag text-generation-inference en el Hub), endpoints compatibles; no se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MedNLI vi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-ViBioMIR | 8,19B | No disponible | 71,10% accuracy / 71,05% F1 | No disponible | Hugging Face (0 descargas) |
| Qwen3-8B (base) | 8,19B | No disponible | 56,89% accuracy / 53,05% F1 | No disponible | Hugging Face (oficial) |
| ViBioMIR v1 LoRA | Adaptador sobre Qwen3-8B | No disponible | No disponible (medido antes de fusion) | No disponible | Hugging Face |

No se dispone de datos de otros modelos biomedicos en vietnamita comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican terminos de uso comercial; el autor indica que es para investigacion no comercial, pero la licencia formal no aparece en los metadatos.
- Riesgo de alucinacion: el propio autor advierte que una completacion plausible puede introducir detalles que el pasaje nunca menciono; el modelo no debe usarse sin revision humana en contextos clinicos.
- Degradacion en la clase neutral: el ajuste reduce los aciertos en casos donde la nota no aporta informacion suficiente (-31 aciertos), lo que puede provocar clasificaciones erroneas de contradiccion cuando no la hay.
- Sesgo de formato: la mitad de los ejemplos de entrenamiento usaban el formato A/B/C del benchmark, por lo que parte de la mejora puede reflejar familiaridad con el formato y no capacidad medica general.
- Evaluacion limitada: los resultados provienen del adaptador antes de la fusion; el checkpoint fusionado solo ha pasado una comprobacion de carga e inferencia, no el benchmark completo. La precision en FP16 puede variar cuando dos logits estan proximos.
- Cobertura linguistica restringida: el ajuste se ha realizado solo en vietnamita; el rendimiento en otros idiomas no esta evaluado.
- Tarea especifica: el modelo esta entrenado para reconstruccion de oraciones y clasificacion NLI, no para responder preguntas medicas abiertas ni detectar errores en la propia nota clinica.
- Filtros de datos incompletos: el pipeline de curacion puede dejar pasar detalles identificativos, parafrasis u otras senales no detectadas por los filtros de diacriticos y palabras comunes.
- Sin datos de contexto maximo: no se documenta la longitud de contexto efectiva tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhminh107/Qwen3-8B-ViBioMIR
- Adaptador LoRA ViBioMIR v1: https://huggingface.co/nhminh107/Qwen3-8B-ViBioMIR-LoRA/tree/0d76af5993308abf8e2daed68b1c14225ba9cced
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset ViBioMIR Biomedical Corpus: https://huggingface.co/datasets/nhminh107/vibiomir-biomedical-corpus
- Snapshot del corpus usado: https://huggingface.co/datasets/nhminh107/vibiomir-biomedical-corpus/tree/e2aef5c121af5d21738a37a56d03e9ecbdd47609
- Dataset Vietnamese MedNLI: https://huggingface.co/datasets/VietAI/vi_mednli/tree/5d231d9c75c0568e4393b4c099860d3469a578be
- Matrices de confusion de la comparativa: ./comparison.json (referenciado en la model card del repositorio)
