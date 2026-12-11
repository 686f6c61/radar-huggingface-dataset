# thisisisheanesu/doomsday-spoiler-shield-lite

## Resumen

Doomsday Spoiler Shield: Lite es un clasificador de texto en ingles de 5,1 millones de parametros, entrenado desde cero mediante destilacion, que puntua si una publicacion de redes sociales revela contenido de una pelicula (spoiler) frente a especulacion, expectacion o conversacion ordinaria. Lo desarrolla el autor independiente thisisisheanesu como herramienta no oficial no afiliada a Marvel ni Disney, dentro del proyecto Doomsday Spoiler Shield.

El modelo es la variante "Lite" del proyecto, disenada como respaldo para dispositivos lentos y funciones edge: el fichero int8 ocupa 5,2 MB y puntua una publicacion de 32 tokens en pocos milisegundos en onnxruntime-web. Se destila del fine-tune de SmolLM2-360M del mismo proyecto y se distribuye en formato ONNX (int8 y fp32), lo que facilita su despliegue en navegador y en entornos serverless.

La relevancia actual reside en su perfil de coste: un clasificador binario de dos logits, con umbrales calibrados a tasas de falsos positivos del 1 % y del 5 %, que permite filtrar spoilers en tiempo real sin infraestructura de GPU. Su vocabulario de 7.259 piezas y su ventana maxima de 256 tokens lo acotan a publicaciones cortas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 4 capas, anchura 256, 4 cabezas, feed-forward 1.024 |
| Parametros totales | 5,1 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens como maximo |
| Tipos de cuantizacion | int8 dinamico (5,2 MB) y fp32 (20,4 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | cc0-1.0 |
| Formato de pesos | ONNX (`onnx/model_int8.onnx`, `onnx/model_fp32.onnx`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder compacto de 4 capas con anchura 256, 4 cabezas de atencion y una capa feed-forward de 1.024, con vocabulario de 7.259 piezas y un maximo de 256 tokens por entrada. El tokenizador usa 7.000 piezas de bytes (de 2 a 15 bytes) sobre UTF-8 con coincidencia codiciosa mas larga; los ids 0 a 255 son bytes, 256 es PAD, 257 es CLS, 258 es el marcador de mascara y desde 259 van las piezas. El vocabulario de piezas se aprendio de los comentarios de las peliculas de entrenamiento y no contiene comentarios completos. La salida son dos logits: el logit 0 indica "revela algo menor o mayor" (la puntuacion principal) y el logit 1 indica "revela algo mayor" (auxiliar, con peso 0,5).

El entrenamiento parte de las etiquetas suaves del fine-tune de SmolLM2-360M sobre 160.000 comentarios sin etiquetar de las peliculas de entrenamiento, con tasa de aprendizaje 5e-4 (rejilla 5e-4 y 1e-3), mejor paso 2.808 de 3.750 y una GPU A10G durante unos 3 minutos. Las etiquetas originales las genero un profesor de pesos abiertos, Qwen/Qwen3.6-35B-A3B-FP8 (Apache 2.0), leyendo cada comentario con el titulo y la fecha de estreno de la pelicula; un segundo profesor, microsoft/phi-4 (MIT), etiqueto un subconjunto de 5.000 comentarios para medir la concordancia. Se etiquetaron 36.040 comentarios de desarrollo (27.560 de entrenamiento y 8.480 de ajuste) y 7.000 de validacion, estratificados por pelicula, tipo de hilo y longitud, con sobremuestreo de comentarios cortos. Antes del entrenamiento se enmascararon los nombres de la lista del proyecto y el titulo de la pelicula, sustituyendolos por el token `ENTITY`, para que el modelo aprenda que dice el comentario y no que nombres contiene. Entrenado directamente sobre las 27.560 etiquetas del profesor, la misma arquitectura alcanzo AUC 0,809.

## Capacidades

- Clasificacion binaria de texto: puntua si una publicacion revela contenido de una pelicula (logit 0) y si revela contenido mayor (logit 1, auxiliar).
- Deteccion de spoilers frente a expectacion, especulacion o conversacion ordinaria, con umbrales calibrados a tasas de falsos positivos del 1 % y del 5 %.
- Inferencia en navegador y en funciones edge mediante onnxruntime-web, con entradas `input_ids` y `attention_mask` int64 de forma [batch, tokens] y salida `logits` float32 [batch, 2].
- Procesamiento por lotes de tamano 1 sin padding; requiere un preprocesado concreto (Unicode NFC, eliminacion de URL, colapso de espacios y sustitucion de nombres por `ENTITY`).
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible.

## Casos de uso

- Filtrado de spoilers en comunidades de cine: el modelo puntua cada comentario y, con el umbral "Careful" (1 % de falsos positivos), oculta el 23,8 % de los spoilers, el 1,5 % de la conversacion inofensiva sobre la pelicula y el 0,8 % de las publicaciones no relacionadas.
- Moderacion en tiempo real en el navegador: al ejecutarse en onnxruntime-web con un fichero int8 de 5,2 MB, puede integrarse en la propia pagina del foro para ocultar contenido antes de renderizarlo, sin enviar el texto a un servidor.
- Funciones edge y serverless: su tamano y su latencia de pocos milisegundos para 32 tokens permiten desplegarlo en funciones ligeras con limites estrictos de memoria.
- Etiquetado previo en pipelines de moderacion: como primera etapa de bajo coste que descarta el ruido y deja solo las publicaciones candidatas a revision humana o a un modelo mayor.
- Extensiones de navegador o clientes de redes sociales: filtrado local de hilos y comentarios de peliculas recientes sin infraestructura de GPU.
- Investigacion sobre deteccion de spoilers: linea base reproducible y ligera (semilla 20261210, umbrales publicados y checksums) para comparar tecnicas de destilacion en clasificacion de contenido.

## Benchmarks y rendimiento

Resultados sobre 5 peliculas de Marvel de validacion no usadas en entrenamiento, ajuste ni umbrales, frente a las etiquetas del profesor y promediados por pelicula (macro):

| Metrica | Valor |
|---|---|
| AUC (modelo) | 0,866 |
| AUC (fichero ONNX int8) | 0,8663 |
| AUC dentro de comentarios sobre la pelicula | 0,835 |
| AUC entrenando sobre etiquetas del profesor (misma arquitectura) | 0,809 |

Umbrales y comportamiento con los umbrales publicados:

| Fichero | Careful (1 %) | Balanced (5 %) |
|---|---|---|
| `onnx/model_int8.onnx` | 1,9896 | 0,3599 |
| `onnx/model_fp32.onnx` | 1,9844 | 0,3516 |

| Modo | Spoilers ocultados | Conversacion inofensiva ocultada | Publicaciones no relacionadas ocultadas |
|---|---|---|---|
| Lite Careful | 23,8 % | 1,5 % | 0,8 % |
| Lite Balanced | 57,6 % | 10,6 % | 4,6 % |

La diferencia media entre las puntuaciones int8 y fp32 es de 0,008 logits.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el fichero int8 pesa 5,2 MB y el fp32 20,4 MB.
- GPU recomendadas: no requiere GPU; el entrenamiento se hizo en una unica A10G durante unos 3 minutos.
- Cabe en cualquier GPU de consumo e incluso en CPU y en navegador; no se necesita GPU dedicada.
- Opciones de despliegue: onnxruntime (Python) y onnxruntime-web (navegador o Node.js); el repositorio incluye ejemplos de uso y ayudas de preprocesado.
- Latencia y throughput: pocos milisegundos para una publicacion de 32 tokens en onnxruntime-web; no se publican cifras de throughput para lotes mayores (el modelo esta pensado para lote 1 sin padding).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencias del propio proyecto, el modelo se destila del fine-tune de SmolLM2-360M y usa como profesores Qwen/Qwen3.6-35B-A3B-FP8 (Apache 2.0) y microsoft/phi-4 (MIT), pero no se incluyen resultados comparativos de rendimiento frente a ellos.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Doomsday Spoiler Shield: Lite | 5,1 M | 256 tokens | cc0-1.0 | ONNX |
| SmolLM2-360M (fine-tune del proyecto) | 360 M | no disponible | no disponible | no disponible |
| Qwen/Qwen3.6-35B-A3B-FP8 (profesor) | no disponible | no disponible | Apache 2.0 | no disponible |
| microsoft/phi-4 (profesor) | no disponible | no disponible | MIT | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado en otros idiomas.
- Ventana maxima de 256 tokens: las publicaciones mas largas deben truncarse y pueden perder informacion relevante.
- Entrenado y medido sobre texto con nombres enmascarados; sin el enmascaramiento el modelo sigue funcionando, pero su calibracion se degrada.
- El preprocesado debe coincidir con el de entrenamiento (Unicode NFC, eliminacion de URL, colapso de espacios y sustitucion de nombres por `ENTITY`); cualquier desviacion afecta a las puntuaciones.
- Las etiquetas proceden de un profesor LLM, por lo que el modelo hereda sus sesgos y errores de anotacion; la concordancia se midio solo en un subconjunto de 5.000 comentarios.
- Con el umbral "Careful" se oculta solo el 23,8 % de los spoilers, de modo que deja pasar la mayoria; con "Balanced" se oculta el 10,6 % de la conversacion inofensiva, lo que puede generar falsos positivos visibles.
- Riesgo de alucinacion no aplicable en el sentido generativo (es un clasificador), pero si de clasificaciones erroneas en textos ambiguos, ironicos o muy cortos.
- Herramienta no oficial, no afiliada a Marvel ni Disney; el conjunto de mascaras del proyecto contiene terminos que pueden ser spoiler y no se distribuye en este repositorio.
- Licencia cc0-1.0: permite uso comercial sin restricciones conocidas, pero el autor no ofrece garantias.
- No se publican datos de entrenamiento ni de evaluacion; el repositorio no contiene texto de los comentarios usados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thisisisheanesu/doomsday-spoiler-shield-lite
- Repositorio del proyecto: https://github.com/thisisisheanesu/doomsday-spoiler-shield
- Conjunto de mascaras del proyecto: https://github.com/thisisisheanesu/doomsday-spoiler-shield (`lists/compact/mask.json`)
- Matcher de palabras completas: https://github.com/thisisisheanesu/doomsday-spoiler-shield (`tools/tester/matcher.js`)
