# sangjin99/Plant_Phenomics_Analysis_Model

## Resumen

Plant_Phenomics_Analysis_Model es un repositorio de modelos de visión por computador orientados al análisis fenotípico de plantas y a la detección de enfermedades foliares, desarrollado por Kim, Yong-Min, JUNG, MINAH y Go, Sangjin y publicado bajo el identificador sangjin99. El pipeline cubre tres tareas complementarias: segmentación a nivel de píxel de la hoja, clasificación de especie y enfermedad en un marco de 13 clases, y segmentación de lesiones dentro de la hoja. No es un modelo de lenguaje, sino un conjunto de modelos de segmentación y clasificación de imágenes entrenados sobre datos de plantas.

El entrenamiento combina aprendizaje supervisado, aumento de datos, optimización de hiperparámetros con Optuna y aprendizaje semi-supervisado mediante self-training con imágenes etiquetadas y no etiquetadas. La mayor parte de las imágenes procede de PlantVillage, con incorporaciones puntuales de Mendeley Data (patata sana) y de AI-Hub (calabaza sana y oídio de calabaza). El repositorio ocupa 722,9 GB y está pensado como material de investigación reproducible, no como producto listo para producción.

Su relevancia actual radica en que ofrece un pipeline completo y reproducible (entrenamiento, evaluación, benchmarking y self-training) para una tarea agronómica crítica como es la fenotipificación y el diagnóstico temprano de enfermedades, con licencia CC BY-SA 4.0 que permite reutilización con atribución y compartir-al-igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se especifica en la model card; se describe como modelos de deep learning para segmentación y clasificación de imágenes) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; modelo de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y coreano (ko) en la documentación y etiquetas del repositorio; el modelo procesa imágenes, no texto |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | No disponible (el repositorio ocupa 722,9 GB; no se detalla el formato de los checkpoints) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura concreta de cada modelo (no indica si se emplean U-Net, Mask R-CNN, SegFormer, ViT u otras). Se describe un pipeline de tres tareas: segmentación de hoja a nivel de píxel, clasificación de especie y enfermedad en 13 clases, y segmentación de lesiones. El entrenamiento se realizó con aprendizaje supervisado, aumento de datos, optimización de hiperparámetros mediante Optuna y aprendizaje semi-supervisado con self-training sobre imágenes etiquetadas y no etiquetadas.

Los datos provienen mayoritariamente de PlantVillage (Mohanty et al., 2016), complementados con el conjunto de hoja de patata de Mendeley Data (Tilahun, 2020) y con imágenes de AI-Hub (calabaza sana y oídio de calabaza). El repositorio incluye código de entrenamiento, evaluación, benchmarking con conjuntos externos de segmentación de plantas y scripts de visualización, lo que facilita la reproducibilidad experimental.

## Capacidades

- Segmentación de hoja a nivel de píxel sobre imágenes de plantas.
- Segmentación de lesiones o síntomas de enfermedad dentro de la hoja.
- Clasificación de especie y enfermedad en un marco de 13 clases.
- Aprendizaje semi-supervisado y self-training con imágenes etiquetadas y no etiquetadas.
- Evaluación comparativa con conjuntos externos de segmentación de plantas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto.
- Capacidades multilingües limitadas a la documentación en inglés y coreano; el modelo opera sobre imágenes.

## Casos de uso

- Investigación en fenotipificación vegetal: el pipeline permite segmentar hojas y lesiones para medir área foliar, proporción de tejido afectado y evolución de síntomas en experimentos controlados, gracias a la segmentación a nivel de píxel.
- Diagnóstico asistido de enfermedades en invernadero: la clasificación en 13 clases de especie y enfermedad permite etiquetar automáticamente imágenes capturadas en condiciones controladas, siempre que las clases coincidan con las del entrenamiento.
- Benchmarking de arquitecturas de segmentación: el repositorio incluye scripts de evaluación comparativa con conjuntos externos, útil para comparar modelos de segmentación de hojas y lesiones en investigación.
- Estudio de aprendizaje semi-supervisado: el código de self-training permite reproducir experimentos con imágenes etiquetadas y no etiquetadas, relevante para investigadores que trabajan con pocos datos anotados.
- Análisis de progresión de lesiones: la segmentación de lesiones a nivel de píxel permite cuantificar la evolución de una enfermedad en series temporales de imágenes de una misma hoja.
- Docencia y formación en visión por computador aplicada: el pipeline completo (entrenamiento, Optuna, evaluación, visualización) sirve como material didáctico reproducible para cursos de deep learning aplicado a agricultura.
- Validación de modelos en datos propios: los scripts de evaluación permiten medir la degradación del rendimiento al pasar de imágenes de laboratorio a imágenes de campo, paso previo a cualquier despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni arquitectura de los modelos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (722,9 GB) sugiere que contiene múltiples checkpoints y datos, no un único modelo de inferencia.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de segmentación de imágenes); el repositorio proporciona código propio de entrenamiento y evaluación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros modelos de segmentación o clasificación de plantas, y no se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La mayoría de las imágenes provienen de PlantVillage, capturadas en condiciones controladas (hojas individuales sobre fondos uniformes); el rendimiento puede degradarse en imágenes de campo con fondos complejos, iluminación variable u oclusiones.
- Las clases Squash Healthy y Squash Powdery Mildew provienen de una fuente distinta (AI-Hub), lo que puede introducir diferencias específicas de fuente en las características de las imágenes.
- La clasificación está limitada a las 13 clases de especie y enfermedad presentes en los datos de entrenamiento; no se soportan especies o enfermedades fuera de ese conjunto.
- Los modelos son herramientas de investigación y no sustituyen el diagnóstico de fitopatólogos o expertos agronómicos.
- Por la política de redistribución de AI-Hub, las imágenes originales de Squash Healthy y Squash Powdery Mildew no se redistribuyen; solo se proporcionan las anotaciones, y el usuario debe obtener las imágenes directamente de AI-Hub (con registro y aprobación).
- La licencia CC BY-SA 4.0 permite uso comercial con atribución y obligación de compartir-al-igual, pero impone condiciones que deben revisarse antes de integrar el modelo en productos propietarios.
- No se documenta la arquitectura ni los parámetros de los modelos, lo que dificulta estimar requisitos de cómputo y reproducir el entrenamiento sin inspeccionar el código del repositorio.
- Se recomienda validar los modelos en datos representativos del entorno objetivo antes de extraer conclusiones, especialmente con imágenes de campo o invernadero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sangjin99/Plant_Phenomics_Analysis_Model
- Repositorio relacionado (self-training): https://huggingface.co/sangjin99/Self-Training-for-Plant-Disease-Analysis
- Dataset en Zenodo: https://doi.org/10.5281/zenodo.23941775
- PlantVillage (Mohanty et al., 2016): https://doi.org/10.3389/fpls.2016.01419
- Potato Leaf (Healthy and Late Blight), Mendeley Data: https://doi.org/10.17632/v4w72bsts5.1
- AI-Hub, imágenes de diagnóstico de enfermedades en cultivos de instalaciones: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=153
- AI-Hub, imágenes de diagnóstico de enfermedades en cultivos de campo abierto: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=147
