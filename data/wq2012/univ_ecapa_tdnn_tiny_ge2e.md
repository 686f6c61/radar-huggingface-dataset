# wq2012/univ_ecapa_tdnn_tiny_ge2e

## Resumen

`univ_ecapa_tdnn_tiny_ge2e` es un modelo de extraccion de embeddings de locutor (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Se trata de una reimplementacion desde cero en JAX/Flax de los algoritmos GE2E, Dr-Vectors, ATP y PFAS publicados en la literatura academica, sin codigo ni datos propietarios. Su funcion es convertir un fragmento de audio en un vector de 128 dimensiones que permite comparar voces mediante similitud coseno, lo que posibilita tareas de verificacion de identidad y agrupamiento de hablantes.

El modelo emplea una arquitectura ECAPA-TDNN en variante `tiny` con pooling temporal ASP (attentive statistics pooling) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos. Cuenta con 626.722 parametros de inferencia (629.600 segun los metadatos del Hub) y acepta audio a 16 kHz con un frontend de 80 dimensiones Mel logaritmicas, VAD por energia y CMVN.

Es relevante ahora por su extrema ligereza —menos de 1 millon de parametros, ejecutable incluso en CPU— y su licencia Apache 2.0, que facilita integraciones en produccion. No obstante, el autor advierte explicitamente de que se trata de un checkpoint de benchmark entrenado sobre un corpus controlado de solo 381 locutores (9.447 enunciados), no de un modelo de estado del arte comparable a sistemas entrenados con VoxCeleb2-dev, por lo que su uso debe ser en comparaciones relativas controladas y no en despliegues de biometria de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante tiny) con pooling temporal ASP |
| Parametros totales | 626.722 (inferencia: encoder + scoring head); 629.600 segun metadatos del Hub |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana variable U(90,180) tramas en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en float de safetensors y msgpack) |
| Idiomas soportados | no disponible (multilingue por los corpora de entrenamiento: LibriSpeech en ingles, CN-Celeb2 en chino y VoxCeleb1 en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |
| Dimension del embedding | 128 |
| Frontend de audio | 80-dim log-Mel a 16 kHz + VAD por energia + CMVN |
| Funcion de verificacion | similitud coseno |
| Libreria | flaxspeaker >= 0.9.0 |

## Arquitectura y entrenamiento

El modelo sigue la familia ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation in Time Delayed Neural Networks), una red convolucional temporal con atencion de canal que procesa el espectrograma log-Mel para producir un embedding de locutor. El pooling temporal emplea ASP (attentive statistics pooling), y el objetivo de optimizacion durante el entrenamiento es GE2E softmax con centroides leave-one-out exactos (formula 6 de Wan et al. 2018). El autor referencia tambien las ideas de Dr-Vectors (decision residual networks), ATP (attentive temporal pooling) y PFAS (parameter-free attentive scoring), repurposiziendo cabeceras de otros trabajos para la tarea de speaker recognition.

El entrenamiento se realizo con 4.600 pasos de gradiente, batch de 32 enunciados (8 locutores x 4 enunciados), un calentamiento de 460 pasos, y aproximadamente 15,58 epocas sobre un conjunto controlado de 9.447 enunciados de 381 locutores procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1. Se utilizaron recortes de longitud variable U(90,180) tramas y una mascara de validez exacta. La ejecucion se realizo en una estacion de trabajo con CPU y semilla 42. La EER ponderada universal evoluciono de 27,24% (1-utt) y 23,37% (3-utt) en el paso 400 a 17,80% (1-utt) y 14,20% (3-utt) en el paso 4.600. La desviacion estandar entre semillas en la EER ponderada (1-utt) es de 0,08-0,41 puntos absolutos, con un intervalo de confianza bootstrap del 95% de +/-0,8 puntos en 8.000 pruebas. El autor subraya que es un checkpoint de corpus pequeno, no una reproduccion a escala de los resultados publicados sobre VoxCeleb2-dev.

## Capacidades

