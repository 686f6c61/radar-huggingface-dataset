# NKI-AI/direct-uniform

## Resumen

DIRECT — UNIFORM multi-anatomy vSHARP es un modelo de reconstruccion de resonancia magnetica (MRI) desarrollado por el grupo NKI-AI (Netherlands Cancer Institute). Implementa UNIFORM, un marco de aprendizaje profundo unificado presentado en MIDL 2025 que reconstruye imagenes de MRI multi-bobina submuestreadas en distintos organos y contrastes con un unico conjunto de pesos. El modelo se construye sobre el algoritmo vSHARP (Variable Splitting Half-quadratic ADMM) dentro del toolkit DIRECT.

A diferencia de los enfoques especializados por anatomia, un solo modelo vSHARP entrenado conjuntamente con datos de fastMRI (cerebro, rodilla, prostata) y CMRxRecon (cardiaco) es capaz de reconstruir a factores de aceleracion de 2x, 4x, 6x y 8x, e incluso generaliza de forma zero-shot a mama segun el paper. Esto reduce el coste de mantenimiento de multiples modelos clinicos y simplifica el despliegue en pipelines de imagen medica.

El repositorio contiene los pesos preentrenados (`uniform_vsharp.pt`), ficheros YAML de inferencia por anatomia, y listas de particion de datos. La licencia es Apache 2.0, lo que facilita su uso comercial e investigador, aunque el modelo es de proposito muy especifico: no es un modelo de lenguaje ni un modelo generativo de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vSHARP: unrolled optimization con ADMM (Variable Splitting Half-quadratic) sobre redes neuronales, dentro del toolkit DIRECT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de vision medica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), compatible con DIRECT |

## Arquitectura y entrenamiento

El modelo sigue el esquema vSHARP, un algoritmo de optimizacion desenrollada (unrolled) basado en ADMM con splitting de variables y aproximacion half-quadratic, donde los pasos iterativos de reconstruccion se sustituyen por bloques neuronales aprendidos. La reconstruccion opera sobre datos de k-space multi-bobina con mascaras de submuestreo configurables (FastMRIRandom para cerebro, FastMRIEquispaced para rodilla, prostata y cardiaco) y fracciones de centro (ACS) ajustables.

El entrenamiento es conjunto (multi-anatomia, multi-contraste) sobre datos de fastMRI multi-coil (cerebro T1w/T2w/FLAIR, rodilla PD con y sin supresion grasa, prostata T2w) y CMRxRecon 2023 (cine, T1w, T2w). El paper reporta evaluacion a 2x, 4x, 6x y 8x y generalizacion zero-shot a mama. No se detalla en la informacion disponible el numero exacto de tokens, volumen de datos ni si hubo tecnicas de RLHF/DPO (no aplicables en este dominio).

## Capacidades

- Reconstruccion de imagenes de MRI multi-bobina a partir de k-space submuestreado.
- Soporte multi-organo con un unico modelo: cerebro, rodilla, prostata y cardiaco.
- Soporte multi-contraste: T1w, T2w, FLAIR, PD, cine cardiaco.
- Factores de aceleracion configurables: 2x, 4x, 6x y 8x mediante mascaras y fracciones de centro.
- Generalizacion zero-shot a anatomia no vista (mama) segun el paper.
- Integracion con el pipeline DIRECT (`direct predict`) para inferencia por lotes.
- No soporta tool calling, agentes, texto ni razonamiento linguistico.

## Casos de uso

