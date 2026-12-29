# wq2012/cn_conformer_small_ge2e

## Resumen

`cn_conformer_small_ge2e` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP, PFAS). El modelo toma audio a 16 kHz, aplica un frontend de 80 dimensiones Mel logaritmicas con VAD a nivel de trama y CMVN, y produce un vector de embedding de 192 dimensiones utilizable para verificacion e identificacion de hablante mediante similitud coseno.

Se trata de un checkpoint de ablacion de la "Tier 1 Controlled Zoo": un modelo backbone Conformer de tamano `small` entrenado sobre un subconjunto controlado muy reducido (119 hablantes, 2,909 enunciados de CN-Celeb2, aproximadamente 17,60 epocas) con el objetivo de generar tablas comparativas controladas para el articulo del proyecto, no como modelo de produccion. Con 2.029.894 parametros de inferencia (encoder y cabeza de scoring, excluyendo pesos de clasificador solo de entrenamiento), es un modelo extremadamente ligero.

Su relevancia practica reside en su valor como referencia reproducible y ligera: permite ejecutar experimentos de verificacion de hablante en CPU, sirve de base para comparar arquitecturas y funciones de perdida dentro del zoo de ablacion, y su licencia Apache 2.0 facilita el estudio y la reutilizacion sin restricciones. No obstante, sus tasas de error absolutas (EER en torno al 22 % con un enunciado en el conjunto de dominio CN-Celeb2) estan muy lejos de sistemas industriales, como advierte explicitamente el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `small`) con pooling temporal atencional (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa fragmentos de audio de 90 a 180 tramas en entrenamiento; con VAD por trama) |
| Tipos de cuantizacion | No disponible (pesos en SafeTensors y MsgPack de Flax sin cuantizacion documentada) |
| Idiomas soportados | No disponible en metadatos (entrenado con CN-Celeb2, corpus en chino mandarin) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y MsgPack nativo de Flax (`flax_model.msgpack`) |
| Dimension del embedding | 192 |
| Funcion de perdida | GE2E softmax (centroides exactos leave-one-out) |
| Metodo de verificacion | Similitud coseno |
| Frontend de audio | 80 Mel logaritmicas naturales a 16.000 Hz + VAD por energia + CMVN (`flaxspeaker.AudioFrontend`) |
| Libreria | flaxspeaker (PyPI) |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer en su variante `small` con pooling temporal atencional (ATP), una cabeza de pooling tomada prestada de un articulo de identificacion de idioma. La representacion de salida es un embedding de 192 dimensiones que se compara mediante similitud coseno. El entrenamiento se realiza con la perdida GE2E softmax con centroides leave-one-out exactos, conforme a la formula 6 de Wan et al. (2018). El modelo incorpora tambien las cabezas Dr-Vector y PFAS para scoring, segun los articulos de referencia citados en la model card (arXiv:2104.01989 y arXiv:2203.05642).

El entrenamiento se llevo a cabo durante 1.600 pasos de gradiente con迷你-batches de 32 enunciados (8 hablantes x 4 enunciados), equivalentes a aproximadamente 17,60 epocas sobre 2.909 enunciados de 119 hablantes del corpus CN-Celeb2, con semilla 42 y en una estacion de trabajo con CPU. La longitud de fragmento de audio fue variable entre 90 y 180 tramas con mascara de validez exacta. La vida util del entrenamiento desde el paso 400 hasta el 1600 muestra una progresion de EER en dominio CN-Celeb2 de 23,50 % a 21,93 % (un enunciado) y de 19,50 % a 17,50 % (tres enunciados). Las metricas de validacion alcanzaron una meseta de convergencia en este pequeno conjunto, y la desviacion estandar entre semillas 0-2 es de 0,08-0,41 % absoluto, mientras que el intervalo de confianza bootstrap al 95 % sobre 8.000 pruebas tiene una semianchura de aproximadamente 0,8 %. El modelo advierte explicitamente de que no es una reproduccion a gran escala de los articulos originales, cuyos experimentos se ejecutaron en infraestructura interna de Google.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones para verificacion (misma persona o no) e identificacion de hablante.
- Verificacion mediante similitud coseno con la cabeza de scoring incluida.
- Scoring con cabezas Dr-Vector y PFAS, ademas de la perdida GE2E softmax.
- Deteccion de actividad de voz (VAD) a nivel de trama integrada en el frontend de audio.
- Procesamiento de audio a 16 kHz con normalizacion CMVN.
- Inferencia en CPU, dado su reducido numero de parametros.
- Reproducibilidad completa con la libreria `flaxspeaker` y la semilla documentada (42).
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling; su unica funcion es la extraccion de caracteristicas de audio.

## Casos de uso

- Verificacion biomedica en aplicaciones pequenas: el modelo puede comparar un enunciado de consulta con un embedding de referencia almacenado utilizando similitud coseno, adecuado para prototipos con pocos usuarios y entornos sin GPU.
- Investigacion academica sobre funciones de perdida: su condicion de checkpoint de ablacion permite comparar GE2E softmax, Dr-Vector y PFAS bajo condiciones controladas dentro del zoo de FlaxSpeaker.
- Experimentos de destilacion y compresion: con 2,03 millones de parametros, sirve como modelo docente o estudiante para estudiar tecnicas de compresion en reconocimiento de hablante.
- Validacion de pipelines de preprocesado de audio: su frontend con VAD y CMVN se puede reutilizar para depurar cadenas de audio antes de entrenar modelos mayores.
- Sistemas embebidos y edge computing: el reducido tamano permite desplegar extraccion de embeddings en dispositivos con recursos limitados, como microcontroladores o Raspberry Pi, siempre que se acepte la precision limitada.
- Deteccion de locutor en corpus de investigacion en chino mandarin: ofrece un punto de partida reproducible para segmentos y comparaciones dentro de CN-Celeb2, con la advertencia de sus EER absolutos elevados.
- Generacion de baseline en benchmarks propios: dado que el autor documenta cifras y protocolo de evaluacion, se puede reproducir la evaluacion de un conjunto propio antes de escalar a modelos de mayor tamano.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible provienen de la trayectoria de entrenamiento sobre CN-Celeb2 y de la evaluacion final del checkpoint. No se han publicado resultados de benchmarks en la informacion disponible para conjuntos externos como VoxCeleb1-O, y la model card advierte explicitamente de que este modelo no debe compararse con sistemas de estado del arte.

