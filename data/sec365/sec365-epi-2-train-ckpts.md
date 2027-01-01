# Sec365/sec365-epi-2-train-ckpts

## Resumen

Sec365 EPI-2 (repositorio `sec365-epi-2-train-ckpts`) es un conjunto de checkpoints intermedios de entrenamiento de un detector de objetos orientado a la deteccion de equipos de proteccion individual (EPI) en entornos laborales. Lo desarrolla SEC365 Tecnologia em Ciberseguranca Ltda., en colaboracion con investigadores de la Universidade Federal do Para, la Universidade Federal Rural da Amazonia y el Instituto Federal do Para. El modelo se basa en RF-DETR Small a resolucion 512, una arquitectura de deteccion basada en transformer (DETR) con backbone preentrenado, y se entrena sobre el dataset BIDJOE/ppe-14classes.

El problema que resuelve es la identificacion automatica de seis clases criticas de seguridad: presencia y ausencia de guantes (`luva` / `sem_luva`), gafas (`oculos` / `sem_oculos`) y botas (`bota` / `sem_bota`). Es relevante ahora porque aplica un detector DETR moderno, ligero y exportable a ONNX (unos 114 MB en FP32), entrenado en una unica RTX 3060 de 12 GB, lo que lo hace accesible para vigilancia de seguridad laboral en entornos con recursos limitados.

