# wq2012/ls_conformer_small_sphereface

## Resumen

`ls_conformer_small_sphereface` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Se trata de una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS), sin usar codigo ni datos propietarios. El modelo emplea un backbone Conformer de tamano "small" con pooling temporal atento (ATP) y se entrena con una funcion de perdida SphereFace para producir representaciones de 192 dimensiones destinadas a tareas de verificacion e identificacion de hablante mediante similitud coseno.

Con 2.029.892 parametros de inferencia, el checkpoint esta disenado como referencia reproducible y ligera para comparaciones controladas dentro del benchmark de FlaxSpeaker. No obstante, su ambito de entrenamiento es deliberadamente reducido: se entreno sobre 5.788 enunciados de LibriSpeech correspondientes a 232 hablantes durante 2.400 pasos (~26,54 epocas), por lo que sus errores absolutos (EER de 8,40 % con 1 enunciado y 4,10 % con 3 enunciados en el dominio propio) no son comparables a sistemas industriales entrenados con miles de hablantes como VoxCeleb2-dev.

Es relevante ahora porque ofrece un pipeline completo y abierto (frontend de audio, arquitectura y cabezas de scoring) bajo licencia Apache 2.0, util para experimentacion en JAX/Flax, validacion de pipelines de biometria de voz y estudios de reproducibilidad en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (backbone `conformer` tamano `small`) con pooling temporal atento (`atp`) y perdida SphereFace |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio con recortes variables de 90 a 180 frames durante entrenamiento) |
| Tipos de cuantizacion | No disponible (solo pesos en formato nativo; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (entrenado con LibriSpeech, corpus de ingles; no se documenta cobertura multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El backbone es un Conformer de tamano "small" orientado a extraccion de caracteristicas de audio, con un frontend que computa 80 dimensiones de Mel en escala logaritmica natural a 16 kHz, deteccion de voz (VAD) a nivel de frame y normalizacion CMVN. Sobre las representaciones del encoder se aplica un pooled temporal atento (`atp`, mecanismo adaptado del paper de identificacion de idioma arXiv:2202.12163). La salida es un vector de 192 dimensiones y el scoring de verificacion se realiza mediante similitud coseno. La funcion de perdida de entrenamiento es SphereFace, siguiendo la linea de GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989) y PFAS (arXiv:2203.05642). No se documenta el uso de RLHF ni DPO, por tratarse de una tarea de extraccion de embeddings.

El entrenamiento se realizo durante 2.400 pasos de gradiente con lotes de 64 enunciados (8 hablantes x 4 enunciados), lo que equivale a ~26,54 epocas sobre 5.788 enunciados de LibriSpeech (232 hablantes), con semilla 42 y margen de seguridad de 2 epocas. Se emplearon recortes de longitud variable U(90, 180) frames con mascara de validez exacta. La EER en dominio LibriSpeech paso de 25,03 % (1 enunciado) en el paso 400 a 8,40 % en el paso 2.400 (4,10 % con 3 enunciados). El autor advierte explicitamente que este es un checkpoint de convergencia sobre un corpus pequeno, no una reproduccion a gran escala de los resultados de los papers originales.

## Capacidades

- Generacion de embeddings de hablante de 192 dimensiones para verificacion e identificacion.
- Verificacion de hablante mediante similitud coseno entre embeddings.
- Pooling temporal atento para representaciones a nivel de enunciado.
- Extraccion de caracteristicas de audio con frontend integrado (Mel 80-dim, VAD por energia, CMVN).
- Evaluacion con metricas EER, minDCF y ROC-AUC documentadas para 1 y 3 enunciados.
- Scorer basado en coseno y cabezas de entrenamiento GE2E/Dr-Vector/PFAS.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento, vision o audio generativo: no disponible.

## Casos de uso

- Verificacion de identidad de hablante en entornos controlados: el modelo extrae un embedding de 192 dimensiones por enunciado y se compara por similitud coseno contra un perfil de referencia, adecuado para prototipos de autenticacion por voz con corpus pequenos.
- Segmentacion de reuniones o grabaciones por hablante: los embeddings permiten agrupar segmentos de audio mediante clustering, gracias a su tamano reducido de 2 M de parametros que facilita ejecutar el extractor sobre muchos segmentos.
- Complemento en pipelines de investigacion en JAX/Flax: sirve como checkpoint de referencia para comparar cambios en arquitectura Conformer, funciones de perdida (SphereFace frente a GE2E) o mecanismos de pooling.
- Validacion reproducible de libretas de evaluacion: el repositorio incluye `eval_results.json` con metricas y CIs bootstrap, lo que permite reproducir resultados y verificar pipelines de evaluacion de biometria de voz.
- Sistemas embebidos o de bajo consumo: al requerir pocos parametros y ofrecer version nativa en Flax Msgpack, es viable en CPU (el entrenamiento se realizo en una estacion de trabajo CPU), util para pruebas en dispositivos sin GPU.
- Deteccion de cambios de hablante en transcripciones diarizadas: los embeddings por ventana pueden usarse como senal auxiliar para diarizacion en flujos donde ya se dispone de ASR.
- Filtrado y depuracion de datasets de voz: el modelo permite detectar inconsistencias de hablante en corpus de entrenamiento de ASR o TTS pequenos.

## Benchmarks y rendimiento

El autor publica metricas de evaluacion en la model card (dominio LibriSpeech, checkpoint final, semilla 42):

| Metrica | 1 enunciado | 3 enunciados |
|---|---|---|
| EER LibriSpeech (checkpoint final) | 8,40 % | 4,10 % |
| EER LibriSpeech (paso 2000) | 8,93 % | 4,30 % |
| EER LibriSpeech (paso 400) | 25,03 % | 19,80 % |
| EER "Universal Pooled" final | 16,60 % | 12,13 % |

Ademas, la model card documenta una desviacion estandar entre semillas 0-2 de 0,08-0,41 % absoluto en EER pooled 1-utt, y una semianchura del intervalo de confianza bootstrap del 95 % (8.000 ensayos) de ~0,8 %. Tambien se menciona una evaluacion en un subconjunto de 10 hablantes de VoxCeleb1-O, aunque el valor concreto no esta disponible en la informacion proporcionada. Para contexto, el autor cita EER de ~0,9 % para ECAPA-TDNN en VoxCeleb1-O completo y ~2 % para sistemas sub-1M en EfficientTDNN, aclarando que no son comparables por diferencia de corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; con 2.029.892 parametros, los pesos en float32 ocupan aproximadamente 8 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; cualquier GPU con soporte JAX puede ejecutar el modelo, incluida una RTX 4090 o superiores.
- GPU de consumo: si cabe en GPUs de consumo y tambien en CPU, ya que el autor entreno el checkpoint en una estacion de trabajo CPU.
- Opciones de despliegue: libreria `flaxspeaker >= 0.9.0` (JAX/Flax); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de generacion de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_sphereface` | 2.029.892 | Embeddings de hablante 192-dim | EER 8,40 % (1-utt) / 4,10 % (3-utt) en LibriSpeech dominio propio | Apache 2.0 | Hugging Face + PyPI (`flaxspeaker`) |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible | Embeddings de hablante | ~0,9 % EER en VoxCeleb1-O completo | No disponible | Implementaciones multiples (SpeechBrain, etc.) |
| EfficientTDNN (Wang et al., 2022) | <1 M | Embeddings de hablante | ~2 % EER en VoxCeleb1-O | No disponible | No disponible |

Nota: la comparacion de EER no es homogenea, dado que este checkpoint se entrena con 232 hablantes de LibriSpeech y los sistemas citados se entrenan con VoxCeleb2-dev (5.994 hablantes, ~1,1M enunciados). La comparativa solo es valida como referencia de magnitud, no como ranking directo.

## Limitaciones y advertencias

- El modelo se entrena exclusivamente con 232 hablantes de LibriSpeech (5.788 enunciados), por lo que su generalizacion a poblaciones, acentos y condiciones acusticas fuera del corpus no esta validada.
- El autor advierte que la EER absoluta esta acotada por la diversidad de hablantes del entrenamiento, lejos de sistemas industriales entrenados con miles de hablantes.
- No se documentan sesgos especificos por genero, edad, acento o idioma, pero el corpus de origen (LibriSpeech) condiciona la distribucion demografica.
- No se documenta cobertura multilingue; el modelo se asocia a LibriSpeech (ingles).
- El frontend de audio (80-dim natural-log Mel a 16 kHz, VAD por energia, CMVN) no es un `AutoFeatureExtractor` de Hugging Face; requiere usar `flaxspeaker.AudioFrontend`, lo que anade dependencia de la libreria.
- Requiere `flaxspeaker >= 0.9.0`; el proyecto no es un producto oficial de Google (aviso explicito en la model card).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar que el uso final cumpla con las politicas aplicables a biometria y proteccion de datos.
- El repo de Hugging Face indica un tamano de 0,0 GB y 54 descargas, lo que sugiere un ecosistema pequeno y poca validacion comunitaria.
- No es un modelo de proposito general: no genera texto, no soporta chat, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_sphereface
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
