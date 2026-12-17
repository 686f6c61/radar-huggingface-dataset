# thefynnbe/xsoma3d-stardist3d-mice-dgc

## Resumen

xsoma3d-stardist3d-mice-dgc es un paquete de bioimage.io que contiene un modelo StarDist3D para la segmentacion de somas neuronales en pilas 3D de microscopia de contraste de gradiente de Dodt (Dodt gradient contrast) de cortes cerebrales de raton, sin marcaje (label-free). El modelo original procede del benchmark XSoma3D (Maiurov et al., HUN-REN Biological Research Centre y Universidad de Szeged, en colaboracion con la Universidad de Bolonia) y se distribuye aqui como reexportacion ONNX con post-procesado StarDist, empaquetado por Fynn Beuttenmueller con ayuda de un asistente de IA.

La relevancia de este paquete es de infraestructura: expone un modelo de segmentacion 3D de referencia dentro del ecosistema bioimage.io, consumible directamente con `bioimageio.core` o la CLI de `bioimageio`, lo que facilita su integracion en pipelines de analisis de imagen biomedica sin depender del codigo de entrenamiento original. No es un modelo de lenguaje ni un modelo generativo: es un modelo de vision por computador especializado en instancia-segmentacion 3D.

El modelo base es `Podtyazhki1337/3d-neurons-segmentation` (concretamente el checkpoint `stardist_mice_neurons_dodt_noaug_final`) y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StarDist3D (Star-convex Polyhedra para deteccion y segmentacion 3D, Weigert et al., WACV 2020) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada = volumen 3D con somas de ~4 x 29 x 29 voxeles tras reescalado) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; el tag de modelo base indica `quantized`) |
| Idiomas soportados | en (metadato de idioma del paquete; no aplica a la tarea) |
| Licencia | MIT |
| Formato de pesos | ONNX (con post-procesado StarDist incluido en el paquete bioimage.io) |

## Arquitectura y entrenamiento

StarDist3D es una red neuronal convolucional que predice, para cada voxel candidato a centro de objeto, un conjunto de distancias radiales que definen un poliedro estrellado-convexo (star-convex polyhedron). La salida se procesa con non-maximum suppression y el post-procesado estandar de StarDist para obtener etiquetas de instancia 3D. El paquete incluye la reexportacion a ONNX con ese post-procesado ya integrado.

Los datos de entrenamiento provienen del dataset XSoma3D (Pál, Maiurov et al., Zenodo 2026), un conjunto a gran escala de somas neuronales en microscopia sin marcaje con generalizacion entre especies. El checkpoint empaquetado corresponde a la variante `stardist_mice_neurons_dodt_noaug_final`, es decir, raton, modalidad Dodt gradient contrast, sin aumento de datos (`noaug`). No se dispone en la informacion proporcionada del numero de tokens (no aplica), del numero de volumenes de entrenamiento, de la composicion exacta del dataset ni de si se aplico algun esquema de ajuste fino posterior. La model card indica explicitamente que el paquete fue generado por un asistente de IA (Claude, Anthropic) en nombre de Fynn Beuttenmueller y no ha sido revisado por los autores originales.

## Capacidades

