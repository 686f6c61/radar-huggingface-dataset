# wenx-guo/occlusion-recurrent-models

## Resumen

`wenx-guo/occlusion-recurrent-models` es un repositorio de investigacion publicado por Wenxuan Guo que agrupa los conjuntos de datos y los diez checkpoints de modelos recurrentes utilizados en el articulo "An amodal code for occluded objects emerges in primate visual cortex" (Guo et al., 2026, arXiv:2612.17160). El objetivo del trabajo es estudiar los mecanismos computacionales del reconocimiento de objetos cuando parte de ellos queda oculta por otro objeto, comparando la geometria representacional dinamica de redes neuronales recurrentes con la de poblaciones neuronales en corteza V4 y corteza inferotemporal posterior de macaco.

El repositorio no contiene un unico modelo, sino una familia de diez redes convolucionales recurrentes (variantes BL, BT, BLT y BR segun el tipo de recurrencia) entrenadas para identificar simultaneamente las dos categorias de objeto presentes en escenas sinteticas de oclusion. Cada modelo recibe una imagen RGB de 96 x 96 pixeles y produce, a lo largo de varios pasos temporales, una puntuacion para cada una de las 82 categorias de objeto. El repositorio ocupa 4,9 GB e incluye 10.565 recortes de objetos, 20.000 imagenes de test renderizadas y metadatos de las tres particiones (480.000 escenas de entrenamiento, 20.000 de validacion y 20.000 de test).

