# poult/ECG-Mamba-V2

## Resumen

ECG-Mamba-V2 es un modelo de espacio de estados (SSM) bidireccional disenado especificamente para la clasificacion multi-etiqueta de electrocardiogramas (ECG) de 12 derivaciones. Lo desarrolla un equipo academico encabezado por Huawei Jiang, con afiliaciones que incluyen instituciones de investigacion en China y Corea del Sur, y ha sido aceptado como carta en *Frontiers of Computer Science*. El modelo no es un LLM generativo, sino un clasificador especializado: recibe una senal ECG y predice el conjunto de patologias cardiacas presentes.

La version V2 refina la arquitectura ECG-Mamba original incorporando convolucion depthwise bidireccional ademas del escaneo SSM bidireccional, colocando el token de clase al final de la secuencia, eliminando el factor de escalado de salida y aplicando dropout uniforme de 0,1 en cada bloque, junto con un schedule de cosine annealing con warm-up lineal. Con 17,17 millones de parametros y 17,49 GMac de coste computacional, es un modelo compacto orientado a inferencia en GPU.

Su relevancia radica en que demuestra que los SSM (familia Mamba) pueden superar a los transformers en tareas de senales biomedicas con un coste computacional contenido, mejorando el AUPRC macro de 0,6083 a 0,6494 en PhysioNet/CinC 2021 respecto a su predecesor. El repositorio contiene el codigo oficial de entrenamiento y evaluacion, no pesos preentrenados listos para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM bidireccional (Mamba) con convolucion depthwise bidireccional, basada en Vision Mamba (Vim) |
| Parametros totales | 17,17 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencia de tokens de la senal ECG; no se especifica el numero) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo sobre senales, no texto) |
| Licencia | no disponible (la model card indica "MIT / Apache-2.0 — choose one", sin decision final) |
| Formato de pesos | no disponible (el repo contiene codigo, tamano 0,1 GB) |

## Arquitectura y entrenamiento

ECG-Mamba-V2 es un modelo de espacio de estados bidireccional que procesa la senal ECG como una secuencia de tokens. Sobre la base de Vision Mamba, aplica un escaneo SSM en ambas direcciones y anade una convolucion depthwise tambien bidireccional, lo que permite capturar dependencias temporales hacia delante y hacia atras en el trazado cardiaco. El token de clase se situa al final de la secuencia (en lugar de al principio), se elimina el factor de escalado de salida y se aplica dropout uniforme con tasa 0,1 en todos los bloques. El entrenamiento usa cosine annealing con warm-up lineal.

Los datos de entrenamiento proceden de los challenges PhysioNet/CinC 2021 y 2020. La validacion cruzada es de 5 folds agrupados por paciente: las grabaciones que comparten clave proxy de paciente (fuente, edad, sexo y conjunto de etiquetas) se mantienen en el mismo fold para evitar fuga de informacion. Los resultados se reportan como media sobre 15 ejecuciones (3 semillas x 5 folds). No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables a una tarea de clasificacion supervisada).

## Capacidades

- Clasificacion multi-etiqueta de ECG de 12 derivaciones: predice simultaneamente multiples patologias cardiacas por registro.
- Procesamiento bidireccional de secuencias temporales gracias al doble escaneo SSM y a la convolucion depthwise bidireccional.
- Generalizacion entre cohortes: evaluado en dos datasets independientes (PhysioNet/CinC 2021 y 2020).
- Entrenamiento reproducible con validacion cruzada agrupada por paciente.
- Perfilado de complejidad incluido (`compute_flops.py`) para medir coste computacional.
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto: es un clasificador de senales, no un modelo generativo.
- Capacidades multilingues: no aplica.

## Casos de uso

- Triaje automatizado en monitorizacion Holter: el modelo puede procesar registros de 12 derivaciones y emitir un conjunto de etiquetas de patologia para priorizar la revision por cardiologos, gracias a su bajo coste (17,49 GMac) que permite inferencia a 252 muestras/s en una RTX 3090 Ti.
- Deteccion multi-patologia en grandes cohortes retrospectivas: util para etiquetar bases de datos de ECG de forma automatica antes de estudios epidemiologicos, con validacion cruzada agrupada por paciente que evita sesgos por duplicados.
- Soporte a la decision clinica en entornos con recursos limitados: al ser un modelo compacto de 17,17 M de parametros, cabe en GPUs de gama media y puede desplegarse en estaciones de trabajo hospitalarias.
- Investigacion en arquitecturas SSM para senales biomedicas: sirve como linea base reproducible (codigo y scripts de entrenamiento incluidos) para comparar Mamba frente a transformers en clasificacion de ECG.
- Filtrado y control de calidad de datasets: el modelo puede usarse para identificar registros con alta probabilidad de patologia y separar subconjuntos de interes en pipelines de curacion de datos.
- Evaluacion comparativa de tecnicas de aumento de datos y preprocesado: los scripts de entrenamiento por folds y semillas permiten medir el impacto de cambios en el pipeline con resultados promediados sobre 15 ejecuciones.