El repositorio contiene los checkpoints brutos de entrenamiento (`.ckpt` de PyTorch Lightning, pesos EMA/nano `.pth` y el export `epi-2.onnx`). El modelo de inferencia listo para produccion se publica por separado en `Sec365/sec365-epi-2`. El checkpoint seleccionado corresponde a la epoca 2 de 16, escogido por el mejor mAP50:95 en pesos EMA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small @512 (detector basado en transformer, licencia Apache-2.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (export ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | portugues (etiquetas en pt: `luva`, `oculos`, `bota`, `sem_luva`, `sem_oculos`, `sem_bota`) |
| Licencia | CC-BY-NC-4.0 (uso no comercial con atribucion) |
| Formato de pesos | `.ckpt` (PyTorch Lightning), `.pth` (EMA/nano), `.onnx` (FP32, ~114 MB) |
| Tamano del repositorio | 0,9 GB |
| Resolucion de entrada | 512 |
| Numero de clases | 6 |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea RF-DETR Small, un detector de objetos de la familia DETR (Detection Transformer) que combina un backbone de extraccion de caracteristicas con un decodificador transformer para la prediccion directa de cajas y clases sin necesidad de post-procesado tipo NMS. Se entrena a resolucion de 512 pixeles sobre el dataset BIDJOE/ppe-14classes, compuesto por 28.800 imagenes en formato YOLO, remapeadas a un esquema COCO de 6 clases.

El entrenamiento se realizo durante 16 epocas en una unica GPU RTX 3060 de 12 GB. El checkpoint seleccionado corresponde a la epoca 2, por obtener el mejor mAP50:95 en pesos EMA. No se documentan tecnicas de RLHF/DPO (no aplica a un modelo de vision) ni innovaciones adicionales mas alla del propio RF-DETR. Se exporta a ONNX en FP32 (~114 MB) para despliegue en inferencia.

## Capacidades

- Deteccion de objetos en imagenes para seis clases de EPI: `luva`, `oculos`, `bota`, `sem_luva`, `sem_oculos`, `sem_bota`.
- Clasificacion de presencia y ausencia de cada EPI, permitiendo detectar incumplimientos de seguridad.
- Inferencia en imagenes individuales mediante el export ONNX (`epi-2.onnx`) y el script `infer.py`.
- Exportacion y despliegue en runtime ONNX para entornos de produccion ligeros.
- Reentrenamiento y ajuste fino a partir de los checkpoints PyTorch Lightning (`.ckpt`) y pesos EMA/nano (`.pth`).
- No soporta generacion de texto, razonamiento linguistico, tool calling, agentes, vision generativa ni capacidades multilingues. Es exclusivamente un detector de objetos.

## Casos de uso

- Monitorizacion de seguridad laboral en planta: el detector analiza fotogramas de camaras para identificar operarios sin guantes, gafas o botas, generando alertas automaticas de incumplimiento.
- Auditoria de imagenes de inspeccion: procesamiento por lotes de fotografias de campo con `epi-2.onnx` para verificar el cumplimiento de EPI y generar informes de cumplimiento.
- Control de acceso en zonas restringidas: verificacion en tiempo real a la entrada de areas peligrosas de que el personal lleva el equipo reglamentario antes de permitir el paso.
- Integracion en pipelines de vision existentes: el export ONNX se incrusta en sistemas de videovigilancia o plataformas de analitica industrial sin depender del stack de PyTorch.
- Aplicaciones de investigacion en seguridad ocupacional: los checkpoints `.ckpt` permiten reentrenar y adaptar el detector a nuevos dominios o clases de EPI, util en estudios academicos.
- Despliegue en entornos con hardware modesto: al entrenarse y exportarse en una RTX 3060 de 12 GB, el modelo puede ejecutarse en dispositivos de borde o equipos con GPU de gama media para inspeccion local.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP50 | 0,599 |
| mAP50:95 | 0,301 |
| Precision | 0,678 |
| Recall | 0,591 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el export ONNX FP32 ocupa ~114 MB en disco y el entrenamiento se realizo en 12 GB de VRAM, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: no se especifican; el entrenamiento se ejecuto en una RTX 3060 de 12 GB.
- Cabe en GPU de consumo: si, segun el hardware de entrenamiento (RTX 3060 12 GB); no se documentan pruebas en otras tarjetas.
- Opciones de despliegue: ONNX Runtime (via `epi-2.onnx`), PyTorch/PyTorch Lightning (via `.ckpt` y `.pth`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. El modelo se basa en RF-DETR Small (Apache-2.0), sobre el que no se aportan datos comparativos frente a alternativas como YOLO u otros detectores DETR.

| Modelo | Arquitectura | Clases | mAP50:95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 EPI-2 (train-ckpts) | RF-DETR Small @512 | 6 | 0,301 | CC-BY-NC-4.0 | Hugging Face |
| RF-DETR Small (upstream) | RF-DETR Small | no disponible | no disponible | Apache-2.0 | no disponible |
| Alternativas YOLO/DETR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los checkpoints son intermedios de entrenamiento, no los artefactos de inferencia; el uso productivo requiere el pipeline del repositorio principal `sec365-epi-2` (`infer.py`, `train.py`, `requirements.txt`).
- La licencia CC-BY-NC-4.0 prohibe el uso comercial sin autorizacion expresa de SEC365 Tecnologia em Ciberseguranca Ltda.; el uso comercial exige licenciamiento separado.
- Los componentes upstream (RF-DETR) mantienen su propia licencia Apache-2.0; la licencia del repositorio no sustituye las obligaciones de atribucion upstream.
- No se documentan sesgos conocidos, pero el dataset proviene de un dominio especifico (imagenes de seguridad laboral) y su generalizacion a otros contextos no esta validada.
- Riesgo de alucinacion/falsos positivos y negativos inherente al detector, reflejado en una precision de 0,678 y un recall de 0,591; no es apto como unica fuente de decision critica sin revision humana.
- El modelo solo soporta portugues en sus etiquetas y no dispone de capacidades de lenguaje ni multilingues.
- No se documentan restricciones de uso sobre datos personales mas alla de la advertencia de no autorizar el uso de datos personales o protegidos por sigilo.

## Enlaces

- Hugging Face (checkpoints de entrenamiento): https://huggingface.co/Sec365/sec365-epi-2-train-ckpts
- Modelo de inferencia listo: https://huggingface.co/Sec365/sec365-epi-2
- Dataset: https://huggingface.co/datasets/BIDJOE/ppe-14classes
- DOI: https://doi.org/10.57967/hf/12701
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
- ORCID Delvek da Silva Venceslau de Sousa: https://orcid.org/0000-0002-4542-3926
- ORCID Allan Douglas Bento da Costa: https://orcid.org/0000-0002-7068-8889
- ORCID Kalleb Guimaraes Ferreira: https://orcid.org/0009-0006-6665-536X
- ORCID Keven Vinicius Santos da Costa: https://orcid.org/0009-0002-4479-1337
- ORCID Carlos Lucas Vieira Barbosa: https://orcid.org/0009-0007-7839-0749
- ORCID Caua Cavalcante Miranda: https://orcid.org/0009-0004-4840-0932
- ORCID Caio Vinicius da Silva Piedade: https://orcid.org/0009-0002-9263-4299
- ORCID Jaqueline de Cassia Rodrigues Correia: https://orcid.org/0009-0003-2352-5942
- ORCID Adiel Lucas Silva Almeida: https://orcid.org/0009-0008-9204-9122
- Contacto comercial: comercial@sec365.com.br