Su relevancia es fundamentalmente cientifica: proporciona un banco de pruebas reproducible para estudiar computacion recurrente en vision bajo oclusion y para establecer comparaciones entre representaciones de modelos artificiales y respuestas neuronales reales. No es un modelo de proposito general ni un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional recurrente (variantes BL, BT, BLT y BR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 96 x 96 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | CC BY 4.0 para checkpoints y metadatos propios; imagenes de terceros excluidas |
| Formato de pesos | PyTorch Lightning `.ckpt` |

## Arquitectura y entrenamiento

Las diez redes comparten una arquitectura convolucional recurrente con cuatro esquemas distintos de recurrencia: BL emplea conexiones laterales dentro de cada capa, BT utiliza retroalimentacion top-down, BLT combina ambas y BR usa auto-conexiones con rampa (ramping self-connections). Cada variante se entrena para clasificar las dos categorias de objeto presentes en una escena de oclusion sintetica, emitiendo puntuaciones sobre las 82 categorias a lo largo de sucesivos pasos temporales. La entrada es una imagen RGB de 96 x 96 pixeles. El nombre de cada fichero de checkpoint identifica la variante del modelo, la epoca de entrenamiento y la puntuacion de validacion usada para seleccionarlo.

El entrenamiento se realizo sobre 480.000 imagenes sinteticas generadas combinando dos recortes de objetos de categorias distintas sobre un fondo uniforme, con 20.000 imagenes de validacion y 20.000 de test. Los ejemplares de test y los pares de categorias se reservaron durante el entrenamiento, de modo que la evaluacion mide generalizacion a combinaciones no vistas. Los recortes de objetos proceden de MS COCO, complementados con imagenes de Pixabay y de listados de productos de Amazon. No se especifican en la informacion disponible el numero de tokens, el uso de RLHF o DPO ni innovaciones como decodificacion especulativa, al tratarse de un modelo de vision y no de lenguaje.

## Capacidades

- Clasificacion de imagenes con dos objetos solapados en una misma escena, devolviendo puntuaciones para 82 categorias de objeto.
- Procesamiento recurrente en multiples pasos temporales, lo que permite analizar la dinamica de la representacion a lo largo del tiempo.
- Comparacion de geometrias representacionales con respuestas neuronales de V4 e IT posterior de macaco.
- Generacion de escenas sinteticas de oclusion a partir de los recortes de objetos y los metadatos de escena proporcionados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingues.
- No dispone de modo de pensamiento (thinking), vision generalista, audio ni generacion de texto.

## Casos de uso

- Investigacion en vision computacional bajo oclusion: el modelo sirve como referencia reproducible para medir cuanto ayuda la recurrencia (lateral, top-down o combinada) a reconocer objetos parcialmente ocultos en escenas sinteticas controladas.
- Neurociencia computacional comparativa: los checkpoints permiten extraer representaciones por capa y por paso temporal y correlacionarlas con registros neuronales de V4 e IT posterior, tal como se hace en el articulo original.
- Estudio de dinamica temporal de representaciones: al emitir puntuaciones en sucesivos timesteps, el modelo permite analizar como evoluciona la decision de clasificacion y cuando se resuelve la ambiguedad por oclusion.
- Generacion de datasets sinteticos de oclusion: los 10.565 recortes y el fichero `metadata.csv` permiten regenerar las particiones de entrenamiento y validacion (no distribuidas como imagenes) con parametros de posicion, solapamiento y color de fondo.
- Benchmark de arquitecturas recurrentes: las cuatro variantes (BL, BT, BLT, BR) permiten comparar empiricamente el efecto de cada tipo de conexion recurrente en una tarea de clasificacion controlada.
- Docencia y reproduccion cientifica: el repositorio y el codigo asociado en GitHub permiten reproducir el entrenamiento, la evaluacion y las comparaciones con datos neuronales en un entorno academico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el nombre de cada checkpoint incluye la puntuacion de validacion usada para seleccionarlo, pero no se proporcionan cifras concretas de accuracy, MMLU, HumanEval, GSM8K ni de ningun otro benchmark en el material disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano de cada checkpoint no se detalla individualmente; el repositorio completo ocupa 4,9 GB, pero la mayor parte corresponde a los datasets (recortes, imagenes de test y metadatos).
- GPU recomendadas: no disponible. Al tratarse de redes convolucionales recurrentes con entrada de 96 x 96, es previsible que la inferencia quepa en GPU consumer, pero no se confirma en la informacion proporcionada.
- Cabe en GPU consumer: no disponible de forma explicita; por el tamano de entrada y la naturaleza del modelo es plausible, pero no se aporta dato confirmado.
- Opciones de despliegue: los checkpoints estan en formato PyTorch Lightning `.ckpt`, por lo que el despliegue natural es mediante PyTorch y el codigo del repositorio `wenx-guo/monkey-occlusion-rsvp`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (redes recurrentes para reconocimiento de objetos bajo oclusion) ni datos de rendimiento que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo de investigacion restringido a vision: no es un modelo de lenguaje ni de proposito general; no genera texto, codigo ni respuestas conversacionales.
- Dominio muy acotado: entrenado exclusivamente sobre escenas sinteticas de dos objetos solapados con 82 categorias y fondo uniforme; no se ha validado en imagenes naturales complejas.
- Entrada de baja resolucion (96 x 96 RGB), lo que limita su aplicacion directa a escenarios reales de alta resolucion.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas: al emitir puntuaciones sobre 82 categorias, puede asignar categorias incorrectas en escenas ambiguas o fuera de distribucion; no se aportan tasas de error.
- Sesgos conocidos: no se documentan sesgos especificos, pero los recortes provienen de MS COCO, Pixabay y Amazon, con la distribucion y los sesgos de esas fuentes.
- Restricciones de licencia: los checkpoints y los metadatos propios estan bajo CC BY 4.0, que permite uso comercial con atribucion. Sin embargo, las fotografias de terceros incorporadas en los recortes, escenas renderizadas y figuras de documentacion quedan excluidas de esa licencia, y no se dispone de registros de licencia por imagen para todos los ejemplares, por lo que los permisos de redistribucion de ese contenido de terceros no estan resueltos.
- Los datos neuronales no estan disponibles hasta la publicacion en revista, lo que limita la reproduccion completa del estudio.
- Las imagenes renderizadas de entrenamiento y validacion no se distribuyen; deben regenerarse a partir de los recortes y los metadatos.
- Caveat para produccion: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere un uso muy incipiente y sin validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wenx-guo/occlusion-recurrent-models
- Articulo en arXiv: https://arxiv.org/abs/2612.17160
- Codigo (analisis de datos neuronales, entrenamiento y evaluacion): https://github.com/wenx-guo/monkey-occlusion-rsvp
- Terminos de uso de COCO: https://cocodataset.org/dataset/termsofuse.htm
- Terminos de Pixabay: https://pixabay.com/service/terms/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