| Conjunto / superficie | EER 1 enunciado | EER 3 enunciados | Nota |
|---|---|---|---|
| CN-Celeb2 en dominio, paso 400 | 23,50 % | 19,50 % | Trayectoria de entrenamiento |
| CN-Celeb2 en dominio, paso 1400 | 22,77 % | 19,00 % | Punto de rodilla |
| CN-Celeb2 en dominio, paso 1600 (final) | 21,93 % | 17,50 % | Metrica publicada en la model card |
| Universal Pooled final | 25,68 % | 21,23 % | Metrica pooled entre semillas |

Como referencia contextual, la model card cita que sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan en torno a 0,9 % de EER en VoxCeleb1-O (Desplanques et al., 2020), y sistemas de menos de 1 millon de parametros alrededor del 2 % (Wang et al., EfficientTDNN, 2022). La diferencia de escala de datos (119 hablantes frente a 5.994 hablantes y ~1,1 millones de enunciados) explica la brecha.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2.029.894 parametros en precision FP32 el modelo ocupa del orden de 8 MB en memoria de pesos, por lo que cabe sin dificultad en CPU y en cualquier GPU integrada o dedicada de gama baja.
- GPU recomendadas: innecesaria; el propio autor documento el entrenamiento en una estacion de trabajo con CPU. Cualquier GPU operativa, como RTX 3060 o superior, acelera la inferencia pero no es requisito.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna (RTX 4050 o superior, e incluso GPU integradas).
- Opciones de despliegue: libreria `flaxspeaker` (PyPI), con pesos en SafeTensors o MsgPack para JAX/Flax. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles de forma numerica; por el tamano del modelo y el uso de CPU, la extraccion de embeddings por fragmento de audio de 90 a 180 tramas a 16 kHz deberia ser inferior a un segundo en hardware modesto, pero no se publican cifras concretas.
- Formato de audio esperado: 16 kHz mono con ventana Mel logaritmica de 80 dimensiones y CMVN integrado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | EER (dominio fuente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cn_conformer_small_ge2e` (este) | 2,03 M | 90-180 tramas en entrenamiento | 21,93 % 1-utt / 17,50 % 3-utt (CN-Celeb2) | Apache 2.0 | Hugging Face, `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion | No disponible | ~0,9 % en VoxCeleb1-O | No disponible en la informacion | Referencia de articulo |
| EfficientTDNN (Wang et al., 2022) | < 1 M | No disponible | ~2 % en VoxCeleb1-O | No disponible en la informacion | Referencia de articulo |
| Otros modelos del FlaxSpeaker Ablation Zoo | 55 checkpoints disponibles en el zoo | Varios | Variables segun configuracion | Apache 2.0 | Hugging Face Collection |

La comparativa es problematicamente directa porque los corpus de evaluacion difieren: CN-Celeb2 frente a VoxCeleb1-O. El propio autor aclara que estos checkpoints estan disenados para comparaciones relativas controladas dentro de su benchmark y no como sustitutos de sistemas de estado del arte entrenados en corpus de miles de hablantes.

## Limitaciones y advertencias

- Es un checkpoint de ablacion de proposito academico, no un modelo de produccion. El autor indica explicitamente que, para uso en produccion, se empleen los seis modelos completos de la coleccion principal de FlaxSpeaker.
- El modelo se entreno con solo 119 hablantes y 2.909 enunciados, por lo que su diversidad de hablantes es muy limitada y las tasas de error absolutas son altas (EER en torno al 22 % con un enunciado en dominio).
- La card advierte de que no es una reproduccion a gran escala de los articulos originales, cuyos experimentos se ejecutaron en infraestructura y datos internos de Google.
- Riesgo de sesgo hacia el dominio de entrenamiento: CN-Celeb2 esta formado por hablantes de chino mandarin, por lo que el comportamiento sobre otros idiomas, acentos o condiciones acusticas distintas no esta documentado.
- La ventana de contexto del modelo no se documenta; las pruebas se hicieron con fragmentos de 90 a 180 tramas, y los audios mas largos deberan fragmentarse y agregarse manualmente.
- No hay soporte para cuantizacion documentada, ni versiones GGUF, ONNX, vLLM u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que no es un producto oficialmente soportado por Google y recomienda no usarlo en aplicaciones finales.
- Las metricas tienen incertidumbre: la semianchura del intervalo bootstrap al 95 % es de aproximadamente 0,8 % absoluto, y la variacion entre semillas es de 0,08-0,41 %, por lo que diferencias pequenas entre configuraciones cercanas podrian no ser estadisticamente significativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Articulo GE2E: https://arxiv.org/abs/1710.10467
- Articulo Dr-Vectors: https://arxiv.org/abs/2104.01989
- Articulo ATP: https://arxiv.org/abs/2202.12163
- Articulo PFAS: https://arxiv.org/abs/2203.05642
