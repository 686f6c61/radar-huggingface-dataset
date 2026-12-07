# oluwagbotty/whisper-small-ug-en-ft-10ep-s3

## Resumen

whisper-small-ug-en-ft-10ep-s3 es un modelo de reconocimiento automatico del habla (ASR) derivado de Whisper small de OpenAI, afinado por el usuario oluwagbotty sobre el checkpoint cdli/whisper-small_finetuned_ugandan_english_nonstandard_speech_v1.0. Su proposito concreto es transcribir ingles hablado por personas que tartamudean, en el contexto de un proyecto de investigacion del Rwanda Innovation Sprint impulsado por CDLI (Centre for Digital Language Inclusion, UCL). El modelo parte de la arquitectura encoder-decoder transformer de Whisper con 241,7 millones de parametros y una ventana de audio de 30 segundos por inferencia.

El problema que aborda es la baja robustez de los sistemas ASR convencionales ante habla no estandar: repeticiones, bloqueos y prolongaciones tipicas de la disfemia degradan la transcripcion y, en el caso de Whisper, pueden provocar bucles de decodificacion. El afinamiento se realiza exclusivamente sobre el split de entrenamiento del dataset CDLI Rwandan English non-standard speech v1.0, con hablantes mayoritariamente jovenes adultos que tartamudean, grabados en interiores con bajo ruido mediante una aplicacion de tableta.

Es relevante ahora porque los modelos ASR de proposito general siguen sin cubrir bien el habla atipica, y este checkpoint publica una evaluacion honesta y acotada (WER agrupado de 25,3 % en test) que sirve como referencia para quien investigue ASR de bajo coste para personas con disfemia. No obstante, su alcance es experimental: nueve hablantes de test, condiciones controladas y una licencia sin confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventana de audio de 30 segundos por inferencia (estandar Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; admite las conversiones habituales de Whisper, no verificadas) |
| Idiomas soportados | ingles (en) |
| Licencia | other (sin licencia confirmada; hereda los terminos del modelo de partida, pendientes de aclarar con CDLI) |
| Formato de pesos | safetensors (carpeta best/) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Whisper small: un encoder que procesa espectrogramas log-Mel de 30 segundos y un decoder autorregresivo que genera tokens de texto, con atencion cruzada entre ambos. No se introducen cambios estructurales; el trabajo consiste en un ajuste fino supervisado sobre un corpus especifico de habla no estandar.

El entrenamiento usa unicamente el split de train del dataset cdli/rwandan_english_nonstandard_speech_v1.0 (acceso restringido), con el split dev para seleccionar checkpoint y el split test puntuado una sola vez tras el entrenamiento; ningun hablante aparece en mas de un split y el split extra no se utiliza. Se ejecutaron hasta 10 epocas con parada temprana sobre WER de dev (paciencia de 3 evaluaciones), semilla 3, learning rate 1e-5 y batch de 16. Las grabaciones se hicieron en Ruanda en 2026, en interiores con bajo ruido, mediante una app de tableta, a partir de estimulos de imagen (descripcion libre) y de texto (lectura de frases). El codigo de entrenamiento esta en scripts/molab/run_experiments.py y experiments/finetune.yaml del repositorio del proyecto. No se documenta uso de RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en ingles, con enfasis en habla con tartamudeo (repeticiones, bloqueos y prolongaciones).
- Manejo de habla leida y de descripcion libre a partir de imagenes en condiciones de interior y bajo ruido.
- Decodificacion greedy por grabacion, con normalizacion de texto basica de Whisper para el calculo de metricas.
- Salida de transcripcion verbatim potencial: los objetivos de entrenamiento escriben las repeticiones del tartamudeo, aunque el modelo puede reproducirlas o no.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio adicional ni modo de razonamiento.
- Capacidad multilingue limitada al ingles; no hay evidencia de manejo de cambio de codigo.

## Casos de uso

- Investigacion en ASR para habla atipica: sirve como checkpoint de referencia y linea base reproducible (semilla, hiperparametros y splits documentados) para comparar tecnicas de adaptacion a disfemia.
- Transcripcion asistida de entrevistas o sesiones con personas que tartamudean en entornos silenciosos: el modelo esta afinado sobre grabaciones de interior con bajo ruido, similar al escenario de captura original.
- Prototipos de accesibilidad en aplicaciones de tableta: el modelo cabe en el flujo de una app movil o de escritorio con backend ligero, dado su tamano de 241,7 M de parametros.
- Evaluacion de tecnicas de mitigacion de bucles de Whisper: la model card reporta el numero de grabaciones con salida repetitiva (1 en test, 0 en dev), lo que permite medir este fallo concreto.
- Generacion de subtitulos de material leido en voz alta por hablantes con disfemia: el modelo rinde mejor en habla leida, segun la propia model card, por lo que encaja en lectura de frases o textos preparados.
- Docencia y divulgacion sobre sesgos en ASR: permite ilustrar como un corpus pequeno y homogeneo (jovenes adultos, mayoritariamente hombres) limita la generalizacion a otros perfiles.

