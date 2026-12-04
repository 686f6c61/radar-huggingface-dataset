# Yaditi/indic-climate-stance-xlmr

## Resumen

El modelo `Yaditi/indic-climate-stance-xlmr` es un clasificador de postura (stance detection) construido mediante fine-tuning de `xlm-roberta-base` sobre la tarea de determinar la posición de un texto respecto a la afirmación "el cambio climático y el calentamiento global son una preocupación seria". Clasifica cada fragmento en tres categorías: `Favour` (a favor), `Against` (en contra) o `None` (sin postura clara). Lo desarrolla el usuario Yaditi en el contexto del proyecto academico CSET346 Milestone 3.

El modelo aborda un problema concreto de NLP aplicado al ambito climatico en lenguas de la India: la mayoria de los sistemas de analisis de opinion estan entrenados para ingles o lenguas europeas, y carecen de cobertura para hindi y bengali. Esta ficha cubre un checkpoint multilingue que cubre las tres lenguas (hi, bn, en) con un unico cabezal de clasificacion.

Tecnicamente es un transformer encoder de tipo XLM-RoBERTa con 278 millones de parametros, ventana de contexto de 512 tokens y licencia MIT. Su relevancia practica es limitada por el momento: cero descargas y cero likes en el momento de redactar esta ficha, y un rendimiento que cae drasticamente en evaluacion zero-shot sobre un corpus externo, lo que sugiere un ajuste muy ligado a la distribucion de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezal de clasificacion de secuencia |
| Parametros totales | 278.045.955 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (limite estandar de XLM-RoBERTa base) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp32/fp16; no hay GGUF ni ONNX) |
| Idiomas soportados | hindi (hi), bengali (bn), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto, 3 clases: 0=Favour, 1=Against, 2=None |
| Tamano del repo | 1,1 GB |
| Modelo base | FacebookAI/xlm-roberta-base |

## Arquitectura y entrenamiento

La arquitectura es la de XLM-RoBERTa base: un transformer encoder de 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion y vocabulario SentencePiece de 250.002 tokens, preentrenado de forma multilingue sobre corpus en 100 idiomas. Sobre esa base se anade una capa lineal de clasificacion (`XLMRobertaForSequenceClassification`) que proyecta la representacion del token `[CLS]` a tres logits correspondientes a las etiquetas Favour, Against y None.

No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en clasificadores). La model card indica que el entrenamiento se realizo sobre texto de medios de comunicacion y redes sociales en hindi, bengali e ingles, y reporta un conjunto de test retenido de 3.369 ejemplos. Tambien se menciona una evaluacion zero-shot sobre el corpus externo ClimaBench (n=900), lo que permite inferir que el entrenamiento no incluyo ese corpus. No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.), lo cual es esperable en un clasificador encoder-only.

## Capacidades

- Clasificacion de postura en tres clases (`Favour`, `Against`, `None`) respecto a una afirmacion fija sobre cambio climatico.
- Procesamiento multilingue de texto en hindi, bengali e ingles con un unico modelo.
- Analisis de texto de medios de comunicacion y redes sociales (dominio declarado en la model card).
- Salida de logits por clase via `pipeline("text-classification")`, compatible con `transformers`.
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- No genera texto libre: solo emite etiquetas y puntuaciones de confianza.

## Casos de uso

- Monitorizacion de opinion publica sobre cambio climatico en medios indios: el modelo permite clasificar grandes volumenes de articulos en hindi y bengali para medir la proporcion de posturas a favor y en contra, algo para lo que la mayoria de clasificadores disponibles solo cubren ingles.
- Analisis de sentimiento en redes sociales durante cumbres climaticas (COP, etc.): procesar tuits y comentarios en las tres lenguas para cuantificar la reaccion del publico ante anuncios politicos.
- Investigacion academica en comunicacion climatica: etiquetar corpus multilingues para estudios comparados entre India y paises angloparlantes, aprovechando que el modelo comparte espacio de representacion entre idiomas.
- Filtrado de contenido en plataformas: detectar discurso negacionista del cambio climatico en comunidades de habla hindi y bengali para moderacion o estudio.
- Enriquecimiento de datasets para entrenamiento posterior: usar el clasificador como etiquetador debil (weak labeling) para generar datos de postura climatica a mayor escala.
- Analisis de cartera de noticias para ESG: clasificar cobertura mediatica de empresas o sectores en funcion de su postura frente al cambio climatico en medios del sur de Asia.
- Seguimiento de campanas de ONG y organismos publicos: medir el impacto de campanas de concienciacion climatico comparando la distribucion de posturas antes y despues.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de la model card:

