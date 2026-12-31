# wq2012/ribline-anatomical-scf

## Resumen

ribline-anatomical-scf es un checkpoint oficial del pipeline **ribline** (v0.3.2) para la extracción de líneas centrales (centerlines) de costillas en tomografías computarizadas (CT) torácicas 3D, junto con un atlas estadístico de 24 costillas. Lo desarrolla el autor de Hugging Face `wq2012` y se describe en el artículo "Hybrid Context Forests and Bilateral Viterbi Matching for 3D Rib Centerline Tracing in CT" (arXiv:2610.16047).

Se trata de una variante **Anatomically Anchored Semantic Context Forest (SCF)**: un bosque aleatorio de 150 árboles y profundidad máxima 24 (serializado en `joblib`) que combina 286 características, incluyendo coordenadas torácicas canónicas ancladas al ápice pulmonar y a la línea media vertebral. A diferencia de otros modelos del mismo suite, esta variante está diseñada para ejecutarse **íntegramente en CPU**, sin PyTorch ni GPU, lo que la hace adecuada para entornos clínicos con recursos limitados.

El modelo resuelve el etiquetado y trazado de las 24 costillas (R01–R12, L01–L12) sobre volúmenes CT de 2 mm del benchmark SCR (Siemens Corporate Research). En la evaluación de 12 escaneos obtiene una distancia Chamfer etiquetada (LCD) de 2,88 ± 1,32 mm y una precisión de etiquetado del 95,1 %, por detrás de la variante completa Hybrid SCF + 3D U-Net (2,05 mm y 97,2 %) pero con un coste computacional mucho menor. Su relevancia actual radica en que ofrece un nivel de precisión cercano al estado del arte en un formato ligero y desplegable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bosque aleatorio (Semantic Context Forest, 150 arboles, max_depth=24) con 286 caracteristicas + atlas estadistico de 24 costillas; pipeline hibrido con Stage 3 (Viterbi bilateral) |
| Parametros totales | No aplica (modelo basado en arboles, no en pesos neuronales); no se reporta numero de parametros |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje); procesa volumenes CT 3D completos |
| Tipos de cuantizacion | No aplica (serializacion `joblib` de scikit-learn; no hay cuantizacion de pesos) |
| Idiomas soportados | No disponible (modelo de imagen medica, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`rib_forest_anatomical.joblib`, `rib_atlas.joblib`); configuracion en JSON (`feature_config_anatomical.json`) |

## Arquitectura y entrenamiento

El modelo es un **Anatomically Anchored Semantic Context Forest**: un bosque aleatorio de 150 árboles con profundidad máxima 24 entrenado sobre un descriptor de 286 características. A diferencia de los bosques aleatorios con invariancia traslacional que dependen solo de parches locales de intensidad, este variante condiciona cada división de los árboles a coordenadas torácicas canónicas relativas al ápice pulmonar detectado automáticamente (`Z_apex`) y a la línea media vertebral (`X_spine(Z)`). El descriptor se compone de: 28 características diferenciales multiescala (intensidad HU estandarizada, intensidad suavizada gaussiana, magnitud de gradiente, 6 derivadas de segundo orden y laplaciano a escalas σ ∈ {1,0, 2,0, 4,0} mm); 3 características de tubularidad (proxy de curvatura diagonal por escala, sin descomposición eigénica de Hessian ni filtro de Frangi); 5 características de coordenadas torácicas canónicas y distancia euclídea al parénquima pulmonar segmentado (`(|u|, u, v, w, d_lung)`); y 250 diferencias de intensidad con desplazamientos aleatorios (semilla 42) en pares de offsets 3D dentro de `[-12, +12]^3` vóxeles (±24 mm).

El entrenamiento se realizó sobre los **47 escaneos anotados** (1.116 costillas) del benchmark SCR de CT torácica de 2 mm, con validación cruzada de 5 pliegues sobre 59 escaneos anotados (1.402 costillas). El atlas estadístico de 24 costillas se ajustó sobre esos mismos 47 escaneos. No se emplearon técnicas de RLHF/DPO (no proceden en este dominio). El pipeline completo combina el bosque SCF con una etapa final (Stage 3) de emparejamiento Viterbi bilateral para optimizar las trayectorias.

## Capacidades

