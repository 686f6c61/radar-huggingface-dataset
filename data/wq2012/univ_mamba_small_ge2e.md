# wq2012/univ_mamba_small_ge2e

## Resumen

`univ_mamba_small_ge2e` es un modelo de extracción de embeddings de locutor (feature-extraction para verificación e identificación de hablante) desarrollado por `wq2012` dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). Con 1.028.674 parámetros de inferencia (encoder más cabeza de scoring) y una salida de 192 dimensiones, el modelo convierte audio a 16 kHz en un vector de embedding comparable mediante similitud coseno.

La arquitectura combina un backbone Mamba en configuración `small` con pooling temporal atento (`asp`) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos. El frontend de audio es un extractor propio de 80 dimensiones de Mel logarítmico natural a 16 kHz con VAD a nivel de trama y CMVN, implementado en `flaxspeaker.AudioFrontend`, no en un `AutoFeatureExtractor` de Hugging Face.

Es relevante ahora por su carácter abierto (licencia Apache-2.0, pesos en SafeTensors y Msgpack) y por su utilidad como checkpoint de referencia convergido en un corpus controlado de 381 locutores (9.447 enunciados de LibriSpeech, CN-Celeb2 y VoxCeleb1), pensado para comparaciones relativas dentro del benchmark FlaxSpeaker y no como modelo de estado del arte. El autor advierte explícitamente que no es un producto oficial de Google y que no reproduce a gran escala los resultados de los papers originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (`small`) con pooling temporal atento (`asp`) |
| Parametros totales | 1.028.674 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada en tramas de audio; ventana variable `U(90, 180)` tramas durante entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

Otras especificaciones: dimensión de salida 192; objetivo GE2E softmax; scorer de verificación por similitud coseno; frontend de 80 dimensiones Mel logarítmico natural a 16.000 Hz con VAD por energía y CMVN; biblioteca `flaxspeaker >= 0.9.0`.

## Arquitectura y entrenamiento

El modelo usa un backbone Mamba (modelo de espacio de estados) en tamaño `small`, seguido de un pooling temporal atento (`asp`, adaptado del paper de ATP sobre identificación de idioma en streaming) que agrega la secuencia temporal en un vector de 192 dimensiones. El entrenamiento emplea la pérdida GE2E softmax descrita en Wan et al. 2018 (ecuación 6) con centroides leave-one-out exactos, y la verificación se realiza por similitud coseno entre embeddings. El checkpoint incluye además las cabezas Dr-Vector y PFAS mencionadas en la model card.

El entrenamiento se realizó durante 4.600 pasos de gradiente con mini-batches de 32 enunciados (8 locutores x 4 enunciados), equivalentes a unas 15,58 épocas sobre un conjunto controlado de 9.447 enunciados y 381 locutores procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, con semilla 42 y un margen de seguridad de dos épocas. Los recortes de audio fueron variables en `U(90, 180)` tramas con máscara de validez exacta. El EER universal agrupado progresó de 26,36 % (1 enunciado) y 23,50 % (3 enunciados) en el paso 400 a 19,57 % y 16,57 % en el paso 4.600, lo que indica convergencia sobre este corpus reducido.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de locutor (misma persona o no) mediante similitud coseno entre embeddings.
- Identificación de locutor por comparación contra una galería de embeddings.
- Scoring con las cabezas GE2E, Dr-Vector y PFAS incluidas en el checkpoint.
- Funcionamiento en modalidad multi-enunciado (métricas reportadas para 1 y 3 enunciados).
- Preprocesado de audio integrado: 80 dimensiones Mel logarítmico natural, VAD por energía y CMVN.
- No soporta generación de texto, tool calling, agentes, visión ni audio-a-texto: es exclusivamente un modelo de feature extraction de audio.

## Casos de uso

- Verificación de identidad en llamadas: comparar el embedding del audio entrante con el del locutor registrado mediante similitud coseno para autenticación de voz.
- Identificación de hablante en grabaciones: generar embeddings de segmentos de audio y asignarlos al locutor más cercano de una galería conocida.
- Diarización asistida: extraer embeddings por segmento para agrupar por similitud coseno en un pipeline de clustering de hablantes.
- Detección de locutor no autorizado en grabaciones de reuniones: comparar cada tramo contra un conjunto de locutores permitidos y marcar desviaciones.
- Benchmark de referencia para investigación: servir de checkpoint controlado (381 locutores, 9.447 enunciados) para comparar variantes de backbone o de pérdida dentro de FlaxSpeaker.
- Prototipado de biometría de voz en entornos JAX/Flax: integrar `flaxspeaker` directamente en pipelines existentes sin cambiar de framework.
- Evaluación reproducible de métricas de reconocimiento de locutor: reproducir EER, minDCF y ROC-AUC con las métricas y los intervalos bootstrap incluidos en `eval_results.json`.
- Filtrado de calidad de datos de audio: usar embeddings para detectar duplicados o inconsistencias de locutor en corpus propios.

