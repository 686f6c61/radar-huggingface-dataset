# wq2012/ribline-scf-pass2-autocontext

## Resumen

`ribline-scf-pass2-autocontext` es un paquete de checkpoints preentrenados del proyecto **ribline** (v0.3.0), una herramienta de codigo abierto para la extraccion de lineas centrales (centerlines) y el etiquetado de las 24 costillas en tomografias computarizadas (CT) toracicas 3D. Lo publica el autor `wq2012` en Hugging Face bajo licencia MIT y esta asociado al articulo *Hybrid Context Forests and Bilateral Viterbi Matching for 3D Rib Centerline Tracing in CT* (arXiv:2610.16047). No es un modelo de lenguaje ni una red neuronal profunda en el sentido habitual: son bosques aleatorios serializados con `joblib` que implementan un *Semantic Context Forest* (SCF) en dos pasadas, junto con un atlas estadistico de 24 costillas.

El modelo resuelve el problema de segmentar y etiquetar costillas individuales (`R01..R12`, `L01..L12`) en CT, una tarea relevante para cuantificacion de fracturas, planificacion quirurgica y analisis morfologico. Su papel concreto en el ecosistema ribline es el de **baseline de ablacion**: sirve para aislar la contribucion de las coordenadas toracicas canonicas frente a un enfoque puramente invariante a la traslacion, siguiendo el esquema de auto-contexto de Wang et al. (MICCAI MCV 2013).

