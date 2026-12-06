# rphammonds/scalesurfer-surface

## Resumen

scalesurfer-surface es un modelo de reconstruccion de superficie cortical a partir de resonancia magnetica T1, desarrollado por el autor rphammonds dentro del proyecto ScaleSurfer (repositorio voytekresearch). Su funcion es generar, para cada hemisferio, las superficies blanca y pial en formato FreeSurfer con topologia fsaverage7 (ico-7) de 163.842 vertices por superficie, alineadas con el volumen `orig.mgz` conformado. Ademas produce grosor cortical por vertice y la parcelacion de Desikan-Killiany.

La version 1.1 mantiene la misma red y receta de entrenamiento que la 1.0, pero reentrena sobre un conjunto de datos ampliado y auditado de 17.269 escaneos procedentes de 580 conjuntos fuente. El modelo es relevante porque sustituye el procesamiento de FreeSurfer, que tradicionalmente requiere horas de CPU por sujeto, por una inferencia de aproximadamente 2,6 segundos por escaneo en una RTX 5090.

Arquitectonicamente es una red MeshNet de solo 4,59 millones de parametros que combina un codificador CNN 3D con una red de grafos sobre el mallado, deformando una plantilla fsaverage de forma gruesa a fina desde ico-1 hasta ico-7, con refinadores de columna que buscan los limites blanco y pial a lo largo de la normal de cada vertice. Los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MeshNet (codificador CNN 3D + red de grafos sobre mallado, deformacion jerarquica ico-1 a ico-7) |
| Parametros totales | 4,59 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a malla, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`meshnet.safetensors`) + `config.json` con `MeshNetConfig` |
| Entrada | T1 conformada (1 mm, 256^3) + segmentacion de 7 canales de `rphammonds/scalesurfer-v8` |
| Salida | superficies white/pial, grosor, area, curvatura, parcelacion aparc, etiqueta cortex y JSON de procedencia |
| Topologia | fsaverage7 (ico-7), 163.842 vertices por superficie |
| Resolucion de malla | ico-1 a ico-7 |

## Arquitectura y entrenamiento

El modelo es una MeshNet que opera en dos fases. Primero coloca una plantilla fsaverage suavizada a partir de los centroides de etiquetas de la segmentacion. Despues, un codificador CNN 3D y una red de grafos sobre el mallado deforman esa plantilla de forma gruesa a fina, desde ico-1 hasta ico-7. Finalmente, dos refinadores de columna buscan a lo largo de la normal de cada vertice (primero mas o menos 2 mm, luego mas o menos 1 mm) los limites de las superficies blanca y pial.

El entrenamiento consistio en una unica ejecucion pre-registrada de tres etapas con 94.000 pasos en total: preentrenamiento de la red base, entrenamiento de los refinadores de columna con la base congelada y ajuste fino conjunto. Todas las semillas, ajustes y checkpoints se fijaron antes de la ejecucion, y el checkpoint final se tomo sin seleccion sobre validacion ni test (sha256 del checkpoint origen `meshnet_last.pt`: `74030b5cd1227ad0…`). Los datos de entrenamiento son 17.269 escaneos de 580 conjuntos fuente (754 grupos de version de FreeSurfer por sitio), referenciados a sus propias salidas de FreeSurfer (5.x: 1.578; 6: 7.336; 7.x: 7.976; 8.2: 379). Cada version de FreeSurfer recibe una cuota igual de muestras y, dentro de cada version, la cuota de un sitio crece con la raiz cuadrada de su tamano. Las fuentes incluyen OpenNeuro, ABIDE I/II, HCP, CoRR, ADHD-200, HBN y Reproducible Brain Charts (BHRC, PNC).

## Capacidades

- Reconstruccion de superficie cortical completa (blanca y pial) por hemisferio a partir de T1.
- Generacion de grosor cortical por vertice, area y curvatura.
- Parcelacion cortical de Desikan-Killiany (`aparc.annot`) y etiqueta de corteza (`cortex.label`).
- Salida en formato FreeSurfer compatible con `fsaverage7` y alineada con `orig.mgz`.
- Inferencia rapida: aproximadamente 2,6 s por escaneo de extremo a extremo en RTX 5090.
- Escritura de un fichero de procedencia (`scalesurfer_surfaces.json`) con metadatos de la ejecucion.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni agentes; su dominio es exclusivamente imagen medica a malla.
- No se documentan capacidades multilingues ni modos especiales (thinking, vision general, audio).

## Casos de uso

- Neuroimagen a gran escala: procesar cohortes de miles de sujetos en horas en lugar de dias, sustituyendo el pipeline completo de FreeSurfer por inferencia de aproximadamente 2,6 s por escaneo, lo que hace viable el analisis morfometrico masivo.
- Estudios de grosor cortical: generar mapas de grosor por vertice directamente comparables con fsaverage7 para analisis estadisticos de grupo en neurociencia cognitiva y clinica.
- Armonizacion entre versiones de FreeSurfer: al entrenarse con referencias de FreeSurfer 5, 6, 7 y 8, permite producir superficies consistentes en conjuntos heterogeneos donde conviven distintas versiones de procesamiento.
- Preprocesamiento en pipelines de investigacion: integrarse en flujos automatizados (por ejemplo, BIDS apps) que necesiten superficies corticales como entrada para conectomica o registro funcional.
- Analisis de conectividad estructural y funcional: las superficies white/pial y la parcelacion generadas sirven de base para proyeccion de tractografia y mapeo de senal fMRI a corteza.
- Deteccion de anomalias morfologicas: la rapida generacion de grosor y area por vertice facilita cribados poblacionales de atrofia cortical o malformaciones en estudios con grandes volumenes de datos.
- Reproducibilidad y auditoria: el fichero de procedencia y el esquema de entrenamiento pre-registrado facilitan la trazabilidad en estudios que exigen resultados reproducibles.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado de 804 escaneos de 67 instituciones, ninguno usado en entrenamiento, evaluados contra las superficies de FreeSurfer propias de cada escaneo. ASSD es la distancia simetrica media de superficie en mm (menor es mejor).

