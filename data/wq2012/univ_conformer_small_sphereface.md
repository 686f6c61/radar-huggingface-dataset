# wq2012/univ_conformer_small_sphereface

## Resumen

`univ_conformer_small_sphereface` es un modelo de extraccion de embeddings de voz (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Conformer de tamano pequeno con pooling temporal atento (ATP) y un objetivo de entrenamiento SphereFace, y produce representaciones de 192 dimensiones que se comparan mediante similitud coseno para tareas de verificacion e identificacion de locutor.

Con 2.029.892 parametros de inferencia (encoder y cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento), es un checkpoint de ablacion de la "Tier 1 Controlled Zoo" del proyecto, entrenado sobre un subconjunto controlado de 9.447 enunciados de 381 locutores procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1. El autor indica explicitamente que no es una reproduccion a gran escala de los resultados de los papers originales, sino un checkpoint convergido para comparaciones relativas controladas dentro del benchmark FlaxSpeaker.

Su relevancia ahora es practica: ofrece un modelo de verificacion de locutor ligero, con licencia Apache 2.0 y pesos en safetensors, util para experimentacion reproducible en JAX/Flax y para prototipos de sistemas de biometria de voz o diarizacion donde no se dispone de infraestructura para modelos de cientos de miles de parametros entrenados sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `small`) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye el clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana fija de tokens; entrenado con recortes variables de 90 a 180 frames y frontend de 80 mel a 16 kHz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre audio, no sobre texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de tamano `small` con pooling temporal atento (`atp`), una cabeza de scoring por similitud coseno y un objetivo de entrenamiento SphereFace. La dimension de salida del embedding es de 192. El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino `flaxspeaker.AudioFrontend`: 80 dimensiones de Mel en escala logaritmica natural a 16.000 Hz, con VAD a nivel de frame basado en energia y normalizacion CMVN.

El entrenamiento se realizo durante 4.600 pasos de gradiente con lotes de 64 enunciados (8 locutores x 4 enunciados), lo que equivale a aproximadamente 31,16 epocas sobre 9.447 enunciados de 381 locutores (hasta 25 enunciados por locutor) procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, con semilla 42 y sobre una estacion de trabajo con CPU. El autor documenta una progresion del EER agrupado universal: 26,93 % (1 enunciado) y 24,17 % (3 enunciados) en el paso 400; 14,59 % y 10,90 % en el paso 4.000; y 14,20 % y 11,07 % en el paso final 4.600. Se aplico un margen de seguridad de 2 epocas y un calentamiento de 460 pasos. Los recortes de entrenamiento fueron variables entre 90 y 180 frames con mascara de validez exacta (`variable_length_training: true`).

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones para verificacion e identificacion.
- Verificacion de locutor mediante similitud coseno entre embeddings.
- Identificacion de locutor mediante comparacion contra un conjunto de embeddings de referencia.
- Entrenado con objetivo SphereFace para separacion angular de clases de locutor.
- Pooling temporal atento (ATP) para agregar informacion a lo largo del tiempo.
- Frontend de audio integrado con deteccion de actividad de voz (VAD) por energia y CMVN.
- No soporta generacion de texto, razonamiento, codigo ni vision: es un modelo de representacion de audio.
- No dispone de soporte documentado de tool calling ni de agentes.
- Capacidades multilingues no disponibles como dato; el modelo procesa audio independientemente del idioma.

## Casos de uso

