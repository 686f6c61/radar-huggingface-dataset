# wq2012/knee_3d_mri_segmentation_OAI_downsampled_subchondral_atlas

## Resumen

`knee_3d_mri_segmentation_OAI_downsampled_subchondral_atlas` es un conjunto de modelos de segmentación de imagen médica desarrollado por el usuario wq2012 para segmentar seis estructuras anatómicas de la rodilla (fémur, cartílago femoral, tibia, cartílago tibial, rótula y cartílago rotuliano) a partir de volúmenes de RMN 3D. No es una red neuronal: el paquete `kneeseg` (>= 0.2.4) distribuye cuatro modelos serializados en formato `joblib` basados en ensembles de árboles (HistGradientBoosting y ExtraTrees) con ingeniería de características específica de dominio, como rayos de superficie normal, transformadas de distancia con signo en espacio físico y atlas probabilísticos articulares.

El modelo está entrenado sobre el conjunto Osteoarthritis Initiative (OAI) remuestreado a una resolución isotrópica de 1,0 mm (volúmenes de 112 x 140 x 140 vóxeles), tras filtrar 17 casos sin etiquetas completas y quedar 159 volúmenes válidos. La arquitectura en cascada encadena dos fases para hueso y dos para cartílago: la segunda fase de hueso refina la superficie subcondral (MAE inferior a 0,13 mm en las tres estructuras óseas) y la segunda de cartílago resuelve la interfaz de contacto entre los tres cartílagos con un refinador de 101 características.

