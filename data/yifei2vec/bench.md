# Yifei2vec/bench

## Resumen

Yifei2vec/bench no es un modelo de lenguaje, sino un repositorio de datos y artefactos asociado al benchmark `robolab_bimanual`, una extensión bimanual del proyecto RoboLab de NVIDIA Labs. El repositorio aloja los ficheros que, por tamaño, no caben en el repositorio de código: activos de simulación (robots, objetos, escenas, materiales), configuraciones de tareas, manifiestos de integridad y archivos comprimidos con los registros de ejecución de cada experimento. Su función es servir de almacén reproducible para que el código del benchmark pueda descargar y verificar los datos con los que se ejecutan las tareas de manipulación bimanual en Isaac Sim.

El contenido está orientado a investigación en robótica y simulación: no contiene pesos de un modelo entrenado ni una arquitectura de red neuronal publicada en la información disponible. Por tanto, las secciones habituales de parámetros, contexto, cuantización o benchmarks de un modelo de lenguaje no aplican y se indican como no disponibles. El valor del repositorio reside en la reproducibilidad del benchmark y en la trazabilidad de los activos de terceros que lo componen.

La relevancia actual es la de un recurso de evaluación para manipulación bimanual: permite a otros grupos reconstruir el entorno de simulación, verificar la integridad de los ficheros mediante SHA-256 y reproducir las comprobaciones internas del benchmark. El repositorio ocupa 27,6 GB y fue creado y actualizado el 26 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos de simulación, no un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mixta, ver `THIRD_PARTY_NOTICES.md` (varias fuentes, algunas no comerciales y share-alike) |
| Formato de pesos | no disponible; los datos se distribuyen como activos USD/USDa, JSON y archivos `tar.zst` |
| Tamano del repositorio | 27,6 GB |
| Pipeline declarado | robotics |
| Etiquetas | robotics, simulation, bimanual-manipulation, isaac-sim |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura de red, dataset de entrenamiento, número de tokens ni proceso de RLHF/DPO que describir. Lo que el repositorio contiene es la infraestructura de datos de un benchmark de manipulación bimanual construido sobre RoboLab (NVlabs) y ejecutado en Isaac Sim. La estructura interna incluye `assets/` con robots, objetos, escenas, fixtures, fondos y materiales en las rutas que espera el código; `configs/tasks/playground.json` con una configuración de tareas demasiado grande para git; `releases/data_manifest.json` con tamaño y SHA-256 de cada fichero de datos; y `archive/runs/*.tar.zst` y `archive/workspace/*.tar.zst` con registros de ejecución y releases congelados.

La innovación técnica relevante es la reproducibilidad: el manifiesto de datos y el `ARCHIVE_MANIFEST.json` permiten verificar integridad y saber qué quedó fuera de cada archivo. Los registros de ejecución se generaron en simulación y, según el autor, son evidencia para las comprobaciones internas del benchmark, no una tabla de clasificación. Los archivos se descomprimen con `tar -I zstd -xf`.

## Capacidades

- Almacenamiento y distribución de activos de simulación para manipulación bimanual (robots, objetos, escenas, materiales).
- Verificación de integridad de ficheros mediante hashes SHA-256 incluidos en los manifiestos.
- Descarga selectiva de registros de ejecución y releases congelados mediante la herramienta `tools/release/large_files.py`.
- Soporte de reproducción de tareas del benchmark `robolab_bimanual` en Isaac Sim.
- Trazabilidad de licencias de terceros por carpeta y por fuente.
- No ofrece generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: no es un modelo generativo.

## Casos de uso

- Reproducción de experimentos de manipulación bimanual: un grupo descarga los activos y las configuraciones con `large_files.py download` y ejecuta las tareas del benchmark en Isaac Sim con el mismo entorno que el autor.
- Verificación de integridad en CI: integrar `large_files.py verify` en un pipeline para comprobar que los ficheros descargados coinciden con los SHA-256 de `releases/data_manifest.json` antes de lanzar evaluaciones.
- Auditoría de licencias: usar `THIRD_PARTY_NOTICES.md` y los `LICENSE` por carpeta para determinar qué activos pueden reutilizarse en un proyecto comercial y cuáles son solo de investigación.
- Reconstrucción de datos excluidos: regenerar los activos de ClothesNet omitidos a partir de la fuente original con `tools/playground/pants.py`, ya que no se redistribuyen.
- Desarrollo de nuevas tareas: partir de `configs/tasks/playground.json` y de los activos incluidos para definir variantes de tareas bimanuales sin rehacer el entorno desde cero.
- Análisis de registros de ejecución: extraer los `archive/runs/*.tar.zst` para estudiar trayectorias y resultados de las comprobaciones internas del benchmark.
- Docencia e investigación en simulación robótica: disponer de un entorno bimanual reproducible para comparar políticas de control bajo las mismas condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los registros de ejecución son evidencia para las comprobaciones internas del benchmark y no una tabla comparativa de rendimiento.

## Requisitos de hardware

- No aplica VRAM de inferencia de un modelo neuronal: el recurso es un conjunto de datos de 27,6 GB.
- Espacio en disco: al menos 27,6 GB para el repositorio, más el espacio de los archivos extraídos (`tar.zst` descomprimidos) y de la escena de Isaac Sim.
- GPU: se requiere una GPU compatible con Isaac Sim para ejecutar el benchmark; la información disponible no especifica modelos concretos.
- No cabe en el sentido habitual de "consumer GPU": la limitación es de simulación y disco, no de memoria de modelo.
- Despliegue: descarga mediante `tools/release/large_files.py` desde un checkout del repositorio de código; extracción con `tar -I zstd`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Recurso | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yifei2vec/bench | Datos de benchmark de manipulación bimanual | 27,6 GB | Mixta, con fuentes no comerciales | Hugging Face |
| NVlabs/RoboLab | Código base del benchmark (no bimanual) | no disponible | Según el repositorio de código | GitHub |
| Alternativas de benchmark bimanual | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros repositorios de datos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no puede usarse para inferencia, generación ni tareas de NLP o visión.
- Licencia mixta: varias fuentes son no comerciales y share-alike (por ejemplo CC BY-NC-SA 4.0 para derivados de GenieSim, HANDAL y HOPE y para la mayoría de modelos de robot); es obligatorio mantener atribución y términos al reutilizar.
- Contenido excluido: el garment `PL_M1_057` de ClothesNet y todo lo derivado no se redistribuye por restricciones de uso solo de investigación; faltan `assets/objects/garments/clothesnet/`, `assets/objects/playground/zs_pants.usda`, dos configuraciones de tareas y los registros de la tarea de doblado de pantalones.
- Los registros de ejecución provienen de simulación y no constituyen una comparativa de rendimiento entre métodos.
- Dependencia del código externo: las rutas y los manifiestos están pensados para el repositorio de código de `robolab_bimanual`; cambios en ese código pueden romper la reproducibilidad.
- Sin datos de idiomas, sesgos ni alucinación aplicables, al no ser un modelo lingüístico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yifei2vec/bench
- Aviso de licencias de terceros: https://huggingface.co/Yifei2vec/bench/blob/main/THIRD_PARTY_NOTICES.md
- RoboLab (NVlabs): https://github.com/NVlabs/RoboLab
