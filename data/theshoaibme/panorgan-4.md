# theshoaibme/PanOrgan-4

## Resumen

PanOrgan 4 es un modelo fundacional de imagen médica desarrollado por el autor de Hugging Face `theshoaibme`. Se presenta como un modelo multimodal unificado 2D y 2.5D entrenado sobre cinco modalidades de imagen clínica (radiografía de tórax, tomografía computarizada, resonancia magnética, ecografía y mamografía) y once cohortes clínicas, con un total de 20.175 muestras fragmentadas procedentes de 9.381 pacientes y una separación estricta a nivel de paciente para evitar fugas de datos.

El modelo combina un backbone compartido denominado PanOrganNetV2 con cabezas espaciales multi-escala aisladas por cohorte. El backbone integra un tallo de modalidad (`OmniModalityStem`), modulación por características físicas (`PhysicsFiLM`), un extractor ConvNeXt-Small, adaptadores LoRA, una capa de mezcla de expertos dispersa con Top-2 (`Sparse Top-2 MoE`) y un mecanismo denominado SACR. La salida de cada cabeza se construye a partir de agrupaciones promedio y máxima a tres escalas espaciales (32×32, 16×16 y 8×8) más un embedding de 384 dimensiones, lo que da un vector de 2.688 dimensiones con aumento de datos por volteo (flip TTA).

Su relevancia radica en que aborda un problema clásico en imagen médica: la fragmentación de modelos por modalidad y por tarea. PanOrgan 4 propone un único modelo que cubre clasificación y segmentación en varias modalidades con un rendimiento reportado de 80,81 % de exactitud ponderada global y un Dice de segmentación de 0,8832 en condiciones limpias, además de una evaluación explícita de robustez frente a oclusión del campo de visión (MNAR). El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small con OmniModalityStem, PhysicsFiLM, LoRA, Sparse Top-2 MoE y SACR; cabezas espaciales multi-escala por cohorte |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE con Top-2, sin recuento publicado) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen médica) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería PyTorch; tamaño del repo 0,4 GB) |

## Arquitectura y entrenamiento

El backbone PanOrganNetV2 se apoya en ConvNeXt-Small como extractor visual, precedido por un `OmniModalityStem` que unifica la entrada de las cinco modalidades y por `PhysicsFiLM`, un mecanismo de modulación de características basado en las propiedades físicas de cada modalidad de imagen. Sobre el extractor se aplican adaptadores LoRA y una capa de mezcla de expertos dispersa con activación Top-2, junto con el componente SACR. Las cabezas de clasificación y segmentación son independientes por cohorte y operan sobre representaciones multi-escala: agrupaciones promedio y máxima a 32×32, 16×16 y 8×8, concatenadas con un embedding de 384 dimensiones, resultando en 2.688 dimensiones con flip TTA.

El entrenamiento se realizó sobre 11 cohortes clínicas con 20.175 muestras de 9.381 pacientes, con separación a nivel de paciente para evitar fugas. Se empleó Class-Balanced Focal Loss por cohorte, ajuste de temperatura (Temperature Scaling), ajuste de umbrales de decisión y un ajuste fino final sobre cohortes débiles (`Weak-FT`). La model card no detalla el número de tokens ni la composición exacta del dataset, ni menciona fases de RLHF o DPO, lo cual es esperable en un modelo de imagen médica supervisado.

## Capacidades

- Clasificación de imágenes médicas en cinco modalidades: radiografía de tórax (CXR), tomografía computarizada (CT), resonancia magnética (MRI), ecografía (US) y mamografía (MG).
- Segmentación de estructuras anatómicas con Dice de 0,8832 en condiciones limpias.
- Cabezas clínicas específicas por cohorte: `cxr_4class`, `busi_3class`, `cmmd_mg`, `cbis_ddsm`, `kidney_ct_abn`, `tcga_kirc_ct`, `tcga_lgg` y `ultrasound_nerve`.
- Calibración de probabilidades mediante Temperature Scaling y ajuste de umbrales, con métricas ECE reportadas por cabeza.
- Robustez frente a oclusión del campo de visión (MNAR), evaluada con pérdidas del 20 % y 40 % del FOV.
- Procesamiento 2D y 2.5D (multimodal y multi-escala).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de texto o audio.

## Casos de uso

