# soumickmj/MIRTO-containers

## Resumen

MIRTO-containers es un paquete de contenedores Apptainer/Singularity (version 0.2.0) desarrollado por soumickmj que agrupa nueve metodos de segmentacion de anomalias no supervisada en resonancia magnetica cerebral potenciada en T2, junto con sus pesos. El artefacto resuelve el problema de reproducir pipelines de investigacion en imagen medica: todo el software, los modelos y las dependencias (incluido FSL) viajan dentro de una imagen de 20,8 GB que funciona sin conexion de red y se ejecuta con una unica orden.

El objetivo del pipeline es dar, para cada volumen T2, un mapa de anomalias, una segmentacion y una prediccion booleana por corte y por volumen. Esta orientacion a resultados por corte y por volumen, sumada a la ausencia de requisito de red, lo hace util para evaluacion retrospectiva de cohortes y para entornos hospitalarios con aislamiento de red.

El paquete se publica como artefacto de investigacion con etiqueta de pipeline `image-segmentation`, licencia "other" (uso exclusivamente investigador y no comercial, condicionada por la inclusion de FSL en la imagen) y no declara idiomas soportados. No proporciona parametros, contexto ni arquitecturas concretas por metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de nueve metodos de segmentacion de anomalias no supervisada; la arquitectura concreta de cada metodo no esta detallada en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (entrada volumetrica NIfTI; dimensiones de parche no especificadas) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen dentro de la imagen de contenedor) |
| Idiomas soportados | No disponible (aplicacion de imagen medica, sin componente de texto) |
| Licencia | Other, "see-page"; uso investigador, no comercial (la imagen incluye FSL). Cada componente tiene su propia licencia |
| Formato de pesos | Empaquetados en imagen Apptainer/Singularity (`.sif`), no en safetensors ni GGUF |
| Modo de entrada | Volumenes T2-weighted de cerebro en NIfTI (`.nii.gz`) montados en `/data` |
| Salidas | Mapa de anomalias, segmentacion y booleano por corte y por volumen |
| Version del contenedor | `mirto-0.2.0.sif`, con comprobacion `sha256sum` frente a `mirto-0.2.0.sif.sha256` |
| Tamano del repositorio | 20,8 GB |
| Aceleracion | GPU NVIDIA con `--nv`; ejecucion sin `--nv` en equipos sin GPU NVIDIA |

## Arquitectura y entrenamiento

No se dispone de la arquitectura interna de los nueve metodos: la model card solo indica que son metodos de segmentacion de anomalias no supervisada aplicados a MRI cerebral T2-weighted. El paquete no documenta numero de parametros, diseno de red, estadisticas de entrenamiento, conjunto de datos, esquema de validacion ni procesos de ajuste por refuerzo o preferencias.

Lo que si esta documentado es la interfaz de ejecucion: el contenedor expone un menu interactivo y un subcomando `infer` con seleccion de metodo (por ejemplo `--method reflect`), lectura de la entrada desde `/data` en modo solo lectura, escritura en `/work` y salida en un directorio `results`. Se puede invocar ignorando la GPU con `--nv` o ejecutando y usar `singularity` en lugar de `apptainer`. Para verificar integridad se proporciona el fichero de hash SHA-256.

## Capacidades

- Segmentacion no supervisada de anomalias en cerebro a partir de MRI T2-weighted, con nueve metodos seleccionables.
- Generacion de un mapa de anomalias continuo por volumen, ademas de la segmentacion binaria derivada.
- Decision booleana de normalidad/anomalia agregada por corte y por volumen.
- Ejecucion completamente offline: no requiere acceso a red en tiempo de inferencia.
- Portabilidad de entorno mediante Apptainer/Singularity, con soporte para ejecucion en CPU (omitiendo `--nv`) y en GPU NVIDIA.
- Inclusion de FSL dentro de la imagen con su codigo fuente en `/opt/fsl/src`, lo que permite trazabilidad de las herramientas de neuroimagen.
- Auditoria de licencias en tiempo de ejecucion con el subcomando `licences`.
- Verificacion de integridad del contenedor mediante SHA-256.

## Casos de uso