Resulta relevante porque obtiene una precisión de contorno subcondral sub-milimétrica sin necesidad de GPU: la inferencia se ejecuta íntegramente en CPU con NumPy, SciPy y scikit-learn, en aproximadamente 25-50 segundos por volumen con 8 núcleos y un pico de RAM de 2,5-3,5 GB, con un peso comprimido de checkpoints de unos 1,33 GB. La licencia MIT y el uso de formatos abiertos (`joblib`) facilitan su integración en pipelines clínicos y de investigación sin dependencias de hardware especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de árboles: HistGradientBoosting y ExtraTrees en cascada de dos fases por estructura (4 modelos joblib) |
| Parametros totales | No aplica (modelos no neuronales; peso de checkpoints ~1,33 GB comprimidos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (segmentación volumétrica 3D; entrada de 112 x 140 x 140 vóxeles) |
| Tipos de cuantizacion | No aplica (formato joblib nativo; no requiere cuantización) |
| Idiomas soportados | No aplica (modelo de imagen médica; sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | joblib (`bone_rf_p1.joblib`, `bone_rf_p2.joblib`, `cartilage_rf_p1.joblib`, `cartilage_rf_p2.joblib`) |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro modelos en cascada. La fase 1 de hueso (`bone_rf_p1.joblib`, 176,33 MB) resuelve la segmentación de fémur, tibia y rótula con 62 características base (HistGradientBoosting + ExtraTrees), correctores globales de cierre cortical por rayos 1D y un especialista patelofemoral, detectando automáticamente volúmenes `.mhd` en orden C estándar y en orden Fortran heredado. La fase 2 (`bone_rf_p2.joblib`, 809,01 MB) aplica un refinador de cáscara de contorno a resolución completa (`RefBone V2`) con 158 características de intensidad y gradiente sobre rayos de superficie normal, y un clasificador binario hueso/no-hueso con ensembles sobre toda la cáscara (`hgbt_all`, `et_all`) y sobre la zona subcondral articular (`hgbt_sub`, `et_sub`), logrando un MAE de 0,071 mm en fémur, 0,094 mm en tibia y 0,125 mm en rótula.

La fase 1 de cartílago (`cartilage_rf_p1.joblib`, 42,69 MB) es un ensemble de cuatro clases (fondo, hueso subcondral/menisco, cartílago objetivo y cartílago opuesto) que emplea transformadas de distancia con signo en espacio físico, perfiles de rayos de superficie normal, 11 tablas de atlas probabilístico 4D medial/lateral y 18 puntos de referencia anatómicos por hueso. La fase 2 (`cartilage_rf_p2.joblib`, 298,30 MB) combina mapas de probabilidad de la fase 1, gradientes 3D y zonas de contacto entre cartílagos con un refinador de frontera subcondral de 101 características (92 base + 9 de contexto), pesos calibrados por out-of-fold (`w_s3 = 0,42 / 0,44 / 0,44`) y umbrales de decisión de 0,56, 0,56 y 0,54 para cartílago femoral, tibial y rotuliano, más un resolvedor de interfaces mutuamente excluyentes entre los tres cartílagos.

## Capacidades

- Segmentación semántica de seis estructuras en RMN 3D de rodilla: fémur (1), cartílago femoral (2), tibia (3), cartílago tibial (4), rótula (5) y cartílago rotuliano (6), con fondo etiquetado como 0.
- Refinado de superficie subcondral con error medio absoluto inferior a 0,13 mm en las tres estructuras óseas.
- Resolución de contacto articular mutuamente excluyente entre los tres cartílagos mediante `resolve_3cartilage_masks`.
- Detección automática del orden de memoria del volumen (C-order y Fortran-order) en archivos `.mhd`.
- Inferencia en CPU pura con NumPy, SciPy y scikit-learn, sin GPU ni librerías de deep learning.
- No dispone de generación de texto, razonamiento, código, visión general, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de segmentación de imagen médica.

## Casos de uso

- **Estudio longitudinal de osteoartritis en cohortes OAI**: el modelo segmenta automáticamente fémur, tibia, rótula y los tres cartílagos en volúmenes remuestreados de 112 x 140 x 140 vóxeles a 1,0 mm, permitiendo cuantificar espesor de cartílago y cambios subcondrales entre visitas V00 y V01 en estudios con centenares de casos.
- **Medición automatizada del grosor de cartílago**: a partir de las máscaras de cartílago femoral, tibial y rotuliano y de las superficies óseas refinadas con MAE sub-milimétrico, se puede calcular el espesor por regiones medial/lateral y comparar con umbrales clínicos de degradación.
- **Control de calidad previo a curaduría**: la salida etiquetada en seis clases se emplea para detectar volúmenes mal recortados, ausencia de rótula en el campo de visión o segmentaciones inconsistentes antes de pasar a revisión manual.
- **Investigación clínica en hardware modesto**: con 25-50 segundos por volumen en CPU de 8 núcleos y pico de 2,5-3,5 GB de RAM, el modelo se puede ejecutar en estaciones de trabajo sin GPU en entornos hospitalarios o académicos con recursos limitados.
- **Análisis de contacto articular**: el resolvedor de interfaz de tres cartílagos permite localizar zonas de contacto femorotibial y patelofemoral, útil para estudios de alineación articular y distribución de carga.
- **Etiquetado asistido y presegmentación**: las máscaras generadas sirven como inicialización para anotadores humanos o para entrenar modelos neuronales de segmentación con menos anotaciones manuales.
- **Integración en pipelines con `kneeseg`**: al distribuirse como paquete Python en PyPI con librería `kneeseg` (>= 0.2.4), se puede incorporar a scripts de procesado por lotes de estudios DICOM/.mhd convertidos a la rejilla de 1,0 mm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (más allá de las métricas internas de error de superficie subcondral indicadas en la model card: MAE de 0,071 mm en fémur, 0,094 mm en tibia y 0,125 mm en rótula, con métrica Dice declarada en los tags).

## Requisitos de hardware

- **VRAM**: no se requiere GPU; todo el cómputo es en CPU con NumPy, SciPy y scikit-learn.
- **RAM**: pico estimado de 2,5-3,5 GB durante la inferencia; huella total de checkpoints comprimidos de aproximadamente 1,33 GB (tamaño del repo: 1,5 GB).
- **CPU recomendada**: entre 8 núcleos (`n_jobs=-1`) para obtener los 25-50 segundos por volumen reportados; con menos núcleos el tiempo de inferencia aumenta proporcionalmente.
- **GPU recomendadas**: no aplica. No se requiere A100, H100 ni RTX 4090; el modelo funciona en cualquier máquina con suficientes núcleos y memoria RAM.
- **Cabe en consumer GPU**: no procede (no usa GPU).
- **Opciones de despliegue**: paquete Python `kneeseg` (>= 0.2.4) instalado desde PyPI, con carga directa de los ficheros `joblib` mediante scikit-learn. No hay soporte de vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de árboles y no de un LLM.
- **Latencia y throughput estimados**: aproximadamente 25-50 segundos por volumen en CPU de 8 núcleos, lo que equivale a 72-144 volúmenes por hora por máquina en el mejor caso.

## Comparativa con modelos similares

| Modelo | Arquitectura | Estructuras | Resolución de entrada | Licencia | Hardware |
|---|---|---|---|---|---|
| `wq2012/knee_3d_mri_segmentation_OAI_downsampled_subchondral_atlas` (este) | Ensemble de árboles (HGB + ExtraTrees) en cascada, CPU | 6 (3 huesos + 3 cartílagos) | 112 x 140 x 140, 1,0 mm isotrópico | MIT | CPU, 2,5-3,5 GB RAM |
| `wq2012/knee_3d_mri_segmentation_OAI_downsampled` | Baseline v1 OAI downsampled | 6 | 112 x 140 x 140, 1,0 mm isotrópico | MIT (según el autor) | CPU |
| `wq2012/knee_3d_mri_segmentation_SKI10_OAI_subchondral_atlas` | Ensemble de árboles en cascada, dominio unificado SKI10 + OAI | 6 | No disponible | MIT (según el autor) | CPU |
| `wq2012/knee_3d_mri_segmentation_SKI10_subchondral_atlas` | Ensemble de árboles en cascada, SKI10 | 4 | No disponible | MIT (según el autor) | CPU |

El modelo de este repositorio está marcado por el autor como el modelo OAI recomendado de 6 estructuras frente a la versión baseline, y la variante SKI10_OAI como modelo unificado entre dominios cuando se necesita generalizar entre SKI10 y OAI.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre la cohorte OAI remuestreada a 1,0 mm isotrópico; no hay garantía de rendimiento sobre imágenes con otra resolución, otro protocolo de secuencia o adquiridas en otros equipos sin reentrenamiento.
- Depende de la rejilla exacta de 112 x 140 x 140 vóxeles y de la convención de intensidades del dataset; volúmenes con orientación o normalización distintas pueden degradar la segmentación.
- Los modelos son stateless e independientes por volumen: no aprovechan información longitudinal entre visitas del mismo paciente.
- No se reportan métricas Dice globales por estructura en la model card; las únicas cifras verificables son los MAE de superficie subcondral.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías clínicas; no debe usarse como dispositivo médico sin validación regulatoria propia.
- Los checkpoints están en `joblib`, formato de serialización de scikit-learn que requiere confianza en el origen del fichero al deserializar; conviene verificar integridad antes de cargarlo en entornos compartidos.
- El entrenamiento se realizó con split a nivel de escaneo (80/20 de 159 volúmenes, 128 para entrenamiento); el autor lo indica explícitamente, por lo que puede haber solapamiento de sujetos entre particiones y sobreestimar la generalización a pacientes nuevos.
- Número de descargas y likes en el momento de la ficha: 0, lo que indica adopción aún muy limitada y poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/knee_3d_mri_segmentation_OAI_downsampled_subchondral_atlas
- GitHub del paquete: https://github.com/wq2012/kneeseg
- PyPI: https://pypi.org/project/kneeseg/
- Colección de segmentación de rodilla: https://huggingface.co/collections/wq2012/knee-mri-segmentation
- Modelo unificado SKI10 + OAI: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10_OAI_subchondral_atlas
- Baseline OAI downsampled: https://huggingface.co/wq2012/knee_3d_mri_segmentation_OAI_downsampled
- Modelo SKI10 recomendado: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10_subchondral_atlas
- Baseline SKI10: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10
- Referencia arXiv citada en los tags: https://arxiv.org/abs/1307.2965
