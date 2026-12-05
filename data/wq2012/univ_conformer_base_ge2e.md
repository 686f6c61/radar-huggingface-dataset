# wq2012/univ_conformer_base_ge2e

## Resumen

`wq2012/univ_conformer_base_ge2e` es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado por el usuario independiente wq2012 dentro del proyecto FlaxSpeaker. No es un modelo de lenguaje: es un sistema de verificacion e identificacion de locutor que transforma fragmentos de audio en vectores de 256 dimensiones, comparables mediante similitud coseno, para determinar si dos grabaciones corresponden a la misma persona. La arquitectura combina un backbone Conformer de tamano "base" con pooling temporal atencional (ATP) y se entrena con la funcion de perdida GE2E softmax.

El modelo es relevante en el ecosistema open source porque ofrece una implementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de locutor (GE2E, Dr-Vectors, ATP, PFAS), sin codigo ni datos propietarios, bajo licencia Apache 2.0. Con solo 4.551.558 parametros de inferencia, es extremadamente ligero y puede ejecutarse en CPU, lo que facilita su uso en entornos con recursos limitados y su integracion en pipelines de audio.

Conviene subrayar que se trata de un checkpoint de convergencia sobre un corpus pequeno (381 locutores, 9.447 enunciados, 4.600 pasos de entrenamiento), no de una reproduccion a gran escala de los resultados de los papers. Su EER absoluto (17,90 % con 1 utterance y 14,40 % con 3 utterances) esta lejos de los sistemas industriales, y el propio autor lo presenta como referencia para comparaciones relativas controladas dentro del benchmark FlaxSpeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante base) con pooling temporal atencional (ATP) |
| Parametros totales | 4.551.558 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de longitud variable; entrenamiento con recortes de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de locutor, no de idioma; entrenado con LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal) y msgpack nativo de Flax (`flax_model.msgpack`) |
| Dimension del embedding | 256 |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz, VAD por energia a nivel de frame y CMVN |
| Funcion de perdida | GE2E softmax (centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Libreria | flaxspeaker >= 0.8.0 (JAX/Flax) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer, que combina bloques de auto-atencion con convoluciones para capturar dependencias locales y globales en la secuencia de audio. La representacion temporal se agrega mediante ATP (Attentive Temporal Pooling), una cabeza de pooling tomada de un paper de identificacion de idioma y reutilizada aqui para producir un unico vector de locutor de 256 dimensiones. La verificacion se realiza por similitud coseno entre embeddings, y el entrenamiento utiliza la perdida GE2E softmax con centroides leave-one-out exactos, siguiendo la formulacion de Wan et al. (2018). El checkpoint incluye ademas las cabezas Dr-Vector y PFAS descritas en los papers de referencia.

El entrenamiento se realizo desde cero en JAX/Flax sobre un pool multi-dominio de 381 locutores y 9.447 enunciados, combinando LibriSpeech, CN-Celeb2 y VoxCeleb1. Se ejecutaron 4.600 pasos de gradiente (aproximadamente 15,58 epocas) con mini-batches de 32 enunciados (8 locutores x 4 enunciados), semilla 42, sobre una estacion de trabajo con CPU. Los recortes de audio fueron de longitud variable U(90, 180) frames con mascara de validez exacta. El EER agrupado universal paso de 25,20 % (1 utterance) en el paso 400 a 17,90 % (1 utterance) y 14,40 % (3 utterances) en el paso 4.600. La desviacion estandar entre semillas 0-2 es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 %.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones a partir de audio a 16 kHz.
- Verificacion de locutor (1:1): comparacion de dos grabaciones mediante similitud coseno.
- Identificacion de locutor (1:N): comparacion contra una galeria de embeddings precalculados.
- Agrupacion y diarizacion basica de locutores mediante clustering sobre los embeddings.
- Funcionamiento multi-dominio: entrenado con datos en ingles (LibriSpeech, VoxCeleb1) y chino (CN-Celeb2).
- Inferencia en CPU: el tamano reducido (4,5 M de parametros) permite ejecucion sin GPU.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso: es un modelo puramente de audio y extraccion de caracteristicas.

## Casos de uso

- Verificacion de identidad por voz en aplicaciones de autenticacion: el modelo genera un embedding del audio entrante y lo compara por coseno con el embedding de referencia del usuario; su ligereza permite ejecutarlo en el dispositivo o en servidores modestos.
- Diarizacion de reuniones y transcripciones: extrayendo embeddings por segmento y aplicando clustering se pueden etiquetar los turnos de habla de cada participante en una reunion grabada.
- Indexacion y busqueda de archivos de audio: precalcular embeddings de una biblioteca de grabaciones permite buscar "quien habla" en un archivo sin transcripcion previa.
- Deteccion de locutor en centros de llamadas: comprobar si la voz de una llamada coincide con la de un cliente registrado, con umbrales ajustables sobre la similitud coseno.
- Filtrado de datos para entrenamiento de ASR: identificar y agrupar grabaciones por locutor para construir splits libres de fuga de hablante entre entrenamiento y validacion.
- Prototipado e investigacion en JAX/Flax: servir como referencia reproducible y ligera para experimentar con perdidas GE2E, pooling ATP y arquitecturas Conformer en reconocimiento de locutor.
- Benchmark comparativo controlado: usar el checkpoint como linea base dentro del benchmark FlaxSpeaker para comparar variantes de arquitectura y pooling bajo las mismas condiciones.

## Benchmarks y rendimiento

Resultados publicados en `eval_results.json` para el checkpoint final (paso 4.600), sobre el pool multi-dominio de 381 locutores:

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| EER agrupado universal | 17,90 % | 14,40 % |
| EER en paso 400 (referencia) | 25,20 % | 22,27 % |
| EER en paso 4.000 (rodilla) | 18,30 % | 14,63 % |

El modelo card menciona ademas minDCF, ROC-AUC e intervalos bootstrap al 95 %, y una evaluacion sobre un subconjunto de 10 locutores de VoxCeleb1-O, pero no se proporcionan los valores numericos concretos de esas metricas en la informacion disponible. Como referencia externa citada por el autor (no resultados de este modelo): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan aproximadamente 0,9 % EER en VoxCeleb1-O completo, y sistemas de menos de 1 M de parametros alrededor del 2 %.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; con 4,5 M de parametros el modelo ocupa unos pocos MB en memoria y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Cualquier GPU (RTX 3060, RTX 4090, A100, H100) acelera la inferencia, pero el modelo fue entrenado y evaluado en CPU.
- Cabe en GPU consumer: si, en todas, incluidas integradas.
- Opciones de despliegue: libreria `flaxspeaker >= 0.8.0` sobre JAX/Flax; carga desde Hugging Face Hub o directorio local. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EER publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_conformer_base_ge2e | 4,55 M | audio variable (90-180 frames en entrenamiento) | 17,90 % (1-utt), 14,40 % (3-utt) en corpus de 381 locutores | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (tipico) | audio variable | ~0,9 % en VoxCeleb1-O completo (VoxCeleb2-dev) | depende de la implementacion | multiples implementaciones open source |
| EfficientTDNN (Wang et al., 2022) | <1 M | audio variable | ~2 % en VoxCeleb1-O (VoxCeleb2-dev) | depende de la implementacion | paper |

La comparacion directa no es homogenea: los EER de ECAPA-TDNN y EfficientTDNN corresponden a entrenamiento sobre VoxCeleb2-dev (5.994 locutores, ~1,1 M enunciados) y evaluacion en VoxCeleb1-O, mientras que este checkpoint se entrena y evalua en un corpus mucho menor. No se dispone de datos de otros checkpoints de la coleccion FlaxSpeaker en la informacion proporcionada.

## Limitaciones y advertencias

- EER absoluto alto (17,90 % con 1 utterance) por la baja diversidad de locutores del entrenamiento (381); no es un modelo de nivel produccion para autenticacion biometrica.
- No es una reproduccion a gran escala de los papers: el autor lo declara explicitamente como checkpoint de convergencia sobre corpus pequeno.
- Sesgos de dominio y demografia desconocidos: el entrenamiento usa LibriSpeech, CN-Celeb2 y VoxCeleb1, con posibles sesgos de acento, genero, edad y calidad de grabacion no evaluados.
- Riesgo de confusion entre locutores con voces similares, especialmente con audio corto o ruidoso; se recomienda usar 3 o mas utterances cuando sea posible.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: requiere el pipeline propio de `flaxspeaker` (Mel de 80 dimensiones, VAD por energia, CMVN), lo que complica la integracion con herramientas estandar.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que no es un producto oficialmente soportado por Google.
- No apto para generacion de texto ni tareas multimodales; su uso esta restringido a audio de locutor.
- Consideraciones legales y eticas: el reconocimiento biometrico por voz esta regulado en varias jurisdicciones (por ejemplo, RGPD en la UE); se requiere consentimiento y base legal para su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_base_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