- Evaluacion retrospectiva de cohortes en investigacion: procesar un directorio de estudios T2 montado en `/data` en modo solo lectura y obtener mapas de anomalias y segmentaciones uniformes para toda la cohorte, evitando diferencias de entorno entre centros.
- Revision asistida en entornos hospitalarios aislados de red: el contenedor funciona sin conexion, por lo que puede ejecutarse en estaciones con acceso restringido y software aprobado dentro de una unica imagen firmada.
- Analisis de anomalias solo a nivel de corte: para tareas de triaje o cribado de volumenes largos, la salida booleana por corte reduce el coste de revision manual frente a inspeccionar las 3D completas.
- Comparacion metodologica de los nueve metodos: invocando el mismo contenedor con distintos valores de `--method` sobre el mismo estudio se obtienen resultados comparables sin reinstalar dependencias ni congelar versiones a mano.
- Reproducibilidad de resultados publicados: el articulo (arXiv:2610.02136) y el repositorio documentan los resultados; el `.sif` con version fija y hash permite reconstruir las mismas salidas.
- Integracion en pipelines de lotes en infraestructura de investigacion: el contenedor admite montajes de directorio y puede lanzarse desde un gestor de trabajos sin privilegios de administrador, usando `singularity` en sistemas HPC.
- Formacion y auditoria de metodos: al incluir FSL con codigo fuente en `/opt/fsl/src` y exponer `licences`, el entorno es inspeccionable y adecuado para cursos o revisiones de conformidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina de resultados del repositorio (`docs/results.md`) para los datos por metodo, pero las cifras no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no publica consumo de memoria para T2-weighted; la ejecucion puede hacerse en CPU omitiendo `--nv`.
- GPU recomendadas: no disponible; se indica compatibilidad con NVIDIA mediante `--nv`, sin modelos concretos (A100, H100, RTX 4090, etc.).
- CPU: soportada explicitamente, aunque se espera mayor latencia que con aceleracion NVIDIA.
- Almacenamiento: 20,8 GB de repositorio, y la imagen `.sif` debe descargarse completa con `apptainer pull`; se recomienda espacio libre adicional para resultados y NIfTI intermedios.
- Opciones de despliegue: Apptainer o Singularity con el subcomando `infer` o el menu interactivo; no se documentan servidores de inferencia tipo vLLM, TGI, Ollama ni `llama.cpp`, que no aplican a este paquete.
- Latencia y throughput: no disponibles.
- Otras dependencias: montaje de directorios con `--bind /ruta/escaneos:/data:ro --bind $PWD:/work --pwd /work`; en equipos sin GPU, retirar `--nv`.

## Comparativa con modelos similares

| Aspecto | MIRTO-containers 0.2.0 | Alternativas de segmentacion de anomalias MRI |
|---|---|---|
| Tipo de artefacto | Contenedor Apptainer/Singularity con 9 metodos | Zonas de pesos sueltas o repositorios de codigo, no disponible en detalle |
| Parametros | No disponible | No disponible |
| Contexto | No disponible | No disponible |
| Rendimiento | No publicado en la informacion disponible | No disponible |
| Licencia | Uso investigador, no comercial; FSL incluido | No disponible |
| Disponibilidad | Descarga directa del `.sif` desde Hugging Face y GitHub | No disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Uso exclusivamente investigador y no comercial: la licencia es "other" ("see-page") y el propio contenedor incluye FSL, cuyas condiciones se aplican al conjunto. No usar en produccion clinica sin revisar `docs/licensing.md` y la licencia de cada componente.
- Cada pieza de software tiene su propia licencia; ejecutar `licences` dentro del contenedor antes de distribuir resultados u otros artefactos.
- Los metodos son no supervisados: no hay garantia de deteccion universal de patologias y los falsos positivos en estructuras normales son un riesgo esperable.
- No se publican metricas de rendimiento en la informacion disponible; cualquier afirmacion de precision requiere consultar `docs/results.md` y el articulo.
- No se especifican sesgos de poblacion, composicion de fabricantes de escaneres ni rango de edades de origen de los datos.
- Entrada limitada a MRI T2-weighted de cerebro en NIfTI; no se documenta soporte para otras secuencias, otras regiones anatomicas ni otros formatos.
- Dependencia de montajes explicitos de directorios en Apptainer/Singularity; errores de permisos o de rutas son la causa mas probable de fallo de ejecucion.
- Integridad: comprobar `sha256sum mirto-0.2.0.sif` frente a `mirto-0.2.0.sif.sha256` antes de usar la imagen en un entorno de investigacion.
- Tamano de 20,8 GB y ausencia de red en ejecucion implican que las actualizaciones requieren descargar de nuevo el contenedor completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/MIRTO-containers
- Contenedor: https://huggingface.co/soumickmj/MIRTO-containers/resolve/main/mirto-0.2.0.sif
- Documentacion de contenedores: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/containers.md
- Articulo: https://arxiv.org/abs/2610.02136
- Codigo y documentacion: https://github.com/soumickmj/MIRTO
- Resultados: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Licencias: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/licensing.md