- Extracción de líneas centrales 3D de las 24 costillas (R01–R12, L01–L12) en volúmenes CT torácicos de 2 mm.
- Etiquetado anatómico de costillas con precisión simétrica a 10 mm del 95,1 % en el conjunto de evaluación de 12 escaneos.
- Anclaje anatómico automático mediante detección del ápice pulmonar (`Z_apex`) y de la línea media vertebral (`X_spine(Z)`).
- Segmentación de parénquima pulmonar para calcular la distancia al pulmón (`d_lung`).
- Ejecución íntegra en CPU sin PyTorch ni GPU (`pip install ribline`).
- Inferencia por línea de comandos (`python -m ribline.scripts.infer_anatomical_scf`) o mediante la API `RibLinePipeline.from_pretrained`.
- Carga independiente de objetos (atlas, bosque) mediante `load_pretrained_models(..., load_unet=False)`.
- No tiene capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling ni agentes.

## Casos de uso

- **Planificación quirúrgica torácica**: el pipeline extrae y etiqueta automáticamente las 24 costillas a partir de un CT, permitiendo a cirujanos identificar costillas concretas (R01–R12, L01–L12) en 3D con una LCD de 2,88 mm, sin necesidad de GPU en el quirófano.
- **Análisis de fracturas costales en urgencias**: dado un CT torácico, el modelo genera las líneas centrales de referencia que sirven para localizar y numerar fracturas automáticamente, con una precisión de etiquetado del 95,1 % que reduce el tiempo de revisión manual.
- **Investigación epidemiológica y cribado**: procesamiento por lotes de cohortes de CT en infraestructura CPU, aprovechando que no requiere PyTorch ni GPU, para estudios poblacionales de patología costal.
- **Integración en PACS o visores DICOM**: como componente de preprocesado que devuelve geometrías de costillas etiquetadas para superponer en visores clínicos, usando la API `RibLinePipeline.from_pretrained` dentro de un servicio Python.
- **Generación de datos de entrenamiento para modelos 3D**: las etiquetas y centerlines generados con 95,1 % de precisión pueden usarse para preanotar datasets y acelerar el etiquetado de nuevos estudios, reduciendo el coste de anotación manual.
- **Control de calidad y auditoría de anotaciones**: el modelo, con su atlas estadístico de 24 costillas, puede comparar anotaciones humanas frente a las predicciones para detectar costillas mal etiquetadas o ausentes (recall 91,3 %, precisión 95,5 % en el ablación reportada).
- **Despliegue en entornos con hardware restringido**: hospitales o laboratorios sin GPU pueden ejecutar la inferencia completa (Stage 1–3) en CPU con `ribline`, a diferencia de las variantes con 3D U-Net que requieren PyTorch.

## Benchmarks y rendimiento

Evaluación sobre 12 escaneos (286 costillas GT tras la corrección documentada en `RIB_007`) y validación cruzada de 5 pliegues sobre 59 escaneos (1.402 costillas):

| Metodo | LCD 12-scan (mm) | Acc 12-scan (%) | LCD 5-Fold CV (mm) | Acc 5-Fold CV (%) |
|---|---|---|---|---|
| Hybrid SCF + 3D U-Net + Stage 3 (suite completa) | 2,05 ± 0,48 | 97,2 | 3,64 ± 3,90 | 91,8 |
| **Anatomically Anchored SCF + Stage 3 (CPU-only, este modelo)** | **2,88 ± 1,32** | **95,1** | **5,28 ± 4,62** | **86,9** |
| Lightweight 3D U-Net + Stage 3 | 3,40 ± 1,99 | 92,0 | 7,44 ± 8,93 | 78,2 |
| 2-Pass Auto-Context SCF Baseline + Stage 3 | 9,36 ± 10,57 | 71,0 | No disponible | No disponible |

Además, en la ablación de 12 escaneos (`benchmark_val12_fixed_gt.json`) se reporta para "RF Pass-1 + Z-sort": LCD 14,10 ± 11,10 mm, UCD 3,31 mm, clDice etiquetado 0,548 / 0,606 (a 3 / 4 mm), exactitud global 64,3 %, 1ª costilla 79,2 %, costillas 2–11 62,9 %, 12ª costilla 63,6 %, recall 91,3 %, precisión 95,5 % (13 FP) y NLD 0,264. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) porque no aplican a este dominio.

## Requisitos de hardware

