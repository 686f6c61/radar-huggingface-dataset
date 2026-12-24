# niclasclassen/segmentations-of-distended-and-collapsed-colons-from-ct-scans

## Resumen

El repositorio `niclasclassen/segmentations-of-distended-and-collapsed-colons-from-ct-scans` aloja un modelo de segmentación de colon entrenado con el framework nnU-Net v2 para imágenes de tomografía computarizada (CT colonography). El autor es niclasclassen y el modelo se distribuye como pesos entrenados de nnU-Net, no como un modelo de lenguaje: su tarea es la segmentación semántica binaria o multiclase del colon (incluyendo segmentos distendidos y colapsados) en volúmenes CT.

El modelo se entrenó sobre imágenes del dataset CT COLONOGRAPHY (ACRIN 6664) de The Cancer Imaging Archive, combinadas con máscaras propias obtenidas mediante un método semiautomático y máscaras del dataset HQColon. El entrenamiento se llevó a cabo en una NVIDIA DGX SPARK GB10, con un consumo energético registrado de 21,94 kWh mediante Carbontracker.

Es relevante porque aborda un problema específico y poco cubierto: la segmentación de colon colapsado en CT colonography, donde los métodos automáticos suelen fallar. El autor lo plantea explícitamente como una herramienta de investigación para generar "silver labels" (etiquetas sintéticas de calidad media) y advierte que no está diseñado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (U-Net auto-configurada, framework de segmentación biomédica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo multimodal de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible en la informacion proporcionada (pesos de nnU-Net v2) |
| Pipeline | image-segmentation |
| Tamano del repositorio | 1,3 GB |
| Framework de inferencia | nnunetv2==2.8.1 (contenedor NVIDIA PyTorch 26.01-py3) |
| Hardware de entrenamiento | NVIDIA DGX SPARK GB10 |
| Consumo energetico del entrenamiento | 21,94 kWh (medido con Carbontracker) |

## Arquitectura y entrenamiento

El modelo emplea nnU-Net v2, un framework de segmentación biomédica que configura automáticamente la arquitectura U-Net, el preprocesado, la augmentación de datos y el esquema de entrenamiento en función de las propiedades del dataset (resolución, espaciado de vóxeles, tamaño de las estructuras). La arquitectura es una U-Net convolutional con conexiones de salto, adaptada a volúmenes 3D de CT. No se dispone de detalles sobre el número de capas, canales o parámetros totales en la información proporcionada.

El entrenamiento utilizó imágenes del dataset CT COLONOGRAPHY (ACRIN 6664) de The Cancer Imaging Archive como datos de imagen, y como máscaras una combinación de anotaciones propias generadas mediante un método semiautomático del autor más las máscaras del dataset HQColon. No se especifica el número de volúmenes, el número de epochs, la composición exacta del split ni si hubo validación cruzada. El entrenamiento se realizó en una NVIDIA DGX SPARK GB10 con un consumo total de 21,94 kWh registrado por Carbontracker. No se menciona el uso de RLHF, DPO ni técnicas de alineación, por tratarse de un modelo de segmentación y no de un modelo generativo de lenguaje.

## Capacidades

- Segmentación de colon en imágenes de CT colonography, incluyendo segmentos distendidos y colapsados.
- Segmentación semántica a nivel de vóxel sobre volúmenes 3D de CT.
- Generación de máscaras binarias o multiclase del colon como salida de segmentación.
- Inferencia por lotes mediante scripts de shell (`run_inference.sh`) dentro de un contenedor Docker.
- Integración con el ecosistema nnU-Net v2 (preprocesado, inferencia y postprocesado estándar).
- No soporta generación de texto, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo "thinking", visión general ni audio: es un modelo específico de segmentación de imagen médica.

## Casos de uso

- Generación de silver labels para entrenamiento posterior: el modelo produce máscaras automáticas del colon que pueden usarse como etiquetas preliminares para entrenar o refinar otros modelos de segmentación, tal y como declara el autor en la model card.
- Preetiquetado en pipelines de anotación médica: acelera el trabajo de radiólogos o anotadores al ofrecer una máscara inicial del colon que luego se corrige manualmente, reduciendo el tiempo de anotación en estudios de CT colonography.
- Investigación en detección de pólipos y lesiones colorrectales: la máscara de colon segmentada permite restringir la búsqueda de pólipos a la región de interés, reduciendo falsos positivos en pipelines de CAD (computer-aided detection).
- Análisis volumétrico del colon: a partir de la segmentación se puede calcular el volumen del colon distendido y colapsado, útil en estudios de calidad de la preparación o de distensión en CT colonography.
- Control de calidad de estudios de CT colonography: la segmentación permite verificar automáticamente si el colon está correctamente distendido o si hay segmentos colapsados que podrían requerir repetición del estudio.
- Investigación sobre métodos de segmentación de estructuras colapsadas: el modelo sirve como baseline o componente en experimentos académicos que comparan enfoques de segmentación de colon en estados distendidos frente a colapsados.
- Estudios de reproducibilidad y eficiencia energética: dado que el autor publica el consumo energético del entrenamiento (21,94 kWh) y el hardware utilizado, el modelo puede emplearse como caso de estudio en trabajos sobre huella de carbono de modelos médicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1,3 GB, por lo que los pesos del modelo caben con holgura en cualquier GPU con al menos 8-16 GB de VRAM para inferencia de volúmenes CT individuales; sin embargo, el requisito real depende del tamaño de los volúmenes de entrada y del espaciado de vóxeles, que no se detalla en la información proporcionada.
- El autor recomienda ejecutar la inferencia en un contenedor Docker con `--gpus=all` y `--shm-size=64g` sobre la imagen `nvcr.io/nvidia/pytorch:26.01-py3`, lo que implica el uso de GPU NVIDIA con CUDA.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento se realizó en una NVIDIA DGX SPARK GB10, pero no se especifican requisitos mínimos de inferencia.
- Compatibilidad con GPU de consumo (por ejemplo, RTX 4090): no confirmada en la información disponible; el tamaño del repositorio (1,3 GB) sugiere que los pesos caben en tarjetas de consumo, pero el requisito de VRAM para volúmenes CT 3D puede ser mayor.
- Opciones de despliegue: nnU-Net v2 (`nnunetv2==2.8.1`) dentro de un contenedor Docker con PyTorch de NVIDIA; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de segmentación de imagen.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| niclasclassen/segmentations-of-distended-and-collapsed-colons-from-ct-scans | nnU-Net para segmentación de colon en CT | no disponible | no aplica | CC-BY-4.0 | Hugging Face, 0 descargas |
| TotalSegmentator (nnU-Net para segmentación de estructuras anatómicas en CT) | nnU-Net genérico para múltiples órganos | no disponible en esta ficha | no aplica | no verificada en esta ficha | ampliamente utilizada en la comunidad |
| HQColon (dataset y pipeline de anotación de colon) | Dataset/pipeline, no modelo comparable directo | no aplica | no aplica | no verificada en esta ficha | OSF |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a la categoría, el tipo de arquitectura y la disponibilidad.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo **no está diseñado ni destinado a uso clínico**; se desarrolló en un entorno de investigación para generar "silver labels".
- El autor recomienda **no aplicar el modelo a ciegas** a nuevos datasets, sino ser crítico con los resultados y no considerarlo un modelo "state of the art".
- Riesgo de alucinación y errores de segmentación: al ser un modelo de segmentación, puede producir máscaras incorrectas en casos atípicos, con mala distensión, artefactos o anatomías poco representadas en los datos de entrenamiento.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque la procedencia del dataset (ACRIN 6664, población concreta de un estudio clínico) implica un posible sesgo de dominio.
- Limitaciones de contexto o idioma: no aplica, al no ser un modelo de lenguaje.
- La licencia CC-BY-4.0 permite uso comercial y modificación con atribución, pero la advertencia del autor sobre el uso clínico prevalece como recomendación ética y de responsabilidad.
- El autor indique que el repositorio contiene pesos entrenados de nnU-Net y requiere el stack nnU-Net v2 y PyTorch; no es compatible con pipelines de inferencia estándar de modelos de lenguaje ni con formatos GGUF/safetensors.
- No se ha publicado el paper asociado ("TBA" en la model card), por lo que faltan métricas de validación, número de casos y detalles metodológicos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La model card contiene errores tipográficos ("desdigned", "modifie") y secciones marcadas como TBA; la documentación no está finalizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/niclasclassen/segmentations-of-distended-and-collapsed-colons-from-ct-scans
- Código en GitHub: https://github.com/niclasclassen/collapsed-colon-segmentation
- Framework nnU-Net: https://github.com/mic-dkfz/nnunet
- Dataset CT COLONOGRAPHY (ACRIN 6664): https://www.cancerimagingarchive.net/collection/ct-colonography/
- Dataset HQColon: https://osf.io/8tkpm/overview
- Paper HQColon (arXiv:2502.21183): https://arxiv.org/abs/2502.21183
- Paper nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Carbontracker (arXiv:2007.03051): https://arxiv.org/abs/2007.03051
- Carbontracker en GitHub: https://github.com/saintslab/carbontracker
