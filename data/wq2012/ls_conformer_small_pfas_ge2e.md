# wq2012/ls_conformer_small_pfas_ge2e

## Resumen

`ls_conformer_small_pfas_ge2e` es un checkpoint de verificacion de hablante (speaker verification) publicado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante descritos en la literatura academica. El modelo combina un backbone Conformer de tamano "small" con pooling temporal PFAS (Parameter-Free Attentive Scoring) y un objetivo de entrenamiento GE2E softmax. Su proposito es extraer embeddings de hablante de 640 dimensiones a partir de audio a 16 kHz, utilizables para tareas de verificacion e identificacion de locutor.

El checkpoint es deliberadamente pequeno: 2.162.187 parametros de inferencia (encoder mas cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento) y un repositorio de 0,1 GB. Se entreno sobre LibriSpeech con solo 232 hablantes y 5.788 enunciados, durante 2.400 pasos de gradiente (unas 13,27 epocas), en una estacion de trabajo con CPU. El autor lo presenta explicitamente como un benchmark de corpus pequeno convergido, no como una reproduccion a gran escala de los resultados de los papers originales.

Su relevancia actual es doble: por un lado, ofrece una implementacion abierta y reproducible en el ecosistema JAX/Flax de tecnicas como GE2E, Dr-Vectors y PFAS, con verificacion de huellas de perdida en el paso cero y resultados de evaluacion archivados; por otro, su tamano minusculo y su licencia Apache 2.0 lo hacen util como referencia controlada para comparativas relativas dentro del propio benchmark FlaxSpeaker y como ejemplo didactico de pipeline completo de speaker verification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `small`) con pooling temporal PFAS y scorer PFAS-SN |
| Parametros totales | 2.162.187 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por recortes variables de 90 a 180 frames de audio) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrenado unicamente con LibriSpeech, audio en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors`, `flax_model.msgpack` (parametros nativos Flax) |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de configuracion `small` que procesa caracteristicas acusticas de 80 dimensiones Mel en escala logaritmica natural a 16 kHz, con VAD a nivel de frame y normalizacion CMVN mediante `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face). Sobre las representaciones del encoder se aplica pooling temporal PFAS y un scorer PFAS-SN, una extension del autor que combina atencion por frames `shared_nonlinear` con un ancla ATP global, usando 4 claves de 32 y 128 dimensiones y las ecuaciones de scoring 5-7 del paper de PFAS. La salida es un embedding de hablante de 640 dimensiones.

El entrenamiento emplea el objetivo GE2E softmax sobre la matriz de prueba contra enrolamiento con particion par/impar del batch, en lugar de centroides leave-one-out, porque el scoring no es coseno. Se entreno durante 2.400 pasos con batches de 32 enunciados (8 hablantes x 4 enunciados), calentamiento de 240 pasos y semilla 42, sobre 5.788 enunciados de 232 hablantes de LibriSpeech, con recortes de longitud variable U(90, 180) frames y mascara de validez exacta. La huella de perdida en el paso cero (2,1126) coincide con la archivada, lo que permite reproducir las metricas publicadas con el codigo actual.

## Capacidades

- Extraccion de embeddings de hablante de 640 dimensiones a partir de audio mono a 16 kHz.
- Verificacion de hablante (misma persona o distinta) mediante scoring PFAS-SN sobre pares de embeddings.
- Identificacion de hablante en modo cerrado dentro del conjunto de hablantes vistos en entrenamiento.
- Evaluacion con metricas EER, minDCF y ROC-AUC, soportadas de forma nativa por el pipeline.
- Evaluacion multi-dominio declarada en `eval_results.json` (1-utt y 3-utt EER, minDCF).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el entrenamiento es solo en ingles (LibriSpeech).
- Capacidades especiales: no dispone de modo thinking, vision ni audio generativo; es exclusivamente un extractor de caracteristicas de audio.

## Casos de uso

- Verificacion de locutor en aplicaciones de control de acceso: el modelo genera un embedding de 640 dimensiones por utterance y el scorer PFAS-SN compara contra el enrolamiento; su tamano de 2,16 M de parametros permite ejecutarlo en CPU con latencia baja para autenticacion puntual.
- Benchmark de referencia en investigacion: sirve como linea base reproducible (semilla 42, huella de paso cero documentada) para comparar variantes de backbone, pooling o funcion de perdida dentro de FlaxSpeaker sin depender de infraestructura propietaria.
- Docencia y reproduccion de papers: al ser una reimplementacion limpia en JAX/Flax de GE2E, Dr-Vectors, ATP y PFAS, permite estudiar el pipeline completo (frontend, VAD, CMVN, pooling, scoring) con un coste computacional minimo.
- Segmentacion y diarizacion a pequena escala: los embeddings por utterance pueden agruparse por similitud para separar locutores en grabaciones con pocos hablantes conocidos, siempre que el dominio acustico se parezca a LibriSpeech.
- Pruebas de integracion en pipelines de audio: su formato safetensors y su paquete PyPI `flaxspeaker` facilitan tests de extremo a extremo en CI sin GPU, validando frontend, inferencia y scoring.
- Prototipado de sistemas de atencion al cliente con identificacion de usuario: como paso previo a un modelo mayor, permite validar la logica de enrolamiento y umbrales de decision con un coste de hardware practicamente nulo.
- Filtrado de datos de audio: puede usarse para descartar o agrupar grabaciones por locutor antes de entrenar otros modelos, aceptando la limitacion de que solo cubre 232 hablantes de LibriSpeech.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el corpus de entrenamiento (LibriSpeech, dominio interno), EER en porcentaje:

