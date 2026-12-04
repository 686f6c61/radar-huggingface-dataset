# rxavier/spica-ranker

## Resumen

Spica next-track ranker es un modelo de ranking musical desarrollado por rxavier que resuelve el problema de predecir la siguiente pista en una sesion de escucha. A diferencia de los modelos generativos, produce una puntuacion escalar por cada candidato, de modo que la pista con mayor puntuacion es la seleccionada. El modelo parte de hasta seis pistas recientes como contexto y puntua cada candidato contra ese contexto mediante cross-attention.

Con solo 1.835.057 parametros, el modelo es deliberadamente compacto: emplea un encoder compartido y libre de contexto para representar cada pista a partir de 71 caracteristicas de alto nivel de Essentia, 377 descriptores de bajo nivel y el ano de publicacion en MusicBrainz, proyectados a un vector de 256 dimensiones. Sobre esa representacion opera una transformer de dos capas con embeddings posicionales, un resumen por media y una MLP final que combina candidato, resumen y su producto elemento a elemento.

Su relevancia practica reside en que el encoder del candidato es independiente del contexto, lo que permite codificar una biblioteca completa una sola vez y reejecutar solo la cabeza por consulta: una proyeccion de 256x256 y un unico matmul sobre el catalogo. Se distribuye con pesos PyTorch y un export ONNX autocontenido de 7,4 MB (opset 17) con paridad numerica respecto al modulo original (error absoluto maximo de 3e-6), lo que facilita su despliegue en produccion con solo numpy y onnxruntime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 2 capas con cross-attention y cabeza MLP para ranking |
| Parametros totales | 1.835.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 6 pistas recientes (fijo en el export ONNX) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de dos torres asimetricas. Cada pista se codifica mediante un encoder compartido y sin contexto que transforma las 71 caracteristicas de alto nivel de Essentia, los 377 descriptores de bajo nivel (estandarizados con media y desviacion tipica incluidas y recortados a +/-10) y el ano de lanzamiento (codificado como par [z, conocido], con 0 para desconocido) en un vector de 256 dimensiones. La secuencia de hasta seis pistas recientes se procesa con embeddings posicionales por una transformer de dos capas y se resume por media. El candidato se cruza con los tokens de contexto mediante cross-attention, y la puntuacion final proviene de una MLP que concatena candidato, resumen y su producto elemento a elemento.

El entrenamiento se realizo sobre 7.454.667 transiciones observadas procedentes de ocho fuentes de radio, listas de reproduccion y programas de DJ, cubriendo 403.219 grabaciones con caracteristicas de AcousticBrainz. El autor documenta un conjunto amplio de ablaciones sobre el mismo corpus, seleccionando por R@1 en validacion: eliminar el ano degrada un 33%, eliminar las caracteristicas de bajo nivel un 25%, y el debiasing de popularidad (IPW con beta 0,5) mejora un 10% agrupado pero solo sobre pistas raras, a costa de precision en pistas populares. El uso de negativos del mismo artista reduce el top-1 de repeticion de artista del 59% al 5% pero cuesta un 30% de precision entre artistas distintos, lo que el autor atribuye a que las caracteristicas de Essentia actuan como huella del artista.

## Capacidades

- Ranking de pistas musicales: asigna una puntuacion escalar a cada candidato dado un contexto de hasta seis pistas recientes.
- Codificacion de catalogo reutilizable: el embedding del candidato es libre de contexto, por lo que una biblioteca se codifica una vez y solo se reejecuta la cabeza por consulta.
- Export ONNX con ejes dinamicos de batch y candidatos, contexto fijo a 6, ejecutable con numpy y onnxruntime.
- Integracion con caracteristicas de Essentia (alto y bajo nivel) y metadatos de ano de MusicBrainz.
- No es un modelo generativo: no produce texto, codigo ni respuestas; su unica salida es una puntuacion por candidato.
- Sin soporte de tool calling, agentes, vision, audio directo ni capacidades multilingues.

## Casos de uso

- Recomendacion de siguiente pista en radios personalizadas: dado el historial reciente de seis pistas, el modelo puntua el catalogo y selecciona la continuacion mas probable, con un hit@1k del 13,7% sobre 403.219 grabaciones, adecuado para generar colas de reproduccion.
- Autocompletado de listas de reproduccion: al construir una lista, el modelo propone la siguiente pista coherente con las seis anteriores, filtrable por artista para evitar repeticiones no deseadas.
- Generacion de sesiones de DJ asistidas: el modelo puede ordenar candidatos por compatibilidad con la secuencia en curso, util para herramientas de mezcla que necesitan sugerencias rapidas por su bajo coste computacional.
- Sistemas de descubrimiento musical: con un hit@32 del 1,4% y un rango mediano de 25.110 sobre el catalogo completo, sirve como primera etapa de recuperacion que luego se reordena con modelos mas costosos.
- Despliegue en entornos con recursos limitados: con 1,84M de parametros y un ONNX de 7,4 MB, puede ejecutarse en CPU con onnxruntime en servicios de streaming o dispositivos edge.
- Investigacion en sistemas de recomendacion secuencial: su codigo y configuracion reproducibles, junto con las ablaciones documentadas, lo convierten en una linea base ligera para experimentos de ranking musical.
- Filtrado previo en pipelines de recomendacion a gran escala: la codificacion unica del catalogo permite reejecutar solo la proyeccion 256x256 y un matmul por consulta, lo que reduce el coste por peticion en servicios con alto QPS.

