# soumickmj/StRegA-containers

## Resumen

StRegA-containers es un paquete de contenedores Apptainer/Singularity publicado por el usuario soumickmj que empaqueta el pipeline completo de StRegA para deteccion de anomalias en resonancia magnetica cerebral. El contenedor incluye FSL, HD-BET y la red neuronal entrenada del articulo MIRTO (arXiv:2610.02136), entrenada con cerebros sanos de los conjuntos MOOD (T1) e IXI (T1 y T2).

El objetivo es ejecutar inferencia, ajuste fino (con pesos completos o LoRA) y entrenamiento desde cero sin instalar dependencias ni requerir conexion de red. Para cada exploracion produce un mapa de anomalias, una segmentacion y una etiqueta verdadero/falso por corte y por volumen.

Su relevancia radica en la reproducibilidad: el pipeline se distribuye como imagen `.sif` autocontenida de 14,2 GB, verificable por SHA-256, que integra herramientas de neuroimagen de uso extendido (FSL) y un modelo de segmentacion de anomalias. Esta restringido a uso en investigacion y no comercial, ya que la imagen incluye FSL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentacion de anomalias (arquitectura no detallada en la informacion disponible; segun el articulo MIRTO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modalidad de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (procesa volumenes de imagen NIfTI, `.nii.gz`) |
| Licencia | `other` / `see-page` (cada componente con su propia licencia; uso en investigacion, no comercial, por incluir FSL) |
| Formato de pesos | no disponible (pesos embebidos en la imagen de contenedor Apptainer/Singularity `.sif`) |

Datos adicionales del repositorio: pipeline `image-segmentation`, etiquetas `mri`, `brain`, `anomaly-segmentation`, `apptainer`, `singularity`, region `us`, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red (tipo de backbone, capas, resolucion de entrada o estrategia de agregacion). Si se indica que la red incluida corresponde a la del articulo MIRTO y que fue entrenada con cerebros sanos procedentes de MOOD (secuencia T1) e IXI (secuencias T1 y T2), lo que la configura como un modelo de deteccion de anomalias basado en aprendizaje no supervisado sobre poblacion sana.

El entrenamiento se realiza sobre datos sanos, de modo que las desviaciones respecto a la distribucion aprendida se interpretan como anomalias. El contenedor permite tres regimenes de entrenamiento: ajuste fino con todos los pesos, ajuste fino con LoRA y entrenamiento desde cero. El pipeline incorpora preprocesado con FSL y HD-BET (extraccion de cerebro) y modulos de calibracion y generacion de informes procedentes de MIRTO.

## Capacidades

- Segmentacion de anomalias en volumenes de RM cerebral en formato NIfTI (`.nii.gz`).
- Generacion de un mapa de anomalias por exploracion.
- Generacion de una segmentacion binaria/mascarizada de las regiones anomalas.
- Clasificacion verdadero/falso por corte individual y por volumen completo.
- Preprocesado cerebral integrado mediante HD-BET (skull stripping) y FSL.
- Inferencia sin conexion de red y sin instalacion de dependencias.
- Ejecucion con GPU NVIDIA (`--nv`) o en CPU (sin `--nv`).
- Ajuste fino supervisado sobre exploraciones de personas sanas, con pesos completos o LoRA.
- Entrenamiento de una red nueva desde cero.
- No se indican capacidades de texto, codigo, vision general, tool calling ni agentes.

## Casos de uso

- Deteccion de anomalias en cribado de investigacion: ejecutar `strega infer` sobre un estudio NIfTI para obtener mapa y segmentacion de anomalias, util como primera lectura en estudios de cohortes.
- Ajuste a la distribucion local: aplicar `strega finetune --data /data/healthy` con exploraciones sanas del propio centro para reducir falsos positivos por diferencias de protocolo o scanner.
- Ajuste eficiente en memoria: usar `strega finetune --lora` cuando el presupuesto de GPU sea limitado, manteniendo los pesos base congelados.
- Entrenamiento desde cero con datos propios: emplear `strega train` para construir un modelo adaptado a una secuencia o poblacion distinta de MOOD/IXI.
- Reproducibilidad de resultados: verificar la integridad de la imagen con `sha256sum` frente al archivo `.sif.sha256` y ejecutar el mismo pipeline en cualquier maquina con Apptainer/Singularity.
- Entornos sin internet o aislados: desplegar el contenedor en equipos de hospital o laboratorio sin conectividad, ya que la imagen es autocontenida.
- Cadena de procesado de neuroimagen: integrar la salida per-slice y per-volume en scripts de control de calidad o en informes automaticos usando el formato de resultados documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de segmentacion, sensibilidad, especificidad ni tiempos de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponibles; el contenedor se distribuye con soporte para GPU NVIDIA mediante la bandera `--nv` de Apptainer.
- Ejecucion en CPU: contemplada; la documentacion indica omitir `--nv` en equipos sin GPU NVIDIA.
- Encaje en GPU de consumo: no se indica; el tamano del repositorio (14,2 GB) incluye la imagen completa con FSL, HD-BET y pesos, no solo los pesos del modelo.
- Opciones de despliegue: Apptainer o Singularity (comando `singularity` como alternativa a `apptainer`), con montaje de datos (`--bind .../:/data:ro`), directorio de trabajo (`--bind $PWD:/work --pwd /work`) y extraccion previa con `apptainer pull`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a otras herramientas de segmentacion de anomalias en RM cerebral.

## Limitaciones y advertencias

- Uso exclusivamente en investigacion: la licencia se marca como `other` / `see-page` y no comercial porque la imagen incluye FSL. Cada componente tiene su propia licencia, consultable con `apptainer run strega-0.3.0.sif licences`.
- Los pesos han sido entrenados solo con cerebros sanos de MOOD (T1) e IXI (T1 y T2); el comportamiento con otras secuencias, resonancias o poblaciones no esta documentado y exige ajuste fino o entrenamiento previo.
- Riesgo de falsos positivos y falsos negativos: los resultados son mapas y segmentaciones de anomalias, no diagnosticos; la salida verdadero/falso por corte y volumen no debe usarse con fines clinicos.
- No es un dispositivo medico: no se indica validacion regulatoria ni datos de sensibilidad/especificidad.
- Dependencias externas empaquetadas: FSL y HD-BET integran codigo con sus propias restricciones de redistribucion; el codigo fuente de los programas de FSL esta en `/opt/fsl/src` dentro de la imagen.
- Requisito de almacenamiento: la imagen `.sif` y el repositorio ocupan 14,2 GB.
- No se dispone de informacion sobre sesgos, rendimiento multilingue (modalidad de imagen), cuantizacion ni limites de resolucion de entrada.
- Ausencia de benchmarks publicados y de comunidad activa en el repositorio (0 descargas, 0 likes en la consulta realizada).
- Verificar la integridad del contenedor con `sha256sum strega-0.3.0.sif` frente a `strega-0.3.0.sif.sha256` antes de su uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/soumickmj/StRegA-containers
- Imagen de contenedor: https://huggingface.co/soumickmj/StRegA-containers/resolve/main/strega-0.3.0.sif
- Codigo fuente de StRegA: https://github.com/soumickmj/StRegA
- Codigo de MIRTO (preprocesado, calibracion e informes): https://github.com/soumickmj/MIRTO
- Documentacion del contenedor: https://github.com/soumickmj/StRegA/blob/HEAD/docs/container.md
- Documentacion de entrenamiento: https://github.com/soumickmj/StRegA/blob/HEAD/docs/train.md
- Documentacion de ajuste fino: https://github.com/soumickmj/StRegA/blob/HEAD/docs/fine-tune.md
- Documentacion de resultados: https://github.com/soumickmj/StRegA/blob/HEAD/docs/results.md
- Articulo MIRTO (arXiv:2610.02136): https://arxiv.org/abs/2610.02136
- Articulo StRegA, Computers in Biology and Medicine 2022: https://doi.org/10.1016/j.compbiomed.2022.106093
