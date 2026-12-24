# Sec365/sec365-epi-1-train-ckpts

## Resumen

Sec365 EPI-1 es un detector de objetos especializado en equipos de proteccion individual (EPI) para entornos de seguridad laboral, desarrollado por SEC365 Tecnologia em Ciberseguridad Ltda. junto a investigadores de la Universidade Federal do Para y centros asociados. Detecta tres clases concretas: casco (`capacete`), ausencia de casco (`sem_capacete`) y chaleco (`colete`), lo que permite automatizar la verificacion del cumplimiento de normativa de seguridad en obra e industria.

El repositorio publicado (`sec365-epi-1-train-ckpts`) contiene los checkpoints brutos del entrenamiento sobre una arquitectura RF-DETR Nano, no un paquete listo para produccion: incluye ficheros PyTorch Lightning (`.ckpt`), pesos EMA/best en `.pth` y un export ONNX FP32 de aproximadamente 108 MB. El autor indica que el modelo de inferencia listo para uso reside en otro repositorio (`Sec365/sec365-epi-1`).

Su relevancia practica radica en las metricas reportadas en validacion sobre 15.500 imagenes y 60.991 objetos anotados del dataset `jhboyo/ppe-dataset`: mAP50 de 0.938 y mAP50:95 de 0.677, entrenado en unas 3h30 sobre una RTX 3060 de 12 GB. Es, por tanto, un artefacto ligero y reproducible, pero con licencia CC-BY-NC-4.0 que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (detector basado en transformer, Apache-2.0 upstream) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para deteccion de objetos) |
| Tipos de cuantizacion | no disponible; se publica export ONNX FP32 |
| Idiomas soportados | pt (etiqueta de idioma del repo; las clases estan en portugues) |
| Licencia | CC-BY-NC-4.0 (componente upstream RF-DETR bajo Apache-2.0) |
| Formato de pesos | `.ckpt` (PyTorch Lightning), `.pth` (EMA/best), ONNX FP32 |
| Clases detectadas | `capacete`, `sem_capacete`, `colete` |
| Tamano del repo | 1,9 GB |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea RF-DETR Nano, un detector de objetos de la familia DETR (transformer sobre extractor de caracteristicas) publicado bajo Apache-2.0. El entrenamiento se realizo sobre el dataset `jhboyo/ppe-dataset`, compuesto por 15.500 imagenes y 60.991 objetos anotados en formato COCO, con tres clases orientadas a la deteccion de EPI en contextos de seguridad laboral.

La configuracion de entrenamiento reportada es de 20 epocas, batch size 8 con acumulacion de gradientes de 2, learning rate 1e-4 y ejecucion en una unica GPU RTX 3060 de 12 GB durante aproximadamente 3h30. No se documenta en la informacion disponible el uso de tecnicas de alineacion como RLHF o DPO (no aplican a un detector), ni detalles adicionales sobre aumentos de datos o composicion por subconjunto.

## Capacidades

- Deteccion de objetos en imagenes con tres clases: casco presente, casco ausente y chaleco.
- Localizacion con cajas delimitadoras en formato COCO, apta para post-procesado y conteo.
- Inferencia via ONNX Runtime sobre el export FP32 de ~108 MB.
- Uso como componente dentro de pipelines de vigilancia y analisis de imagenes de obra.
- Orientado a escenarios de seguridad laboral (EPI), con etiquetas en portugues.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades conversacionales: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Monitorizacion de cumplimiento de EPI en obra: el modelo detecta `capacete` y `sem_capacete` por fotograma, permitiendo generar alertas cuando se identifica personal sin casco en zonas restringidas.
- Control de acceso en planta industrial: integrado en camaras de entrada, verifica casco y chaleco antes de permitir el paso, reduciendo inspecciones manuales.
- Auditoria de seguridad a partir de archivos fotograficos: procesado por lotes con el export ONNX para revisar imagenes historicas y cuantificar tasas de cumplimiento por turno o zona.
- Analisis de video en tiempo casi real en hardware modesto: al ser un RF-DETR Nano con ONNX de ~108 MB, puede ejecutarse en GPU de gama media o en CPU para flujos de baja cadencia.
- Generacion de informes de siniestralidad y cumplimiento: las detecciones se agregan en dashboards para identificar horarios y ubicaciones con mayor incidencia de `sem_capacete`.
- Prototipado academico y de investigacion en vision por computador aplicada a seguridad laboral, con checkpoints reproducibles y metricas de validacion documentadas.
- Integracion en sistemas de inspeccion con drones o camaras fijas para cubrir zonas de dificil acceso, siempre que la imagen tenga resolucion suficiente para distinguir el EPI.

