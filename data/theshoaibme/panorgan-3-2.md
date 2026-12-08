# theshoaibme/PanOrgan-3.2

## Resumen

PanOrgan 3.2 es un modelo fundacional multimodal orientado a imagen médica, publicado por el autor theshoaibme bajo el paraguas del proyecto "Pan-Organ Net". El modelo integra cinco modalidades de imagen (resonancia magnética, tomografía computarizada, ecografía, radiografía de tórax y mamografía) en un único backbone denominado `PanOrganNetV2`, entrenado sobre 11 cohortes que suman 20.175 muestras de 9.381 pacientes, con un control explícito de fuga de datos a nivel de paciente (cero leakage declarado por el autor).

El modelo aborda dos tareas simultáneas: clasificación diagnóstica con calibración de probabilidades (temperatura óptima T = 1,1851) y segmentación de estructuras anatómicas y lesiones. Además incorpora predicción conformal multiclase (MC2) con un nivel de significación alpha = 0,10, lo que permite generar conjuntos de predicción con cobertura garantizada y tasas de abstención, un mecanismo relevante para entornos clínicos donde la incertidumbre debe cuantificarse.

La relevancia del modelo radica en su planteamiento de "screening multimodal" unificado: en lugar de un modelo por modalidad, propone un único checkpoint que cubre CT, MRI, US, CXR y MG. El repositorio ocupa 0,7 GB e incluye pesos (`best.pt`), definición del modelo (`modeling_panorgan.py`), configuración e informe completo de evaluación (`thesis_report.json`). La información disponible no detalla la arquitectura interna, el número de parámetros ni la longitud de contexto, por lo que estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `PanOrganNetV2` (definida en `modeling_panorgan.py`); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen medica, sin capacidades linguisticas declaradas) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`best.pt`); no se distribuyen safetensors ni GGUF |
| Modalidades de entrada | MRI, CT, Ultrasound (US), Chest X-Ray (CXR), Mammography (MG) |
| Tareas | Clasificacion, segmentacion, calibracion, prediccion conformal multiclase |
| Cohortes de entrenamiento | 11 (`pulmonary_cxr`, `cxr_multiclass`, `busi_breast_us`, `ultrasound_nerve`, `kidney_ct_mri`, `kits23_ct`, `tcga_kirc_ct`, `cbis_ddsm`, `vindr_mammo_mg`, `cmmd_mg`, `prostatex_mri`) |
| Tamano del repositorio | 0,7 GB |
| Libreria | PyTorch |
| Descargas | 46 |
| Fecha de creacion | 2026-11-24 |

## Arquitectura y entrenamiento

La model card identifica el backbone como `PanOrganNetV2`, definido en el fichero `modeling_panorgan.py` que se distribuye junto con los pesos. No se especifica en la informacion disponible si se trata de un transformer, una CNN, una arquitectura hibrida ni el numero de parametros. Tampoco se detallan los datos de preentrenamiento, el numero de tokens o imagenes de preentrenamiento, ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje por refuerzo (poco habituales en imagen medica).

El entrenamiento se realizo sobre 11 cohortes heterogeneas que cubren cinco modalidades y multiples organos: pulmon (CXR), mama (US, MG), nervio periferico (US), rinon (CT, MRI), prostata (MRI) y mamografia multi-clase (CBIS-DDSM, VinDr-Mammo, CMMD). El autor declara 20.175 muestras y 9.381 pacientes unicos con cero fuga a nivel de paciente, lo que indica una particion train/test/validacion controlada por identificador de paciente.

Como innovaciones tecnicas destacables, la model card menciona calibracion post-hoc mediante escalado de temperatura (T = 1,1851) y prediccion conformal multiclase (MC2) con alpha = 0,10 para generar conjuntos de prediccion con cobertura marginal garantizada y tasa de abandono (abstention rate). Tambien se incluye una figura de "MNAR stress" que sugiere evaluacion bajo mecanismos de datos faltantes no aleatorios, aunque los valores numericos no estan disponibles en el texto.

## Capacidades

- Clasificacion diagnostica multimodal sobre cinco modalidades de imagen medica (MRI, CT, US, CXR, MG).
- Segmentacion de estructuras y lesiones (Dice, IoU y HD95 declarados como metricas, aunque sin valores numericos en la informacion disponible).
- Calibracion de probabilidades mediante escalado de temperatura, con reduccion del error de calibracion esperado (ECE) de 0,0845 a 0,0479 segun el informe.
- Prediccion conformal multiclase (MC2) con conjuntos de prediccion y abandono controlado para alpha = 0,10.
- Evaluacion bajo datos faltantes no aleatorios (MNAR) mediante el escenario de estres incluido en las figuras.
- Capacidad de clasificacion multi-clase (cohorte `cxr_multiclass`) y binaria por cohorte.
- Soporte de tool calling / function calling: no disponible (no es un modelo linguistico).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: calibracion y conformal prediction integradas; no consta vision general, audio ni modo thinking.

## Casos de uso