- Extraccion de embeddings de locutor de 128 dimensiones para verificacion de identidad (1:1) y reconocimiento (1:N).
- Puntuacion por similitud coseno entre embeddings, adecuada para comparaciones por pares.
- Capacidad multilingue limitada a los corpora de entrenamiento (ingles y chino).
- No es un modelo generativo: no produce texto, codigo, matematicas ni vision.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento ni de etiquetas think.
- No dispone de capacidades de audio generativo ni transcripcion.
- Compatible con el pipeline `feature-extraction` de Hugging Face.

## Casos de uso

- Verificacion de identidad en aplicaciones de acceso controlado: el modelo produce el embedding del fragmento de audio del usuario y la aplicacion compara la similitud coseno con el embedding almacenado de su perfil, permitiendo aceptar o rechazar la solicitud en funcion de un umbral calibrado con el minDCF del modelo.
- Agrupamiento (clustering) de grabaciones de reuniones: extraer embeddings por tramo y aplicar clustering basado en coseno permite separar quien habla en grabaciones multi-locutor, aprovechando los 128 dimensiones compactas para almacenar y procesar miles de segmentos en CPU.
- Diarizacion ligera de llamadas telefonicas: por su tamano inferior a 1 millon de parametros, se puede desplegar en infraestructura sin GPU para etiquetar segmentos de conversacion y añadir metadatos de locutor a los registros de atencion al cliente.
- Deteccion de suplantacion o duplicidad en plataformas de contenido de audio: comparar el embedding del emisor frente a un indice vectorial de perfiles ya registrados permite marcar subidas repetidas por el mismo locutor no declarado.
- Benchmark y validacion de pipelines de reconocimiento de locutor: el modelo esta disenado como referencia controlada dentro de FlaxSpeaker (mismo corpus, misma semilla, margen de seguridad de +2 epocas), por lo que es util para comparar experimentalmente preprocesado, cuantizacion o variantes de scoring manteniendo las demas variables fijas.
- Experimentacion academica y ensenanza: el modelo puede servir como punto de partida para reproducir en JAX/Flax el flujo completo GE2E + ECAPA-TDNN y para ejecutar comparativas relativas sin depender de modelos cerrados.
- Prototipos en dispositivos de borde: con menos de 1 millon de parametros y una ventana de audio de 16 kHz, puede ejecutarse en Raspberry Pi o portatiles sin GPU para tareas de deteccion de cambio de hablante.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion proporcionada son los de la evaluacion multi-dominio del propio checkpoint (procedentes de `eval_results.json`, citados en la model card). Se expresan como EER ponderada universal sobre el corpus de 381 locutores, no sobre VoxCeleb1-O completo.

| Metrica | Valor |
|---|---|
| EER ponderada 1-utt (paso 400, referencia) | 27,24% |
| EER ponderada 3-utt (paso 400, referencia) | 23,37% |
| EER ponderada 1-utt (paso 4000, rodilla) | 18,48% |
| EER ponderada 3-utt (paso 4000, rodilla) | 14,37% |
| EER ponderada 1-utt (paso 4600, final) | 17,80% |
| EER ponderada 3-utt (paso 4600, final) | 14,20% |
| Desviacion entre semillas 0-2, EER 1-utt | 0,08 - 0,41 puntos absolutos |
| Intervalo bootstrap 95% (8.000 pruebas) | +/-0,8 puntos |
| Referencia orientativa publicada: ECAPA-TDNN full sobre VoxCeleb1-O | ~0,9% EER (Desplanques et al., 2020) |
| Referencia orientativa publicada: sistemas sub-1M sobre VoxCeleb1-O | ~2% EER (Wang et al., EfficientTDNN, 2022) |

No se han encontrado resultados de MMLU, HumanEval, GSM8K ni de tareas de texto porque el modelo no las cubre. Para las metricas exactas de minDCF y ROC-AUC con intervalos de confianza, el autor remite al archivo `eval_results.json` incluido en el repositorio, y a un subconjunto de 10 locutores de VoxCeleb1-O.

## Requisitos de hardware

