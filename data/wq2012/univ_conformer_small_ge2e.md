# wq2012/univ_conformer_small_ge2e

## Resumen

`univ_conformer_small_ge2e` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario `wq2012` dentro de su proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de hablante. El modelo emplea un backbone Conformer de tamano "small" con pooling temporal atento (ATP), se entrena con la funcion de perdida GE2E softmax y produce vectores de 192 dimensiones que se comparan mediante similitud coseno para tareas de verificacion e identificacion de hablante.

Con 2.029.894 parametros de inferencia y un pipeline de `feature-extraction`, esta pensado para entornos con recursos limitados y para comparativas controladas dentro del banco de pruebas de FlaxSpeaker. Es importante senalar que se trata de un checkpoint de ablacion (Tier 1 Controlled Zoo), entrenado sobre un subconjunto de 9.447 enunciados y 381 hablantes procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, no sobre el corpus completo a gran escala, por lo que su EER (en torno al 17,5 % en 1 enunciado y 13,9 % con 3 enunciados) refleja esa limitacion de diversidad de hablantes.

Su relevancia actual reside en la disponibilidad de pesos en formatos safetensors y TFLite, su licencia Apache 2.0 y su utilidad como punto de partida reproducible para experimentos de verificacion de hablante en JAX, aunque no debe confundirse con un modelo de produccion entrenado sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer ("small") con pooling temporal atento (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el frontend usa ventanas de 90 a 180 frames en entrenamiento; no se especifica ventana maxima de inferencia) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, msgpack y TFLite) |
| Idiomas soportados | No aplica (modelo de audio multilingue por datos: ingles, chino y multilingue de VoxCeleb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, flax (msgpack), TFLite |

## Arquitectura y entrenamiento

El modelo se basa en un backbone Conformer de tamano reducido con un modulo de pooling temporal atento (ATP), tomado de un paper de identificacion de idioma y reutilizado aqui para agregar la informacion temporal en un embedding de hablante de 192 dimensiones. La cabeza de entrenamiento es GE2E softmax con centroides leave-one-out exactos (Wan et al., 2018, Eq. 6), y la verificacion en inferencia se realiza con similitud coseno (scorer `cosine`). El frontend de audio es un extractor propio de FlaxSpeaker: log Mel de 80 dimensiones a 16 kHz, VAD por energia a nivel de frame y normalizacion CMVN, que no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo durante 4.600 pasos de gradiente con minibatches de 32 enunciados (8 hablantes x 4 enunciados), equivalentes a unas 15,58 epocas sobre 9.447 enunciados de 381 hablantes, con un calentamiento de 460 pasos, semilla 42 y recortes variables de 90 a 180 frames con mascara de validez exacta. El EER con pooling universal paso de 25,52 % (1 enunciado) / 22,37 % (3 enunciados) en el paso 400 a 17,54 % / 13,87 % en el paso 4.600. La desviacion estandar entre semillas 0-2 es de 0,08-0,41 % absoluto y el intervalo de confianza bootstrap del 95 % (8.000 ensayos) tiene una semi-amplitud de ~0,8 %, lo que acota la precision esperada de esas cifras. Las etiquetas think no aplican a este modelo.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificacion de hablante (comprobar si dos audios pertenecen a la misma persona) mediante similitud coseno.
- Identificacion de hablante (asignar un audio a un hablante de un conjunto cerrado) comparando contra embeddings de referencia.
- Agrupacion y diarizacion basica de segmentos por similitud de embeddings.
- Entrada con VAD integrado por energia, lo que permite trabajar con fragmentos con silencios.
- Inferencia en JAX/Flax, con exportacion disponible a TFLite.
- Capacidades multilingues limitadas a la cobertura de los datos de entrenamiento (ingles, chino y multilingue).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Verificacion de locutor en telefonos o call centers: dado un par de audios de 16 kHz, extraer sus embeddings y aceptar la identidad si la similitud coseno supera un umbral, con un coste de 2 millones de parametros por inferencia.
- Prototipos de autenticacion por voz en dispositivos embebidos: al contar con exportacion TFLite, se puede integrar en aplicaciones moviles o de borde con presupuesto computacional ajustado.
- Diarizacion ligera de reuniones grabadas: segmentar por VAD y agrupar los embeddings resultantes por similitud para separar interlocutores en grabaciones de pocos participantes.
- Investigacion reproducible en JAX: emplear el checkpoint como referencia de ablacion para comparar variantes de pooling (ATP frente a media estadistica) o de funcion de perdida (GE2E frente a Dr-Vectors).
- Filtrado de datos de entrenamiento de ASR: detectar duplicados o hablantes sobrerrepresentados agrupando los embeddings de un corpus antes de entrenar un modelo de reconocimiento.
- Demos academicas de reconocimiento de hablante: al ser un modelo pequeno y con licencia Apache 2.0, sirve para impartir practicas sin depender de pesos propietarios.
- Benchmark interno de pipelines de audio: validar la integracion del frontend de FlaxSpeaker (Mel 80D a 16 kHz, VAD y CMVN) frente a otras librerias de procesamiento.

## Benchmarks y rendimiento

Se han publicado resultados de EER con pooling universal dentro de la model card (evaluacion en 1 y 3 enunciados), aunque no corresponden a benchmarks estandar como VoxCeleb1-O y no se comparan con modelos externos en tabla.

| Metrica | Paso 400 | Paso 4000 | Paso 4600 (final) |
|---|---|---|---|
| EER universal, 1 enunciado | 25,52 % | 17,91 % | 17,54 % |
| EER universal, 3 enunciados | 22,37 % | 13,90 % | 13,87 % |
| Desviacion estandar entre semillas (1-utt EER) | — | — | 0,08-0,41 % absoluto |
| Semi-amplitud IC 95 % bootstrap (8.000 ensayos) | — | — | ~0,8 % |

No se han publicado resultados de benchmarks adicionales (ROC-AUC, min-DCF en VoxCeleb1-O, etc.) en la informacion disponible; las metricas listadas en los tags (EER, min-DCF, ROC-AUC) no aparecen con valores concretos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 2,03 M parametros mas la estructura del frontend Mel; es compatible con CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier CPU moderna. En GPU, incluso integrradas o GTX 1650 en adelante, la latencia por utterance sera minima.
- Cabe en cualquier GPU consumer actual y en dispositivos de borde dado el respaldo TFLite.
- Opciones de despliegue: JAX/Flax nativo con la libreria `flaxspeaker`, TFLite para movil/edge, y carga de `model.safetensors` con cualquier framework que lea ese formato. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a audio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para orientacion, un Conformer small de 2 M parametros procesa tipicamente decenas de utterances por segundo en CPU moderna, pero no se ha publicado una medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | EER publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_conformer_small_ge2e` | 2,03 M | Recortes de 90-180 frames en entrenamiento | 17,54 % (1-utt) / 13,87 % (3-utt) en corpus controlado | Apache 2.0 | Hugging Face, JAX/Flax, TFLite |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20-80 M segun configuracion | VoxCeleb2-dev | ~0,9 % en VoxCeleb1-O | Depende de la reimplementacion | Referencia publicada; implementaciones en SpeechBrain, etc. |
| EfficientTDNN (Wang et al., 2022) | <1 M | VoxCeleb2-dev | ~2 % | Segun implementacion | Articulo cientifico |
| Otros checkpoints de FlaxSpeaker Ablation Zoo (55 modelos) | Variable | Variable | No disponible en esta ficha | Apache 2.0 | Hugging Face Collection de `wq2012` |

La comparativa no es directa: los EER de ECAPA-TDNN y EfficientTDNN corresponden a entrenamientos con miles de hablantes (VoxCeleb2-dev, ~1,1 M utterances, 5.994 hablantes), mientras que este checkpoint se entreno con 381 hablantes y 9.447 utterances. Se incluye solo como referencia de orden de magnitud y para destacar que su proposito es la comparativa relativa dentro del banco de FlaxSpeaker, no la competitividad frente a sistemas industriales.

## Limitaciones y advertencias

- Es un checkpoint de ablacion (Tier 1 Controlled Zoo), no un modelo de produccion; la propia model card remite a los 6 modelos flagship de datos completos de la coleccion FlaxSpeaker para uso real.
- EER mucho mas alta que los sistemas de referencia entrenados con miles de hablantes. La diversidad de hablantes (381) limita la generalizacion a locutores no vistos.
- Sesgos conocidos: la distribucion de los datos (LibriSpeech, CN-Celeb2, VoxCeleb1) condiciona el rendimiento segun idioma, genero, canal y acento; no se documentan analisis de sesgo especificos.
- Riesgo de confusion entre locutores con timbre similar, especialmente en condiciones de ruido o canales diferentes.
- La ventana de inferencia no esta documentada de forma explicita; conviene validar el comportamiento con audios fuera del rango 90-180 frames usado en entrenamiento.
- El frontend de audio es propio de `flaxspeaker` y no es un `AutoFeatureExtractor` de Hugging Face: los pipelines estandar de la libreria `transformers` no funcionaran sin adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no cuenta con soporte oficial de Google y el propio autor lo declara como reimplementacion academica.
- La variabilidad entre semillas (0,08-0,41 % absoluto en EER 1-utt) y el intervalo bootstrap (~0,8 %) implican que diferencias de EER menores a ~1 punto porcentual no son significativas en este corpus.
- No debe utilizarse en aplicaciones de seguridad critica (control de acceso fisico, verificacion forense) sin una evaluacion exhaustiva en el dominio de destino.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (Wan et al., 2018): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (2021): https://arxiv.org/abs/2104.01989
- Paper ATP (2022): https://arxiv.org/abs/2202.12163
- Paper PFAS (2022): https://arxiv.org/abs/2203.05642
