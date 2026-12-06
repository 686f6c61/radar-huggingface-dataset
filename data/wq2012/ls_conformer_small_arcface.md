# wq2012/ls_conformer_small_arcface

## Resumen

`ls_conformer_small_arcface` es un modelo de extraccion de embeddings de locutor (speaker verification) desarrollado por el usuario independiente wq2012 como parte de la libreria FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo convierte una senal de audio de 16 kHz en un vector de 192 dimensiones que representa la identidad del locutor, utilizable para tareas de verificacion (misma persona o no) y de reconocimiento (identificar quien habla).

La arquitectura combina un backbone Conformer de tamano "small" con pooling temporal atento (ATP) y un objetivo de entrenamiento ArcFace con similitud coseno para la puntuacion. Con solo 2.029.892 parametros de inferencia, es un modelo muy ligero disenado para entornos con recursos limitados. El checkpoint liberado se ha entrenado hasta convergencia sobre un corpus reducido de LibriSpeech (232 locutores, 5.788 enunciados, 2.400 pasos, aproximadamente 26,54 epocas).

Es relevante ahora porque ofrece una implementacion abierta, reproducible y de bajo coste computacional (entrenada en una estacion de trabajo con CPU) para experimentar con pipelines de speaker verification en JAX, aunque sus cifras absolutas de EER estan acotadas por la diversidad de locutores del corpus de entrenamiento y no deben compararse con sistemas industriales entrenados sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante "small") con pooling temporal atento (ATP) y cabeza ArcFace |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrenado con recortes variables de 90-180 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre caracteristicas acusticas, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y Flax msgpack (`flax_model.msgpack`) |
| Dimension del embedding de salida | 192 |
| Entrada de audio | Mel log-natural de 80 dimensiones a 16.000 Hz, VAD por energia a nivel de frame y CMVN |
| Datos de entrenamiento | LibriSpeech (232 locutores, 5.788 enunciados) |
| Pasos de entrenamiento | 2.400 pasos, batch de 64 enunciados, semilla 42 |
| Metrica de verificacion | Similitud coseno |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer, una arquitectura que combina bloques de auto-atencion con convoluciones para capturar dependencias locales y globales en secuencias de audio. Sobre la salida del encoder se aplica un pooling temporal atento (ATP), originalmente propuesto en un articulo de identificacion de idioma, que agrega la informacion temporal en un unico vector de 192 dimensiones. La funcion de perdida de entrenamiento es ArcFace, que anade un margen angular a la clasificacion de locutores para mejorar la discriminabilidad de los embeddings, mientras que la verificacion en inferencia se realiza mediante similitud coseno.

El entrenamiento se ejecuto durante 2.400 pasos de gradiente (aproximadamente 26,54 epocas) con mini-batches de 64 enunciados (8 locutores x 4 enunciados) sobre el subconjunto de entrenamiento de LibriSpeech con 232 locutores, en una estacion de trabajo con CPU y semilla 42. El margen angular se incrementa linealmente durante los primeros 300 pasos antes de fijarse. Se utilizaron recortes variables de 90 a 180 frames con mascara de validez exacta. La EER in-domain en LibriSpeech evoluciono desde el 24,47 % (1 enunciado) y 20,20 % (3 enunciados) en el paso 400 hasta el 8,13 % y 4,20 % respectivamente en el paso 2.400. El modelo es una reimplementacion desde cero basada unicamente en articulos publicados, sin codigo ni datos propietarios.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio de 16 kHz.
- Verificacion de locutor (comprobar si dos segmentos pertenecen a la misma persona) mediante similitud coseno.
- Reconocimiento de locutor (identificar a que locutor registrado corresponde un audio) mediante comparacion contra un conjunto de embeddings de referencia.
- Agregacion de multiples utterances por locutor (evaluacion 1-utt y 3-utt) para reducir la EER.
- Frontend de audio integrado: Mel de 80 dimensiones, VAD por energia y CMVN.
- No soporta tool calling, function calling, agentes, vision ni audio general; es un modelo especializado de speaker embeddings.
- Capacidades multilingues: no disponible como dato explicito; el modelo se entrena sobre caracteristicas acusticas y no declara idiomas.

## Casos de uso

