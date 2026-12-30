# wq2012/univ_conformer_base_ge2e

## Resumen

`univ_conformer_base_ge2e` es un modelo de extraccion de embeddings de hablante (speaker verification) implementado en JAX/Flax y distribuido por el autor `wq2012` dentro del proyecto FlaxSpeaker. Concretamente, se trata de un checkpoint de ablacion de la "Tier 1 Controlled Zoo", entrenado no para uso en produccion sino para generar tablas comparativas controladas en el paper asociado a la libreria.

Arquitectura Conformer de tamano `base` con pooling temporal atento (ATP) y objetivo de entrenamiento GE2E softmax, produce embeddings de 256 dimensiones con los que se calcula similitud coseno para verificar si dos fragmentos de audio pertenecen al mismo hablante. Cuenta con 4.551.558 parametros de inferencia y fue entrenado sobre un corpus controlado de 381 hablantes y 9.447 utterances procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible en JAX para comparar arquitecturas y funciones de perdida de reconocimiento de hablante, no como sustituto de sistemas como ECAPA-TDNN entrenados a gran escala. El autor advierte explicitamente que no es un producto oficial de Google y que las cifras de EER obtenidas (17,90 % en escenario 1-utt) estan acotadas por la baja diversidad del corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`base`) con pooling temporal atento (ATP) |
| Parametros totales | 4.551.558 (inferencia: encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrenado con recortes variables de 90 a 180 frames (audio de 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponibles (modelo independiente del idioma; depende del idioma de los datos de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y msgpack nativo de Flax (`flax_model.msgpack`) |
| Dimension del embedding | 256 |
| Funcion de perdida | GE2E softmax (Wan et al. 2018, Ec. 6, centroides exactos leave-one-out) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel natural-log de 80 dimensiones a 16.000 Hz + VAD por energia + CMVN (`flaxspeaker.AudioFrontend`) |
| Libreria | `flaxspeaker` (JAX/Flax) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo combina un backbone Conformer con una cabeza de pooling temporal atento (ATP) tomada de un trabajo de identificacion de idioma (arXiv:2202.12163). La representacion resultante es un vector de 256 dimensiones que se compara con similitud coseno, opcionalmente mediante esquemas de scoring derivados de PFAS (arXiv:2203.05642) y Dr-Vectors (arXiv:2104.01989). El entrenamiento usa la perdida GE2E softmax con centroides leave-one-out exactos, con mini-batches de 32 utterances (8 hablantes x 4 utterances).

El regimen de entrenamiento consistio en 4.600 pasos de gradiente con un calentamiento de 460 pasos, equivalente a aproximadamente 15,58 epocas sobre 9.447 utterances de 381 hablantes, con semilla 42 y ejecutado en una estacion de trabajo con CPU. Los datos provienen de LibriSpeech, CN-Celeb2 y VoxCeleb1 en un subconjunto controlado (menos de 25 utterances por hablante). El frontend procesa audio a 16 kHz con recortes variables entre 90 y 180 frames y una mascara de validez exacta.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones para verificacion e identificacion.
- Speaker verification mediante similitud coseno entre dos embeddings.
- Speaker recognition (clasificacion sobre un conjunto conocido de hablantes) usando los embeddings como caracteristicas.
- Procesamiento de audio multilingue a traves de un frontend Mel natural-log de 80 dimensiones con VAD por energia.
- Inferencia en JAX/Flax con libreria dedicada (`flaxspeaker`).
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni vision.

## Casos de uso

- Validacion reproducible de arquitecturas: usar este checkpoint como referencia controlada en JAX para comparar cambios de backbone o de pooling frente a configuraciones equivalentes del ablation zoo.
- Control de acceso por voz en entornos de laboratorio: registrando un embedding de referencia por usuario y verificando con similitud coseno, adecuado por su bajo coste computacional y ligereza (4,55 M de parametros).
- Estudios academicos de perdida y pooling: evaluar el efecto de GE2E softmax frente a otras funciones de perdida (e.g. Dr-Vectors, PFAS) manteniendo constante el resto del pipeline en JAX.
- Deteccion de reaparicion de hablante en corpus de investigacion: generar embeddings para pilas de audio de LibriSpeech, CN-Celeb2 y VoxCeleb y agruparlos por similitud coseno.
- Benchmark de infraestructura JAX/Flax: medir throughput de inferencia en CPU/GPU con un modelo pequeno como carga de trabajo de referencia en pipelines de investigacion.
- Prototipo de diarizacion ligera: usar los embeddings como punto de partida para clustering de segmentos de hablante en experimentos docentes o de investigacion.
- Complemento para analisis de sesgo en reconocimiento de hablante: comparar tasas de error entre dominios (ingles, chino, condiciones de VoxCeleb) y documentar el efecto de un corpus de entrenamiento pequeno.

## Benchmarks y rendimiento

Resultados reportados en la model card (Universal Pooled EER, datos del ablation zoo):

| Configuracion | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 25,20 % | 22,27 % |
| Paso 4000 (rodilla) | 18,30 % | 14,63 % |
| Paso 4600 (final) | 17,90 % | 14,40 % |

Referencia del propio autor (orientativa, no medida sobre este checkpoint): sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan ~0,9 % de EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas de menos de 1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022). No se han publicado en la informacion disponible otros benchmarks como MMLU, HumanEval o GSM8K, que no aplican a un modelo de speaker verification.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa menos de 100 MB en pesos en punto flotante (arquitectura de 4,55 M de parametros); cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: practicamente cualquier GPU moderna; incluso NVIDIA GeForce RTX 4090/RTX 3060 con holgura amplia. Funciona tambien en CPU, de hecho el checkpoint fue entrenado en una estacion de trabajo con CPU.
- Cabe en GPU consumer: si, cualquier GPU con 1 GB o mas de VRAM, y en CPU.
- Opciones de despliegue: libreria `flaxspeaker` (JAX/Flax) como via principal; no hay version ONNX ni GGUF publicada, por lo que vLLM, llama.cpp, Ollama y TGI no aplican directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: ~0,1 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_base_ge2e` (este) | 4,55 M | Recortes de 90-180 frames a 16 kHz | 17,90 % (1-utt) en el split controlado de 381 hablantes | Apache 2.0 | Hugging Face + FlaxSpeaker |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20-22 M | Utterances completas de VoxCeleb1-O | ~0,9 % en VoxCeleb1-O | No disponible en la informacion | Disponible en repositorios de referencia (SpeechBrain, etc.) |
| EfficientTDNN (<1 M) (Wang et al., 2022) | <1 M | Utterances de VoxCeleb1-O | ~2 % en VoxCeleb1-O | No disponible en la informacion | Publicado en paper |
| Resto del Ablation Zoo de FlaxSpeaker | Variable (~55 modelos) | Similar al de este checkpoint | Reportes comparables en el zoo | Apache 2.0 | Hugging Face (coleccion `flaxspeaker-ablation-zoo`) |

Las cifras de EER no son directamente comparables porque las referencias de ECAPA-TDNN y EfficientTDNN se evaluan en VoxCeleb1-O completo (5.994 hablantes y ~1,1 M utterances en entrenamiento), mientras que este checkpoint se evalua en un split controlado de 381 hablantes con <=25 utterances por hablante.

## Limitaciones y advertencias

- Checkpoint de ablacion, no de produccion: el autor indica explicitamente que debe usarse el zoo de 6 flagships de FlaxSpeaker para produccion.
- Entrenamiento limitado: 4.600 pasos, ~15,58 epocas sobre 9.447 utterances y 381 hablantes, con semilla 42, frente a los corpora de miles de hablantes usados en sistemas SOTA.
- EER absolutos elevados (17,90 % 1-utt, 14,40 % 3-utt) acotados por la diversidad del corpus de entrenamiento.
- No es un producto oficial de Google; es una reimplementacion desde cero basada en papers publicados.
- El frontend es propio de `flaxspeaker.AudioFrontend`, no un `AutoFeatureExtractor` de Hugging Face, por lo que no encaja en los pipelines estandar del Hub sin adaptacion.
- Sin datos publicados sobre sesgos por genero, edad, acento o idioma; la naturaleza del corpus de entrenamiento (mezcla de ingles, chino y VoxCeleb) puede introducir sesgos de dominio no medidos.
- No hay estimaciones de robustez a ruido, codecs o canales reales en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero sin obligacion de soporte ni garantias del autor.
- El aviso del autor indica que el checkpoint se distribuye para reproducir las tablas de ablacion del paper, no para aplicaciones criticas.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_conformer_base_ge2e
- Repositorio GitHub de FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
