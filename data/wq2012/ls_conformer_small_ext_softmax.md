# wq2012/ls_conformer_small_ext_softmax

## Resumen

FlaxSpeaker `ls_conformer_small_ext_softmax` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de hablante publicados en articulos academicos (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Conformer de tamano pequeno (2,03 M de parametros de inferencia), pooling temporal atentivo (ATP) y una cabeza de clasificacion entrenada con una variante de Extended-Set Softmax, y produce vectores de 192 dimensiones para verificacion e identificacion de hablante mediante similitud coseno.

Su relevancia es metodologica mas que de rendimiento absoluto: se trata de un checkpoint de ablacion ("Tier 1 Controlled Zoo") entrenado sobre un subconjunto controlado de LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.400 pasos, pensado para comparaciones relativas dentro del benchmark de FlaxSpeaker y para validar la libreria en entornos sin infraestructura propietaria. No es un modelo de estado del arte: el propio autor advierte que la diversidad de hablantes limita su EER absoluto frente a sistemas industriales entrenados con VoxCeleb2-dev.

Al estar implementado integramente en JAX/Flax con pesos en safetensors y licencia Apache 2.0, resulta util como referencia reproducible para investigacion en verificacion de hablante y para desplegar pipelines ligeros de diarizacion o autenticacion por voz en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal ATP y cabeza de clasificacion Extended-Set Softmax |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; entrenamiento con recortes variables de U(90, 180) frames y mascara de validez exacta |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre LibriSpeech, audio en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria flaxspeaker, JAX/Flax) |

Especificaciones adicionales: dimension del embedding de salida 192, scorer de verificacion por similitud coseno, frontend de audio de 80 dimensiones Mel-log natural a 16.000 Hz con VAD por energia a nivel de frame y CMVN (no es un `AutoFeatureExtractor` de Hugging Face), pipeline `feature-extraction`, 164 descargas y 0 likes en el Hub.

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer de tamano small con temporal pooling atentivo (ATP), una cabeza de pooling repurposada del paper de identificacion de idioma en streaming (arXiv:2202.12163). La funcion de perdida es una variante propia de FlaxSpeaker del Extended-Set Softmax: mezcla al 50 % de row-softmax y al 50 % de extended-set con un desplazamiento de logit de -log N, que no coincide exactamente con la Eq. 2 del paper original. La verificacion se realiza por similitud coseno sobre embeddings de 192 dimensiones.

El entrenamiento se hizo desde cero en JAX/Flax usando solo los papers publicados, sin codigo ni datos propietarios, y se ejecuto en una estacion de trabajo CPU con semilla 42: 2.400 pasos de gradiente con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), aproximadamente 13,27 epocas sobre 5.788 enunciados de LibriSpeech (232 hablantes), con warmup de 240 pasos y un margen de seguridad de 2 epocas. No se menciona RLHF/DPO ni datos adicionales de CN-Celeb o VoxCeleb en el entrenamiento de este checkpoint, aunque aparecen como datasets etiquetados en el repositorio. La trayectoria de EER in-domain en LibriSpeech paso de 24,90 % (1-utt) / 22,20 % (3-utt) en el paso 400 a 14,00 % / 9,20 % en el paso 2.400 (Universal Pooled final: 22,32 % / 18,23 %). La desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones para tareas de verificacion (speaker verification) e identificacion (speaker recognition).
- Scoring por similitud coseno para decidir si dos fragmentos de audio pertenecen al mismo hablante.
- Pooling temporal atentivo (ATP) que agrega informacion a lo largo de la secuencia, adecuado para enunciados de longitud variable.
- Frontend propio de audio: 80 Mel-log a 16 kHz con VAD por energia y CMVN.
- Entrenamiento con recortes de longitud variable U(90, 180) frames y mascara de validez exacta, lo que permite procesar audios de duracion heterogenea.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni vision.
- Capacidades multilingues no disponibles: el entrenamiento se limito a LibriSpeech (ingles).

## Casos de uso

