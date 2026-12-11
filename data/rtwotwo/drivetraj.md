# Rtwotwo/DriveTraj

## Resumen

DriveSTA (publicado en Hugging Face bajo el identificador Rtwotwo/DriveTraj) es un artefacto de investigacion para planificacion de trayectorias en conduccion autonoma, desarrollado por el autor Rtwotwo en el contexto del benchmark NAVSIM. No se trata de un modelo de lenguaje, sino de un repositorio de activos que combina una coleccion masiva de bancos de trayectorias candidatas junto con cuatro checkpoints entrenados de un planificador (Base/Scale x Stage 1/Stage 2). El paquete resuelve el problema de reproducibilidad en la investigacion de planificacion end-to-end: libera tanto los datos derivados (trayectorias muestreadas y puntuadas) como los pesos finales, de forma que otros grupos puedan auditar, reentrenar o comparar sin regenerar el pipeline de minado.

El repositorio pesa 157,4 GB e incluye 308.119 escenas repartidas en 48 archivos `.tar.gz` independientes (103.288 escenas de Navtrainval y 204.831 de SimScale), mas metadatos inmutables de entrenamiento. Cada escena contiene 3.072 trayectorias candidatas completas con forma `[8, 3]` (x, y, heading en marco ego, muestreadas cada 0,5 s), junto con sus puntuaciones y metadatos de construccion.