| Metodo | ASSD mediana | ASSD media | MAE grosor | HD95 | Caras autointersectadas (%) |
|---|---|---|---|---|---|
| scalesurfer-surface 1.1 | 0,153 | 0,171 | 0,243 | 0,61 | 0,002 |
| DeepSurfer (brainmask de referencia) | 0,179 | 0,191 | 0,244 | 0,59 | 0,014 |
| DeepSurfer (T1 crudo) | 0,183 | 0,204 | 0,253 | 0,68 | 0,013 |
| BrainNet | 0,259 | 0,279 | 0,299 | 1,00 | 0,026 |

Diferencias pareadas de ASSD (mediana, mm) frente a las lineas base:

| 1.1 menos linea base | DeepSurfer (brainmask) | DeepSurfer (T1 crudo) | BrainNet |
|---|---|---|---|
| FreeSurfer 5 (155 escaneos) | −0,024 | −0,032 | −0,089 |
| FreeSurfer 6 (372) | −0,023 | −0,027 | −0,107 |
| FreeSurfer 7 (229) | −0,026 | −0,031 | −0,101 |
| FreeSurfer 8 (48) | −0,011 | −0,022 | −0,081 |
| Agregado (804) | −0,023 | −0,028 | −0,101 |

El criterio pre-registrado (ASSD inferior a las dos variantes de DeepSurfer y a BrainNet en cada version de FreeSurfer y en agregado, con intervalo de confianza al 95 % bootstrap por institucion por debajo de 0) se cumplio en las 15 comparaciones. En velocidad, la mediana es de 2,59 s por escaneo de extremo a extremo en RTX 5090: 0,57 s para conformar, 0,46 s para segmentacion y 1,53 s para las superficies (48 escaneos de test, mediana de tres pasadas; variacion de aproximadamente mas o menos 0,1 s).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,59 M de parametros el modelo es muy ligero, aunque el coste dominante es el volumen T1 de 256^3 y la segmentacion de 7 canales.
- GPU recomendadas: RTX 5090 (medicion oficial de 2,59 s por escaneo); cualquier GPU con suficiente memoria para el volumen 3D deberia ser viable, aunque no se publican cifras para otros modelos.
- Cabe en GPU de consumo: si, segun la medicion en RTX 5090; no se documentan requisitos minimos para GPUs de gama inferior.
- Opciones de despliegue: paquete Python `scalesurfer` (instalacion con `pip install -e ".[surface]"`), script `scripts/predict_surfaces.py` y API `ScaleSurfer`; requiere ademas el modelo de volumen `rphammonds/scalesurfer-v8` para la segmentacion de entrada.
- Latencia y throughput: mediana de 2,59 s por escaneo de extremo a extremo en RTX 5090 (0,57 s conformado, 0,46 s segmentacion, 1,53 s superficies).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | ASSD mediana (mm) | Grosor MAE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| scalesurfer-surface 1.1 | 4,59 M | MeshNet sobre T1 + segmentacion | 0,153 | 0,243 | no disponible | Hugging Face (rphammonds/scalesurfer-surface) |
| DeepSurfer (brainmask) | no disponible | Reconstruccion de superficie | 0,179 | 0,244 | no disponible | no disponible en la informacion |
| DeepSurfer (T1 crudo) | no disponible | Reconstruccion de superficie | 0,183 | 0,253 | no disponible | no disponible en la informacion |
| BrainNet | no disponible | Reconstruccion de superficie | 0,259 | 0,299 | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- El modelo depende de la segmentacion de `rphammonds/scalesurfer-v8`; usar otra segmentacion puede degradar los resultados, ya que se entreno sobre esa salida concreta.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- No se documentan sesgos demograficos ni de adquisicion, aunque el entrenamiento proviene de cohortes de investigacion (OpenNeuro, ABIDE, HCP, CoRR, ADHD-200, HBN, BHRC, PNC) que pueden no representar poblaciones clinicas diversas.
- El rendimiento se ha validado en escaneos T1 conformados a 1 mm y 256^3; entradas con otras resoluciones o protocolos no estan cubiertas por la evaluacion publicada.
- Existe riesgo de superficies erroneas en cerebros con patologia severa, artefactos de movimiento o referencias de FreeSurfer problematicas; el propio autor excluyo 25 escaneos de test marcados por problemas de referencia en un analisis de sensibilidad.
- La comparacion con la version 1.0 muestra una mejora en MAE de grosor (−0,0034 mm) pero un empate en ASSD (−0,0006 mm, IC −0,0011 a +0,00004), por lo que la ganancia frente a 1.0 es limitada.
- No es un modelo de lenguaje: no soporta texto, codigo, tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- La velocidad reportada (2,59 s) corresponde a una RTX 5090; en hardware inferior la latencia puede ser considerablemente mayor y no se publican estimaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rphammonds/scalesurfer-surface
- Repositorio del proyecto ScaleSurfer: https://github.com/voytekresearch/scalesurfer
- Modelo de volumen de entrada (segmentacion): https://huggingface.co/rphammonds/scalesurfer-v8
- Tag de la version 1.0: https://huggingface.co/rphammonds/scalesurfer-surface/tree/v1.0
