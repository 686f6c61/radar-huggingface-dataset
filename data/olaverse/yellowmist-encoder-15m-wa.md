# olaverse/YellowMIST-Encoder-15M-WA

## Resumen

YellowMIST-Encoder-15M-WA es un codificador (encoder) de texto de caracteres de tamano muy reducido, desarrollado por olaverse, disenado especificamente para ajuste fino (fine-tuning) en tareas de procesamiento de texto en dispositivo (on-device). Cubre 25 lenguas de Africa Occidental escritas en alfabeto latino, incluyendo yoruba, hausa, ibo, ewe, wolof y criollo, entre otras. Con 15.017.168 parametros (60 MB en fp32), su proposito no es generar texto sino etiquetarlo o corregirlo: deteccion de code-switching, segmentacion de palabras, autocorreccion, restauracion de marcas tonales, puntuacion y mayusculas, o NER de pequena escala.

La arquitectura es inusual para un modelo de este tamano: el preset `dew-1-enc-hybrid` de la familia Dew combina 4 capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida en ambos sentidos) con 2 capas de atencion, cada una con un bloque feed-forward SwiGLU denso. El modelo opera a nivel de caracteres (puntos de codigo NFC), por lo que no requiere tokenizador y maneja cualquier ortografia o marca tonal de su script. Entrena con objetivo de caracteres enmascarados sobre 8.000 millones de caracteres del corpus YellowMIST.