- Verificacion de identidad por voz en aplicaciones de autenticacion: el modelo genera un embedding de 192 dimensiones del audio entrante y lo compara por similitud coseno con el embedding de referencia del usuario registrado, con un umbral ajustable segun la tasa de falsos positivos tolerada.
- Control de acceso a espacios o dispositivos: integrado en un pipeline de captura de audio de 16 kHz, el modelo permite validar en tiempo real si la voz coincide con la de un usuario autorizado, gracias a su bajo coste computacional.
- Diarizacion de reuniones y transcripciones: los embeddings de locutor permiten agrupar segmentos de audio por hablante y etiquetar las intervenciones en una transcripcion, combinando el modelo con un sistema ASR.
- Deteccion de fraude por suplantacion de voz en call centers: comparar el embedding del audio recibido con el del cliente legitimo registrado previamente para detectar discrepancias de identidad.
- Investigacion y docencia en reconocimiento de locutor: al ser una reimplementacion abierta en JAX/Flax con licencia Apache 2.0, sirve como base reproducible para experimentar con funciones de perdida (ArcFace, GE2E), pooling (ATP) y arquitecturas Conformer en entornos academicos.
- Benchmarking controlado de pipelines de speaker verification: el checkpoint, entrenado hasta convergencia sobre un corpus pequeno y con metricas archivadas (EER, minDCF, ROC-AUC), permite comparaciones relativas dentro de la suite FlaxSpeaker sin necesidad de GPU.
- Prototipado en dispositivos con recursos limitados: con 2 millones de parametros, es viable ejecutar la inferencia en CPU o en hardware embebido para pruebas de concepto de autenticacion por voz.

## Benchmarks y rendimiento

Resultados reportados en la model card para el checkpoint liberado (paso 2.400):

| Metrica | 1-utt | 3-utt |
|---|---|---|
| EER in-domain LibriSpeech (pooled) | 8,13 % | 4,20 % |
| EER in-domain LibriSpeech (Universal Pooled) | 16,23 % | 12,40 % |

Evolucion durante el entrenamiento (EER in-domain LibriSpeech):

| Paso | EER 1-utt | EER 3-utt |
|---|---|---|
| 400 | 24,47 % | 20,20 % |
| 2000 (knee) | 8,33 % | 4,40 % |
| 2400 (final) | 8,13 % | 4,20 % |

La model card indica que `eval_results.json` contiene metricas multi-dominio adicionales (EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos de confianza bootstrap del 95 % y un subconjunto de 10 locutores de VoxCeleb1-O), pero no se proporcionan sus valores numericos en la informacion disponible. Como referencia externa, la model card cita que sistemas ECAPA-TDNN entrenados sobre VoxCeleb2-dev alcanzan aproximadamente un 0,9 % de EER en la lista completa VoxCeleb1-O, y sistemas de menos de 1 millon de parametros alrededor del 2 %; estas cifras no son comparables directamente con este checkpoint por la diferencia de corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2,03 millones de parametros, los pesos ocupan unos pocos megabytes en precision completa.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo se entreno en CPU, por lo que la inferencia en CPU es plenamente viable.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: la libreria FlaxSpeaker (JAX/Flax) es la via principal; los pesos estan en safetensors y msgpack. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_arcface` (este) | 2.029.892 | Audio 16 kHz, recortes 90-180 frames | 8,13 % (1-utt) / 4,20 % (3-utt) en LibriSpeech | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | Audio 16 kHz | ~0,9 % en VoxCeleb1-O completo | no disponible | Referencia bibliografica |
| EfficientTDNN (Wang et al., 2022) | < 1 M | Audio 16 kHz | ~2 % en VoxCeleb1-O | no disponible | Referencia bibliografica |

La comparacion con ECAPA-TDNN y EfficientTDNN procede de las cifras citadas en la propia model card como orientacion; no son comparaciones equivalentes porque aquellos sistemas se entrenaron sobre VoxCeleb2-dev (5.994 locutores, aproximadamente 1,1 millones de enunciados), mientras que este checkpoint usa 232 locutores y 5.788 enunciados.

## Limitaciones y advertencias

- Corpus de entrenamiento reducido: 232 locutores y 5.788 enunciados, frente a los miles de locutores de los benchmarks industriales; las EER absolutas estan acotadas por esta diversidad.
- No es una reproduccion a gran escala de los articulos originales: los experimentos de GE2E, Dr-Vectors, ATP y PFAS se ejecutaron con infraestructura y datos internos de Google, no con esta libreria.
- Riesgo de sesgo hacia las caracteristicas acusticas de LibriSpeech (lectura de audiolibros en ingles), con posible degradacion en otros dominios, idiomas o condiciones de ruido.
- El modelo no declara idiomas soportados ni sesgos demograficos conocidos; no hay datos publicados sobre equidad entre generos, edades o acentos.
- Riesgo de falsos positivos y falsos negativos en verificacion: la EER del 8,13 % (1-utt) implica una tasa de error considerable para aplicaciones de seguridad; se recomienda combinar con otros factores de autenticacion.
- La evaluacion con 3 utterances reduce la EER pero requiere almacenar varios embeddings de referencia por locutor.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: requiere usar `flaxspeaker.AudioFrontend` con las configuraciones de VAD y CMVN del `config.json`.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara explicitamente que no es un producto oficialmente soportado por Google.
- No se documentan opciones de cuantizacion ni formatos GGUF/ONNX para despliegue fuera de JAX/Flax.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_arcface
- Coleccion FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