## Benchmarks y rendimiento

Evaluacion agrupada con 256 candidatos sobre un conjunto de validacion separado por fuente (169.670 filas); el azar es 1/256 = 0,0039.

| Metodo | R@1 |
|---|---|
| Aleatorio | 0,0039 |
| Coseno de Essentia al contexto | ~0,01 |
| Spica ranker | 0,0823 |
| Media macro sobre fuentes | 0,0670 |

R@1 por fuente: kexp 0,1021; deezer 0,0802; bbc1 0,0934; bbc6 0,0334; nts 0,1137; wxyc 0,0480; abc 0,0415; bbc2 0,0235.

El autor advierte que la cifra agrupada esta inflada por filas cuya respuesta es otra pista del mismo artista (7,1% de las filas, con R@1 de 0,3403); en el 93% restante, donde la siguiente pista es de otro artista, el modelo obtiene 0,0626, que el autor considera la cifra honesta para produccion. Frente al catalogo completo (403.219 grabaciones, filtros de produccion aplicados, 2.000 filas), hit@1k es 13,7%, hit@32 es 1,4%, el rango mediano es 25.110 y p_better es 0,839. Contra todas las continuaciones observadas por ancla (mediana de 12 por ancla): hit@1 2,75%, hit@10 9,0%, hit@32 15,5%, frente a 1,4%, 2,0% y 1,9% de un coseno de Essentia simple.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo completo ocupa 7,4 MB en ONNX y los pesos safetensors son de escala similar.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; una RTX 4090, A100 o H100 ejecutarian el modelo con holgura, pero no son necesarias.
- Cabe en cualquier GPU de consumo e incluso en CPU: el export ONNX solo requiere numpy y onnxruntime.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (con `onnx_runner.py`), y export reproducible mediante `python -m deploy.export_onnx --packed <dir> --out <dir>`.
- Latencia y throughput: no disponibles de forma explicita; el autor indica que por consulta solo se ejecuta una proyeccion 256x256 y un matmul sobre el catalogo, lo que sugiere coste muy bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spica ranker | 1,84M | 6 pistas | Ranking con cross-attention sobre caracteristicas de Essentia | MIT | Hugging Face (PyTorch + ONNX) |
| Coseno de Essentia (linea base) | 0 (sin entrenamiento) | no aplica | Similitud coseno entre caracteristicas | no disponible | Implementacion propia |
| Aleatorio | no aplica | no aplica | Seleccion uniforme | no aplica | no aplica |

No se dispone de informacion sobre otros modelos de ranking musical comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Repeticion de artista: sobre el catalogo completo, el 59% de las mejores selecciones del modelo son de un artista ya presente en el contexto, frente al 7% en los datos; en produccion se filtran antes del ranking y las metricas reportadas ya aplican ese filtro.
- Las metricas de coincidencia exacta subestiman el rendimiento, ya que la siguiente pista no esta determinada de forma unica; el R@1 contra la pista que realmente sono es una cota inferior.
- Procedencia de caracteristicas: el modelo se entreno con caracteristicas de AcousticBrainz tal como se publicaron (envios colaborativos de audio arbitrario); calcular las mismas caracteristicas localmente con Essentia reproduce las 71 dimensiones de alto nivel con r aproximado de 0,80 frente a los valores almacenados, similar a la autoconsistencia de AcousticBrainz (r aproximado de 0,82), por lo que son intercambiables dentro de ese ruido.
- El modelo solo ordena; no tiene nocion del gusto del oyente mas alla del contexto suministrado.
- Las metricas basadas en el corpus (hit@1, hit@10, hit@32 sobre continuaciones observadas) son sensibles al corpus y deben compararse solo dentro de una misma version, nunca entre versiones.
- El contexto esta fijo a 6 pistas en el export ONNX, lo que limita la ventana a ese historial.
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni soporte del autor.
- Riesgo de alucinacion no aplica en el sentido generativo, pero el modelo puede producir rankings sin sentido musical si las caracteristicas de entrada estan mal calculadas o fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rxavier/spica-ranker
- Repositorio de entrenamiento y export (referenciado en la model card): no disponible como URL directa
- AcousticBrainz: no disponible como URL directa en la informacion proporcionada
- Essentia: no disponible como URL directa en la informacion proporcionada
- MusicBrainz: no disponible como URL directa en la informacion proporcionada
