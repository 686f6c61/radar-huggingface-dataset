# zhuxiangru/HumanCentricEdit-SFT-Data-50k

## Resumen

HumanCentricEdit-SFT-Data-50k es un conjunto de datos de entrenamiento (no un modelo de lenguaje) para edicion de imagen centrada en personas, publicado por el usuario zhuxiangru en Hugging Face. Contiene 49.329 registros generados a partir de 24.667 imagenes fuente, cada uno con una imagen de origen, una imagen editada y una instruccion revisada que describe la edicion. Los pares se organizan en direccion directa (foto natural a resultado editado) e inversa (resultado editado a foto natural), y se particionan por dataset de origen, subconjunto y direccion.

El dataset esta pensado para ajuste supervisado (SFT) de modelos de edicion de imagen orientados a retratos y figuras humanas. Las fotografias naturales seleccionadas cumplen umbrales de calidad: lado corto de al menos 512 pixeles, CLIP aesthetic score de al menos 5,5 y portrait aesthetic score de al menos 7. La taxonomia de ediciones distingue tres regiones gruesas (rostro, cuerpo y accesorio) con pares de categoria y subcategoria.

Es relevante porque cubre un nicho poco representado en datos abiertos de edicion de imagen: instrucciones verificadas y pares bidireccionales con trazabilidad de procedencia. No obstante, el repositorio aun no se ha subido completo, no se ha especificado licencia y no hay resultados de entrenamiento ni evaluacion asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (es un dataset, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) en las instrucciones |
| Licencia | no disponible; el autor indica que aun no se han especificado los terminos de licencia y redistribucion |
| Formato de pesos | no aplica; datos en Parquet (434 shards, objetivo de 400 MiB por shard, validados por debajo de 500 MiB) |

Datos del dataset:

| Parametro | Valor |
|---|---|
| Registros totales | 49.329 |
| Muestras fuente | 24.667 |
| Registros forward | 24.667 |
| Registros reverse | 24.662 |
| Particiones | 30 (source/subset/direction) |
| Splits | solo `train` |
| Campos por registro | `id`, `source_image`, `target_image`, `instruction`, `category`, `task`, `source`, `question_infos`, `natural_image_key`, `source_dataset`, `source_subset`, `taxonomy_categories`, `natural_image_clipscore`, `natural_image_portrait_aesthetic_score`, `natural_image_resolution` |
| Categorias de edicion | `face`, `body`, `accessory` |
| Resolucion minima de la foto natural | lado corto >= 512 px |
| CLIP aesthetic score minimo | 5,5 |
| Portrait aesthetic score minimo | 7 |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el artefacto es un dataset de pares imagen-instruction-imagen, no una red neuronal. Las imagenes se almacenan como bytes embebidos en ficheros Parquet, particionados por dataset de origen (`pico`, `imgedit`, `omniedit_original`), subconjunto y direccion (`forward` o `reverse`). En `pico` existen ademas subcarpetas `sft`, `preference` y `multi-turn`.

Cada muestra fuente produce un registro forward (fotografia natural a candidato editado seleccionado) y, cuando la instruccion inversa supera la revision, un registro reverse (candidato editado a fotografia natural). El campo `natural_image_key` indica en que lado del par esta la fotografia original, verificado a partir del historial de procesamiento y de la inspeccion de los ficheros, no solo por los nombres de ruta. El campo `question_infos` contiene preguntas de evaluacion de la edicion solo en los registros forward. `taxonomy_categories` conserva dos niveles de la taxonomia original (por ejemplo `face_editing` y `makeup`), y `task` es un identificador estable `tNN` cuyo mapeo esta en `data/task_mapping.json`. El fichero `data/output_manifest.jsonl` traza cada registro hasta su identificador original, ubicacion, cuatro rutas de imagen, valores de filtro y resultados de revision de la instruccion.

## Capacidades

- Generacion de pares de entrenamiento para edicion de imagen guiada por instrucciones en ingles.
- Cobertura de ediciones sobre rostro, cuerpo y accesorios, con taxonomia de dos niveles.
- Pares bidireccionales (forward y reverse) para entrenar modelos capaces de invertir ediciones.
- Preguntas de evaluacion asociadas a los registros forward (`question_infos`) para construir tareas de juicio o verificacion.
- Metadatos de calidad por imagen natural: CLIP aesthetic score, portrait aesthetic score y resolucion.
- Trazabilidad completa de procedencia mediante manifiestos y mapeo de tareas.
- No incluye capacidades de tool calling, agentes, vision general ni audio: es un dataset, no un modelo.