- Verificacion de identidad por voz en aplicaciones de acceso: se extrae el embedding del audio de enrolamiento y se compara por coseno con el del audio de prueba; el modelo es pequeno (2,03 M de parametros) y puede correr en CPU para autenticacion en dispositivos edge.
- Diarizacion ligera de reuniones: segmentar un audio por turnos de habla usando VAD y agrupar los embeddings resultantes por similitud coseno para separar interlocutores en grabaciones de pocos participantes.
- Deteccion de locutor en pipelines de transcripcion: etiquetar cada segmento de una transcripcion con un identificador de hablante para mejorar la legibilidad de notas de reunion o actas.
- Investigacion y ablaciones reproducibles: el checkpoint forma parte del FlaxSpeaker Ablation Zoo (55 modelos) y sirve para comparar variantes de backbone, pooling y funcion de perdida bajo un presupuesto de entrenamiento controlado.
- Validacion de la libreria FlaxSpeaker en JAX: util como caso de prueba de la API `flaxspeaker` (AudioFrontend, modelos, evaluacion) en entornos sin GPU y sin datos propietarios.
- Filtrado de audio por hablante en conjuntos de datos: descartar o separar grabaciones de un mismo locutor antes de construir corpus de entrenamiento o evaluacion.
- Prototipado de sistemas de control de calidad de locucion: comprobar si dos clips de una misma sesion de grabacion corresponden al locutor esperado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| EER in-domain LibriSpeech, 1-utt (paso 2.400) | 14,00 % |
| EER in-domain LibriSpeech, 3-utt (paso 2.400) | 9,20 % |
| EER Universal Pooled, 1-utt (final) | 22,32 % |
| EER Universal Pooled, 3-utt (final) | 18,23 % |
| EER in-domain en el paso 400 (referencia) | 24,90 % (1-utt) / 22,20 % (3-utt) |
| Desviacion estandar entre semillas 0-2 (pooled 1-utt) | 0,08-0,41 % absoluto |
| Semianchura del CI bootstrap al 95 % (8.000 ensayos) | ~0,8 % |

El autor cita como orientacion que los sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020) y los sistemas de menos de 1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022). Estas cifras no son comparables directamente con este checkpoint, que se entrena sobre 232 hablantes con <= 25 enunciados por hablante. No se han publicado resultados de benchmarks adicionales (min-DCF, ROC-AUC) en la informacion disponible, aunque las metricas EER, min-DCF y ROC-AUC aparecen declaradas en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 2,03 M de parametros, mas el coste de activaciones del Conformer small para recortes de 90-180 frames; no se han publicado cifras exactas.
- GPU recomendadas: no disponible; el checkpoint se entreno en una estacion de trabajo CPU, por lo que cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) es sobrada para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte JAX/CUDA, y tambien en CPU.
- Opciones de despliegue: JAX/Flax con la libreria `flaxspeaker` (PyPI) y pesos safetensors; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings de audio de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrenamiento | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_ext_softmax` (este) | 2,03 M | Recortes U(90, 180) frames; 232 hablantes, 5.788 enunciados | 14,00 % / 9,20 % (1-utt / 3-utt, in-domain) | Apache 2.0 | Hugging Face, libreria flaxspeaker |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion | Entrenado en VoxCeleb2-dev (5.994 hablantes, ~1,1 M enunciados) | ~0,9 % en VoxCeleb1-O | No disponible | No disponible |
| EfficientTDNN (Wang et al., 2022) | < 1 M | No disponible | ~2 % | No disponible | No disponible |

La comparacion debe interpretarse con cautela: los sistemas ECAPA-TDNN y EfficientTDNN usan corpus de entrenamiento ordenes de magnitud mayores, por lo que sus EER no son directamente equiparables a los de este checkpoint de ablacion. Otras variantes del propio FlaxSpeaker Ablation Zoo (55 modelos) son los comparadores naturales para este modelo.

## Limitaciones y advertencias

- Checkpoint de ablacion, no de produccion: el autor indica explicitamente que para uso en produccion se consulten los 6 modelos flagship entrenados con datos completos de la coleccion principal de FlaxSpeaker.
- Diversidad de hablantes muy limitada: 232 hablantes y <= 25 enunciados por hablante, lo que acota el EER absoluto y puede degradar gravemente el rendimiento fuera del dominio de LibriSpeech.
- Entrenamiento solo en ingles: no hay datos que respalden su uso con hablantes o audios en otros idiomas.
- No es un producto oficial de Google; es una reimplementacion desde cero basada en papers, con desviaciones documentadas respecto a ellos (incluida la funcion de perdida, que no coincide con la Eq. 2 del paper original).
- Riesgo de sobreajuste al corpus de 232 hablantes y de mala calibracion del umbral de coseno fuera de dominio.
- El frontend de audio es parte de la libreria `flaxspeaker` y no un `AutoFeatureExtractor` de Hugging Face, lo que anade una dependencia de codigo para usar el modelo.
- No se han publicado datos sobre sesgos, min-DCF, ROC-AUC ni evaluaciones fuera de dominio en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el autor no ofrece soporte oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_ext_softmax
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper de referencia del modelo (arxiv:2612.45261): https://arxiv.org/abs/2612.45261
