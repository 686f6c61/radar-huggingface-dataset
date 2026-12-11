# RUIMA294264/Mol-1

## Resumen

Mol-1 es un espejo no oficial, byte a byte idéntico, del modelo Mol-1 publicado por molence (versión v1.0.0, commit `7480cc41a7c64b5c517709184bdc81c08dbd5fdb`, licencia Apache-2.0). El repositorio de Hugging Face lo mantiene el usuario RUIMA294264 con el objetivo de facilitar la descarga desde China continental a través de hf-mirror.com. No se trata de un modelo nuevo ni de una variante afinada: los pesos y los datos de referencia provienen del bucket oficial de release de molence y se verifican mediante `CHECKSUMS.sha256`.

El artefacto principal es `checkpoint/mol-1-base.pt`, un checkpoint de 2.393.615.173 bytes (aproximadamente 2,4 GB) que corresponde al modelo base. El repositorio incluye además componentes auxiliares: el fichero de componentes CCD en formato CIF junto con su índice RDKit, datos de clustering por entidad, índices de secuencia a PDB, cachés de fechas de release, tablas de obsolescencia y una base de datos de secuencias para búsqueda de plantillas (`pdb_seqres_20261001.fasta`). El tamaño total del repo es de 5,8 GB.

Por la naturaleza de los componentes (CCD, secuencias PDB, búsqueda de plantillas, fechas de release) el modelo está orientado a tareas de biología estructural y química computacional, presumiblemente predicción de estructura de proteínas o de complejos, aunque la model card disponible no detalla la arquitectura ni el pipeline de inferencia más allá del comando `mol pred` o `python -m mol.runner.inference`. La información técnica publicada en esta ficha es escasa y muchos campos quedan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (los componentes CCD/PDB sugieren un modelo para biología estructural) |
| Parámetros totales | no disponible (checkpoint de 2.393.615.173 bytes) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoint `mol-1-base.pt`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. Los artefactos incluidos en el repositorio (componentes CCD en CIF con índice RDKit, clustering por entidad, índice secuencia-PDB, caché de fechas de release y base de datos de secuencias `pdb_seqres_20261001.fasta`) apuntan a un sistema de predicción estructural que combina un modelo neuronal con búsqueda de plantillas contra PDB y metadatos químicos del Chemical Component Dictionary.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado. El repositorio es un espejo del release oficial v1.0.0; cualquier detalle de entrenamiento debería consultarse en el repositorio GitHub de molence, no incluido en la información proporcionada.

## Capacidades

- Predicción estructural a partir de secuencias, invocable mediante `mol pred` o `python -m mol.runner.inference`.
- Búsqueda de plantillas contra la base de datos `pdb_seqres_20261001.fasta`.
- Uso de componentes químicos del CCD (Chemical Component Dictionary) mediante ficheros CIF e índices RDKit.
- Manejo de metadatos de release y obsolescencia de entradas PDB (`release_date_cache.json`, `obsolete_to_successor.json`).
- Agrupamiento por entidad para deduplicación o selección de representantes (`clusters-by-entity-40.txt`).
- Soporte de descarga acelerada en China continental vía hf-mirror.com.
- No se dispone de información sobre tool calling, agentes, capacidades multilingües ni modos de razonamiento extendido.

## Casos de uso

- Predicción de estructura de proteínas: ejecutar `mol pred` sobre secuencias de interés usando el checkpoint base y los componentes CCD para obtener modelos estructurales, aprovechando la base de plantillas PDB incluida.
- Búsqueda de plantillas estructurales: utilizar `search_database/pdb_seqres_20261001.fasta` para identificar homólogos en PDB antes de predecir, lo que reduce el coste computacional en secuencias con plantilla conocida.
- Análisis de ligandos y componentes químicos: emplear `common/components.cif` y `components.cif.rdkit_mol.pkl` para integrar información de moléculas pequeñas en pipelines de química computacional con RDKit.
- Deduplicación de datasets estructurales: usar `clusters-by-entity-40.txt` para agrupar cadenas por entidad al 40 % de identidad y evitar fugas en conjuntos de evaluación.
- Filtrado de entradas obsoletas: aplicar `obsolete_to_successor.json` y `obsolete_release_date.csv` para mapear identificadores PDB retirados a sus sucesores en bases de datos históricas.
- Despliegue en infraestructura china: descargar el modelo desde hf-mirror.com y verificar integridad con `sha256sum -c CHECKSUMS.sha256`, útil en entornos con acceso restringido a huggingface.co.
- Reproducibilidad de experimentos: al ser un espejo byte a byte del commit fijado, permite replicar resultados del release oficial v1.0.0 sin depender de la disponibilidad del bucket original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint pesa 2,4 GB en precisión original; la VRAM necesaria dependerá del modo de ejecución (CPU/GPU) y de si se cargan los componentes auxiliares en memoria.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del checkpoint (2,4 GB) es compatible con GPUs de consumo de 8 GB o más en teoría, pero no se confirma en la documentación.
- Opciones de despliegue: el repositorio solo documenta la ejecución mediante `mol pred` o `python -m mol.runner.inference` desde el código fuente incluido en `source/mol-1-7480cc41a7c64b5c517709184bdc81c08dbd5fdb.tar.gz`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación fundamentada.

## Limitaciones y advertencias

- Es un espejo no oficial: la responsabilidad de mantenimiento y actualización recae en RUIMA294264, no en molence.
- La model card no documenta arquitectura, datos de entrenamiento ni evaluación; cualquier uso en producción requiere consultar el repositorio oficial en GitHub.
- No se especifican sesgos conocidos ni tasas de alucinación.
- No se documentan limitaciones de contexto ni de idioma.
- Licencia Apache-2.0: permite uso comercial y modificación, pero se recomienda conservar los avisos de copyright y verificar la procedencia de los datos auxiliares (CCD, PDB) que pueden tener sus propias licencias.
- La integridad del espejo debe verificarse siempre con `sha256sum -c CHECKSUMS.sha256` antes de usar los pesos.
- El repositorio no incluye el código fuente como submódulo, sino como archivo tar.gz; conviene extraerlo y revisar el commit fijado antes de ejecutar.
- No hay garantía de que el bucket de origen permanezca disponible; este espejo mitiga ese riesgo pero no lo elimina a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RUIMA294264/Mol-1
- Repositorio oficial en GitHub: https://github.com/molence/Mol-1
- Commit fijado: `7480cc41a7c64b5c517709184bdc81c08dbd5fdb` (v1.0.0, Apache-2.0)
- Bucket de release oficial: `mol-1-release.oss-cn-shanghai.aliyuncs.com`
- Espejo de Hugging Face para China: https://hf-mirror.com
