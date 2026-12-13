# wq2012/ribline-anatomical-scf

## Resumen

ribline-anatomical-scf es un checkpoint de un bosque aleatorio (random forest) especializado en la extraccion de centerlines (lineas centrales) de costillas en tomografias computarizadas (CT) toracicas 3D, junto con un atlas estadistico de 24 costillas. Lo desarrolla el usuario wq2012 como parte de la libreria open source ribline (v0.3.0), y esta descrito en el articulo "Hybrid Context Forests and Bilateral Viterbi Matching for 3D Rib Centerline Tracing in CT" (arXiv:2610.16047). No es un modelo de lenguaje ni una red neuronal profunda: es un modelo de vision por computador clasico basado en features de imagen y un bosque de 150 arboles.

El modelo resuelve el problema de trazar y etiquetar automaticamente las 24 costillas (R01-R12 y L01-L12) en volumenes CT, una tarea relevante en imagen medica para planificacion quirurgica, analisis de fracturas y cuantificacion anatomica. Su principal atractivo es que funciona exclusivamente en CPU, sin necesidad de GPU, lo que facilita su despliegue en entornos clinicos con hardware modesto.

La innovacion clave es el anclaje anatomico: en lugar de depender solo de parches de intensidad local (invarianza a traslacion), cada split del arbol se condiciona a coordenadas toracicas canonicas relativas al apice pulmonar detectado automaticamente y a la linea media vertebral. El checkpoint ocupa 0.2 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random forest (Semantic Context Forest, SCF) con anclaje anatomico; 150 arboles, profundidad maxima 24, 286 features |
| Parametros totales | no disponible (modelo basado en arboles, no en pesos neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa volumenes CT 3D completos; sin ventana de tokens) |
| Tipos de cuantizacion | no aplica (formato joblib; sin cuantizacion) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | joblib (`rib_forest_anatomical.joblib`, `rib_atlas.joblib`) |

## Arquitectura y entrenamiento

El modelo es un bosque aleatorio de 150 arboles con profundidad maxima 24, entrenado sobre 286 features extraidas de cada voxel. Las features se agrupan en cuatro bloques: (1) 28 dimensiones de features diferenciales multiescala (intensidad HU estandarizada, intensidad suavizada gaussiana, magnitud de gradiente, 6 derivadas de segundo orden y laplaciano a escalas sigma de 1.0, 2.0 y 4.0 mm); (2) 3 dimensiones de proxy de tubularidad basado en curvatura diagonal; (3) 5 dimensiones de coordenadas toracicas canonicas (u, v, w normalizadas respecto al apice pulmonar y la linea media vertebral) mas la distancia euclidea al parenquima pulmonar segmentado; y (4) 250 dimensiones de diferencias de intensidad en pares de offsets 3D con semilla determinista (seed=42) en el rango de -12 a +12 voxeles (mas o menos 24 mm).

El entrenamiento se realizo sobre 47 escaneos CT toracicos anotados (1,116 costillas) del benchmark Siemens Corporate Research (SCR) a 2 mm, con validacion en 12 escaneos (286 costillas tras una correccion documentada en RIB_007) y validacion cruzada de 5 folds sobre los 59 escaneos anotados (1,402 costillas). El pipeline incluye una etapa 3 (Stage 3) de refinamiento. El atlas estadistico de 24 costillas (`rib_atlas.joblib`) se ajusto sobre los 47 escaneos de entrenamiento y captura forma y topologia. No se reporta uso de RLHF ni DPO, al no ser un modelo generativo.

## Capacidades

- Extraccion de centerlines 3D de las 24 costillas en volumenes CT toracicos.
- Etiquetado anatomico de costillas (R01-R12, L01-L12) con precision simetrica a 10 mm.
- Deteccion automatica de referencias anatomicas: apice pulmonar y linea media vertebral.
- Segmentacion implicita de parenquima pulmonar como feature de distancia.
- Funcionamiento exclusivo en CPU, sin requerir GPU.
- Integracion con la libreria ribline mediante `load_pretrained_models` y CLI (`python -m ribline.scripts.infer_anatomical_scf`).
- Uso del atlas estadistico de 24 costillas para regularizacion topologica.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo linguistico).

## Casos de uso

- Planificacion quirurgica toracica: el modelo traza y etiqueta las 24 costillas en el CT preoperatorio, permitiendo al cirujano identificar costillas concretas y planificar resecciones o abordajes con referencia anatomica precisa.
- Deteccion y cuantificacion de fracturas costales: al disponer de centerlines etiquetadas, se puede comparar la curvatura esperada del atlas con la observada para localizar discontinuidades o deformaciones.
- Analisis de escoliosis y deformidad toracica: las coordenadas canonicas ancladas a la linea media vertebral permiten medir asimetrias y angulos de costilla respecto a referencias anatomicas estables.
- Investigacion en imagen medica: servir como baseline CPU-only reproducible (semilla fija, configuracion de features exportada) para comparar metodos de extraccion de centerlines.
- Despliegue en entornos clinicos con hardware modesto: al no requerir GPU y ocupar 0.2 GB, puede ejecutarse en estaciones de trabajo hospitalarias o servidores sin aceleradores.
- Preprocesado para pipelines de segmentacion o registro: las centerlines etiquetadas pueden alimentar etapas posteriores de registro de atlas, segmentacion de hueso o analisis morfometrico.
- Educacion y prototipado: la licencia MIT y la disponibilidad del codigo y los reportes de benchmark facilitan su uso en docencia y experimentacion.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de evaluacion de 12 escaneos (286 costillas) y validacion cruzada de 5 folds (59 escaneos):