- Segmentacion de instancias 3D de somas neuronales en volumenes de microscopia de contraste de gradiente de Dodt (label-free, brightfield).
- Deteccion de centros de objeto y prediccion de poliedros star-convexos por voxel.
- Post-procesado StarDist integrado en el grafo ONNX (NMS y generacion de etiquetas).
- Entrada 3D con reescalado obligatorio a un tamano de celula estandar de aproximadamente 4 x 29 x 29 voxeles.
- Consumo directo desde Python via `bioimageio.core.predict` y desde la CLI de `bioimageio`.
- Compatibilidad con herramientas asociadas de bioimage.io (informes de compatibilidad publicados en la coleccion de bioimage.io).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Segmentacion de somas en stacks de cortes cerebrales de raton adquiridos con Dodt gradient contrast: el modelo recibe el volumen 3D reescalado y devuelve una mascara de etiquetas de instancia, sustituyendo el etiquetado manual en estudios histologicos de alta throughput.
- Analisis morfometrico de poblaciones neuronales: a partir de las etiquetas de instancia se pueden extraer volumenes, formas y densidades de somas por region, utiles en estudios de neurociencia comparada.
- Integracion en pipelines bioimage.io: el identificador `huggingface/thefynnbe/xsoma3d-stardist3d-mice-dgc/1.0` se carga directamente con `bioimageio.core`, lo que permite encadenar la segmentacion con otras tareas (filtrado, medicion, visualizacion) dentro del mismo ecosistema.
- Procesamiento batch de grandes colecciones de volumenes: al estar en ONNX y con post-procesado incluido, se puede desplegar en servidores de inferencia sin dependencias del framework de entrenamiento original.
- Reproducibilidad de benchmarks: sirve como referencia para comparar resultados frente a otros modelos del benchmark XSoma3D en la misma modalidad (raton, Dodt) y condiciones.
- Prototipado en investigacion: validacion rapida de la calidad de segmentacion sobre un nuevo lote de imagenes antes de decidir si se necesita ajuste fino con el codigo de entrenamiento disponible en el repositorio de GitHub.
- Docencia y formacion en analisis de imagen: ejemplo funcional de un pipeline StarDist3D 3D consumible con pocas lineas de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (por ejemplo, AP o F1 de instancia) para este checkpoint concreto; el articulo de XSoma3D esta indicado como no publicado todavia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un modelo convolucional 3D sobre volumenes pequenos (somas de ~4 x 29 x 29 voxeles tras reescalado), la huella de memoria depende del tamano del tile de entrada y del numero de canales; no se han publicado cifras.
- GPU recomendadas: no disponible. Por la naturaleza de la tarea (CNN 3D sobre tiles), se espera que funcione en GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: `bioimageio.core` (Python) y la CLI de `bioimageio`; el artefacto es ONNX, por lo que tambien es ejecutable con runtime ONNX (ONNX Runtime) siempre que se respete el preprocesado de reescalado y el post-procesado incluido en el paquete.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| xsoma3d-stardist3d-mice-dgc (este) | StarDist3D, ONNX | Dodt gradient contrast, raton | MIT | Hugging Face / bioimage.io |
| Podtyazhki1337/3d-neurons-segmentation | Modelo base XSoma3D (todos los modelos del benchmark) | Multiples modalidades y especies | no disponible en la informacion | Hugging Face |
| StarDist3D original (Weigert et al., WACV 2020) | StarDist3D | Microscopia de fluorescencia 3D | no disponible en la informacion | Codigo y pesos en el repositorio de StarDist |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la comparativa se limita a tipo, modalidad, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos por dependencia del protocolo de imagen, uso de un tipo celular concreto (somas neuronales) y datos de entrenamiento limitados a una especie (raton) y una modalidad (Dodt gradient contrast).
- Riesgo de asumir generalizacion a condiciones experimentales no vistas; la model card advierte explicitamente contra ello.
- Riesgo de confiar en las salidas del modelo sin validacion sobre el dataset del usuario.
- Riesgo de mala interpretacion de resultados en analisis posteriores.
- Requiere reescalar la entrada para que los somas midan aproximadamente 4 x 29 x 29 voxeles; no hacerlo degrada la segmentacion.
- No validado para modalidades de imagen distintas de las del entrenamiento.
- Probablemente no adecuado para fines diagnosticos.
- El paquete fue generado por un asistente de IA y no ha sido revisado por los autores originales del modelo; conviene verificar la integridad del artefacto antes de usarlo en produccion.
- Licencia MIT: permite uso comercial, pero no exime de la obligacion de validar el modelo en el dominio de aplicacion.
- El articulo de XSoma3D no esta publicado, por lo que faltan detalles de entrenamiento y metricas reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/thefynnbe/xsoma3d-stardist3d-mice-dgc
- Modelo base: https://huggingface.co/Podtyazhki1337/3d-neurons-segmentation
- Repositorio de codigo: https://github.com/podtyazhki1337/3d-neurons-segmentation
- Dataset XSoma3D (Zenodo): https://www.doi.org/10.5281/zenodo.19812777
- Codigo del dataset y benchmark (Zenodo): https://www.doi.org/10.5281/zenodo.24320772
- Paper StarDist (WACV 2020): https://www.doi.org/10.1109/WACV45572.2020.9093435
- Documentacion de bioimageio.core: https://bioimage-io.github.io/core-bioimage-io-python/latest/get-started
- Informes de compatibilidad bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource
- Licencia MIT: https://spdx.org/licenses/MIT.html