## Casos de uso

- Ajuste supervisado de modelos de edicion de retratos: usar los registros `sft/forward` para entrenar un modelo imagen-a-imagen condicionado por instruccion en ingles, aprovechando que las fotos cumplen umbrales de estetica y resolucion.
- Entrenamiento de edicion reversible: emplear los registros `reverse` para que el modelo aprenda a deshacer ediciones (por ejemplo, quitar maquillaje o restaurar la imagen original), con instruccion revisada.
- Ajuste con preferencias: los registros bajo `pico/preference` permiten construir pares de comparacion para DPO o reward modeling en edicion de imagen.
- Edicion multi-turno: los registros bajo `pico/multi-turn` sirven para entrenar modelos que aplican secuencias de ediciones sobre la misma persona.
- Evaluacion de modelos de edicion: los campos `question_infos` y `taxonomy_categories` permiten construir benchmarks por region (rostro, cuerpo, accesorio) y por tipo de edicion.
- Filtrado y curacion de datos propios: los campos `natural_image_clipscore`, `natural_image_portrait_aesthetic_score` y `natural_image_resolution` sirven de referencia para definir criterios de calidad en pipelines de recoleccion de retratos.
- Analisis de taxonomia de ediciones humanas: `task_mapping.json` y `taxonomy_categories` permiten estudiar la distribucion de tipos de edicion en los datasets de origen (`pico`, `imgedit`, `omniedit_original`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia de modelo: el dataset se consume con la libreria `datasets` de Hugging Face o leyendo los Parquet directamente.
- Almacenamiento: 434 shards Parquet con objetivo de 400 MiB cada uno (validados por debajo de 500 MiB), lo que implica del orden de 170-200 GB si se descarga el repositorio completo; el autor indica que el repositorio aun no se ha subido.
- Memoria RAM: para cargar un shard completo conviene disponer de al menos 1-2 GB libres; para procesar el dataset completo en streaming se recomienda usar `load_dataset` con iteracion por lotes.
- GPU: no requerida para leer los datos; si se usan para entrenar modelos de edicion sobre este dataset, la VRAM dependera del modelo entrenado, no del dataset.
- Despliegue: no aplica (no hay pesos ni servidor de inferencia). La carga se realiza con `load_dataset("parquet", data_files={"train": "data/train/**/*.parquet"}, split="train")`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datasets comparables en la informacion recibida.

## Limitaciones y advertencias

- El repositorio no se ha subido: el autor indica explicitamente que aun no esta disponible para descarga.
- Licencia y terminos de redistribucion no especificados; no es apto para uso comercial ni redistribucion hasta que se aclaren.
- Solo existe split `train`; no hay validacion ni test oficial, por lo que la evaluacion requiere particion propia.
- Las instrucciones estan unicamente en ingles.
- Los registros reverse son ligeramente menos numerosos (24.662 frente a 24.667) porque solo se incluyen cuando la instruccion inversa pasa revision; el dataset esta desbalanceado entre direcciones en algunos subconjuntos.
- Los datos derivan de fotografias de personas reales; no se documentan consentimientos, anonimizacion ni politicas de uso de imagen, lo que supone un riesgo legal y etico en produccion.
- El campo `question_infos` esta vacio en los registros reverse, lo que limita la evaluacion automatica de esa direccion.
- `task` usa codigos opacos `tNN`; sin consultar `task_mapping.json` no son interpretables.
- Riesgo de sesgo en la seleccion por aesthetic score: los umbrales de CLIP (5,5) y portrait aesthetic (7) favorecen ciertos estilos fotograficos y pueden excluir rostros diversos o condiciones de iluminacion no convencionales.
- No hay informacion sobre el proceso de revision de instrucciones (quien revisa, criterios, tasa de rechazo) mas alla de que existen resultados de revision en `output_manifest.jsonl`.

## Enlaces

- Hugging Face: https://huggingface.co/zhuxiangru/HumanCentricEdit-SFT-Data-50k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