- Verificacion de locutor en aplicaciones de control de acceso: el modelo genera un embedding de 192 dimensiones por cada fragmento de audio y compara la similitud coseno contra el embedding de referencia del usuario registrado; su tamano de 2 M de parametros permite ejecutarlo en entornos con recursos limitados.
- Identificacion de hablante en grabaciones cortas: permite clasificar un segmento de audio contra un catalogo de embeddings de referencia, util en herramientas de transcripcion que necesitan etiquetar quien habla.
- Diarizacion basica en entornos controlados: combinando los embeddings con un algoritmo de clustering se pueden separar turnos de habla de distintos locutores en reuniones o entrevistas.
- Prototipado de pipelines de biometria de voz en investigacion: al estar implementado en JAX/Flax y liberado con Apache 2.0, sirve como base reproducible para comparar tecnicas de pooling, objetivos de perdida o frontends de audio.
- Validacion de tecnicas de aprendizaje profundo en audio: el checkpoint forma parte del FlaxSpeaker Ablation Zoo, por lo que puede usarse para reproducir tablas de ablacion controladas sin depender de infraestructura propietaria.
- Sistemas de deteccion de fraude o suplantacion como componente inicial: comparar embeddings de una llamada frente a un locutor registrado permite marcar coincidencias o discrepancias, siempre como senal auxiliar y no como unica decision.
- Experimentacion educativa en JAX/Flax: el codigo y los pesos permiten estudiar de forma practica el entrenamiento de modelos Conformer y funciones de perdida angulares sobre audio.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al EER agrupado universal (Universal Pooled EER) durante el entrenamiento, no a tablas comparativas con otros modelos:

| Metrica | Paso 400 | Paso 4.000 | Paso 4.600 (final) |
|---|---|---|---|
| Universal Pooled EER, 1 enunciado | 26,93 % | 14,59 % | 14,20 % |
| Universal Pooled EER, 3 enunciados | 24,17 % | 10,90 % | 11,07 % |

El autor indica que la desviacion estandar entre semillas 0-2 en EER agrupado de 1 enunciado es de 0,08 a 0,41 % absoluto, y que el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semi-anchura de aproximadamente 0,8 %. No se han publicado resultados de benchmarks estandar como VoxCeleb1-O completo, MMLU o HumanEval, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2.029.892 parametros, los pesos en precision completa ocupan aproximadamente 8 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no hay requisitos especificos; el entrenamiento documentado se realizo en CPU, y la inferencia es viable en CPU y en GPU convencionales.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual, asi como en CPU.
- Opciones de despliegue: la libreria oficial es `flaxspeaker` (JAX/Flax) instalable desde PyPI; los pesos estan en safetensors y Flax Msgpack. No hay informacion sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de embeddings de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_conformer_small_sphereface` | 2.029.892 | Audio 16 kHz, recortes de 90-180 frames en entrenamiento | EER agrupado 1-utt 14,20 % en su corpus controlado de 381 locutores | Apache 2.0 | Hugging Face |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion proporcionada | Audio | EER ~0,9 % en VoxCeleb1-O completo | No disponible | No disponible |
| EfficientTDNN (Wang et al., 2022) | Menos de 1 M | Audio | EER ~2 % en VoxCeleb1-O completo | No disponible | No disponible |

La comparacion directa no es valida: los modelos ECAPA-TDNN y EfficientTDNN fueron entrenados sobre VoxCeleb2-dev (5.994 locutores, aproximadamente 1,1 M de enunciados), mientras que este checkpoint usa un corpus controlado de 381 locutores y hasta 25 enunciados por locutor. El propio autor advierte que los checkpoints de este zoo no deben considerarse estado del arte, sino herramientas de comparacion relativa.

## Limitaciones y advertencias

- El EER absoluto esta acotado por la diversidad de locutores del corpus de entrenamiento (381 locutores), muy inferior a los miles de locutores de los benchmarks industriales.
- Es un checkpoint de ablacion de la Tier 1 Controlled Zoo, no un modelo de produccion; para produccion el autor remite a los seis modelos "flagship" de la coleccion principal FlaxSpeaker.
- Sesgos conocidos no disponibles; el corpus combina LibriSpeech, CN-Celeb2 y VoxCeleb1, lo que puede introducir sesgos de dominio y de idioma no cuantificados.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la verificacion de locutor, especialmente con audio de baja calidad o fuera de dominio.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`) y no un `AutoFeatureExtractor` de Hugging Face, lo que impide usar directamente las utilidades estandar del ecosistema Transformers.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y declara que no es un producto oficialmente soportado de Google.
- No se han documentado cuantizaciones oficiales ni tiempos de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_sphereface
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper de referencia citado en los tags: https://arxiv.org/abs/2612.45261