| Conjunto | Tamano | Accuracy | Macro F1 | Weighted F1 |
|---|---|---|---|---|
| Test retenido primario | 3.369 | 89,94 % | 0,9017 | 0,9007 |
| Validacion | no disponible | no disponible | 0,9013 | no disponible |
| ClimaBench zero-shot (Exp C) | 900 | no disponible | 0,4647 | no disponible |
| ClimaBench (variante, sin detallar) | 900 | no disponible | 0,5846 | no disponible |

No se han publicado comparaciones con otros modelos en la informacion disponible. La caida de Macro F1 de ~0,90 en test interno a ~0,46-0,58 en zero-shot sobre ClimaBench es la senal mas relevante del rendimiento real fuera de distribucion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,1 GB de pesos mas activaciones; en la practica cabe con comodidad en 2-4 GB.
- VRAM estimada en fp16: ~560 MB de pesos, ejecutable en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB (GTX 1650, RTX 3050, RTX 4060, T4). Para lotes grandes, A10G, L4 o A100 si se procesan millones de documentos.
- Cabe en GPU consumer: si, en practicamente todas las GPUs dedicadas de los ultimos 8 anos; tambien en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` (PyTorch), `pipeline("text-classification")`, ONNX Runtime tras exportacion manual, TorchScript. No hay pesos GGUF publicados, por lo que llama.cpp/Ollama requeririan conversion propia. vLLM y TGI no estan pensados para clasificadores encoder-only de este tamano.
- Throughput estimado: no disponible en la informacion proporcionada; por tamano, en una T4 deberia procesar cientos de fragmentos por segundo con batching, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento en la tarea |
|---|---|---|---|---|---|
| Yaditi/indic-climate-stance-xlmr | 278 M | 512 | hi, bn, en | MIT | Macro F1 0,9017 en test interno; 0,46-0,58 zero-shot |
| FacebookAI/xlm-roberta-base (sin fine-tuning) | 278 M | 512 | 100 idiomas | MIT | No aplica directamente (no clasifica postura) |
| CardiffNLP/twitter-xlm-roberta-base-sentiment | ~278 M | 512 | multilingue | no disponible | Clasifica sentimiento, no postura climatica |
| Modelos de stance detection en ingles (p. ej. fine-tunes de BERT/RoBERTa) | 110-355 M | 512 | en | variable | No cubren hindi ni bengali |

No hay en la informacion disponible benchmarks comparables directamente con otros clasificadores de postura climatica multilingues. La comparativa se limita a alternativas genericas de la misma familia o tarea.

## Limitaciones y advertencias

- El rendimiento cae drasticamente fuera de distribucion: Macro F1 de 0,46 en ClimaBench zero-shot frente a 0,90 en test interno, lo que indica sobreajuste al dominio y estilo del dataset de entrenamiento.
- Modelo con cero descargas y cero likes en el momento de la ficha: no hay validacion independiente por parte de la comunidad.
- La model card no documenta composicion del dataset, balance de clases ni proceso de anotacion, lo que dificulta evaluar sesgos.
- Posibles sesgos derivados de la fuente de datos (medios y redes sociales en India): sobrerrepresentacion de ciertos medios, temas y registros.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de falsos positivos y negativos en la clasificacion, especialmente en textos ironicos, ambiguos o que mencionan el cambio climatico sin tomar postura.
- La tarea esta limitada a una unica afirmacion fija ("el cambio climatico es una preocupacion seria"); no es un clasificador de postura generico sobre cualquier tema.
- Contexto maximo de 512 tokens: documentos largos deben truncarse o dividirse, perdiendo informacion.
- Cobertura linguistica limitada a hi, bn y en; el resto de lenguas de la India (tamil, telugu, marathi, etc.) no estan soportadas explicitamente, aunque XLM-R tenga cierta transferencia.
- Licencia MIT permite uso comercial, pero la falta de documentacion sobre el dataset subyacente impide verificar que los datos de entrenamiento no tengan restricciones adicionales.
- No hay pesos cuantizados publicados; el despliegue en CPU o en entornos con llama.cpp requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yaditi/indic-climate-stance-xlmr
- Repositorio del proyecto (CSET346 Milestone 3): https://github.com/vanditagoel/NLP_Proj
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
