# tysirai/DAN-STR

## Resumen

DAN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por tysirai en Hugging Face. Se trata de un modelo de vision a texto orientado a la transcripcion de palabras y lineas cortas presentes en imagenes naturales, no de un modelo de lenguaje generativo. Con 18.231.967 parametros y un repositorio de aproximadamente 0,1 GB en formato safetensors, esta disenado para una tarea acotada y computacionalmente ligera: leer texto en fotografias del mundo real.

Su relevancia practica radica en que el autor publica resultados propios sobre once conjuntos de evaluacion clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L) bajo un mismo run del board "TysirAI str board 2026.6". Esto permite situar el modelo en un rango de precision util para casos no controlados, si bien los resultados caen drasticamente en subconjuntos de texto artistico, curvado, multi-orientacion y en escenas densas como SVHN o COCO-Text-V2.

La licencia MIT sobre codigo y pesos, junto con el tamano reducido, lo convierte en un candidato para pipelines de extraccion de texto en documentos, carteles o numeros de matricula con recursos de GPU modestos. El entrenamiento declara el uso de MJSynth y SynthText, dos datasets sinteticos habituales en esta tarea, y la model card referencia el arXiv 1912.10205.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de pipeline: image-to-text; libreria propia `tysirai`, tipo "hosted") |
| Parametros totales | 18.231.967 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: unknown |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: no se indica si se trata de un encoder CNN con cabeza de decodificacion, un transformer vision-language o un hibrido, ni se detalla el numero de capas, dimensiones o mecanismo de decodificacion. La informacion disponible se limita a los metadatos del Hub: un total de 18.231.967 parametros, formato safetensors, tarea `str/recognition` (scene text recognition) y libreria propia del autor (`tysirai`). El campo de pipeline de Hugging Face es `image-to-text`.

En cuanto a datos de entrenamiento, la model card declara explicitamente MJSynth y SynthText, dos corpus sinteticos de imagenes de texto generadas por composicion, muy habituales en la literatura de scene text recognition porque permiten generar millones de muestras etiquetadas sin coste de anotacion. No se documenta el numero de iteraciones, la receta de aumento de datos, si hubo entrenamiento supervizado adicional sobre datos reales, ni procesos de ajuste como RLHF o DPO. La referencia arXiv 1912.10205 aparece entre las fuentes enlazadas por el autor, pero la model card no indica si la arquitectura sigue ese trabajo.

## Capacidades

- Reconocimiento de palabras y lineas cortas de texto en imagenes naturales (scene text recognition), devolviendo la cadena transcrita como salida de texto.
- Funcionamiento sobre texto horizontal y en buena medida recto, segun el rendimiento declarado en los subconjuntos de evaluacion estandar.
- Tolerancia parcial a texto curvado (33,43 % de word accuracy en el benchmark `curve` de Union14M-L).
- Tarea unica de image-to-text: no se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general ni comprension de imagenes mas alla de la lectura de texto.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento ni capacidades de audio.
- Soporte multilingue: no disponible (no se especifican idiomas ni alfabetos cubiertos).

## Casos de uso

- Digitalizacion de carteles y rotulos comerciales: el modelo extrae palabras cortas de fotografias tomadas en la calle, escenario para el que esta disenado y donde obtiene 82,48 % de word accuracy en TextZoom (que evalua texto de baja resolucion frente a su version de alta resolucion).
- Lectura de matriculas y senales con caracteres alfanumericos: aplicable en flujos de control de acceso o inventario, siempre que la captura sea frontal, con orientacion correcta y resolucion suficiente; conviene validar en datos propios porque no hay benchmark de matriculas en la ficha.
- Indexado de bibliotecas de imagenes y archivos escaneados: sirve como primer paso para anadir etiquetas de texto a imagenes existentes antes de un motor de busqueda o un OCR de documento completo.
- Extraccion de texto en capturas de pantalla y fotogramas de video con UI: con condiciones de texto horizontal y sin rotaciones, el modelo alcanza mas del 88 % de word accuracy en los conjuntos de evaluacion clasicos (IC03, IC13, IIIT5K).
- Preprocesado para OCR de documentos con recortes de campo: sobre recortes de una sola linea o palabra generados por un detector de texto, el modelo aporta una transcripcion rapida con un coste de inferencia muy bajo.
- Filtrado y moderacion de marcas de agua textuales o avisos legales en imagenes subidas por usuarios: util como clasificador de primera pasada cuando el texto es grande y legible.
- Verificacion en pipelines de vision sobre dispositivos modestos: con 18,2 millones de parametros y un repositorio de 0,1 GB, el modelo cabe en GPU de gama media y en CPU con latencias bajas por recorte.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (todos con `verified: false`), correspondientes al run 4dfb928c9fe138ab del board "TysirAI str board 2026.6":

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 90,27 | 95,25 |
| SVT | test | 88,72 | 94,88 |
| IC03 | test | 89,82 | 94,07 |
| IC13 | test | 88,13 | 92,63 |
| IC15 | test | 71,59 | 84,94 |
| SVTP | test | 79,38 | 90,28 |
| CUTE80 | test | 84,03 | 93,17 |
| SVHN | test | 53,63 | 54,82 |
| COCO-Text-V2 | valid | 55,06 | 70,37 |
| TextZoom | test | 82,48 | 89,05 |
| Union14M-L (curve) | benchmark_curve | 33,43 | 65,26 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 3,65 | 19,36 |
| Union14M-L (artistic) | benchmark_artistic | 38,67 | 72,82 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos dentro de la model card; los datos anteriores son mediciones propias del autor sin verificacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial, pero con 18,23 millones de parametros los pesos ocupan aproximadamente 73 MB en FP32 y en torno a 36 MB en FP16/BF16; sumando activaciones, la inferencia cabe en menos de 1 GB de VRAM en la practica.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no requiere aceleradores de datacenter como A100 o H100. RTX 4090, RTX 3060 y GPU integradas de gama media son suficientes. En CPU la inferencia de recortes individuales es viable.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer actual e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: no disponible. La model card indica `library_name: tysirai` y `kind: hosted`, sin documentar integracion con vLLM, llama.cpp, Ollama, TGI o Transformers. El formato publicado es safetensors, no GGUF.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones. Por el tamano del modelo, el cuello de botella sera el coste de carga y el preprocesado de imagen, no el calculo en si.

