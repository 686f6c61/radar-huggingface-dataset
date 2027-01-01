# wq2012/ribline-3d-ct-centerline

## Resumen

`ribline-3d-ct-centerline` es el paquete de checkpoints oficiales de **ribline** (v0.3.2), un pipeline híbrido de aprendizaje automático y topología deformable desarrollado por el autor de GitHub **wq2012** para la extracción automática de líneas centrales de costillas y su numeración anatómica (`R01..R12`, `L01..L12`) en tomografías computarizadas (TC) torácicas. El modelo combina tres componentes entrenados: bosques de contexto semántico (SCF) anclados anatómicamente, una 3D U-Net ligera de 339.889 parámetros y un atlas estadístico de caja torácica de 24 costillas, más una etapa final de etiquetado y refinamiento (Stage 3).

El problema que resuelve es la trazabilidad y numeración de costillas en TC 3D, una tarea clásica en imagen médica con alto coste manual. Los checkpoints se entrenaron con las **47 exploraciones anotadas** (1.116 costillas) del benchmark SCR de TC torácico a 2 mm y se evaluaron sobre **12 exploraciones** (286 costillas tras la corrección documentada del ground truth), alcanzando un LCD de 2,05 ± 0,48 mm y un 97,2 % de precisión de etiquetado en esas 12 exploraciones.

