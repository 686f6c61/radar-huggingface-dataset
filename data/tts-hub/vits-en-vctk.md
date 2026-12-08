# tts-hub/vits-en-vctk

## Resumen

VITS entrenado sobre el corpus VCTK es un modelo de sintesis de voz (text-to-speech) multihablante en ingles, publicado por el usuario `tts-hub` en Hugging Face. Se trata del checkpoint `tts_models/en/vctk/vits` del proyecto coqui-tts (mantenido por IDIAP), originalmente distribuido como release del repositorio archivado coqui-ai/TTS. El modelo no es nuevo en cuanto a pesos: lo que cambia en esta publicacion es la correccion del mapeo de nombres de hablante, que en la release original estaba desalineado respecto a las voces reales.

La arquitectura es VITS (Conditional Variational Autoencoder with Adversarial Learning for End-to-End Text-to-Speech), un modelo end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en HiFi-GAN y un discriminador adversarial, con embeddings de hablante para el modo multihablante. Genera audio a 22,05 kHz a partir de fonemas obtenidos con espeak-ng. Cubre 109 hablantes: 108 del corpus VCTK mas un hablante adicional masculino (`ED`) cuyo origen de datos de entrenamiento se desconoce.

Su relevancia practica es la de un modelo de referencia ligero y libre (Apache 2.0) para sintesis multihablante en ingles, util para prototipado rapido, generacion de voces sinteticas en pipelines de datos y evaluacion de sistemas TTS sin depender de APIs comerciales. El repo ocupa 0,2 GB, lo que lo hace desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (VAE condicional con aprendizaje adversarial, end-to-end) con embeddings de hablante |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la entrada es texto/fonemas, no secuencia de contexto) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido sin cuantizar; libreria coqui) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 (corpus VCTK bajo CC BY 4.0) |
| Formato de pesos | checkpoint de coqui-tts (no safetensors ni GGUF) |
| Frecuencia de muestreo de salida | 22,05 kHz |
| Entrada | fonemas generados con espeak-ng (`en`), requiere espeak-ng instalado |
| Numero de hablantes | 109 (108 de VCTK + `ED`) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

VITS es un modelo generativo end-to-end que integra en una sola red el encoder de texto, el modelado de duracion y pitch, el decoder de audio y el discriminador adversarial. La variante multihablante incorpora embeddings de hablante que condicionan la generacion, permitiendo seleccionar la voz mediante un identificador (`p225`, `p330`, etc.). La salida se sintetiza a 22,05 kHz. El texto de entrada se convierte a fonemas con espeak-ng antes de pasar por el modelo.

El entrenamiento se realizo sobre el corpus VCTK (version 0.92), un corpus multihablante de ingles con acentos variados grabado por 109 hablantes. El modelo excluye el hablante `p315` por falta de transcripciones y anade un hablante masculino `ED` cuyo origen de datos no se documenta. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables de forma habitual en TTS). La innovacion destacable de esta publicacion concreta es la correccion del mapeo de nombres de hablante: en la release original los nombres de `speaker_ids.json` no coincidian con las voces, y aqui se reasignaron comparando embeddings de hablante H/ASP de audio sintetizado frente a grabaciones reales de VCTK, con similitud coseno de 0,82 a 0,95 para el hablante correcto y al menos 0,24 de margen sobre el siguiente.

## Capacidades

- Sintesis de voz multihablante en ingles con 109 voces seleccionables por identificador.
- Generacion de audio a 22,05 kHz a partir de texto plano.
- Control de voz mediante el parametro `speaker` (o `--speaker_idx` en CLI).
- Conversion de texto a fonemas con espeak-ng para la entrada.
- Uso programatico via API de Python de coqui-tts (`TTS.api`) y via linea de comandos (`tts`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Prototipado de asistentes de voz en ingles: el modelo permite generar respuestas habladas con distintas voces para evaluar la experiencia de usuario sin coste de API, gracias a sus 109 hablantes y su licencia Apache 2.0.
- Generacion de datos sinteticos de audio para entrenar o aumentar modelos ASR: se pueden producir utterances con acentos y voces variadas del corpus VCTK para ampliar datasets de reconocimiento de voz.
- Doblaje y locucion automatizada de contenido en ingles: sintesis de narraciones o guiones con una voz concreta seleccionada por identificador, util para videos, podcasts o audiolibros de prueba.
- Pruebas de regresion en pipelines TTS: al ser un checkpoint fijo y ligero (0,2 GB), sirve como linea base reproducible para comparar mejoras de otros sistemas de sintesis.
- Accesibilidad: lectura en voz alta de texto para aplicaciones de apoyo a personas con discapacidad visual, desplegable en hardware modesto.
- Investigacion en sintesis de voz: evaluacion de la arquitectura VITS y de tecnicas de mapeo de hablantes (el caso de la correccion de nombres con embeddings H/ASP es un ejemplo reproducible).
- Generacion de voces para videojuegos o prototipos interactivos: seleccion de voces por personaje mediante el parametro de hablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repo (0,2 GB) y la arquitectura VITS, es esperable que quepa en GPUs de gama baja, pero no se confirma con datos.
- GPU recomendadas: no disponible; el modelo es lo bastante pequeno para ejecutarse en CPU, aunque no se aportan cifras de latencia.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint, aunque no se especifica modelo concreto.
- Opciones de despliegue: coqui-tts (libreria Python `TTS.api` y CLI `tts`); requiere espeak-ng instalado en el sistema.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tts-hub/vits-en-vctk (este) | no disponible | texto/fonemas | ingles | Apache 2.0 | Hugging Face, coqui-tts |
| tts_models/en/vctk/vits (coqui-ai/TTS original) | no disponible | texto/fonemas | ingles | Apache 2.0 (repo archivado) | Release original, mapeo de hablantes incorrecto |
| Piper (voces VCTK) | no disponible | texto/fonemas | varios | MIT (segun proyecto) | Repositorio Piper |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. La diferencia principal frente a la release original de coqui-ai/TTS es la correccion del mapeo de nombres de hablante; los pesos son identicos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Requiere espeak-ng instalado para la conversion de texto a fonemas.
- El hablante `ED` no pertenece a VCTK y su origen de datos de entrenamiento es desconocido, lo que plantea dudas sobre su procedencia y posibles restricciones.
- El mapeo de nombres de hablante cambio respecto a la release original: quien usara el modelo antes debe consultar `speaker_mapping.json` para conservar una voz (por ejemplo, la voz que antes era `p225` ahora es `p330`).
- Riesgo de artefactos y pronunciacion incorrecta en textos fuera del dominio del corpus VCTK (acentos, nombres propios, siglas).
- Licencia Apache 2.0 para el modelo, pero el corpus VCTK esta bajo CC BY 4.0, lo que exige atribucion si se redistribuyen datos derivados.
- No es un modelo de lenguaje: no hace razonamiento, tool calling ni agentes; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- No se documentan sesgos especificos, pero al entrenarse sobre VCTK puede heredar sesgos de acento y genero del corpus.
- No se han publicado cifras de latencia, throughput ni calidad subjetiva (MOS) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tts-hub/vits-en-vctk
- Paper VITS: https://arxiv.org/abs/2106.06103
- Corpus VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- coqui-tts (IDIAP): https://github.com/idiap/coqui-ai-TTS
- coqui-ai/TTS (archivado): https://github.com/coqui-ai/TTS
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Embeddings de hablante H/ASP usados para el mapeo: https://huggingface.co/tts-hub/speaker_encoder_hasp
- Licencia CC BY 4.0 del corpus VCTK: https://creativecommons.org/licenses/by/4.0/
