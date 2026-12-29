# TheBarLab/perturbation-aging-clocks

## Resumen

TheBarLab/perturbation-aging-clocks es un paquete de benchmark y diagnóstico publicado por el laboratorio de Daniel Z. Bar (Gray Faculty of Medical & Health Sciences, Universidad de Tel Aviv) que agrupa relojes transcriptómicos de envejecimiento diseñados para evaluar pantallas de perturbación single-cell sin metadatos auxiliares. No es un único modelo generativo, sino una suite de 11 relojes congelados (regresión Ridge sobre pseudobulk, variantes lineales single-cell y redes MLP residuales), un ensemble de 58 relojes elegibles (Rashomon) y aproximaciones nulas replicadas para falsación estadística.

El problema que aborda es la ausencia de controles rigurosos a la hora de interpretar si una perturbación "rejuvenece" una célula según la salida de un reloj de edad: el paquete cuantifica la sensibilidad de los rankings a la composición de cohorte, la modalidad (pseudobulk frente a single-cell) y el solapamiento con genes de estrés. Es relevante ahora porque las pantallas de perturbación tipo Perturb-seq se están usando como candidatas a intervenciones antienvejecimiento sin auditorías sistemáticas.

Técnicamente son modelos ligeros (unos 47 MB los 11 relojes principales, 0,3 GB el repositorio completo), operan sobre 20.080 genes codificantes Ensembl y no cuentan con arquitectura transformer, parámetros en escala de miles de millones ni ventana de contexto lingüístico; su "contexto" es la matriz de expresión génica por célula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Relojes lineales Ridge sobre pseudobulk (`LinearPB`) y single-cell (`LinearSC`) más redes MLP residuales (`CleanScResMLP`) con medias Polyak; conjunto Rashomon de 62 miembros (58 estrictamente elegibles) |
| Parametros totales | No disponible como recuento único; los 11 relojes principales ocupan ~47 MB en safetensors; repositorio completo 0,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de lenguaje); entrada: 20.080 genes codificantes Ensembl de `protein_coding_var.parquet` |
| Tipos de cuantizacion | No disponible; los checkpoints se distribuyen en safetensors con metadatos de calibración (`a0`, `a1`, `arm_name`, `arch`) y `b_sex = 0.0` |
| Idiomas soportados | No disponible (no es modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (100 % del paquete, sin ficheros pickle) |
| Libreria | safetensors |
| Pipeline | No disponible |
| Tamano del repositorio | 0,3 GB |
| Inferencia | NumPy puro con `score_anndata.py` (sin PyTorch); diferencia frente a los checkpoints PyTorch originales `< 5e-5` años en los 11 relojes principales |
| Formato de entrada | `.h5ad` con UMI crudos sin normalizar; mapeo por Ensembl ID o símbolo HGNC; transformación `log1p(CP10k)` con denominador limpio excluyendo `MT-`, `RPL`/`RPS` |

## Arquitectura y entrenamiento

La suite combina tres familias de modelos. La familia `LinearPB` es una regresión Ridge entrenada sobre pseudobulk: el modelo primario es `LinearPB_PairOnly_Arm3_CleanCore`, acompañado de dos ablaciones de brazo de features (`Arm0`, `Arm2`). La familia `LinearSC` agrupa tres relojes lineales entrenados a nivel single-cell con promediado Polyak, y la familia `CleanScResMLP` está formada por cinco redes MLP residuales también con Polyak. A esto se añade el ensemble Rashomon: 56 relojes `LinearPB` (producto de combinaciones `Arm x Reg`, leave-fold-out y bootstrap de componentes) que, junto con los 6 relojes SC/ResMLP, conforman 62 miembros, de los cuales 58 pasan el criterio estricto (`passes_strict_bar` en `freeze_manifest.json`).

Los datos de entrenamiento proceden de CELLxGENE Census LTS `2025-11-08`: 175 datasets bloqueados de 79 colecciones, de los cuales 113 aportan (94 de desarrollo y 19 de test), con atribución completa en `training_datasets_credits.csv` (incluye `collection_name`, `dataset_title`, `collection_doi` y URL de citación). El orden génico se fija a 20.080 genes codificantes. La calibración se almacena en cada checkpoint (`a0`, `a1`) y los coeficientes de sexo se anulan explícitamente (`b_sex = 0.0`). El paquete incorpora además diagnósticos de falsación: 10 y 100 relojes nulos con edad de donante permutada dentro de cohorte, 25 nulos `LinearSC` y 25 nulos `CleanScResMLP` emparejados por arquitectura y permutación, 56 ablaciones de cohorte y cola de edad (`OneK1K`, `AIDA`, `BrainPFC`, `Eye`, `Fold-0`, 330 pares de edad compartida, `Oldest 100-600` frente a muestreos aleatorios emparejados, en modos `FullRefit` y `FixedMask`) y 10 ensembles nulos con permutación compartida (110 relojes).

## Capacidades

- Puntuación de edad transcriptómica por célula individual y por grupo de perturbación a partir de recuentos UMI crudos en `.h5ad`.
- Cálculo de desplazamientos a nivel de perturbación frente a controles no dirigidos (`non-targeting`), devolviendo simultáneamente PB, SC, ResMLP, `SC_median_8` y las estadísticas del ensemble estricto de 58 miembros (mediana, desviación estándar, IQR y fracción de acuerdo a la baja).
- Agregación por gen o etiqueta arbitraria mediante `--groupby` y comparación con control mediante `--control`.
- Auditoría de robustez: particiones mitad-mitad de células, contraste pseudobulk frente a single-cell y evaluación de solapamiento con genes de estrés.
- Cuantificación de incertidumbre mediante ensembles Rashomon y comparación contra distribuciones nulas emparejadas.
- Exportación de pesos legibles en CSV (`primary_linear_arm3_weights.csv`, con `weight_std` precalibrado y `weight_std_recalibrated = 0.520 * weight_std`).
- Verificación de integridad mediante `SHA256SUMS.txt`.
- No incluye generación de texto, visión, audio, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Auditoría de pantallas Perturb-seq: puntuar cada grupo de perturbación frente a controles `non-targeting` con `score_anndata.py --groupby gene --control non-targeting` y comprobar si el desplazamiento se mantiene en PB, SC y ResMLP; apropiado porque el paquete reporta las cuatro vistas en paralelo.
- Falsación de candidatos a rejuvenecimiento: comparar la posición de una perturbación frente a los 100 relojes nulos PB y los 25 nulos emparejados por arquitectura para descartar que el efecto provenga del azar en la permutación de edades.
- Control de sesgo por composición de cohorte: ejecutar las 56 ablaciones de cohorte (`OneK1K`, `AIDA`, `BrainPFC`, `Eye`, `Fold-0`, colas de edad) y comprobar si la clasificación de perturbaciones cambia al eliminar tejidos o cohortes concretas.
- Análisis de sensibilidad al muestreo de células: repetir la puntuación sobre submuestras split-half para estimar la variabilidad del ranking antes de seleccionar intervenciones.
- Selección de genes candidatos mediante inspección de pesos: usar `primary_linear_arm3_weights.csv` para identificar los genes con mayor peso absoluto y contrastarlos con firmas de estrés conocidas.
- Integración en pipelines bioinformáticos ligeros: `score_anndata.py` solo exige NumPy, safetensors, pandas, scipy y anndata, sin PyTorch, por lo que puede ejecutarse en contenedores de análisis con recursos limitados.
- Reproducibilidad de estudios: el manifiesto congelado (`freeze_manifest.json`, flags `passes_strict_bar`, métricas OOB y pendientes de calibración), el listado de 175 datasets y los checksums permiten reconstruir exactamente la evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El paquete incluye métricas de ajuste y calibración en `freeze_manifest.json` (flag `passes_strict_bar`, métricas OOB y pendientes de calibración) y una comprobación de paridad de inferencia: la implementación NumPy iguala a los checkpoints PyTorch con error inferior a `5e-5` años en los 11 relojes principales. La model card indica que los relojes pan-tejido single-cell presentan precisión absoluta modesta en edad del donante, sin cifra concreta en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los 11 relojes principales ocupan ~47 MB en safetensors; el repositorio completo suma 0,3 GB, de los cuales ~204 MB corresponden a los 25 nulos `CleanScResMLP`. La inferencia se ejecuta en CPU.
- GPU recomendadas: no se requieren GPU; la puntuación usa NumPy puro y memoria limitada por la matriz de entrada (células x 20.080 genes). GPU opcional para acelerar operaciones matriciales.
- Cabe en cualquier GPU de consumo: incluso en tarjetas sin memoria dedicada relevante como RTX 3060, RTX 4090 o GTX series, ya que el cuello de botella es RAM y tamaño del `.h5ad`, no VRAM.
- Opciones de despliegue: ejecución directa de `score_anndata.py` desde línea de comandos o importado como módulo Python; descarga de artefactos con `huggingface_hub`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Familia | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| perturbatoin-aging-clocks (este) | Relojes transcriptómicos + benchmark de falsación | ~47 MB (11 relojes principales); 0,3 GB repo | No aplica; 20.080 genes | MIT | Hugging Face |
| Relojes de edad transcriptómicos publicados (p. ej. variantes tipo CellAge) | Reloj transcriptómico | No disponible | No disponible | No disponible | no disponible |
| Alternativas estándar de relojes epigenéticos o proteicos | No aplica a pantallas single-cell | No disponible | No disponible | No disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables con cifras verificables de parámetros, licencia y disponibilidad. La model card no cita comparaciones numéricas con relojes alternativos; se limita a señalar que los relojes pan-tejido single-cell tienen precisión absoluta modesta para edad del donante.

## Limitaciones y advertencias

- No es un predictor clínico de edad ni un detector autónomo de rejuvenecimiento; el propio autor lo etiqueta como suite de investigación y falsación.
- Los rankings de perturbaciones de edad baja son sensibles al muestreo de células, a la modalidad del reloj (pseudobulk frente a single-cell), a la composición de la cohorte de entrenamiento y al solapamiento directo con genes de estrés.
- Precisa evaluar cualquier candidato en PB y SC, con submuestras split-half y con endpoints funcionales independientes; una única métrica no es concluyente.
- Requiere `adata.X` con UMI crudos sin normalizar ni escalar; entradas log-transformadas o pre-escaladas invalidan la puntuación.
- Filtro de genes obligatorio en la transformación `log1p(CP10k)` (excluye `MT-`, `RPL`/`RPS`); no aplicarlo altera los resultados.
- El mapeo génico depende de IDs Ensembl o símbolos HGNC contra `protein_coding_var.parquet`; genes ausentes o renombrados se descartan.
- Los coeficientes de sexo están forzados a cero (`b_sex = 0.0`), por lo que las diferencias de sexo se neutralizan en lugar de modelarse.
- Solo se cubre expresión génica single-cell humana; no hay modalidades de imagen, secuencia genómica o multimodalidad.
- El paquete usa `huggingface_hub` con la ruta `d6557356/perturbation-aging-clocks` en el ejemplo de la model card, distinta del ID del repositorio; conviene verificar esa referencia antes de automatizar descargas.
- La licencia MIT permite uso comercial, pero el autor desaconseja explícitamente interpretaciones clínicas o diagnósticas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheBarLab/perturbation-aging-clocks
- Estudio en curso citado por el autor (no enlazado en la información disponible): "Can transcriptomic clocks be used on single-cell perturbations?"
- CELLxGENE Census LTS `2025-11-08` (fuente de datos, sin URL proporcionada en la información disponible).