- Triaje radiologico multimodal en urgencias: un unico checkpoint puede procesar CXR, CT y US para clasificar hallazgos y priorizar estudios, evitando mantener cinco modelos separados por modalidad.
- Segmentacion de lesiones renales en CT y MRI: las cohortes `kits23_ct` y `tcga_kirc_ct` permiten usar el modelo para delimitar tumores renales y apoyar la planificacion quirurgica, con Dice e IoU como metricas de referencia.
- Deteccion y segmentacion de cancer de mama en mamografia y ecografia: las cohortes `cbis_ddsm`, `vindr_mammo_mg`, `cmmd_mg` y `busi_breast_us` cubren el cribado mamario en dos modalidades, lo que permite un pipeline unico de lectura asistida.
- Segmentacion de nervio periferico en ecografia: la cohorte `ultrasound_nerve` habilita el uso en bloqueos nerviosos guiados por imagen y en formacion de anestesistas, donde la delimitacion precisa del nervio es critica.
- Clasificacion de radiografias de torax multi-clase: la cohorte `cxr_multiclass` permite clasificar patologias pulmonares multiples en una sola pasada, util para sistemas de cribado poblacional.
- Cuantificacion de incertidumbre en produccion clinica: la prediccion conformal MC2 con alpha = 0,10 permite que el sistema se abstenga cuando el conjunto de prediccion es demasiado grande, derivando el caso a un radiologo humano y reduciendo el riesgo de errores silenciosos.
- Investigacion en calibracion y conformal prediction aplicada a imagen medica: el repositorio incluye `thesis_report.json` y nueve figuras de evaluacion, lo que facilita la reproducibilidad y la comparacion con otros metodos de calibracion.
- Evaluacion bajo datos faltantes (MNAR): el escenario de estres incluido permite estudiar el comportamiento del modelo cuando faltan modalidades o metadatos, situacion frecuente en datos clinicos reales.

## Benchmarks y rendimiento

Los unicos valores numericos publicados en la informacion disponible corresponden a clasificacion y calibracion sobre el conjunto de test reservado. Las tablas de segmentacion y de cobertura conformal aparecen con valores `None` en la model card, por lo que no se pueden reportar.

| Metrica | Sin calibrar | Calibrada |
|---|---:|---:|
| `macro_f1` | 0,8479 | 0,8479 |
| `accuracy` | 0,7897 | 0,7897 |
| `ece` | 0,0845 | 0,0479 |
| `brier` | 0,3331 | 0,3253 |

Temperatura optima de calibracion: T = 1,1851.

Segmentacion (Dice, IoU, HD95): no disponible (la model card muestra `None` para `busi`, `tcga_lgg`, `pulmonology_cxr`, `ultrasound_nerve`, `pulmonology_cxr_ext` y `overall`).

Cobertura conformal MC2 (alpha = 0,10): no disponible (la tabla `per_group` muestra `None` en cobertura marginal, tamano medio de conjunto y tasa de abandono).

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos de imagen medica (por ejemplo, MMLU, HumanEval o GSM8K no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el checkpoint ocupa 0,7 GB en disco, pero el consumo en GPU depende de la resolucion de entrada y del tamano del backbone, que no se especifica.
- GPU recomendadas: no disponibles. Por el tamano del repositorio (0,7 GB), es plausible que quepa en GPUs de consumo, pero el autor no lo confirma.
- Cabe en GPU de consumo: no confirmado; el peso del checkpoint sugiere que si, pero no se aportan requisitos oficiales.
- Opciones de despliegue: al ser un checkpoint PyTorch puro (`best.pt`) con definicion en `modeling_panorgan.py`, el despliegue requiere cargar el estado con `torch.load` y la clase `PanOrganNetV2`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision medica de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos fundacionales de imagen medica (por ejemplo, BiomedCLIP, MedSAM, RadImageNet o MONAI bundles), ni datos de parametros de PanOrgan 3.2 que permitan una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PanOrgan 3.2 | no disponible | no aplica | macro_f1 0,8479; ECE calibrado 0,0479 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de validacion externa: las metricas reportadas provienen de un unico `thesis_report.json` generado por el autor; no consta validacion en cohortes independientes ni en entornos clinicos reales.
- Datos de segmentacion incompletos: la model card muestra `None` en todas las filas de la tabla de segmentacion, lo que impide verificar el rendimiento real en Dice, IoU y HD95.
- Datos de conformal prediction incompletos: la tabla MC2 aparece con `None` en cobertura marginal, tamano de conjunto y tasa de abandono, por lo que no se puede confirmar la garantia de cobertura declarada.
- Riesgo de alucinacion y falsos negativos: como cualquier modelo de clasificacion medica, puede producir falsos negativos con alta confianza; la calibracion reduce el ECE pero no elimina el riesgo.
- Sesgos poblacionales: las 11 cohortes proceden de conjuntos publicos con distribucion demografica y de equipos concreta; no se documenta analisis de sesgo por sexo, edad o etnia.
- Limitaciones de idioma: no aplica como modelo linguistico, pero tampoco se documentan metadatos clinicos en texto ni soporte multilingue.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; sin embargo, el uso clinico real exige validacion regulatoria adicional (marcado CE / FDA) que el autor no declara.
- Caveat de produccion: el checkpoint se distribuye como `best.pt` con `weights_only=False` en el ejemplo de carga, lo que implica ejecutar codigo Python arbitrario al deserializar; en produccion conviene auditar el fichero y migrar a `safetensors`.
- Trazabilidad limitada: no se publican hiperparametros de entrenamiento, numero de parametros, arquitectura detallada ni composicion exacta del dataset por cohorte, lo que dificulta la reproducibilidad.
- Fecha de publicacion futura (2026-11-24): conviene verificar la vigencia y posibles actualizaciones antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theshoaibme/PanOrgan-3.2
- Checkpoint de pesos: https://huggingface.co/theshoaibme/PanOrgan-3.2/blob/main/best.pt
- Definicion del modelo: https://huggingface.co/theshoaibme/PanOrgan-3.2/blob/main/modeling_panorgan.py
- Configuracion: https://huggingface.co/theshoaibme/PanOrgan-3.2/blob/main/config.json
- Informe de evaluacion: https://huggingface.co/theshoaibme/PanOrgan-3.2/blob/main/thesis_report.json
- Figuras de evaluacion: https://huggingface.co/theshoaibme/PanOrgan-3.2/tree/main/figures
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
