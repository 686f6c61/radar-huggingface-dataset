# theshoaibme/PanOrgan-2

## Resumen

PanOrgan-2 es un checkpoint de un modelo fundacional de imagen médica desarrollado por el usuario theshoaibme, publicado bajo el paraguas del proyecto Pan-Organ Net. Se presenta como la primera release unificada multi-cohorte del backbone PanOrganNetV2, entrenada con preentrenamiento auto-supervisado MA-UGM, calibración de temperatura y predicción conformal MC2. Cubre tres modalidades de imagen (MRI, CT y ecografía) y tres cohortes de entrenamiento: `prostatex_mri`, `kidney_ct_mri` y `ultrasound_nerve`.

El modelo aborda dos tareas simultáneas: segmentación de estructuras anatómicas y clasificación diagnóstica, incorporando además mecanismos de cuantificación de incertidumbre (calibración y conformal prediction con abstención). Es relevante por su enfoque en la fiabilidad de las predicciones en un dominio crítico como el diagnóstico por imagen, aunque la información publicada sobre arquitectura interna, datos de entrenamiento y resultados de segmentación es incompleta.

El repositorio (0,8 GB) contiene el checkpoint `best.pt`, la definición del modelo en `modeling_panorgan.py`, un `config.json`, un informe de evaluación `thesis_report.json` y siete figuras de diagnóstico. No se especifican parámetros totales, longitud de contexto ni idiomas, dado que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PanOrganNetV2 (definida en `modeling_panorgan.py`); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `best.pt` en precision original) |
| Idiomas soportados | no disponible (no aplica; modelo multimodal de imagen médica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`), cargado con `torch.load` |
| Modalidades | MRI, CT, ecografía (US) |
| Cohortes de entrenamiento | `prostatex_mri`, `kidney_ct_mri`, `ultrasound_nerve` |
| Tareas | Segmentación, clasificación, predicción conformal con abstención |
| Hardware de entrenamiento | Apple M4 (MPS) |

## Arquitectura y entrenamiento

La model card indica que el backbone es PanOrganNetV2, definido en el fichero `modeling_panorgan.py` incluido en el repositorio, pero no se detalla su topología interna (número de capas, tipo de bloques, mecanismos de atención, resolución de entrada, etc.). El entrenamiento se realizó en hardware Apple M4 mediante el backend MPS, lo que sugiere un modelo de tamaño moderado, coherente con un repositorio de 0,8 GB.

El preentrenamiento emplea una estrategia auto-supervisada denominada MA-UGM (sin más detalle en la documentación disponible). Sobre esa base se aplican dos componentes de fiabilidad: temperature scaling para calibración de las probabilidades de clasificación y predicción conformal MC2 (con alpha = 0,10) para generar conjuntos de predicción con cobertura marginal controlada y tasa de abstención. Las tres cohortes cubren próstata en MRI, riñón en CT/MRI y nervios en ecografía, lo que configura un entrenamiento conjunto multi-cohorte y multimodal.

## Capacidades

- Segmentación de estructuras anatómicas en imágenes de MRI, CT y ecografía.
- Clasificación diagnóstica a nivel de cohorte con probabilidades calibradas.
- Cuantificación de incertidumbre mediante predicción conformal MC2 con opción de abstención.
- Procesamiento conjunto de tres modalidades de imagen médica en un único backbone.
- Evaluación bajo estrés de missingness MNAR (figura `v2_mnar_stress.png`).
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Triaje de estudios de próstata en MRI: el modelo segmenta la glándula y clasifica el estudio, y la capa conformal permite derivar a revisión humana los casos con conjuntos de predicción grandes o abstención.
- Segmentación renal en CT y MRI: útil para volumetría automática y planificación quirúrgica, aprovechando el entrenamiento específico en la cohorte `kidney_ct_mri`.
- Identificación de estructuras nerviosas en ecografía: apoyo a procedimientos guiados por imagen donde la localización del nervio es crítica.
- Control de calidad con abstención: en pipelines de producción, descartar automáticamente predicciones de baja confianza usando la tasa de abstención conformal antes de enviar resultados al clínico.
- Investigación en calibración de modelos médicos: el par de métricas ECE y Brier antes y después de calibración sirve como referencia para comparar estrategias de temperature scaling.
- Estudio de robustez ante datos faltantes: la evaluación MNAR permite analizar el comportamiento del modelo cuando faltan modalidades o secuencias, escenario habitual en datos clínicos reales.

## Benchmarks y rendimiento

Resultados de clasificación y calibración publicados en `thesis_report.json`:

| Metrica | Sin calibrar | Calibrado |
|---|---:|---:|
| macro_f1 | 0,6011 | 0,6011 |
| accuracy | 0,6982 | 0,6982 |
| ece | 0,1296 | 0,1609 |
| brier | 0,4304 | 0,4208 |

Segmentación (test held-out): los valores de Dice, IoU y HD95 para `busi`, `tcga_lgg` y `overall` figuran como `None` en el informe, por lo que no hay resultados de segmentación disponibles. La cobertura conformal MC2 (`per_group`) también aparece como `None`. No se han publicado resultados de benchmarks en la informacion disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del checkpoint (0,8 GB de repositorio) sugiere que la inferencia puede caber en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en Apple M4 con MPS, no en GPU NVIDIA.
- Compatibilidad con GPU de consumo: probable por el tamaño del checkpoint, pero no verificada en la documentación.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `best.pt`) e importación de `PanOrganNetV2` desde `modeling_panorgan.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa: la model card no incluye parámetros, contexto ni comparaciones con otros modelos de imagen médica. Como referencia cualitativa de la categoría (modelos fundacionales de imagen médica multimodal), podrían considerarse alternativas como MedSAM, MONAI Generative Models o BiomedCLIP, pero no se han publicado en la información disponible métricas comparables de PanOrgan-2 frente a ellos.

| Modelo | Parametros | Modalidades | Tareas | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| PanOrgan-2 | no disponible | MRI, CT, US | Segmentación, clasificación, conformal | MIT | accuracy 0,6982; macro_f1 0,6011 |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación: no se documenta validación clínica externa ni aprobación regulatoria; no debe usarse para diagnóstico autónomo.
- Resultados de segmentación ausentes en el informe (`None`), por lo que no puede evaluarse su calidad en esa tarea.
- La calibración empeora el ECE (de 0,1296 a 0,1609) aunque mejora ligeramente el Brier (de 0,4304 a 0,4208); el beneficio de la calibración no está demostrado de forma consistente.
- Rendimiento de clasificación moderado (accuracy 0,6982, macro_f1 0,6011) sobre cohortes limitadas; riesgo de sobreajuste a las tres cohortes de entrenamiento.
- Entrenado en Apple M4 (MPS), lo que puede implicar un tamaño reducido y menor capacidad que modelos entrenados a mayor escala.
- No se documentan sesgos demográficos ni composición de los datasets; riesgo de sesgo por cohorte desconocido.
- Licencia MIT permite uso comercial, pero la ausencia de garantías y de validación clínica desaconseja su uso en producción sanitaria sin auditoría.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/theshoaibme/PanOrgan-2
- Checkpoint: https://huggingface.co/theshoaibme/PanOrgan-2/blob/main/best.pt
- Definición del modelo: https://huggingface.co/theshoaibme/PanOrgan-2/blob/main/modeling_panorgan.py
- Informe de evaluación: https://huggingface.co/theshoaibme/PanOrgan-2/blob/main/thesis_report.json
- Configuración: https://huggingface.co/theshoaibme/PanOrgan-2/blob/main/config.json