Se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la ficha, sin pipeline declarado y sin idiomas (no aplica). Su interes es metodologico y reproducible: permite reconstruir la Tabla 2 del paper y comparar el rendimiento del auto-contexto clasico con alternativas mas modernas del mismo proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Semantic Context Forest (bosque aleatorio) en 2 pasadas con auto-contexto; no es una red neuronal |
| Parametros totales | No disponible (no aplica; se reportan 120 arboles en Pass-1 y 100 en Pass-2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; artefactos `joblib` serializados, sin versiones GGUF/ONNX publicadas |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | `joblib` (Pass-1, Pass-2, atlas) + JSON de configuracion de features |
| Tamano del repositorio | 0,4 GB |
| Features Pass-1 | 228: intensidad cruda + 27 derivadas gaussianas multiescala (sigma en {1,0, 2,0, 4,0} mm) + 200 pares RSID con offsets en [-20, +20]^3 voxels (+/-40 mm) |
| Features Pass-2 | 306: 228 de imagen de Pass-1 + 28 diferenciales multiescala del mapa de probabilidad + 50 diferencias de probabilidad de largo alcance en [-40, +40]^3 voxels (+/-80 mm) |
| Arboles | 120 (Pass-1) y 100 (Pass-2), profundidad ilimitada |
| Datos de entrenamiento | 47 scans CT toracicos (1.116 costillas) del benchmark SCR a 2 mm |
| Evaluacion | 12 scans (286 costillas tras correccion de ground truth en RIB_007) + validacion cruzada 5-fold sobre 59 scans (1.402 costillas) |
| Libreria | `ribline` (Python) |

## Arquitectura y entrenamiento

El modelo implementa un esquema de **auto-contexto en dos etapas**. La Pass-1 es un bosque de apariencia puramente local: 120 arboles de profundidad ilimitada sobre 228 features que combinan intensidad cruda, derivadas gaussianas multiescala (sigma de 1, 2 y 4 mm) y 200 pares de features de diferencia de intensidad con offsets aleatorios dentro de un cubo de +/-40 mm (pares RSID). El entrenamiento usa aumentacion rigida aleatoria para inducir invariancia a la traslacion y rotacion. La Pass-2 es un bosque de auto-contexto de 100 arboles y 306 features: reutiliza las 228 de imagen de la Pass-1 y anade 28 features diferenciales multiescala calculadas sobre el mapa de probabilidad de la Pass-1, mas 50 diferencias de probabilidad de largo alcance con desplazamientos en +/-80 mm. Este diseno inyecta contexto espacial de largo alcance sin necesidad de convoluciones.

El paquete incluye ademas `rib_atlas.joblib`, un atlas estadistico de forma y topologia de 24 costillas ajustado sobre los 47 scans de entrenamiento, y un conjunto de informes de evaluacion (`benchmark_val12_fixed_gt.json`, `benchmark_cv5.json`, `benchmark_train47.json`, etc.) junto con estadisticas de monotonicidad azimutal (`polar_stats_all59.json`) y el registro de la unica correccion de ground truth (`gt_fix_log.json`). Un detalle relevante para reproducibilidad: la Pass-2 publicada se entreno sobre mapas de probabilidad generados por una instantanea anterior de la Pass-1 (`experiments/full_v4`), y se conserva estrictamente como baseline de ablacion, no como modelo de produccion.

La innovacion metodologica del conjunto del paper (contexto hibrido + Viterbi bilateral) no reside en este checkpoint, sino en las variantes completas del proyecto; este repositorio aísla la contribucion de las coordenadas canonicas eliminando el anclaje anatomico explicito.

## Capacidades

- Extraccion de lineas centrales 3D de costillas individuales en CT toracicos, con etiquetado anatomico `R01..R12` y `L01..L12`.
- Prediccion de mapas de probabilidad de voxel a costilla mediante bosques aleatorios sobre features de intensidad y contexto.
- Aprendizaje de contexto de largo alcance (hasta +/-80 mm) mediante auto-contexto en dos pasadas.
- Ajuste topologico y de forma mediante atlas estadistico de 24 costillas.
- Evaluacion integrada con metricas de la literatura: Chamfer distance etiquetada (LCD), UCD, clDice etiquetado a 3 y 4 mm, exactitud simetrica a 10 mm, recall, precision y NLD.
- Soporte de validacion cruzada 5-fold y de conjuntos de evaluacion multiples (12 scans, 47 scans, 59 scans).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues: es un componente de vision medica especializado.

## Casos de uso

- **Investigacion reproducible en extraccion de costillas**: cargar los checkpoints con `load_pretrained_models("wq2012/ribline-scf-pass2-autocontext", load_unet=False)` para reproducir la Tabla 2 del paper y verificar la ablacion del auto-contexto frente al anclaje anatomico.
- **Linea base para comparar nuevos metodos**: al ser un baseline explicito y de codigo abierto, sirve para medir la mejora de arquitecturas deep learning (3D U-Net, hibridos) sobre el mismo split de 12 scans y las mismas metricas (LCD, clDice, exactitud a 10 mm).
- **Desarrollo y depuracion del pipeline ribline**: sus informes de evaluacion (`benchmark_val12_fixed_gt.json`, `benchmark_cv5.json`) permiten validar cambios en el codigo de post-proceso (Stage 3, ordenacion Z, Viterbi) sin reentrenar.
- **Analisis de sensibilidad al contexto espacial**: las dos pasadas y los distintos radios de offset (+/-40 mm y +/-80 mm) permiten estudiar experimentalmente cuanto contexto de largo alcance aporta el auto-contexto en CT toracicos.
- **Prototipado en entornos sin GPU**: al ser bosques `joblib` sobre features de voxel, puede ejecutarse en CPU, lo que facilita experimentos en maquinas sin acelerador dedicado (aunque el coste de inferencia sobre volumenes 3D completos no es trivial).
- **Docencia y formacion en vision medica clasica**: ilustra el paradigma de auto-contexto de Wang et al. (2013) con artefactos listos para usar y metricas de referencia publicadas.

## Benchmarks y rendimiento

Resultados de la evaluacion sobre 12 scans (286 costillas tras la correccion de ground truth), extraidos de `benchmark_val12_fixed_gt.json`:

| Metodo | LCD (mm) | IC 95 % | UCD (mm) | clDice 3/4 mm | Exactitud global | Exactitud 1.a | Exactitud 2-11 | Exactitud 12.a | Recall | Precision (FP) | NLD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RF Pass-1 + Z-sort | 14,10 +/- 11,10 | [7,96; 20,46] | 3,31 | 0,548 / 0,606 | 64,3 % | 79,2 % | 62,9 % | 63,6 % | 91,3 % | 95,5 % (13) | 0,264 |
| SCF Pass-2 + Z-sort | 21,30 +/- 13,33 | [13,79; 28,67] | 4,16 | 0,416 / 0,452 | 43,0 % | 45,8 % | 44,2 % | 27,3 % | 76,2 % | 100,0 % (0) | 0,254 |
| **SCF Pass-2 + Stage 3 (este modelo)** | **9,36 +/- 10,57** | **[4,24; 16,19]** | **3,73** | **0,683 / 0,720** | **71,0 %** | **54,2 %** | **73,8 %** | **59,1 %** | **78,0 %** | **99,6 % (1)** | **0,226** |
| Anatomical SCF + Stage 3 | 2,88 +/- 1,32 | [2,23; 3,73] | 2,41 | 0,845 / 0,915 | 95,1 % | 91,7 % | 95,0 % | 100,0 % | 95,1 % | 99,7 % (1) | 0,088 |
| 3D U-Net + Z-sort | 7,57 +/- 7,43 | [3,97; 12,17] | 2,75 | 0,710 / 0,813 | 83,6 % | 70,8 % | 86,7 % | 63,6 % | 92,0 % | 100,0 % (0) | 0,147 |
| 3D U-Net + Stage 3 | 3,40 +/- 1,99 | [2,42; 4,64] | 2,30 | 0,835 / 0,902 | 92,0 % | 66,7 % | 95,4 % | 81,8 % | 93,0 % | 100,0 % (0) | 0,121 |

Resumen comparativo del proyecto (tabla de la model card):

| Repositorio | Variante | LCD 12 scans (mm) | Exactitud 12 scans (%) | LCD CV 5-fold (mm) | Exactitud CV 5-fold (%) |
|---|---|---|---|---|---|
| `wq2012/ribline-3d-ct-centerline` | Hibrido SCF + 3D U-Net + Stage 3 | 2,05 +/- 0,48 | 97,2 | 3,64 +/- 3,90 | 91,8 |
| `wq2012/ribline-anatomical-scf` | SCF anatomico + Stage 3 (solo CPU) | 2,88 +/- 1,32 | 95,1 | 5,28 +/- 4,62 | 86,9 |
| `wq2012/ribline-3d-unet` | 3D U-Net ligera + Stage 3 | 3,40 +/- 1,99 | 92,0 | 7,44 +/- 8,93 | 78,2 |
| `wq2012/ribline-scf-pass2-autocontext` | SCF auto-contexto 2 pasadas + Stage 3 | 9,36 +/- 10,57 | 71,0 | No disponible | No disponible |

## Requisitos de hardware

- **VRAM**: no aplica en sentido estricto; los bosques `joblib` se ejecutan en CPU y la memoria depende del volumen CT de entrada y del numero de features calculadas por voxel. Para un CT toracico tipico a 2 mm, el consumo de RAM durante la extraccion de features puede situarse en el orden de varios GB, aunque el dato exacto no esta disponible.
- **GPU recomendadas**: no disponibles ni necesarias para este checkpoint; el proyecto ribline incluye variantes con 3D U-Net que si requieren GPU, pero este repositorio se carga con `load_unet=False`.
- **GPU de consumo**: no aplica; el modelo esta pensado para ejecucion en CPU.
- **Opciones de despliegue**: libreria `ribline` (v0.3.0) en Python; carga mediante `load_pretrained_models`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de artefacto).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | LCD 12 scans (mm) | Exactitud 12 scans (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **ribline-scf-pass2-autocontext** | Bosque aleatorio 2 pasadas | Auto-contexto invariante a traslacion | 9,36 +/- 10,57 | 71,0 | MIT | Hugging Face, 0 descargas |
| ribline-anatomical-scf | Bosque aleatorio con ancla anatomica | Coordenadas toracicas canonicas | 2,88 +/- 1,32 | 95,1 | MIT | Hugging Face |
| ribline-3d-unet | Red neuronal 3D | 3D U-Net ligera | 3,40 +/- 1,99 | 92,0 | MIT | Hugging Face |
| ribline-3d-ct-centerline | Hibrido | SCF + 3D U-Net + Stage 3 | 2,05 +/- 0,48 | 97,2 | MIT | Hugging Face |

La comparacion muestra que la variante de auto-contexto sin anclaje anatomico es claramente inferior en LCD y exactitud a las alternativas del mismo proyecto, lo que es coherente con su papel de baseline de ablacion: su valor no es el rendimiento absoluto, sino aislar la contribucion de las coordenadas canonicas.

## Limitaciones y advertencias

- **Rendimiento limitado por diseno**: LCD de 9,36 mm y exactitud del 71,0 %, muy por debajo de las variantes anatomica (2,88 mm / 95,1 %) e hibrida (2,05 mm / 97,2 %). No debe usarse como modelo de produccion.
- **Baseline de ablacion**: el propio autor indica que la Pass-2 publicada se entreno con mapas de probabilidad de una instantanea anterior de la Pass-1 (`experiments/full_v4`) y se conserva estrictamente como referencia experimental.
- **Sin validacion cruzada publicada**: la tabla de la model card deja la columna de CV 5-fold como "no disponible" para esta variante, a diferencia de las demas.
- **Sesgos de dominio**: entrenado exclusivamente con 47 scans del benchmark SCR a 2 mm; el comportamiento en otros protocolos de adquisicion, grosores de corte, contrastes o poblaciones no esta caracterizado.
- **Riesgo de falsos positivos y fallos de etiquetado**: la exactitud en la primera costilla (54,2 %) y en la 12.a (59,1 %) es notablemente baja, con un recall del 78,0 %, lo que implica costillas no detectadas o mal etiquetadas.
- **Dependencia de la correccion de ground truth**: los resultados se reportan tras una correccion documentada en `RIB_007`; existen informes alternativos (`benchmark_val12_original_gt.json`, `benchmark_gt_original_excl_rib007_R07.json`) que conviene consultar para interpretar las cifras.
- **Licencia MIT**: permite uso comercial y modificacion con atribucion, pero al ser un artefacto de investigacion no hay garantias de idoneidad clinica; no es un dispositivo medico.
- **Sin cuantizaciones ni formatos alternativos**: solo se distribuyen ficheros `joblib`, lo que limita su integracion en ecosistemas que esperan ONNX, GGUF o safetensors.
- **Sin idiomas ni capacidades generativas**: no es un modelo de lenguaje; cualquier uso fuera de vision medica de costillas carece de sentido.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ribline-scf-pass2-autocontext
- Repositorio ribline: https://github.com/wq2012/ribline
- Paper (arXiv): https://arxiv.org/abs/2610.16047
- PDF del paper: https://arxiv.org/pdf/2610.16047
- Variante hibrida completa: https://huggingface.co/wq2012/ribline-3d-ct-centerline
- Variante SCF anatomica: https://huggingface.co/wq2012/ribline-anatomical-scf
- Variante 3D U-Net: https://huggingface.co/wq2012/ribline-3d-unet