## Benchmarks y rendimiento

Resultados macro-averaged, media sobre 15 ejecuciones (3 semillas x 5 folds), validacion cruzada de 5 folds agrupada por paciente:

| Dataset | Modelo | AUPRC | AUROC |
|---|---|---|---|
| PhysioNet/CinC 2021 | ECG-Mamba | 0,6083 | 0,9643 |
| PhysioNet/CinC 2021 | ECG-Mamba-V2 | 0,6494 | 0,9716 |
| PhysioNet/CinC 2020 | ECG-Mamba | 0,5554 | 0,9524 |
| PhysioNet/CinC 2020 | ECG-Mamba-V2 | 0,5681 | 0,9561 |

Complejidad: 17,17 M de parametros, 17,49 GMac, 252 muestras/s con batch size 20 en una RTX 3090 Ti.

## Requisitos de hardware

- Requiere GPU CUDA; el camino rapido necesita `mamba-ssm` y `causal-conv1d` instalados.
- VRAM estimada para inferencia: no disponible de forma explicita; con 17,17 M de parametros en FP32 el modelo ocupa aproximadamente 69 MB de pesos, por lo que la VRAM dominante sera la de activaciones y batch.
- GPU recomendadas: el autor reporta mediciones en RTX 3090 Ti; por el tamano del modelo cabe en cualquier GPU consumer moderna (RTX 3060 en adelante, previsiblemente).
- Cabe en GPU consumer: si, dado el reducido numero de parametros.
- Opciones de despliegue: el repositorio esta orientado a scripts de entrenamiento y evaluacion en PyTorch con `mamba-ssm`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 252 muestras/s con batch size 20 en RTX 3090 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | AUPRC (CinC 2021) | AUROC (CinC 2021) | Licencia |
|---|---|---|---|---|---|
| ECG-Mamba-V2 | 17,17 M | Clasificacion multi-etiqueta ECG 12 derivaciones | 0,6494 | 0,9716 | no disponible |
| ECG-Mamba | no disponible | Clasificacion multi-etiqueta ECG 12 derivaciones | 0,6083 | 0,9643 | no disponible |
| Vision Mamba (Vim) | no disponible | Vision general (base arquitectonica) | no aplica | no aplica | no disponible |

No se dispone en la informacion proporcionada de resultados de otros clasificadores de ECG comparables (por ejemplo, basados en transformers) para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- No es un modelo generativo ni un LLM: no admite prompts, tool calling ni conversacion; cualquier uso fuera de clasificacion de ECG carece de sentido.
- Solo se ha evaluado en los datasets PhysioNet/CinC 2021 y 2020; el rendimiento en otras cohortes, paises o equipos de adquisicion no esta documentado.
- El repositorio contiene codigo, no pesos preentrenados listos para produccion; es necesario entrenar el modelo con los datos de PhysioNet.
- Licencia sin decidir: la model card indica "MIT / Apache-2.0 — choose one", por lo que el uso comercial queda en un limbo legal hasta que el autor la concrete.
- Requiere dependencias CUDA especificas (`mamba-ssm`, `causal-conv1d`), lo que complica el despliegue en entornos sin GPU o con versiones de CUDA no compatibles.
- Riesgo de falsos negativos y positivos en patologias poco frecuentes: el AUPRC macro de 0,6494 en CinC 2021 indica margen de mejora sustancial, especialmente en clases minoritarias.
- No sustituye el diagnostico clinico; cualquier uso en contexto medico requiere validacion regulatoria y supervision profesional.
- No se documentan sesgos demograficos ni analisis de subgrupos (edad, sexo, etnia), lo que impide evaluar su equidad.

## Enlaces

- Hugging Face: https://huggingface.co/poult/ECG-Mamba-V2
- DOI del modelo: https://doi.org/10.57967/hf/10341
- Paper (Frontiers of Computer Science): https://doi.org/10.1007/s11704-026-60814-4
- Pagina del paper en el journal: https://journal.hep.com.cn/fcs/EN/10.1007/s11704-026-60814-4
- PhysioNet/CinC Challenge 2021: https://physionet.org/content/challenge-2021/
- Vision Mamba (Vim): https://github.com/hustvl/Vim
- Mamba: https://github.com/state-spaces/mamba