- **VRAM**: no aplica; el modelo está diseñado para ejecutarse íntegramente en CPU, sin PyTorch y sin GPU.
- **GPU recomendadas**: no se requiere GPU. No hay datos publicados de rendimiento en GPU.
- **Cabe en GPU de consumo**: sí, pero la ejecución prevista es en CPU.
- **Opciones de despliegue**: paquete `ribline` (v0.3.2) vía `pip install ribline`; API `RibLinePipeline.from_pretrained`; `load_pretrained_models(..., load_unet=False)`; CLI `python -m ribline.scripts.infer_anatomical_scf`. Dependencia de serialización: `scikit-learn==1.8.0` y Python >= 3.11.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Almacenamiento**: el repositorio ocupa 0,2 GB.

## Comparativa con modelos similares

| Modelo | Tipo | LCD 12-scan (mm) | Acc 12-scan (%) | LCD CV (mm) | Requiere GPU/PyTorch | Licencia |
|---|---|---|---|---|---|---|
| wq2012/ribline-3d-ct-centerline | Hybrid SCF + 3D U-Net + Stage 3 | 2,05 ± 0,48 | 97,2 | 3,64 ± 3,90 | Sí (U-Net backbone) | No disponible en la información |
| **wq2012/ribline-anatomical-scf** | Anatomically Anchored SCF + Stage 3 (CPU-only) | 2,88 ± 1,32 | 95,1 | 5,28 ± 4,62 | No (CPU-only) | MIT |
| wq2012/ribline-3d-unet | Lightweight 3D U-Net + Stage 3 | 3,40 ± 1,99 | 92,0 | 7,44 ± 8,93 | Sí (U-Net backbone) | No disponible en la información |
| wq2012/ribline-scf-pass2-autocontext | 2-Pass Auto-Context SCF Baseline + Stage 3 | 9,36 ± 10,57 | 71,0 | No disponible | No | No disponible en la información |

La variante `ribline-anatomical-scf` ofrece un compromiso entre precisión y coste computacional: pierde 0,83 mm de LCD y 2,1 puntos de exactitud frente a la suite completa, pero elimina la dependencia de PyTorch y GPU.

## Limitaciones y advertencias

- **Sesgos**: el modelo se entrena únicamente con 47 escaneos del benchmark SCR de 2 mm; no hay evidencia de generalización a otros escáneres, grosores de corte o protocolos DICOM clínicos distintos.
- **Dependencia de la anatomía**: el anclaje depende de la detección automática del ápice pulmonar y de la línea media vertebral; fallos en esa detección degradan el etiquetado. Los resultados empeoran tras correcciones del ground truth (el propio repositorio registra un fix en `RIB_007`).
- **Riesgo de alucinación anatómica**: al ser un modelo estadístico, puede generar trayectorias de costillas plausibles pero incorrectas en anatomías atípicas o con patología grave (fracturas, deformidades). El recuerdo es del 91,3 % y la LCD tiene una desviación de 1,32 mm en 12 escaneos, y de 4,62 mm en validación cruzada.
- **Ausencia de validación clínica**: no hay datos de validación prospectiva ni de rendimiento en datos multicéntricos; no debe usarse como diagnóstico sin supervisión experta.
- **Restricciones de licencia**: licencia MIT, que permite uso comercial y modificación siempre que se conserve el aviso de copyright y la licencia.
- **Requisitos de entorno**: el archivo `joblib` requiere `scikit-learn==1.8.0` y Python >= 3.11; versiones distintas pueden impedir la deserialización.
- **No soporta otros idiomas ni modalidades**: no es un modelo de lenguaje ni de visión general; no procesa texto, imágenes 2D ni otros tipos de imagen médica fuera de CT torácica 3D.
- **Caveat de producción**: las 13 falsos positivos por escaneo reportados en la ablación sugieren que en producción conviene filtrar predicciones con umbrales de confianza o incluir revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ribline-anatomical-scf
- Repositorio `ribline`: https://github.com/wq2012/ribline
- Artículo arXiv: https://arxiv.org/abs/2610.16047
- PDF del artículo: https://arxiv.org/pdf/2610.16047
- Variante completa Hybrid SCF + 3D U-Net: https://huggingface.co/wq2012/ribline-3d-ct-centerline
- Variante 3D U-Net: https://huggingface.co/wq2012/ribline-3d-unet
- Variante 2-Pass Auto-Context SCF: https://huggingface.co/wq2012/ribline-scf-pass2-autocontext