## Benchmarks y rendimiento

Metricas de validacion reportadas por el autor en la model card:

| Metrica | Valor |
|---|---|
| mAP50 | 0.938 |
| mAP50:95 | 0.677 |
| Precision | 0.912 |
| Recall | 0.888 |

No se han publicado resultados comparativos frente a otros detectores (por ejemplo YOLO o variantes DETR) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento reportado: una RTX 3060 de 12 GB, 20 epocas, ~3h30 con batch 8 y acumulacion 2.
- Inferencia con el export ONNX FP32 (~108 MB): huella de memoria moderada, apta para GPU consumer (RTX 3060 12 GB, RTX 4060 y superiores) y viable en CPU para cargas por lotes.
- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del export ONNX (~108 MB) sugiere un consumo bajo, pero depende de la resolucion de entrada y del backend.
- Opciones de despliegue: ONNX Runtime para el fichero `epi-1.onnx`; PyTorch para los `.pth` EMA/best; los `.ckpt` son artefactos de entrenamiento con PyTorch Lightning, no pensados para servir en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Script de inferencia incluido en la model card: `python infer.py --model epi-1.onnx --input foto.jpg --output resultado.jpg`.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo se basa en RF-DETR Nano (Apache-2.0) y seria comparable a otros detectores ligeros de la familia DETR o YOLO, pero no se han facilitado metricas de esos modelos en este contexto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 EPI-1 (RF-DETR Nano) | no disponible | no aplica | mAP50 0.938 / mAP50:95 0.677 (validacion propia) | CC-BY-NC-4.0 | Hugging Face (repo de checkpoints) |
| RF-DETR Nano (upstream) | no disponible | no aplica | no disponible | Apache-2.0 | no disponible en esta ficha |
| Otros detectores EPI | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin licencia separada de los titulares de derechos. Esto afecta a cualquier despliegue empresarial de vigilancia o auditoria.
- El repositorio contiene checkpoints de entrenamiento, no un paquete de inferencia listo para produccion; el autor remite a `Sec365/sec365-epi-1` para ese fin.
- Solo cubre tres clases (`capacete`, `sem_capacete`, `colete`) y etiquetas en portugues; no detecta otros EPI (guantes, gafas, arnes, calzado) ni condiciones de riesgo adicionales.
- Entrenado con 15.500 imagenes de un unico dataset (`jhboyo/ppe-dataset`): riesgo de sesgo hacia condiciones de iluminacion, angulos y tipos de obra presentes en ese corpus, con posible caida de rendimiento fuera de dominio.
- Metricas reportadas en validacion propia; no hay evaluacion independiente ni comparativa con otros detectores en la informacion disponible.
- Riesgo de falsos negativos en `sem_capacete` (clase critica para seguridad) en escenas con oclusion, personal lejano o baja resolucion; el recall reportado es 0.888, por debajo de la precision (0.912).
- No se documentan sesgos demograficos ni evaluacion por subgrupos; en aplicaciones de vigilancia de personas deben considerarse requisitos normativos y de privacidad (RGPD y equivalentes).
- La licencia no autoriza el uso de datos personales ni de informacion protegida por secreto profesional.
- Los componentes upstream (RF-DETR, dataset) mantienen sus licencias originales; la licencia del repo no concede derechos sobre ellos.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/Sec365/sec365-epi-1-train-ckpts
- Modelo de inferencia listo: https://huggingface.co/Sec365/sec365-epi-1
- Dataset utilizado: https://huggingface.co/datasets/jhboyo/ppe-dataset
- DOI del artefacto: https://doi.org/10.57967/hf/12700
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
