# wq2012/ls_ecapa_tdnn_base_ge2e

## Resumen

`ls_ecapa_tdnn_base_ge2e` es un modelo de reconocimiento de hablante (speaker verification y speaker recognition) implementado en JAX/Flax y publicado por el autor wq2012 dentro de la colección FlaxSpeaker. Su funcion no es generar texto, sino extraer embeddings de voz de 256 dimensiones que permiten determinar si dos fragmentos de audio corresponden a la misma persona. Emplea una arquitectura ECAPA-TDNN de tamano base con pooling temporal atencional (ASP) y se entrena con la funcion de perdida GE2E softmax, una reimplementacion desde cero basada unicamente en articulos publicados.

El modelo es deliberadamente pequeno: 3.199.264 parametros totales segun los pesos safetensors, de los cuales 3.190.626 corresponden al codificador mas la cabeza de scoring en inferencia. Se entreno sobre un subconjunto de LibriSpeech (232 hablantes, 5.788 utterances) durante 2.600 pasos, aproximadamente 14,37 epocas, en una estacion de trabajo con CPU y semilla 42. Es, por tanto, un checkpoint de referencia para comparaciones relativas controladas dentro del ecosistema FlaxSpeaker, no un modelo de produccion a gran escala.

Su relevancia actual reside en dos factores. Primero, ofrece una implementacion abierta y reproducible en JAX/Flax de algoritmos clasicos de verificacion de hablante (GE2E, Dr-Vectors, pooling atencional, PFAS), algo poco comun en un ecosistema dominado por PyTorch. Segundo, su licencia Apache 2.0 y su reducido tamano lo hacen util como banco de pruebas para experimentos de investigacion, validacion de pipelines y docencia, aunque sus tasas de error absolutas quedan lejos de los sistemas entrenados sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (backbone `ecapa_tdnn`, variante `base`) con pooling temporal atencional (`asp`) |
| Parametros totales | 3.199.264 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana de audio de 90 a 180 frames (crops de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre caracteristicas acusticas, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y Flax msgpack (`flax_model.msgpack`) |
| Dimension del embedding de salida | 256 |
| Funcion de perdida | GE2E softmax (Wan et al. 2018, Eq. 6, centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz, VAD por energia a nivel de frame y CMVN |
| Datos de entrenamiento | LibriSpeech unicamente (232 hablantes, 5.788 utterances) |
| Presupuesto de entrenamiento | 2.600 pasos, batch de 32 utterances (8 hablantes x 4), ~14,37 epocas, semilla 42 |
| Libreria | flaxspeaker (>= 0.8.0) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la familia ECAPA-TDNN, una red convolucional temporal con bloques de agregacion de estadisticas que combina capas TDNN con modulos de atencion por canales. Sobre el backbone se aplica un pooling temporal atencional (ASP) que agrega la secuencia de frames en un unico vector de 256 dimensiones. La cabeza de entrenamiento implementa la perdida GE2E softmax con centroides leave-one-out exactos, siguiendo la formulacion de Wan et al. (2018). El checkpoint incluye ademas pesos para las cabezas Dr-Vector y PFAS, aunque la evaluacion de referencia usa la similitud coseno como scorer.

El entrenamiento se realizo exclusivamente sobre LibriSpeech, con 232 hablantes y 5.788 utterances, durante 2.600 pasos de gradiente (warmup de 260 pasos) en una CPU, con recortes de longitud variable U(90, 180) frames y mascara de validez exacta. El autor documenta una huella de perdida en el paso 0 de 2,0984 con recortes variables, coincidente con el checkpoint archivado. La curva de EER in-domain progresa desde 16,97 % (1 utterance) y 13,50 % (3 utterances) en el paso 400 hasta 10,60 % y 6,20 % en el paso 2.600. La desviacion estandar entre semillas 0-2 del EER agrupado a 1 utterance es de 0,08-0,41 puntos absolutos, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 puntos.

El autor advierte explicitamente de que se trata de una reimplementacion desde cero basada solo en articulos publicados, sin codigo ni datos propietarios, y que los experimentos originales de los papers se ejecutaron sobre infraestructura interna de Google. No es un producto oficialmente soportado por Google ni una reproduccion a gran escala de los resultados publicados.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificacion de hablante (1:N) por comparacion contra un conjunto de embeddings de referencia.
- Scoring multi-utterance: el autor reporta evaluacion con 1 y 3 utterances por hablante, con mejora clara al agregar mas audio.
- Soporte de cabezas alternativas: GE2E softmax, Dr-Vector y PFAS incluidas en los pesos.
- Frontend de audio integrado con VAD por energia y CMVN, implementado en `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face).
- Ejecucion en JAX/Flax sobre CPU y aceleradores compatibles con JAX.
- No soporta generacion de texto, tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Verificacion de identidad por voz en prototipos: el modelo extrae un embedding de 256 dimensiones de una muestra de audio y lo compara por similitud coseno con el embedding de referencia del usuario, permitiendo validar un acceso con un umbral calibrado sobre el conjunto de evaluacion.
- Investigacion en reconocimiento de hablante: sirve como linea base reproducible en JAX/Flax para comparar variantes de pooling, funciones de perdida o frontends, gracias a que el autor publica las huellas de perdida y los resultados por paso.
- Docencia y formacion: su tamano reducido (3,2 M de parametros) y su entrenamiento en CPU permiten ejecutar el pipeline completo en un portatil, lo que facilita explicar el flujo de embeddings, centroides y verificacion coseno en un curso de aprendizaje automatico.
- Validacion de pipelines de audio: util para comprobar la integracion del frontend Mel de 80 dimensiones, el VAD por energia y la normalizacion CMVN antes de escalar a modelos mayores.
- Segmentacion y diarizacion preliminar en conjuntos pequenos: agrupando embeddings por similitud se pueden separar locutores en grabaciones con pocos participantes, siempre que la diversidad de hablantes sea limitada.
- Benchmark interno de infraestructura: al ser un checkpoint convergido y pequeno, permite medir latencia y throughput de despliegues JAX en CPU o GPU antes de migrar a modelos de mayor tamano.
- Experimentos de destilacion o poda: su reducido numero de parametros lo convierte en un candidato razonable como estudiante o como referencia para comparar tecnicas de compresion.

## Benchmarks y rendimiento

El autor publica resultados de EER in-domain sobre LibriSpeech y una evaluacion multi-dominio en `eval_results.json`. Los datos disponibles en la informacion proporcionada son los siguientes:

| Metrica | Paso 400 | Paso 2200 | Paso 2600 (final) |
|---|---|---|---|
| EER 1 utterance (LibriSpeech) | 16,97 % | 10,73 % | 10,60 % |
| EER 3 utterances (LibriSpeech) | 13,50 % | 6,80 % | 6,20 % |
| EER Universal Pooled 1 utterance | no disponible | no disponible | 20,12 % |
| EER Universal Pooled 3 utterances | no disponible | no disponible | 16,47 % |

Como referencia externa, el autor cita que los sistemas ECAPA-TDNN publicados entrenados sobre VoxCeleb2-dev alcanzan aproximadamente 0,9 % de EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y que los sistemas con menos de 1 M de parametros rondan el 2 % (Wang et al., EfficientTDNN, 2022). El checkpoint aqui descrito no es comparable directamente con esas cifras porque se entrena sobre un corpus mucho menor (232 hablantes frente a 5.994 y ~1,1 M de utterances en VoxCeleb2-dev). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 3,2 M de parametros (unos 12,8 MB en fp32) mas el buffer de audio y el frontend Mel.
- GPU recomendadas: cualquier GPU compatible con JAX; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060 o superiores. Tambien funciona en CPU, de hecho el autor lo entreno en una estacion de trabajo con CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en Raspberry Pi o entornos embebidos con JAX.
- Opciones de despliegue: la libreria oficial `flaxspeaker` (>= 0.8.0) sobre JAX/Flax; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera latencia de milisegundos por utterance en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_ecapa_tdnn_base_ge2e` (este) | 3,2 M | 232 hablantes LibriSpeech | 10,60 % (1 utt) / 6,20 % (3 utt) in-domain | Apache 2.0 | Hugging Face, JAX/Flax |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (tipico) | VoxCeleb2-dev (5.994 hablantes) | ~0,9 % en VoxCeleb1-O | Codigo no publicado originalmente | Referencia bibliografica |
| EfficientTDNN (Wang et al., 2022) | <1 M | VoxCeleb2-dev | ~2 % en VoxCeleb1-O | No disponible | Referencia bibliografica |
| Modelos tipo ResNet de speaker verification en PyTorch | Variable (5-30 M) | VoxCeleb2-dev | ~0,8-1,5 % en VoxCeleb1-O | Variable segun implementacion | Ecosistema SpeechBrain / PyTorch |

La comparacion debe interpretarse con cautela: las cifras de los sistemas externos corresponden a corpus de entrenamiento con miles de hablantes, mientras que este checkpoint se entrena con 232. No es un competidor directo en rendimiento absoluto, sino una implementacion de referencia en JAX con trazabilidad completa del entrenamiento.

## Limitaciones y advertencias

- El EER absoluto es alto (10,60 % a 1 utterance, 6,20 % a 3 utterances) en comparacion con sistemas industriales entrenados sobre VoxCeleb2-dev, debido a la baja diversidad de hablantes del corpus de entrenamiento.
- El autor advierte explicitamente de que no es un producto oficialmente soportado por Google ni una reproduccion a gran escala de los papers citados.
- El modelo se entreno solo con LibriSpeech (lectura de audiolibros en ingles); su generalizacion a otros dominios, acentos, idiomas o condiciones acusticas (telefonia, ruido, musica) no esta documentada y probablemente sea limitada.
- No se han publicado resultados de sesgos; al operar sobre caracteristicas acusticas, puede heredar sesgos de los hablantes de LibriSpeech (predominantemente hablantes de ingles con caracteristicas demograficas concretas).
- Riesgo de falsos positivos y falsos negativos en verificacion: cualquier uso en produccion requiere calibracion de umbrales sobre datos propios y evaluacion con metricas como minDCF.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face; es obligatorio usar `flaxspeaker.AudioFrontend` para reproducir los resultados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye "tal cual".
- No se documentan tipos de cuantizacion ni optimizaciones de despliegue; el rendimiento en entornos de produccion no esta caracterizado.
- El checkpoint incluye pesos de cabezas Dr-Vector y PFAS, pero la evaluacion publicada se centra en similitud coseno; el rendimiento de las cabezas alternativas no esta detallado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_ecapa_tdnn_base_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