- Reconstruccion clinica acelerada de cerebro: usar `uniform_brain.yaml` con mascara FastMRIRandom y factor 4x para reducir tiempo de adquisicion en exploraciones T1w/T2w/FLAIR manteniendo calidad diagnostica.
- Reconstruccion de rodilla en produccion: con `uniform_knee.yaml` y FastMRIEquispaced a 4x se puede integrar en el flujo del escaner para reducir el tiempo de exploracion en estudios de ligamento y cartilago.
- Estudios de prostata T2w: el modelo unico evita mantener un modelo especifico por organo, simplificando el despliegue en servicios de radiologia con multiples protocolos.
- Resonancia cardiaca (CMRxRecon): reconstruccion de cine, T1w y T2w usando los datos en formato `ValidationSet/FullSample` aplanados a `P0XX_cine_*.mat`, util para analisis funcional cardiaco.
- Investigacion en tecnicas de submuestreo: el modelo sirve como baseline reproducible para comparar nuevas mascaras o estrategias de aceleracion usando las listas de particion incluidas.
- Evaluacion de generalizacion zero-shot: probar el modelo en anatomias no vistas (p. ej. mama) para estudiar la transferencia entre dominios en reconstruccion de MRI.
- Despliegue en pipelines de investigacion con DIRECT: automatizar reconstruccion por lotes con `direct predict`, `--filenames-filter` y multiples GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper de UNIFORM (MIDL 2025) reporta evaluacion a 2x, 4x, 6x y 8x y generalizacion zero-shot a mama, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo pesa 0,4 GB, lo que sugiere pesos ligeros, pero no se especifica el consumo en memoria de la reconstruccion).
- GPU recomendadas: no disponible en la informacion proporcionada; el comando de ejemplo usa `--num-gpus 1`.
- Compatibilidad con GPU de consumo: no confirmada; dado el tamano del checkpoint (0,4 GB) es plausible que quepa en GPUs consumer, pero no se aporta dato oficial.
- Opciones de despliegue: CLI `direct predict` del toolkit DIRECT (PyTorch), con soporte de multiples GPUs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Multi-organo | Aceleraciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DIRECT UNIFORM vSHARP (este) | vSHARP unificado | Si (cerebro, rodilla, prostata, cardiaco) | 2x, 4x, 6x, 8x | Apache 2.0 | Hugging Face + DIRECT |
| Modelos especializados fastMRI (p. ej. E2E-VarNet, unet) | Especificos por anatomia | No | Tipicamente 4x, 8x | Variable | Repos de investigacion |
| Otros modelos DIRECT (por anatomia) | vSHARP especifico | No | Configurable | Apache 2.0 | GitHub NKI-AI |

No se dispone de datos numericos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito especifico: no es un modelo de lenguaje, no genera texto ni soporta agentes ni tool calling.
- Dependencia del formato de datos: requiere datos fastMRI multi-coil o CMRxRecon en la estructura esperada; el cardiaco debe aplanarse a `P0XX_cine_*.mat`.
- Las mascaras de submuestreo deben configurarse manualmente en el YAML; las listas de aceleracion en inferencia deben tener longitud 1 (las listas multiples son solo para entrenamiento).
- La inferencia no lee `filenames_lists` del YAML; hay que pasar `--filenames-filter` explicitamente.
- Riesgo de artefactos de reconstruccion en regimenes de alta aceleracion o anatomias fuera de distribucion; no se aportan metricas de error en la informacion disponible.
- No se documentan sesgos demograficos ni de adquisicion; la validacion clinica externa no esta descrita.
- Licencia Apache 2.0 permite uso comercial, pero el uso clinico requiere validacion regulatoria independiente (no incluida).
- No se especifican requisitos de version de CUDA, PyTorch ni memoria GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NKI-AI/direct-uniform
- Paper UNIFORM (OpenReview): https://openreview.net/forum?id=I13Y1nU6gs
- PDF UNIFORM: https://openreview.net/pdf?id=I13Y1nU6gs
- vSHARP (DOI): https://doi.org/10.1016/j.mri.2024.110266
- vSHARP (arXiv): https://arxiv.org/abs/2309.09954
- Codigo UNIFORM en DIRECT: https://github.com/NKI-AI/direct/tree/main/projects/UNIFORM
- Toolkit DIRECT: https://github.com/NKI-AI/direct
- fastMRI: https://fastmri.med.nyu.edu/
- CMRxRecon: https://cmrxrecon.github.io/