## Benchmarks y rendimiento

Resultados reportados por el autor con decodificacion greedy, una grabacion a la vez y normalizador de texto basico de Whisper. El WER agrupado cuenta todas las palabras; el WER y CER por enunciado son medias por grabacion, cada una limitada al 100 %.

| Split | WER agrupado (%) | CER (%) | WER por enunciado (%) | CER por enunciado (%) | Bucles |
|---|---|---|---|---|---|
| test (9 hablantes) | 25,3 | 16,7 | 26,1 | 17,5 | 1 |
| dev (6 hablantes) | 32,2 | 22,7 | 30,3 | 21,2 | 0 |

El autor advierte que, con solo 9 hablantes de test, no pueden confirmarse diferencias inferiores a unos 3 puntos de WER entre dos modelos. No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 241,7 M de parametros, la inferencia en fp32 ronda 1 GB de pesos y en fp16 aproximadamente 0,5 GB, mas el overhead del runtime y del procesado de audio.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia comoda, y una RTX 4090 o A100 no aportan ventaja practica por el tamano del modelo.
- Cabe en GPU consumer: si, incluidas GPUs de gama baja y, previsiblemente, ejecucion en CPU con latencia aceptable para audio corto.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags de Hugging Face; conversiones a otros runtimes (llama.cpp, Ollama, TGI, vLLM) no estan verificadas en la informacion disponible.
- Latencia y throughput: no disponibles. El repo ocupa 22,2 GB, lo que sugiere la presencia de artefactos de entrenamiento ademas de los pesos; conviene descargar solo la carpeta best/.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-ug-en-ft-10ep-s3 | 241,7 M | 30 s | ASR ingles con tartamudeo | other (sin confirmar) | Hugging Face, 67 descargas |
| cdli/whisper-small_finetuned_ugandan_english_nonstandard_speech_v1.0 | tamano de Whisper small (no confirmado en detalle) | 30 s | ASR ingles no estandar (modelo de partida) | no disponible | Hugging Face |
| Whisper small original (OpenAI) | 244 M | 30 s | ASR multilingue general | MIT (segun la publicacion original de Whisper) | Amplia |

La comparacion de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada; el autor solo advierte que diferencias menores de 3 puntos de WER no son concluyentes con 9 hablantes de test.

## Limitaciones y advertencias

- Pocos hablantes y condiciones estrechas: 9 hablantes de test, mayoritariamente jovenes adultos y hombres, grabaciones de interior con bajo ruido y habla leida o descrita a partir de imagenes, no conversacional. El rendimiento en ninos, otras discapacidades, entornos ruidosos, audio telefonico o cambio de codigo es desconocido.
- Objetivos verbatim: las repeticiones del tartamudeo se escriben en las transcripciones, y el modelo puede reproducirlas o no; los bloqueos y prolongaciones no son visibles en el texto.
- Sesgo hacia habla leida: las frases leidas tambien aparecen en las transcripciones de entrenamiento, por lo que los resultados con estimulos de imagen son mejor guia para habla abierta.
- Riesgo de bucles de decodificacion, fallo tipico de Whisper; se observo 1 caso en test.
- Riesgo de alucinacion y de cambio de significado: una transcripcion erronea puede alterar lo que la persona dijo; debe mostrarse el texto al hablante antes de actuar sobre el.
- Restricciones de uso: no usar para diagnosticar o evaluar condiciones del habla, identificar hablantes ni en decisiones clinicas, legales o policiales. Los terminos de CDLI prohiben reidentificar hablantes y crear voces que imiten a una persona.
- Licencia sin confirmar: el modelo de partida no declara licencia y CDLI no la ha confirmado; debe consultarse antes de cualquier reutilizacion, incluido uso comercial.
- El dataset no se incluye en el repositorio y su acceso esta restringido; no puede compartirse desde el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oluwagbotty/whisper-small-ug-en-ft-10ep-s3
- Modelo de partida: https://huggingface.co/cdli/whisper-small_finetuned_ugandan_english_nonstandard_speech_v1.0
- Dataset: https://huggingface.co/datasets/cdli/rwandan_english_nonstandard_speech_v1.0
- Paper de Whisper (referencia de la arquitectura base): https://arxiv.org/abs/2212.04356
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