Es relevante ahora porque el autor ha publicado una corrección importante: el `rib_unet_3d.pth` anterior era una instantánea intermedia que no reproducía los mapas de probabilidad reportados, y se ha sustituido por el checkpoint de la época 20 (md5 `9e456ba9ff81c402a58436c666f152ef`). Todas las métricas se han recalculado con el código publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: Semantic Context Forests (Pass-1 y Pass-2 auto-context) + 3D U-Net de 3 niveles (16 -> 32 -> 64, Conv-GroupNorm-ReLU x2 por nivel, sin bloques residuales) + atlas estadístico de 24 costillas + Stage 3 de etiquetado y refinamiento ligamentario (Viterbi bilateral) |
| Parametros totales | 339.889 parámetros en la 3D U-Net; los bosques tienen 120 (Pass-1), 100 (Pass-2) y 150 árboles (anatómicos) con profundidad máxima 24 en el SCF anatómico; el atlas contiene 80 puntos por costilla y una nube de 15.000 puntos para corrección de inclinación |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen médica 3D; parches de 64^3 vóxeles) |
| Tipos de cuantizacion | no disponible (checkpoints en joblib, PyTorch .pth y JSON; no se distribuyen versiones cuantizadas GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `rib_forest_pass1.joblib`, `rib_forest_pass2.joblib`, `rib_forest_anatomical.joblib`, `rib_unet_3d.pth` (PyTorch), `rib_atlas.joblib`, configuración en JSON (`feature_config_*.json`, `train_config_unet.json`) |

## Arquitectura y entrenamiento

El sistema se articula en varios componentes. El **Pass-1 forest** usa 120 árboles y 228 características por vóxel: intensidad cruda, 27 características de derivada gaussiana multiescala (sigma 1/2/4 mm: suavizado, magnitud de gradiente, 6 segundas derivadas y laplaciano) y 200 pares RSID con desplazamientos en [-20, 20] vóxeles (±40 mm). El **Pass-2 auto-context forest** añade 28 características multiescala del mapa de probabilidad del Pass-1 y 50 diferencias de probabilidad con desplazamiento aleatorio en [-40, 40] vóxeles (±80 mm), totalizando 306 características con 100 árboles; es una línea base de ablación. El **SCF anclado anatómicamente** emplea 150 árboles, profundidad máxima 24 y 286 características: 28 características diferenciales estandarizadas en HU, un proxy de tubularidad por curvatura diagonal (sin descomposición eigen de Hessian ni filtro de Frangi), coordenadas canónicas `|u|, u, v, w`, distancia al pulmón y 250 pares RSID en [-12, 12] vóxeles (±24 mm).

La **3D U-Net** es una U-Net plana de tres niveles (16 -> 32 -> 64), dos bloques Conv-GroupNorm-ReLU por nivel y sin bloques residuales. Se entrena con parches de 64^3 vóxeles, entrada consistente en z-score por volumen de las intensidades crudas almacenadas, pérdida 0,5 soft-Dice + 0,5 BCE, optimizador Adam a 1e-3, lote de 2, 8 parches por exploración y época, 20 épocas y sin aumento de datos. El **atlas estadístico** contiene curvas canónicas medias de 80 puntos por costilla, medias y desviaciones estándar de descriptores 5D, estadísticas de espaciado intercostal y la nube de 15.000 puntos de corrección de inclinación; se reproduce con `python -m ribline.scripts.build_atlas` sobre las 47 exploraciones de entrenamiento.

## Capacidades

- Extracción automática de líneas centrales de costillas en TC torácico 3D.
- Numeración anatómica de costillas en ambos lados (`R01..R12`, `L01..L12`).
- Segmentación de costillas basada en mapas de probabilidad de la 3D U-Net entrenada con Dice + BCE.
- Ajuste al atlas estadístico de caja torácica de 24 costillas con corrección de inclinación.
- Etiquetado y refinamiento con emparejamiento Viterbi bilateral en la etapa Stage 3 del pipeline ribline.
- Evaluación integrada mediante `ribline.model.metrics.evaluate_subject_ribs` (LCD etiquetada, clDice etiquetado a 3/4 mm, precisión y recall con criterio simétrico de 10 mm).
- Modelo de imagen médica, no de lenguaje: no dispone de tool calling, razonamiento multilingüe ni otras capacidades textuales.

## Casos de uso

- **Planificación quirúrgica torácica**: extraer y numerar costillas sobre TC preoperatorio para localizar fracturas, tumores o deformidades por nivel (R01..R12, L01..L12) sin revisión manual exhaustiva; adecuado por la precisión de etiquetado del 97,2 % en 12 exploraciones y el LCD de 2,05 mm.
- **Automatización de informes radiológicos**: incorporar las líneas centrales y su numeración como capa auxiliar en un pipeline PACS para que el radiólogo verifique niveles sospechosos; reduce tiempo de tipeo anatómico.
- **Detección de fracturas costales**: usar las líneas centrales como referencia geométrica para cuantificar desplazamiento o discontinuidad de cortical en segmentos etiquetados.
- **Seguimiento de lesiones entre estudios**: emparejar costillas por etiqueta canónica entre TC longitudinales para medir cambios de tamaño de lesiones óseas.
- **Investigación en epidemiología ósea**: procesar cohortes retrospectivas con puntuaciones densitométricas o morfométricas por costilla, aprovechando que el pipeline ofrece una etapa CPU-only (variante `ribline-anatomical-scf`) para despliegues sin GPU.
- **Generación de ground truth asistido**: los checkpoints y los scripts reproducibles (`build_atlas`, métricas) permiten reanotar o auditar datasets de imagen torácica a escala de 47-59 exploraciones con protocolo documentado.
- **Validación de algoritmos de segmentación ósea**: usar los informes de benchmark incluidos (`benchmark_val12_fixed_gt.json`, `benchmark_cv5.json`) como referencia reproducible de ablación frente a nuevos métodos.

## Benchmarks y rendimiento

| Repositorio / variante | 12-Scan LCD (mm) | 12-Scan Acc (%) | 5-Fold CV LCD (mm) | 5-Fold CV Acc (%) |
|---|---|---|---|---|
| `wq2012/ribline-3d-ct-centerline` (híbrido SCF + 3D U-Net + Stage 3) | 2,05 ± 0,48 | 97,2 | 3,64 ± 3,90 | 91,8 |
| `wq2012/ribline-anatomical-scf` (SCF anclado + Stage 3, solo CPU) | 2,88 ± 1,32 | 95,1 | 5,28 ± 4,52 | 86,9 |
| `wq2012/ribline-3d-unet` (3D U-Net ligera + Stage 3) | 3,40 ± 1,99 | 92,0 | 7,44 ± 8,93 | 78,2 |
| `wq2012/ribline-scf-pass2-autocontext` (Pass-2 auto-context + Stage 3) | 9,36 ± 10,57 | 71,0 | no disponible | no disponible |

Métricas reportadas en la model card (protocolo de `evaluate_subject_ribs`: LCD sobre todas las costillas de GT con 50 mm de penalización por costillas ausentes, criterio simétrico de 10 mm para el etiquetado correcto, medias de sujeto con SD e IC bootstrap del 95 %). Los informes `benchmark_val12_fixed_gt.json`, `benchmark_cv5.json`, `benchmark_train47.json` y variantes de sensibilidad al ground truth están incluidos en el repositorio.

## Requisitos de hardware

- **VRAM**: no disponible de forma oficial en la model card. Por el tamaño (3D U-Net de 339.889 parámetros; bosques joblib y atlas, fundamentalmente CPU), la inferencia de los modelos es manejable en memoria; la etapa SCF anclado anatómico está declarada como **CPU-only** en la comparativa de variantes.
- **GPU recomendadas**: no disponibles en la documentación. Cualquier GPU con soporte PyTorch para el `.pth` de la U-Net; el resto del pipeline puede ejecutarse en CPU.
- **Cabe en consumer GPU**: no se indica VRAM específica; el tamaño del repositorio (0,6 GB) y el número de parámetros de la U-Net permiten esperar ejecución en GPU de gama media o superior, pero no hay confirmación oficial.
- **Despliegue**: pipeline `ribline` (v0.3.2) con librería `ribline` y módulos `ribline.model.metrics.evaluate_subject_ribs` y `ribline.scripts.build_atlas`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo / variante | Metodología | Parámetros | 12-Scan LCD (mm) | 12-Scan Acc (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `wq2012/ribline-3d-ct-centerline` | SCF + 3D U-Net + Stage 3 | 339.889 (U-Net) | 2,05 ± 0,48 | 97,2 | MIT | HF + GitHub |
| `wq2012/ribline-anatomical-scf` | SCF anclado anatómicamente + Stage 3 (CPU-only) | Bosques (150 árboles) | 2,88 ± 1,32 | 95,1 | MIT | HF |
| `wq2012/ribline-3d-unet` | 3D U-Net ligera + Stage 3 | 339.889 | 3,40 ± 1,99 | 92,0 | MIT | HF |
| `wq2012/ribline-scf-pass2-autocontext` | Pass-2 auto-context SCF + Stage 3 (baseline) | Bosques (100 árboles) | 9,36 ± 10,57 | 71,0 | MIT | HF |

No se dispone en la información proporcionada de modelos externos comparables de extracción de líneas centrales de costillas.

## Limitaciones y advertencias

- **Caveat de protocolo documentado por el autor**: las constantes del código de etiquetado y refinamiento de Stage 3 se ajustaron inspeccionando las métricas sobre estas mismas 12 exploraciones de evaluación, por lo que las cifras de 12-Scan estarían sesgadas al alza respecto a una estimación limpia.
- **Riesgo de sobreajuste al benchmark**: las evaluaciones se apoyan en un conjunto pequeño (12 exploraciones, 286 costillas tras corrección del ground truth) y en un único dataset (SCR 2 mm); la CV de 5 pliegues sobre 59 exploraciones da LCD de 3,64 mm y exactitud del 91,8 %, sensiblemente peores.
- **Sensibilidad al ground truth**: el autor documenta una corrección de ground truth (`gt_fix_log.json`, exclusión de la costilla `rib007_R07`) y publica variantes de sensibilidad (`benchmark_gt_original_excl_rib007_R07.json`, `benchmark_noSko.json`); comparar cifras con iteraciones previas requiere tenerlo en cuenta.
- **Sin evaluaciones fuera de dominio**: no hay datos sobre CT con patología grave, reconstrucciones finas, campos de visión parciales ni anatomía atípica.
- **Dependencia de la etapa Stage 3**: los números reportados incluyen la etapa de refinamiento; el propio autor advierte que fue ajustada con las métricas de la evaluación.
- **Restricciones de licencia**: MIT permite uso comercial y modificación con atribución de copyright y aviso de licencia; no se han documentado restricciones adicionales de uso clínico ni regulatorias (MDR/FDA), que el usuario debe verificar por su cuenta antes de cualquier uso diagnóstico.
- **No es un modelo de lenguaje**: no soporta tool calling, agentes, generación de texto ni multilingüismo; su uso está acotado al procesado de TC torácico con el pipeline `ribline`.
- **Formato y reproducibilidad**: los checkpoints son joblib y `.pth`; el número de árboles y features está acoplado a los `feature_config_*.json`, por lo que no se puede reemplazar de forma trivial por pesos de otro框架.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ribline-3d-ct-centerline
- Colección ribline en Hugging Face: https://huggingface.co/collections/wq2012/ribline
- Variante SCF anatómico: https://huggingface.co/wq2012/ribline-anatomical-scf
- Variante 3D U-Net: https://huggingface.co/wq2012/ribline-3d-unet
- Variante Pass-2 auto-context: https://huggingface.co/wq2012/ribline-scf-pass2-autocontext
- Repositorio GitHub: https://github.com/wq2012/ribline
- Paper arXiv: https://arxiv.org/abs/2610.16047
- PDF del paper: https://arxiv.org/pdf/2610.16047
