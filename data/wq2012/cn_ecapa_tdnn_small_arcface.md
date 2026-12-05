# wq2012/cn_ecapa_tdnn_small_arcface

## Resumen

`cn_ecapa_tdnn_small_arcface` es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Implementa una arquitectura ECAPA-TDNN en su variante "small" con pooling atencional `asp` y funcion de perdida ArcFace, reimplementada desde cero en JAX/Flax a partir de los papers publicados (GE2E, Dr-Vectors, ATP y PFAS), sin usar codigo ni datos propietarios. El modelo no es un producto oficial de Google, aunque las tecnicas que reimplementa provienen de esa linea de investigacion.

El modelo resuelve la tarea de verificacion e identificacion de locutor: dado un fragmento de audio, produce un vector de 192 dimensiones que representa la identidad vocal, comparable mediante similitud coseno. Esta pensado como checkpoint de referencia dentro de un benchmark controlado de FlaxSpeaker, no como sistema de produccion a gran escala.

Su relevancia es doble: por un lado, demuestra que es posible reimplementar en JAX/Flax los algoritmos de reconocimiento de locutor de referencia usando solo publicaciones cientificas; por otro, ofrece un punto de comparacion reproducible y ligero (1,69 M de parametros) para experimentos de investigacion. El entrenamiento se realizo sobre un subconjunto de CN-Celeb2 (119 locutores, 2.909 enunciados), por lo que sus metricas absolutas no son comparables a los sistemas entrenados sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante `small`), pooling temporal `asp`, perdida ArcFace |
| Parametros totales | 1.690.176 (safetensors); 1.684.416 en inferencia (encoder + cabeza de scoring, sin pesos de clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; audio con recortes variables de U(90, 180) frames durante entrenamiento |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (el modelo es agnostico al contenido linguistico; se entreno sobre CN-Celeb2, corpus en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` y `flax_model.msgpack` (parametros nativos Flax) |
| Dimension del embedding | 192 |
| Frontend de audio | Mel de 80 dimensiones en log natural a 16 kHz, VAD por energia a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Scorer de verificacion | Similitud coseno |
| Libreria | `flaxspeaker` (PyPI), JAX/Flax |

## Arquitectura y entrenamiento

El modelo es una ECAPA-TDNN en configuracion `small`: una red convolucional temporal con bloques de agregacion de estadisticas, seguida de un pooling atencional (`asp`) que colapsa la secuencia temporal en un unico vector de 192 dimensiones. Sobre ese embedding se aplica una cabeza ArcFace con margen angular, cuyo margen se calienta linealmente durante los primeros 250 pasos (`margin_warmup_steps`) antes de fijarse en el valor objetivo. La verificacion en inferencia se realiza con similitud coseno entre embeddings.

El entrenamiento se ejecuto durante 1.800 pasos de gradiente con mini-batches de 64 enunciados (8 locutores x 4 enunciados), aproximadamente 39,60 epocas sobre 2.909 enunciados de 119 locutores de CN-Celeb2, en una estacion de trabajo con CPU y semilla 42. Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta, y el checkpoint publicado corresponde a esa configuracion (`variable_length_training: true`). La huella de perdida en el paso 0 reproduce el valor archivado (8,6025), lo que confirma la reproducibilidad del pipeline. No se documenta RLHF, DPO ni ajuste fino adicional; el modelo se entrena de forma supervisada con la perdida de clasificacion ArcFace.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio de voz.
- Verificacion de locutor (1:1) mediante similitud coseno entre embeddings.
- Identificacion de locutor (1:N) por comparacion contra una galeria de embeddings.
- Agrupacion y diarizacion basica de hablantes usando los embeddings como caracteristica.
- Frontend de audio integrado: Mel de 80 dimensiones, VAD por energia y CMVN, sin dependencia de un feature extractor de Hugging Face.
- Implementacion nativa en JAX/Flax, compatible con aceleracion en GPU/TPU mediante el ecosistema JAX.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio-texto: es un modelo puramente de representacion de audio.

## Casos de uso

- Verificacion de identidad por voz en entornos controlados: comparar el embedding de una muestra con el de referencia del usuario mediante similitud coseno; adecuado por su tamano reducido y su naturaleza determinista.
- Benchmark de investigacion en reconocimiento de locutor: sirve como linea base reproducible (semilla 42, huella de paso 0 verificada) para comparar variantes de arquitectura o de perdida dentro de FlaxSpeaker.
- Prototipado de sistemas de autenticacion biometrica: el modelo cabe en CPU y permite iterar rapidamente sobre umbrales de EER y minDCF antes de escalar a corpus mayores.
- Diarizacion de reuniones en pequenos grupos: agrupar segmentos de audio por similitud de embeddings para separar intervenciones de pocos hablantes.
- Filtrado y limpieza de corpus de voz: detectar duplicados o segmentos del mismo locutor en datasets de entrenamiento mediante similitud entre embeddings.
- Investigacion en JAX/Flax: al ser una reimplementacion limpia y pequena, sirve como material didactico para estudiar ECAPA-TDNN, pooling atencional y ArcFace en un framework funcional.
- Evaluacion comparativa de frontends de audio: permite medir el impacto de VAD, CMVN y recortes de longitud variable en las metricas de verificacion.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de dominio interno (CN-Celeb2) y de un subconjunto de 10 locutores de VoxCeleb1-O, no del conjunto completo. Se presentan tal cual, sin extrapolacion:

| Metrica | 1-utt | 3-utt |
|---|---|---|
| EER en CN-Celeb2, paso 400 | 20,60 % | 15,20 % |
| EER en CN-Celeb2, paso 1600 (knee) | 17,87 % | 13,60 % |
| EER en CN-Celeb2, paso 1800 (final) | 17,63 % | 13,00 % |
| EER en CN-Celeb2, Universal Pooled final | 17,32 % | 12,83 % |

La desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8.000 remuestreos tiene una semianchura de aproximadamente 0,8 %. La model card incluye tambien `eval_results.json` con EER, minDCF, ROC-AUC e intervalos bootstrap, y una evaluacion sobre un subconjunto de 10 locutores de VoxCeleb1-O, pero no se reproducen aqui sus valores por no estar detallados en la informacion disponible. Como referencia externa, los sistemas ECAPA-TDNN publicados entrenados sobre VoxCeleb2-dev alcanzan alrededor del 0,9 % de EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y los sistemas de menos de 1 M de parametros alrededor del 2 % (Wang et al., EfficientTDNN, 2022); estas cifras corresponden a corpus y presupuestos de entrenamiento muy superiores.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en FP32 para los 1,69 M de parametros, mas el buffer de activaciones del frontend de audio; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte JAX (RTX 3060 o superior, A100, H100); el modelo se entreno en CPU, por lo que la inferencia en CPU es viable.
- Cabe en GPU consumer: si, en todas las generaciones recientes; tambien en CPU para cargas por lotes pequenas.
- Opciones de despliegue: `flaxspeaker` (PyPI) con JAX/Flax; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cn_ecapa_tdnn_small_arcface` (este) | 1,69 M | audio 16 kHz, recortes 90-180 frames | 17,63 % (1-utt) / 13,00 % (3-utt) en CN-Celeb2 | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN original (Desplanques et al., 2020) | ~20 M (estimado, no confirmado en la informacion) | audio 16 kHz | ~0,9 % en VoxCeleb1-O completo | no disponible | pesos no publicados oficialmente |
| EfficientTDNN (Wang et al., 2022) | <1 M | audio 16 kHz | ~2 % en VoxCeleb1-O | no disponible | no disponible en la informacion |

La comparacion no es homogenea: los dos sistemas de referencia se entrenaron sobre VoxCeleb2-dev (5.994 locutores, ~1,1 M enunciados), mientras que este checkpoint usa 119 locutores y 2.909 enunciados. Las diferencias de EER reflejan principalmente la diversidad de locutores del corpus de entrenamiento, no solo la arquitectura.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementacion independiente basada unicamente en papers publicados.
- Entrenado sobre un corpus pequeno (119 locutores, 2.909 enunciados de CN-Celeb2); el EER absoluto esta acotado por la diversidad de locutores y no es comparable a sistemas industriales.
- El corpus de entrenamiento es en chino; el rendimiento en otros idiomas o acentos no esta documentado.
- Riesgo de sesgo por la composicion del corpus: puede degradarse con locutores fuera de la distribucion de CN-Celeb2 (edad, genero, canal, ruido).
- El modelo produce embeddings, no texto: no genera explicaciones ni puntuaciones calibradas; los umbrales de decision deben ajustarse por aplicacion.
- La verificacion depende de la calidad del frontend (VAD y CMVN); audio ruidoso o segmentos muy cortos pueden producir embeddings poco fiables.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio objetivo antes de produccion.
- No se documentan cuantizaciones ni formatos portables tipo GGUF/ONNX, lo que limita su despliegue fuera del ecosistema JAX/Flax.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/cn_ecapa_tdnn_small_arcface
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