| Metodo | LCD 12-scan (mm) | Acc 12-scan (%) | LCD 5-fold CV (mm) | Acc 5-fold CV (%) |
|---|---|---|---|---|
| Hybrid SCF + 3D U-Net + Stage 3 (suite completa) | 2.05 +/- 0.48 | 97.2 | 3.64 +/- 3.90 | 91.8 |
| Anatomically Anchored SCF + Stage 3 (CPU-only, este modelo) | 2.88 +/- 1.32 | 95.1 | 5.28 +/- 4.62 | 86.9 |
| Lightweight 3D U-Net + Stage 3 | 3.40 +/- 1.99 | 92.0 | 7.44 +/- 8.93 | 78.2 |
| 2-Pass Auto-Context SCF Baseline + Stage 3 | 9.36 +/- 10.57 | 71.0 | no disponible | no disponible |

Ablacion detallada en el split de 12 escaneos (286 costillas):

| Metodo | LCD (mm) | IC 95 % | UCD (mm) | clDice 3/4 mm | Acc total | Acc 1a costilla | Acc 2-11 | Acc 12a | Recall | Precision (FP) | NLD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RF Pass-1 + Z-sort | 14.10 +/- 11.10 | [7.96, 20.46] | 3.31 | 0.548 / 0.606 | 64.3 % | 79.2 % | 62.9 % | 63.6 % | 91.3 % | 95.5 % (13) | 0.264 |
| SCF Pass-2 + Z-sort | 21.30 +/- 13.33 | [13.79, 28.67] | 4.16 | 0.416 / 0.452 | 43.0 % | 45.8 % | 44.2 % | 27.3 % | 76.2 % | 100.0 % (0) | 0.254 |
| SCF Pass-2 + Stage 3 | 9.36 +/- 10.57 | [4.24, 16.19] | 3.73 | 0.683 / 0.720 | 71.0 % | 54.2 % | 73.8 % | 59.1 % | 78.0 % | 99.6 % (1) | 0.226 |
| Anatomical SCF + Stage 3 | 2.88 +/- 1.32 | [2.23, 3.73] | 2.41 | 0.845 / 0.915 | 95.1 % | 91.7 % | 95.0 % | 100.0 % | no disponible | no disponible | no disponible |

Definiciones: LCD (Labeled Chamfer Distance) es la media de 0.5*(d_p2g + d_g2p) entre cada costilla GT y la curva predicha con la misma etiqueta, con penalizacion de 50 mm si falta la etiqueta. La precision de etiquetado simetrica a 10 mm exige que exista una prediccion con la misma etiqueta, d_p2g <= 10 mm, d_g2p <= 10 mm, y que la costilla GT sea la mas cercana a esa prediccion.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo es CPU-only y no requiere GPU.
- GPU recomendadas: ninguna; no se necesita acelerador.
- Cabe en cualquier CPU consumer; el checkpoint ocupa 0.2 GB en disco y el bosque de 150 arboles es ligero en memoria.
- Opciones de despliegue: libreria ribline (Python), CLI `python -m ribline.scripts.infer_anatomical_scf`, integracion via `load_pretrained_models`. No compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un bosque de 150 arboles con 286 features por voxel, el coste dominante es la extraccion de features sobre el volumen CT.

## Comparativa con modelos similares

| Modelo | Tipo | LCD 12-scan (mm) | Acc 12-scan (%) | Licencia | Hardware |
|---|---|---|---|---|---|
| ribline-anatomical-scf (este) | Random forest anatomico + Stage 3 | 2.88 +/- 1.32 | 95.1 | MIT | CPU-only |
| ribline-3d-ct-centerline | Hybrid SCF + 3D U-Net + Stage 3 | 2.05 +/- 0.48 | 97.2 | no disponible | requiere GPU |
| ribline-3d-unet | 3D U-Net ligera + Stage 3 | 3.40 +/- 1.99 | 92.0 | no disponible | requiere GPU |
| ribline-scf-pass2-autocontext | SCF auto-context 2 pasadas + Stage 3 | 9.36 +/- 10.57 | 71.0 | no disponible | CPU |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre el benchmark SCR de 47 escaneos a 2 mm; la generalizacion a otros protocolos, resoluciones o poblaciones no esta validada.
- El rendimiento cae en validacion cruzada (LCD 5.28 mm, acc 86.9 %) respecto al split fijo, lo que sugiere sensibilidad al conjunto de datos.
- Requiere deteccion previa fiable del apice pulmonar y la linea media vertebral; errores en estas referencias degradan las features canonicas.
- Depende de la segmentacion de parenquima pulmonar para la feature de distancia al pulmon.
- No es un modelo generativo ni linguistico: no soporta tool calling, agentes ni capacidades multilingues.
- Riesgo de fallo en costillas con fracturas severas, implantes metalicos o artefactos que alteren la intensidad HU.
- La documentacion menciona una correccion de ground-truth en RIB_007; los resultados pueden variar segun la version del GT utilizada (se incluyen reportes con y sin correccion).
- Licencia MIT permite uso comercial, pero al ser un modelo medico no debe usarse como unico criterio en decision clinica sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ribline-anatomical-scf
- Repositorio ribline: https://github.com/wq2012/ribline
- Articulo arXiv: https://arxiv.org/abs/2610.16047
- PDF del articulo: https://arxiv.org/pdf/2610.16047
- Checkpoint suite completa: https://huggingface.co/wq2012/ribline-3d-ct-centerline
- Checkpoint 3D U-Net: https://huggingface.co/wq2012/ribline-3d-unet
- Checkpoint SCF auto-context: https://huggingface.co/wq2012/ribline-scf-pass2-autocontext