- Triaje radiológico de tórax: la cabeza `cxr_4class` alcanza 94,68 % de exactitud y AUROC 0,9930 sobre 1.071 muestras, lo que permite priorizar estudios con hallazgos sospechosos en un flujo de lectura asistida.
- Detección de anomalías renales en CT: la cabeza `kidney_ct_abn` (414 muestras, 63,53 % de exactitud) puede integrarse como segunda lectura en estudios abdominales para señalizar casos que requieran revisión del radiólogo.
- Segmentación de estructuras en pipelines de posprocesado: con Dice 0,8832 e IoU 0,8489, el modelo sirve para delimitar órganos y alimentar cálculos volumétricos o de dosimetría.
- Clasificación de ecografía de nervios periféricos: la cabeza `ultrasound_nerve` (266 muestras, 67,67 % de exactitud, AUROC 0,7666) puede apoyar la localización nerviosa en procedimientos guiados por imagen.
- Investigación en glioma y carcinoma renal a partir de TCGA: las cabezas `tcga_lgg` (94,97 % de exactitud) y `tcga_kirc_ct` permiten clasificar cohortes de investigación, aunque esta última muestra un AUROC de 0,5142 que limita su uso clínico.
- Análisis de mamografía en estudios poblacionales: la cabeza `cmmd_mg` (437 muestras, 59,27 % de exactitud) puede emplearse para experimentación y generación de hipótesis, no como herramienta diagnóstica autónoma.
- Evaluación de robustez en condiciones de adquisición degradadas: la curva MNAR (Dice 0,8832 → 0,8819 → 0,8445 con pérdidas de FOV del 0 %, 20 % y 40 %) permite simular escenarios de campo de visión reducido en validación de dispositivos.

## Benchmarks y rendimiento

Resultados de test reportados en la model card (n = 3.038 para clasificación, n = 1.804 para segmentación).

| Metrica global | Valor |
|---|---|
| Exactitud ponderada global | 80,81 % |
| Macro-F1 medio por cabeza | 71,87 % |
| Dice de segmentación (limpio) | 0,8832 |
| IoU de segmentación (limpio) | 0,8489 |

| Cabeza clínica | Muestras | Exactitud | Macro-F1 | AUROC | ECE |
|---|---:|---:|---:|---:|---:|
| `cxr_4class` | 1071 | 94,68 % | 93,46 % | 0,9930 | 0,0204 |
| `busi_3class` | 109 | 87,16 % | 85,85 % | 0,9458 | 0,0430 |
| `cmmd_mg` | 437 | 59,27 % | 57,82 % | 0,6538 | 0,0847 |
| `cbis_ddsm` | 15 | 66,67 % | 66,06 % | 0,6000 | 0,1292 |
| `kidney_ct_abn` | 414 | 63,53 % | 62,92 % | 0,6503 | 0,0462 |
| `tcga_kirc_ct` | 189 | 65,61 % | 48,93 % | 0,5142 | 0,2510 |
| `tcga_lgg` | 537 | 94,97 % | 94,20 % | 0,9790 | 0,0246 |
| `ultrasound_nerve` | 266 | 67,67 % | 65,68 % | 0,7666 | 0,0706 |

| Robustez MNAR (perdida de FOV) | Dice |
|---|---|
| 0 % | 0,8832 |
| 20 % | 0,8819 |
| 40 % | 0,8445 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el tamaño del repositorio (0,4 GB) sugiere un modelo compacto, pero no se especifica el número de parámetros ni la memoria necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repo es plausible en GPUs consumer, pero no hay dato oficial.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no están indicados); la librería declarada es PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No se han publicado comparaciones con otros modelos fundacionales de imagen médica en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PanOrgan 4 | no disponible | no aplica (imagen) | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy desigual entre cabezas: `tcga_kirc_ct` presenta AUROC 0,5142 (equivalente a azar) y ECE 0,2510, lo que indica mala calibración y capacidad discriminativa casi nula en esa cohorte.
- `cbis_ddsm` se evalúa con solo 15 muestras, por lo que sus métricas (66,67 % de exactitud) tienen una fiabilidad estadística muy baja.
- `cmmd_mg` (59,27 % de exactitud, AUROC 0,6538) y `kidney_ct_abn` (63,53 %, AUROC 0,6503) quedan lejos de un uso clínico fiable.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de falsos positivos y negativos en clasificación; la calibración deficiente en varias cabezas agrava este riesgo.
- No hay información sobre sesgos demográficos, de adquisición o de centro hospitalario en el dataset de entrenamiento.
- No se documentan idiomas ni capacidades de texto; el modelo es exclusivamente de imagen.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo no está validado clínicamente y no debe usarse como dispositivo médico sin la certificación correspondiente.
- La model card no detalla el número de parámetros, los formatos de pesos ni las opciones de cuantización, lo que dificulta planificar el despliegue en producción.
- El ajuste fino sobre cohortes débiles (`Weak-FT`) puede haber sobreajustado a las cohortes con mejor rendimiento en detrimento de las débiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theshoaibme/PanOrgan-4
- Dataset: https://huggingface.co/datasets/theshoaibme/PanOrgan-Dataset
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