- Inferencia en CPU viable: con 626.722 parametros y embeddings de 128 dimensiones, el modelo entra ampliamente en cualquier procesador moderno; el autor lo entreno y evaluo en una estacion de trabajo con CPU.
- VRAM estimada para inferencia en GPU: no disponible de forma explicita; por el tamano de los pesos (inferior a 1 millon de parametros), ocuparia del orden de pocos MB en precision completa, extremadamente inferior a cualquier GPU consumer.
- GPU recomendadas: no se requieren; el modelo cabe en cualquier GPU consumer (RTX 3050 o superior) y en aceleradores de borde.
- Opciones de despliegue: el modelo usa la libreria `flaxspeaker >= 0.9.0` (JAX/Flax) y se distribuye con `model.safetensors` y `flax_model.msgpack`. No se indica soporte para vLLM, TGI, llama.cpp ni Ollama en la informacion disponible.
- Nota de compatibilidad: el frontend de audio es `flaxspeaker.AudioFrontend` y no es un `AutoFeatureExtractor` de Hugging Face, por lo que hay que usar la propia libreria para preprocesar el audio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_ecapa_tdnn_tiny_ge2e` (este) | 626.722 | audio 16 kHz, ventana variable; embedding 128 dim | 17,80% EER 1-utt / 14,20% EER 3-utt en corpus de 381 locutores | Apache 2.0 | Hugging Face, GitHub, PyPI (flaxspeaker) |
| ECAPA-TDNN full (Desplanques et al., 2020) | no disponible en la informacion proporcionada | audio 16 kHz; embedding 192 dim en el paper original | ~0,9% EER en VoxCeleb1-O | no disponible | implementaciones publicas en SpeechBrain y otros |
| EfficientTDNN sub-1M (Wang et al., 2022) | sub-1M (cifra exacta no disponible) | audio 16 kHz | ~2% EER en VoxCeleb1-O | no disponible | solo en literatura, no se apunta repo |
| FlaxSpeaker variantes de mayor tamano (familia del mismo autor) | no disponible | audio 16 kHz | no disponible | Apache 2.0 (presumible por la coleccion) | coleccion FlaxSpeaker en Hugging Face |

Comparacion cualitativa: el checkpoint aqui descrito es entre 5 y 10 veces menos preciso que las referencias publicadas sobre VoxCeleb1-O, y la diferencia se explica por la diversidad de locutores (381 frente a 5.994 en VoxCeleb2-dev) y por el presupuesto de entrenamiento. Para comparaciones relativas de variantes dentro del mismo benchmark FlaxSpeaker, el modelo es valido; para despliegues reales de biometria, no es competitivo.

## Limitaciones y advertencias

- Las metricas absolutas estan acotadas por la diversidad de locutores del corpus de entrenamiento (381) frente a los miles usados en sistemas industriales; la EER de 17,80% es muy superior a la de sistemas ECAPA-TDNN en VoxCeleb1-O (~0,9%).
- El propio autor declara que el modelo no es un producto oficial de Google y que la reimplementacion se hizo unicamente a partir de papers publicados; los experimentos de los papers originales no se reprodujeron a escala.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la verificacion por coseno si se utiliza con umbrales no calibrados.
- Sesgos de idioma: el entrenamiento cubre ingles (LibriSpeech, VoxCeleb1) y chino (CN-Celeb2); no hay garantia de rendimiento para otros idiomas.
- Limitacion de contexto: la longitud maxima de audio no esta especificada; en entrenamiento se usaron recortes de 90 a 180 tramas, por lo que audios mucho mas largos requeriran particionado y agregacion de embeddings.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, al ser un modelo de biometria de bajo rendimiento, no se recomienda para decisiones de alta exigencia legal o de seguridad.
- La cadena de dependencias requiere `flaxspeaker >= 0.9.0`; no hay integracion directa con `AutoModel` ni con `AutoFeatureExtractor` de Hugging Face.
- El repositorio ocupa 0.0 GB (muy pequeño) y tiene 76 descargas y 0 likes en el momento de la ultima actualizacion; comunidad nula, por lo que el soporte depende del autor.
- Metricas de robustez frente a ruido, canal telefonico, edad, genero y revote no estan publicadas en la informacion proporcionada.
- La metrica de EER del checkpoint debe compararse siempre con la misma configuracion de frontend y recortes; cambios en VAD o CMVN pueden alterar significativamente los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_ecapa_tdnn_tiny_ge2e
- Coleccion FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS (Parameter-Free Attentive Scoring): https://arxiv.org/abs/2203.05642