Su relevancia actual reside en la combinacion de un coste computacional minimo (apto para movil y edge) con una cobertura linguistica poco habitual: 25 lenguas africanas, muchas de ellas con menos de un millon de caracteres de texto disponible, donde los modelos multilingues convencionales rinden mal por fragmentacion de tokenizador. Es un modelo base para fine-tuning, no un modelo listo para produccion por si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid`: 6 capas (4 Gated DeltaNet bidireccionales + 2 de atencion), SwiGLU denso por capa, hidden size 320 |
| Parametros totales | 15.017.168 |
| Parametros activos | No aplica (modelo denso; los presets MoE "Nap" de Dew no se usan en YellowMIST) |
| Longitud de contexto | 512 caracteres en entrenamiento; admite texto mas largo en inferencia |
| Tipos de cuantizacion | int8 mencionado (unos 15 MB), aunque el fichero no esta exportado todavia; fp32 disponible (60 MB) |
| Idiomas soportados | 25: bam, ber, dag, dyu, eng, ewe, fon, fuf, fuv, hau, ibo, kab, kbp, kea, kri, mos, nzi, pcm, shi, sus, tiv, twi, wol, yal, yor (todos en script latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); exportacion a ONNX disponible via la libreria `yellowmist` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida poco comun en el rango de 15M: cuatro capas de Gated DeltaNet, un mecanismo de memoria lineal de tamano fijo derivado de Mamba2 con regla delta (Yang, Kautz y Hatamizadeh, 2024), configuradas de forma bidireccional, mas dos capas de atencion convencional. Cada capa incorpora un bloque feed-forward SwiGLU denso. El hidden size es 320. El primer token del texto es una etiqueta de idioma con el formato `<|lang:xxx_Xxxx|>`. El entrenamiento usa los kernels de flash-linear-attention sobre GPU.

El objetivo es de caracteres enmascarados: se ocultan spans de 3 caracteres en el 15% de las posiciones y el modelo los reconstruye. Los datos proceden de texto web y de chat del corpus YellowMIST, filtrado por licencia, con 2.210 millones de caracteres unicos en este grupo linguistico. El entrenamiento total fue de 8.000 millones de caracteres en 122.070 pasos de 128 x 512. Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento para evitar dominancia. En un piloto de 3 semillas sobre datos de Africa Occidental, esta arquitectura supero a un encoder transformer del mismo tamano en todas las pruebas (caracteres enmascarados 65,89 frente a 64,43; restauracion de marcas 82,89 frente a 82,44; F1 de puntuacion 36,67 frente a 34,33; F1 de mayusculas 59,07 frente a 57,07), con diferencias superiores a la dispersion entre semillas.

## Capacidades

- Relleno de caracteres enmascarados (tarea `fill-mask`), con un 68,5% de acierto en documentos no vistos.
- Restauracion de marcas diacriticas y tonales: 83,3% de palabras correctas de media en 11 lenguas con sonda de fine-tuning.
- Prediccion de puntuacion (F1 40,4) y de mayusculas (F1 60,2) tras ajuste fino corto.
- Deteccion de code-switching entre las 25 lenguas cubiertas.
- Segmentacion de palabras (word boundaries) mediante ajuste fino.
- Reconocimiento de entidades nombradas (NER) de pequena escala.
- Procesamiento a nivel de caracteres: no necesita tokenizador y tolera cualquier ortografia o marca tonal del script latino.
- Etiquetado de idioma por token de texto (`<|lang:xxx_Xxxx|>`).
- No genera texto: es un encoder bidireccional de etiquetado y correccion.

## Casos de uso

- Autocorreccion y restauracion de tonos en yoruba, hausa o ibo: tras un fine-tuning breve con `train.finetune_punct` o las sondas de restauracion, el modelo repone diacriticos y marcas tonales en texto escrito sin ellos, con un 83,3% de palabras correctas de media. Util para normalizar entradas de usuario en apps de mensajeria.
- Puntuacion y mayusculas automaticas en transcripciones de voz: el modelo inserta puntuacion (F1 40,4) y capitaliza (F1 60,2) texto sin formato procedente de ASR, mejorando la legibilidad en chats y subtitulos.
- Deteccion de code-switching en redes sociales: clasifica que fragmentos de un mensaje estan en yoruba, ingles o pcm (criollo nigeriano), lo que permite enrutar contenido al modelo o al corrector adecuado.
- Segmentacion de palabras para lenguas sin separacion consistente: genera fronteras de palabra que alimentan indices de busqueda o analizadores morfologicos en lenguas como el ewe o el twi.
- NER ligero en dispositivo: etiqueta nombres propios y entidades en textos cortos dentro de una app movil, sin conexion, gracias a sus 15 MB en int8 y su contexto de 512 caracteres.
- Normalizacion de texto para pipelines de datos: como paso previo en la construccion de corpus de lenguas africanas, restaura tonos y puntuacion antes de indexar o entrenar modelos mayores.
- Corrector ortografico embebido: al operar sobre caracteres, detecta y rellena caracteres erroneos en cualquier variante ortografica de la lengua, sin depender de un vocabulario fijo.

## Benchmarks y rendimiento

Resultados sobre documentos reservados (nunca vistos en entrenamiento), por idioma:

| Idioma | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| eng_Latn | 85,5 | – | 55,8 | 84,8 | 1.160M |
| hau_Latn | 82,7 | 99,6 | 43,8 | 81,6 | 302M |
| yor_Latn | 76,9 | 77,0 | 56,3 | 54,4 | 294M |
| ibo_Latn | 81,7 | 95,7 | 42,5 | 71,8 | 292M |
| kab_Latn | 82,1 | 94,5 | 81,9 | 93,9 | 65M |
| ber_Latn | 88,9 | – | 84,0 | 96,4 | 35M |
| ewe_Latn | 64,3 | 89,6 | 42,7 | 21,0 | 6M |
| wol_Latn | 58,8 | 91,8 | 30,7 | 43,6 | 13M |
| twi_Latn | 59,9 | 92,2 | 26,1 | 60,4 | 6M |
| bam_Latn | 67,6 | 98,1 | 47,1 | 73,3 | 7M |
| pcm_Latn | 77,0 | – | 48,0 | 80,8 | 5M |
| kea_Latn | 57,3 | 77,8 | 24,3 | 16,2 | 8M |
| fon_Latn | 64,9 | – | – | – | <1M |
| dyu_Latn | 63,5 | – | – | – | <1M |
| fuv_Latn | 62,2 | – | 17,3 | 42,5 | 12M |
| shi_Latn | 53,1 | – | 42,1 | 39,5 | 2M |
| mos_Latn | 49,9 | – | – | – | <1M |
| tiv_Latn, nzi_Latn, kri_Latn, dag_Latn, kbp_Latn, sus_Latn, yal_Latn | – | – | – | – | <1M |

Medias globales: caracteres enmascarados 68,5%; restauracion de marcas 83,3%; F1 puntuacion 40,4; F1 mayusculas 60,2. El guion (–) indica que no se ejecuto la sonda o que la lengua tiene menos de 1M de caracteres y su conjunto de test es demasiado pequeno para una puntuacion estable.

## Requisitos de hardware

- VRAM para inferencia: menos de 1 GB en fp32 (60 MB de pesos mas activaciones y overhead); aproximadamente 15 MB de pesos en int8 cuando se exporte esa cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en una RTX 3060, RTX 4090 o incluso en CPU. Para fine-tuning, una GPU con 8-16 GB es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas; tambien en movil y dispositivos edge tras conversion a ONNX o int8.
- Opciones de despliegue: libreria `yellowmist` (recomendada, con exportacion a ONNX para `ym.register`), transformers con el paquete `dew-lm[hf]` que registra la arquitectura Dew, y exportacion a ONNX para inferencia en dispositivo.
- Latencia y throughput: no se han publicado cifras concretas; por el tamano (15M de parametros) se espera inferencia en milisegundos en CPU y sub-milisegundo en GPU para secuencias de 512 caracteres, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-WA | 15M | 512 caracteres | 25 lenguas de Africa Occidental | Apache 2.0 | Encoder de caracteres hibrido (DeltaNet + atencion) |
| Encoder transformer de 15M (referencia del piloto) | 15M | no disponible | mismos datos del piloto | no disponible | Encoder transformer clasico |
| Modelos multilingues tipo mBERT / XLM-R | 100M-500M+ | 512 tokens | 100+ idiomas | MIT / varias | Tokenizador subword; cobertura escasa de lenguas africanas |

La comparacion directa con el encoder transformer de referencia procede del piloto del autor: sobre los mismos datos y pasos, el hibrido Dew supera al transformer en caracteres enmascarados (65,89 frente a 64,43), restauracion de marcas (82,89 frente a 82,44), F1 de puntuacion (36,67 frente a 34,33) y F1 de mayusculas (59,07 frente a 57,07). Frente a mBERT o XLM-R, la ventaja es de eficiencia (15M frente a cientos de millones de parametros) y de tratamiento a nivel de caracteres, que evita la fragmentacion de tokenizador en lenguas de bajos recursos; no hay benchmarks cruzados publicados con esos modelos.

## Limitaciones y advertencias

- Es un modelo base para fine-tuning: sin ajuste fino no resuelve tareas de produccion por si mismo.
- No genera texto: es un encoder de etiquetado y correccion, no un modelo de lenguaje generativo.
- Contexto de 512 caracteres en entrenamiento; textos mas largos requieren troceado y pueden degradar la coherencia entre fragmentos.
- Cobertura desigual: varias lenguas (tiv, nzi, kri, dag, kbp, sus, yal) tienen menos de 1M de caracteres y no alcanzan puntuaciones estables; los resultados en ewe, wolof, twi o kea son claramente inferiores a los de hausa o kabyle.
- La restauracion de marcas solo aplica a lenguas con diacriticos o tonos; en ingles o bereber no se evaluo.
- Riesgo de alucinacion en el relleno de caracteres: el modelo puede insertar caracteres plausibles pero incorrectos en spans ambiguos, especialmente en lenguas de bajos recursos.
- Sesgos derivados del corpus web y de chat: posible sobrerrepresentacion de registros informales y de variedades urbanas.
- La cuantizacion int8 esta anunciada pero el fichero no esta exportado todavia; solo hay pesos fp32 en safetensors.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al corpus de entrenamiento.
- Requiere el paquete `dew-lm[hf]` para cargar la arquitectura en transformers puro; sin el, la carga falla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-WA
- Repositorio Dew: https://github.com/Olaverse-Labs/dew
- Documentacion de la libreria yellowmist: https://olaverse-labs.github.io/yellowmist/
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