## Benchmarks y rendimiento

Resultados de evaluación disponibles en la model card (corpus controlado, 381 locutores, semilla 42):

| Metrica | 1 enunciado | 3 enunciados |
|---|---|---|
| EER universal agrupado (paso 400) | 26,36 % | 23,50 % |
| EER universal agrupado (paso 4000) | 19,94 % | 16,33 % |
| EER universal agrupado (paso 4600, final) | 19,57 % | 16,57 % |

Otros datos reportados: desviación estándar entre semillas 0-2 del EER agrupado con 1 enunciado de 0,08-0,41 % absoluto; semiancho del intervalo de confianza bootstrap al 95 % con 8.000 ensayos de aproximadamente 0,8 %. También se incluyen minDCF, ROC-AUC y una evaluación sobre un subconjunto de 10 locutores de VoxCeleb1-O en `eval_results.json`, sin cifras publicadas en la model card.

Como referencia del autor (orientativa, no resultados de este modelo): sistemas ECAPA-TDNN entrenados con VoxCeleb2-dev alcanzan aproximadamente 0,9 % EER en VoxCeleb1-O, y sistemas con menos de 1 millón de parámetros alrededor de 2 % (EfficientTDNN, 2022).

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 1.028.674 parámetros, los pesos ocupan unos pocos MB en FP32 y menos aún en precisión reducida.
- GPU recomendadas: cualquier GPU con soporte JAX, incluidas NVIDIA A100 o H100 para lotes grandes; también funciona en CPU (el propio checkpoint se entrenó en una estación de trabajo CPU).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual (RTX 3090, RTX 4090) y en equipos sin GPU dedicada.
- Opciones de despliegue: biblioteca `flaxspeaker >= 0.9.0` sobre JAX/Flax; carga desde Hugging Face Hub o directorio local; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un extractor de embeddings de audio).
- Latencia y throughput: no disponibles. El coste de cálculo lo dominan el frontend de audio y la operación de Mamba sobre secuencias de 90-180 tramas.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Licencia | Observaciones |
|---|---|---|---|---|
| `wq2012/univ_mamba_small_ge2e` | 1.028.674 | 192-dim, coseno, GE2E | Apache-2.0 | Corpus controlado de 381 locutores; EER agrupado final 19,57 % (1 utt) / 16,57 % (3 utt) |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion | Embedding de locutor | No disponible en la informacion | Referencia del autor: ~0,9 % EER en VoxCeleb1-O entrenado con VoxCeleb2-dev |
| EfficientTDNN (Wang et al., 2022) | Menos de 1 millón | Embedding de locutor | No disponible en la informacion | Referencia del autor: ~2 % EER según la model card |

La comparación directa de EER no es homogénea: el modelo de wq2012 se entrenó con 381 locutores frente a los miles de locutores de los sistemas de referencia, por lo que los EER absolutos no son comparables.

## Limitaciones y advertencias

- El autor declara explícitamente que no es un producto oficial de Google y que la implementación se hizo desde cero a partir de papers publicados, sin código ni datos propietarios.
- Es un checkpoint convergido sobre un corpus reducido (381 locutores, 9.447 enunciados), no una reproducción a gran escala de los resultados de los papers; los EER absolutos están limitados por la diversidad de locutores de entrenamiento.
- Rendimiento esperado muy inferior al de sistemas industriales entrenados con miles de locutores (VoxCeleb2-dev, ~1,1 millones de enunciados, 5.994 locutores).
- Recomendado para comparaciones relativas dentro del benchmark FlaxSpeaker, no para producción biométrica sin evaluación previa en el dominio objetivo.
- Riesgo de degradación con idiomas, condiciones acústicas o canales no representados en LibriSpeech, CN-Celeb2 y VoxCeleb1.
- No se documentan sesgos específicos, pero el sesgo de los datasets de entrenamiento (mayormente inglés y chino, grabaciones de internet) es un riesgo plausible que debe evaluarse.
- El frontend de audio propio (`flaxspeaker.AudioFrontend` con Mel de 80 dimensiones, VAD y CMVN) no es un `AutoFeatureExtractor` de Hugging Face, por lo que usar el modelo fuera de la biblioteca `flaxspeaker >= 0.9.0` requiere reimplementar el preprocesado de forma exacta.
- La licencia Apache-2.0 permite uso comercial; no obstante, las condiciones de los datasets de entrenamiento (LibriSpeech, CN-Celeb2, VoxCeleb1) deben revisarse antes de un despliegue comercial.
- No hay información sobre cuantizaciones, latencia ni requisitos de hardware documentados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_mamba_small_ge2e
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
