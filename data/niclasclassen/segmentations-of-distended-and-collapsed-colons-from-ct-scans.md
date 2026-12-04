# niclasclassen/segmentations-of-distended-and-collapsed-colons-from-ct-scans

## Resumen

El modelo `segmentations-of-distended-and-collapsed-colons-from-ct-scans` es un modelo de segmentación de imágenes médicas desarrollado por niclasclassen, entrenado para delimitar el colon (tanto distendido como colapsado) en imágenes de colonografía por tomografía computarizada (CTC). Está construido sobre nnU-Net, el framework de segmentación biomédica auto-configurable de referencia, y se distribuye como un modelo ya entrenado listo para inferencia mediante el contenedor oficial de nnU-Net v2.

El modelo aborda un problema concreto en imagen médica: la segmentación fiable del colon en CT colonography, donde la variabilidad entre segmentos distendidos y colapsados complica los pipelines automáticos. Se entrenó con imágenes del dataset CT COLONOGRAPHY (ACRIN 6664) de The Cancer Imaging Archive y máscaras propias obtenidas mediante un método semiautomático, complementadas con las máscaras del dataset HQColon.

Es relevante como herramienta de investigación para generar etiquetas plateadas (silver labels) a escala, no como producto clínico. El autor advierte explícitamente que el modelo no está diseñado para uso clínico y que debe aplicarse con criterio crítico. El repositorio ocupa 1,3 GB y no registra descargas ni interacciones en el momento de la consulta, lo que refleja su carácter de artefacto de investigación reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (framework auto-configurable de segmentación biomédica, basado en U-Net) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada volumétrica 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (pesos de nnU-Net v2, distribuidos en el repositorio) |

## Arquitectura y entrenamiento

El modelo emplea nnU-Net, un método auto-configurable que deriva la arquitectura, el preprocesado y el esquema de entrenamiento a partir de las propiedades del dataset (resolución, modalidad, tamaño de las estructuras). La topología subyacente es una U-Net con conexiones residuales y normalización por instancia, adaptada a volúmenes 3D de CT. El repositorio contiene el modelo entrenado listo para ejecutarse con `nnunetv2==2.8.1`.

Los datos de entrenamiento combinan imágenes crudas del dataset CT COLONOGRAPHY (ACRIN 6664) de The Cancer Imaging Archive con máscaras generadas por un método semiautomático propio del autor y máscaras del dataset HQColon. El entrenamiento se realizó en una NVIDIA DGX SPARK GB10, con un consumo energético total de 21,94 kWh medido mediante Carbontracker. No se especifican en la información disponible el número de volúmenes, el número de épocas ni la composición exacta del split de validación.

## Capacidades

- Segmentación semántica de colon en volúmenes de CT colonography, distinguiendo entre segmentos distendidos y colapsados.
- Procesamiento de imágenes médicas 3D en formato de volúmenes de TC.
- Generación de etiquetas plateadas (silver labels) para datasets de imagen médica a escala.
- Inferencia por lotes mediante pipeline de nnU-Net v2 sobre Docker con soporte GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de segmentación.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Generación de etiquetas plateadas para datasets de colonografía: el modelo produce máscaras de colon sobre grandes volúmenes de CT que después pueden revisarse y corregirse manualmente, reduciendo el coste de anotación en pipelines de investigación.
- Preprocesado en estudios de detección de pólipos: la segmentación del colon permite aislar la región de interés antes de aplicar clasificadores o detectores de lesiones.
- Análisis de distensión colónica: al distinguir entre colon distendido y colapsado, el modelo sirve para evaluar la calidad de la preparación en estudios de CTC.
- Investigación en segmentación biomédica comparativa: sirve como baseline nnU-Net reproducible para comparar con otros métodos de segmentación de colon.
- Construcción de datasets de referencia: combinado con las máscaras de HQColon, permite ampliar corpus anotados de imagen abdominal para entrenar modelos posteriores.
- Validación de pipelines de imagen médica: integrable en entornos Docker con GPU para pruebas de robustez de sistemas de análisis de CT antes de despliegues de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la configuración de nnU-Net (parche 3D) y del tamaño del volumen de entrada.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA DGX SPARK GB10; para inferencia se requiere una GPU compatible con CUDA a través del contenedor `nvcr.io/nvidia/pytorch:26.01-py3`.
- Cabe en GPU de consumo: no confirmado en la información disponible; nnU-Net suele requerir GPUs con suficiente memoria para parches 3D, típicamente 8-24 GB según configuración.
- Opciones de despliegue: Docker con `nnunetv2==2.8.1`, ejecutando `run_inference.sh` con `--gpus=all` y `--shm-size=64g`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (niclasclassen) | nnU-Net | Segmentación de colon en CTC | Volúmenes CT 3D | CC-BY-4.0 | Hugging Face, 1,3 GB |
| nnU-Net base (Isensee et al.) | nnU-Net | Segmentación biomédica general | Volúmenes 3D | Apache-2.0 (código) | GitHub oficial |
| TotalSegmentator | nnU-Net | Segmentación de órganos abdominales | Volúmenes CT 3D | no disponible | Repositorio público |
| HQColon (pipeline) | ML interactivo | Etiquetado y segmentación de colon | Volúmenes CT 3D | no disponible | OSF / arXiv |

La comparación con TotalSegmentator y HQColon se basa en que ambos abordan la segmentación de estructuras abdominales en CT; no se dispone de métricas comparativas de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no está diseñado ni previsto para uso clínico; se desarrolló en un entorno de investigación para generar silver labels.
- No debe aplicarse de forma automática y acrítica a nuevos datasets; el autor recomienda revisión crítica de las salidas.
- No se han publicado benchmarks ni métricas de validación en la información disponible, por lo que el rendimiento real es desconocido.
- Posibles sesgos derivados del dataset de entrenamiento (ACRIN 6664), que puede no representar la variabilidad de poblaciones, equipos o protocolos de adquisición distintos.
- Riesgo de fallos en casos fuera de distribución: anatomías atípicas, artefactos de movimiento, preparación deficiente o volúmenes con resolución distinta a la de entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero la advertencia del autor sobre uso no clínico debe respetarse.
- El repositorio no registra descargas ni validación externa, lo que limita la evidencia sobre su robustez.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/niclasclassen/segmentations-of-distended-and-collapsed-colons-from-ct-scans
- GitHub del proyecto: https://github.com/niclasclassen/collapsed-colon-segmentation
- nnU-Net (repositorio oficial): https://github.com/mic-dkfz/nnunet
- Dataset CT COLONOGRAPHY (ACRIN 6664), TCIA: https://www.cancerimagingarchive.net/collection/ct-colonography/
- Dataset HQColon: https://osf.io/8tkpm/overview
- Paper HQColon (arXiv): https://arxiv.org/abs/2502.21183
- Paper Carbontracker (arXiv): https://arxiv.org/abs/2007.03051
- Publicación del modelo: TBA (pendiente de publicación según la model card)