Es relevante ahora porque la comunidad de conduccion autonoma carece de releases de datos derivados verificables y con checksums por shard: este repositorio ofrece manifiestos SHA-256 por archivo, scripts de verificacion y reparacion selectiva, y conserva los marcadores de estado originales del minado (25 escenas reales y 8.514 sinteticas con carencias de banco alto) en lugar de ocultarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (planificador de trayectorias; el codigo de modelo se mantiene en repo separado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `.ckpt` sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 (codigo y metadatos de release); datasets y modelos de terceros conservan sus propios terminos |
| Formato de pesos | `.ckpt` (PyTorch); trayectorias en arrays legibles con NumPy mmap dentro de `.tar.gz` |
| Tamano del repositorio | 157,4 GB (146,44 GiB de activos binarios + ~170 MiB de inventarios) |
| Escenas liberadas | 308.119 (103.288 Navtrainval + 204.831 SimScale) |
| Checkpoints | 4: `base_s1.ckpt`, `base_s2.ckpt`, `scale_s1.ckpt`, `scale_s2.ckpt` |
| Trayectorias por escena | 3.072 candidatas completas + subconjunto de alta puntuacion |
| Forma de trayectoria | `[8, 3]` (x, y, heading), muestreo cada 0,5 s |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del planificador: la model card indica explicitamente que la implementacion completa de NAVSIM, el modelo y el minado se mantienen en un repositorio separado del de activos. Lo que si se documenta es la receta de entrenamiento de la variante Scale, que usa 232.672 escenas (103.263 reales + 129.409 sinteticas), una cifra distinta de la coleccion completa liberada de 308.119 escenas. Los indices de entrenamiento inmutables se incluyen en el archivo de metadatos, lo que permite reconstruir exactamente que escenas participaron en cada configuracion.

El pipeline incluye un proceso de minado de trayectorias guiado por EPDMS (metrica de evaluacion de NAVSIM) que genera los bancos de candidatas; la model card senala que los bancos minados por EPDMS son entradas separadas y no se incluyen en el paquete. Los cuatro checkpoints preservan byte a byte las salidas originales del entrenamiento, y la validacion del empaquetado cubrio 503 tests, comprobaciones de configuracion y ensayos de dano/recuperacion sobre escenas reales. No se reejecutaron el entrenamiento completo ni la evaluacion completa de benchmarks durante este paso de empaquetado.

## Capacidades

- Generacion de bancos de trayectorias candidatas para planificacion de movimiento en conduccion autonoma: 3.072 trayectorias por escena con coordenadas ego-frame.
- Puntuacion de trayectorias: cada escena incluye scores asociados a las candidatas y metadatos de construccion.
- Planificacion en dos etapas: los checkpoints Stage 1 y Stage 2 permiten estudiar el refinamiento progresivo de la propuesta.
- Dos escalas de modelo: variantes Base y Scale para comparar el efecto del tamano y del volumen de datos.
- Integracion con NAVSIM: los datos estan alineados con el benchmark y sus escenas de entrenamiento/validacion.
- Verificacion y reparacion selectiva: scripts en Python 3.9+ (solo stdlib, mas NumPy para leer arrays) para localizar escenas por token y reparar shards danados.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de experimentos de planificacion: un grupo de investigacion descarga los cuatro checkpoints y los indices inmutables para replicar las cifras publicadas de DriveSTA sin reentrenar desde cero, usando las mismas 232.672 escenas de la receta Scale.
- Auditoria de bancos de trayectorias: con 308.119 escenas y checksums SHA-256 por shard, un equipo de validacion puede comprobar la integridad de los datos derivados antes de incorporarlos a su propio pipeline.
- Entrenamiento de planificadores alternativos: los bancos de candidatas con scores sirven como supervision para modelos de seleccion o reranking de trayectorias, sin necesidad de ejecutar el muestreo original.
- Estudio del efecto de datos sinteticos: la separacion entre 103.263 escenas reales y 129.409 sinteticas en la receta Scale permite ablaciones controladas sobre la proporcion de datos simulados.
- Benchmarking en NAVSIM: comparar un planificador propio contra los checkpoints Base y Scale en las mismas escenas de validacion, con la ventaja de disponer de las trayectorias de referencia ya puntuadas.
- Recuperacion selectiva en produccion de datos: si un shard se corrompe durante la transferencia, el helper de reparacion descarga solo ese archivo y restaura unicamente los ficheros que fallan, reduciendo el coste de red frente a una redescarga completa de 157 GB.
- Docencia y divulgacion: el formato `.tar.gz` por shard y el lector con NumPy mmap permiten trabajar con subconjuntos pequenos en maquinas modestas sin descargar el repositorio entero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion completa de benchmarks no se reejecuto durante el empaquetado y remite al repositorio de codigo separado para las cifras de rendimiento.

## Requisitos de hardware

- Almacenamiento: 157,4 GB para el repositorio completo; se puede trabajar por shards individuales (16 archivos de Navtrainval, 32 de SimScale) para reducir la huella.
- VRAM para inferencia: no disponible; depende de la arquitectura del planificador, que no se documenta en este repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; los checkpoints `.ckpt` requeriran el codigo del repositorio DriveSTA para cargarse.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo de lenguaje). El consumo previsto es via PyTorch y los scripts del repositorio de codigo.
- Memoria RAM: el script de lectura usa NumPy mmap, por lo que el consumo depende del shard abierto y no del total del dataset.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Escenas / datos | Checkpoints | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DriveSTA (este) | Bancos de trayectorias + pesos de planificador | 308.119 escenas | 4 (Base/Scale x S1/S2) | Apache-2.0 | Hugging Face, 157,4 GB |
| Alternativas de planificacion en NAVSIM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en el material proporcionado, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts, tool calling ni generacion de texto; cualquier evaluacion debe hacerse con el codigo de NAVSIM del repositorio separado.
- Arquitectura no documentada en este repositorio: los parametros, la ventana de contexto y los requisitos de VRAM no se pueden determinar a partir de la model card.
- Cobertura incompleta de escenas: se conservan las carencias originales de banco alto (25 escenas reales y 8.514 sinteticas); los marcadores de estado describen resultados de minado, no corrupcion de descarga.
- Dependencias externas no incluidas: imagenes, logs originales, mapas, caches de caracteristicas/evaluacion y bancos minados por EPDMS son entradas separadas que el usuario debe obtener por su cuenta.
- Licencias de terceros: aunque el codigo y los metadatos de release son Apache-2.0, los datasets y modelos preentrenados de terceros conservan sus propios terminos, que pueden restringir el uso comercial.
- Sin validacion de rendimiento en este empaquetado: el entrenamiento y la evaluacion completos no se reejecutaron, por lo que las cifras de rendimiento deben tomarse del repositorio de codigo y no de este release.
- Riesgo de confusion por el nombre: el repositorio se llama DriveTraj pero la model card usa DriveSTA; los nombres de archivo se mantienen estables para no romper manifiestos existentes, lo que puede generar ambiguedad en busquedas.
- Sin datos de sesgo: al no ser un modelo linguistico, no aplican sesgos de lenguaje, pero los datos de conduccion pueden reflejar sesgos de las ciudades y condiciones de captura del dataset original.

## Enlaces

- Hugging Face: https://huggingface.co/Rtwotwo/DriveTraj
- Codigo: https://github.com/Rtwotwo/DriveSTA
- Pagina del proyecto: https://rtwotwo.github.io/DriveSTA/
- Guia de descarga y recuperacion: docs/DOWNLOAD_VERIFY.md (dentro del repositorio)
- Manifiesto escena-a-shard: manifests/scene_to_shard.csv
- Inventario de shards: manifests/shard_summary.csv
- Resumen de validacion: docs/release/validation_summary.json
