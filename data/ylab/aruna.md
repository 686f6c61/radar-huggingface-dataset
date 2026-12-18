# ylab/ARUNA

## Resumen

ARUNA es un conjunto de modelos preentrenados de autoencoder convolucional de eliminación de ruido (denoising convolutional autoencoder) auto-supervisado que aumenta la resolución de metilomas de ADN obtenidos mediante secuenciación dirigida (como RRBS) hasta resolución de genoma completo (WGBS). Lo desarrolla el laboratorio ylab y se distribuye como modelos auxiliares de la herramienta de línea de comandos `aruna`, con código y pipelines de preprocesamiento en GitHub.

El modelo opera sobre "rebanadas de metilación" (methylation slices): una ventana de 128 CpGs de la muestra objetivo apilada con la misma ventana de otras muestras, de forma que tanto la correlación local entre CpGs como la estructura entre muestras informan cada imputación. Se publica un modelo independiente por autosoma (chr1 a chr22) en formato PyTorch y un índice de posiciones CpG de referencia para hg38 (27,9 millones de CpGs).

Es relevante porque permite reconstruir la metilación en regiones no cubiertas por ensayos económicos de baja cobertura (RRBS) sin necesidad de secuenciar el genoma completo, lo que reduce costes en estudios de epigenómica a escala de cohorte. El repositorio ocupa 0,3 GB y la licencia es BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional de eliminación de ruido (denoising convolutional autoencoder), auto-supervisado |
| Parametros totales | no disponible (pesos totales de los 22 modelos: 262 MB en formato PyTorch) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 128 CpGs por rebanada de metilación |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo genómico, no de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch state dict (`.pth`), un fichero por autosoma; índice CpG en `.npz` |

## Arquitectura y entrenamiento

ARUNA es un autoencoder convolucional de eliminación de ruido entrenado de forma auto-supervisada sobre datos de secuenciación de bisulfito de genoma completo (WGBS) de GTEx. Cada modelo se especializa en un autosoma (chr1 a chr22) y trabaja sobre ventanas de 128 CpGs apiladas con la misma ventana de otras muestras de la cohorte, combinando información de correlación local entre CpGs y estructura entre muestras para reconstruir los valores de metilación ausentes.

El repositorio incluye además `hg38_cpg.npz`, un array ordenado con la posición de inicio (base 0) de cada CpG en hg38 chr1–chr22 (27,9 millones de CpGs), que define el orden de CpGs que usan los modelos. Para cohortes de menos de 8 muestras, la herramienta completa las rebanadas con un panel de referencia de muestras RRBS de ENCODE alojado en `ylab/encode_preprocessed`. No se dispone de detalles adicionales sobre número de tokens, composición exacta del dataset ni técnicas de regularización más allá de lo indicado en la model card.

## Capacidades

- Imputación y aumento de resolución de metilomas de ADN: convierte datos dispersos de RRBS en perfiles de metilación a resolución de genoma completo.
- Procesamiento por autosoma: un modelo dedicado por cada cromosoma autosómico (chr1–chr22).
- Manejo de ventanas de 128 CpGs con información entre muestras (cohortes).
- Integración con panel de referencia ENCODE para cohortes pequeñas (menos de 8 muestras).
- Salida en formato bedGraph con todos los CpGs de chr1–chr22, conservando los CpGs medidos tal cual.
- Entrada basada en ficheros de cobertura merged-CpG de Bismark alineados a hg38 (`coverage2cytosine --merge_CpG --zero_based`).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, tool calling ni agentes.

## Casos de uso

- Estudios epigenómicos de cohortes con presupuesto limitado: secuenciar las muestras con RRBS (bajo coste) y usar ARUNA para reconstruir la metilación en regiones no cubiertas, evitando el coste del WGBS completo.
- Análisis de asociación epigenómica (EWAS): obtener perfiles de metilación densos en todos los CpGs de chr1–chr22 para aumentar la potencia estadística de los análisis de asociación.
- Integración de datos multiensayo: armonizar muestras RRBS y WGBS de un mismo estudio llevando las RRBS a resolución de genoma completo.
- Biomarcadores de metilación: reconstruir regiones concretas no cubiertas por RRBS que sean candidatas a biomarcador en enfermedades o tejidos específicos.
- Cohortes pequeñas: usar el panel de referencia ENCODE RRBS que la herramienta incorpora automáticamente cuando hay menos de 8 muestras, permitiendo aplicar el método en estudios piloto.
- Pipelines de investigación reproducibles: integrar `aruna impute` en flujos de análisis bioinformático sobre ficheros de cobertura de Bismark, con salida bedGraph lista para análisis posteriores.
- Validación de regiones de interés: priorizar regiones candidatas antes de decidir qué muestras secuenciar a mayor profundidad o con WGBS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos totales de los 22 modelos suman 262 MB, por lo que la huella de memoria es reducida y compatible con GPU de consumo.
- GPU recomendadas: no disponible; por el tamaño de los pesos, cualquier GPU con unos pocos GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (el repositorio completo ocupa 0,3 GB).
- Opciones de despliegue: la herramienta oficial `aruna` (instalable con `pip install -e .` desde el repositorio de GitHub), que descarga los modelos automáticamente y verifica sus checksums en el primer uso; los pesos son state dicts de PyTorch cargables directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Se trata de un modelo especializado en imputación de metilación de ADN, una categoría distinta a la de los modelos de lenguaje, y no se han aportado alternativas en la documentación disponible.

## Limitaciones y advertencias

- Modelo específico de genoma humano hg38: los modelos y el índice CpG están definidos para chr1–chr22 de hg38; no se indica soporte para otros genomas, cromosomas sexuales u otras especies.
- Dependencia del panel de referencia: para cohortes de menos de 8 muestras se completa con muestras RRBS de ENCODE, lo que puede introducir sesgos propios de ese panel.
- Entrada restringida: requiere ficheros de cobertura merged-CpG de Bismark alineados a hg38 con el formato exacto indicado (`coverage2cytosine --merge_CpG --zero_based`).
- Riesgo de imputación inexacta: al ser un método de imputación, los valores reconstruidos en CpGs no medidos son estimaciones y no mediciones reales; los CpGs medidos se conservan tal cual.
- Sin benchmarks publicados en la información disponible: no hay métricas de rendimiento verificables en el repositorio.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; conviene revisar los términos completos antes de uso en producción.
- No es un modelo de lenguaje: no debe evaluarse ni utilizarse para tareas de texto, código o razonamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ylab/ARUNA
- Código, documentación y pipelines de preprocesamiento: https://github.com/ylaboratory/ARUNA
- Panel de referencia ENCODE RRBS: https://huggingface.co/datasets/ylab/encode_preprocessed
- Publicación: Singh, J., Lee, W. H., Yu, G., & Yao, V. (2026). ARUNA: Slice-based self-supervised imputation for upscaling DNA methylation sequencing assays. *bioRxiv*, 2026-01.