## Comparativa con modelos similares

No se han publicado en la informacion disponible resultados comparativos con otros modelos de scene text recognition, ni la model card lista alternativas. Por tanto la comparativa con modelos similares queda como no disponible. Como referencia contextual, la tarea se enmarca en la familia de modelos de reconocimiento de texto en escena evaluados sobre los mismos conjuntos (IIIT5K, SVT, IC13, IC15, CUTE80), pero no se dispone aqui de sus cifras para hacer una comparacion rigurosa.

| Aspecto | DAN-STR | Alternativas |
|---|---|---|
| Parametros | 18,23 M | no disponible |
| Contexto / max longitud de cadena | no disponible | no disponible |
| Word accuracy IIIT5K | 90,27 (autor, no verificado) | no disponible |
| Licencia | MIT | no disponible |
| Formato | safetensors | no disponible |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); deben tratarse como orientativos hasta que exista replicacion independiente.
- Rendimiento muy bajo en condiciones no canonicas: 3,65 % de word accuracy en Union14M-L multi-oriented, 33,43 % en curve y 38,67 % en artistic. El modelo falla casi por completo con texto rotado o altamente deformado.
- Mal comportamiento en escenas densas y de baja calidad: 53,63 % en SVHN y 55,06 % en COCO-Text-V2, frente a mas del 88 % en conjuntos clasicos. Numeros y texto sobre fondo complejo son un punto debil evidente.
- Sesgos conocidos: no se documentan; el entrenamiento con MJSynth y SynthText es sintetico, lo que puede sesgar la distribucion hacia tipografias y estilos presentes en esos generadores.
- Idiomas y alfabetos: no disponibles; no hay informacion sobre si el modelo cubre solo caracteres latinos o tambien otros alfabetos, por lo que no debe asumirse soporte multilingue.
- No es un modelo de lenguaje: no genera texto libre, no mantiene conversaciones y no debe usarse para tareas de razonamiento o generacion.
- Restricciones de licencia: pesos y codigo bajo MIT, que permite uso comercial con atribucion; sin embargo, la licencia de los datos de entrenamiento figura como `unknown`, lo que conviene revisar antes de un despliegue comercial.
- Alucinacion: en esta tarea se manifiesta como caracteres inventados, especialmente en imagenes borrosas o de baja resolucion; conviene acompanar la salida de un umbral de confianza o validacion por diccionario.
- Version hosted y libreria propietaria (`tysirai`): la ausencia de integracion documentada con frameworks estandar puede implicar dependencia de codigo del autor para la inferencia.
- No se documentan limites de longitud de cadena ni resolucion de entrada recomendada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DAN-STR
- Resultados del board STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Datasets de evaluacion: https://huggingface.co/datasets/tysirai/IIIT5K-STR , https://huggingface.co/datasets/tysirai/SVT-STR , https://huggingface.co/datasets/tysirai/IC03-STR , https://huggingface.co/datasets/tysirai/IC13-STR , https://huggingface.co/datasets/tysirai/IC15-STR , https://huggingface.co/datasets/tysirai/Union14M-L-STR
- Paper referenciado en los tags: https://arxiv.org/abs/1912.10205
- Datasets de entrenamiento declarados: MJSynth y SynthText (no se proporcionan URLs especificas en la ficha)