| Punto de entrenamiento | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 20,27 % | 18,80 % |
| Paso 2000 (rodilla) | 12,10 % | 8,00 % |
| Paso 2400 (final) | 11,60 % | 9,20 % |
| Universal Pooled final | 20,57 % | 17,70 % |

Datos adicionales de robustez: la desviacion tipica entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8.000 remuestreos tiene una semi-amplitud de aproximadamente 0,8 %. No se han publicado resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo de audio. Para contextualizar, el autor cita ECAPA-TDNN sobre VoxCeleb2-dev con aproximadamente 0,9 % EER en VoxCeleb1-O y sistemas de menos de 1 M de parametros con cerca del 2 % (EfficientTDNN, 2022), pero advierte que no son comparables por la diferencia de corpus y numero de hablantes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2,16 M de parametros en fp32 los pesos ocupan unos 8,6 MB, y el grueso del consumo es el buffer de audio y las activaciones intermedias.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entreno en CPU y no requiere acelerador. Una RTX 4090 o A100 estarian sobredimensionadas para este checkpoint.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU integrada; el entrenamiento original se ejecuto en una estacion de trabajo con CPU.
- Opciones de despliegue: el paquete `flaxspeaker` (PyPI) y el codigo de `wq2012/FlaxSpeaker` en GitHub; al ser pesos Flax/safetensors, no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo y la longitud de recorte (90-180 frames) se espera procesamiento en tiempo real o mas rapido en CPU, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Corpus de entrenamiento | EER publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ls_conformer_small_pfas_ge2e` | 2,16 M | recortes de 90-180 frames, 16 kHz | LibriSpeech (232 hablantes) | 11,60 % 1-utt / 9,20 % 3-utt (LibriSpeech) | Apache 2.0 | Hugging Face, PyPI, GitHub |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la informacion | no disponible | VoxCeleb2-dev (5.994 hablantes) | ~0,9 % en VoxCeleb1-O | no disponible en la informacion | implementaciones de referencia en SpeechBrain y otras |
| EfficientTDNN (Wang et al., 2022) | < 1 M | no disponible | no disponible en la informacion | ~2 % | no disponible en la informacion | no disponible en la informacion |

La comparacion debe leerse con cautela: los EER de ECAPA-TDNN y EfficientTDNN corresponden a VoxCeleb y a corpus de miles de hablantes, mientras que el checkpoint de FlaxSpeaker se entrena y evalua sobre 232 hablantes de LibriSpeech, por lo que las cifras absolutas no son directamente equiparables.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; es una reimplementacion independiente basada solo en papers publicados.
- El entrenamiento usa unicamente LibriSpeech (232 hablantes, 5.788 enunciados) y no reproduce los resultados a gran escala de los papers originales; los EER absolutos estan acotados por la diversidad de hablantes.
- El rendimiento fuera del dominio LibriSpeech (otros idiomas, ruido, telefonia, grabaciones espontaneas) no esta documentado y previsiblemente sera peor.
- Riesgo de sesgo: los hablantes de LibriSpeech son en su mayoria lectura en ingles; el modelo puede no representar bien acentos, edades o generos infrarrepresentados en el corpus.
- Riesgo de falsos positivos y negativos en verificacion: con EER en el rango del 9-12 %, no es adecuado para autenticacion de alta seguridad sin un umbral calibrado y una segunda factor.
- El frontend de audio (`flaxspeaker.AudioFrontend`) no es un `AutoFeatureExtractor` de Hugging Face, lo que complica la integracion con pipelines estandar del Hub.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que el modelo es un benchmark de investigacion y no un sistema listo para produccion.
- Los pesos estan en formato Flax/safetensors y msgpack; no hay versiones GGUF ni ONNX publicadas en la informacion disponible.
- El modelo no genera texto, no soporta tool calling ni agentes; cualquier uso fuera de la extraccion de embeddings de hablante queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_pfas_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
