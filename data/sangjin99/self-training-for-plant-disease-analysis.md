# sangjin99/Self-Training-for-Plant-Disease-Analysis

## Resumen

`Self-Training-for-Plant-Disease-Analysis` es un repositorio de investigación publicado por sangjin99 (autores: Kim, Yong-Min; Jung, Minah; Go, Sangjin) que agrupa modelos de visión por computador para fenotipado vegetal y análisis de enfermedades en hojas. El pipeline cubre tres tareas: segmentación a nivel de píxel de la hoja, clasificación de especie y enfermedad en un esquema de 13 clases, y segmentación de lesiones dentro de la hoja.

El interés técnico está en que no se limita a entrenamiento supervisado: incorpora aumentación de datos, optimización de hiperparámetros con Optuna y un flujo de aprendizaje semi-supervisado con self-training sobre imágenes etiquetadas y no etiquetadas. El repositorio pesa 722,9 GB, lo que indica que incluye pesos, checkpoints y artefactos de evaluación además de código.

No se trata de un modelo de lenguaje: es un conjunto de modelos de segmentación y clasificación de imágenes (pipeline `image-segmentation`), con foco en reproducibilidad y comparación de arquitecturas. La licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir-al-igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de segmentación y clasificación de imágenes; arquitectura concreta no especificada en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, ko (etiquetas de idioma del repositorio; el modelo procesa imágenes, no texto) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | No disponible (el repositorio contiene implementaciones y artefactos de entrenamiento; formato concreto no especificado) |
| Tareas | Segmentación de hoja, segmentación de lesión, clasificación de especie y enfermedad (13 clases) |
| Datasets de entrenamiento | mohanty/PlantVillage, Potato Leaf (Healthy and Late Blight, Mendeley), AI-Hub (facility crop y open-field crop disease) |
| Pipeline | image-segmentation |
| Tamano del repositorio | 722,9 GB |

## Arquitectura y entrenamiento

La model card describe un pipeline de tres tareas independientes pero relacionadas: segmentación de hoja (identificación y segmentación a nivel de píxel de la región foliar), clasificación de especie y enfermedad mediante un marco de 13 clases, y segmentación de lesiones (identificación a nivel de píxel de las zonas afectadas por enfermedad dentro de la hoja). No se especifica en la información disponible qué arquitecturas concretas (U-Net, DeepLab, SegFormer, ViT, etc.) se emplean en cada tarea.

El entrenamiento combina varias estrategias: aprendizaje supervisado como línea base, aumentación de datos, optimización de hiperparámetros con Optuna y aprendizaje semi-supervisado mediante self-training con imágenes etiquetadas y no etiquetadas. El repositorio incluye código para entrenamiento, evaluación, benchmarking con datasets externos de segmentación vegetal, comparación entre modelos base y optimizados, y scripts de visualización. No se indican en la información disponible el número de épocas, el tamaño del conjunto de datos ni detalles de la función de pérdida.

## Capacidades

- Segmentación a nivel de píxel de hojas en imágenes de plantas.
- Segmentación a nivel de píxel de lesiones y síntomas de enfermedad dentro de la hoja.
- Clasificación de especie vegetal y enfermedad en un esquema de 13 clases.
- Aprendizaje semi-supervisado con self-training sobre imágenes etiquetadas y no etiquetadas.
- Evaluación y benchmarking con datasets externos de segmentación vegetal.
- Flujos reproducibles de entrenamiento, evaluación y comparación de arquitecturas.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de visión especializado.

## Casos de uso

- Fenotipado vegetal en investigación agronómica: el modelo segmenta la hoja a nivel de píxel, lo que permite medir área foliar, perímetro y forma para estudios de crecimiento y respuesta a tratamientos.
- Cuantificación de severidad de enfermedad: la segmentación de lesiones permite calcular la proporción de área foliar afectada, métrica habitual en ensayos de resistencia a patógenos.
- Clasificación automática de especie y enfermedad en 13 clases: útil para triaje inicial en laboratorio o invernadero con imágenes controladas.
- Generación de datasets etiquetados a bajo coste: el flujo de self-training permite aprovechar imágenes no etiquetadas para ampliar el conjunto de entrenamiento con pseudoetiquetas.
- Benchmarking de arquitecturas de segmentación: el repositorio incluye evaluación comparativa con datasets externos, útil para investigadores que quieran reproducir o comparar métodos.
- Docencia y formación en visión por computador aplicada: el código de entrenamiento, aumentación, optimización con Optuna y evaluación sirve como referencia reproducible para cursos y talleres.
- Validación de pipelines de inspección en agricultura de precisión: como etapa de investigación previa a un despliegue en campo, permite medir la caída de rendimiento entre imágenes controladas y condiciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica arquitectura ni tamaño de los modelos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la información disponible (no hay referencias a vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de visión de este tipo).
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 722,9 GB, por lo que el almacenamiento necesario para clonarlo o descargarlo es elevado independientemente de la VRAM de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni resultados de benchmarks que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La mayor parte de las imágenes provienen de PlantVillage, capturadas en condiciones controladas (hojas individuales sobre fondos uniformes); el rendimiento puede caer en imágenes de campo con fondos complejos, iluminación variable u oclusión.
- Las clases Squash Healthy y Squash Powdery Mildew provienen de una fuente distinta (AI-Hub), lo que puede introducir diferencias específicas de fuente en las características de las imágenes.
- La clasificación está limitada a las 13 clases de especie y enfermedad presentes en los datos de entrenamiento; no se soportan especies o enfermedades fuera de ese conjunto.
- Los modelos son herramientas de investigación y no sustituyen el diagnóstico de fitopatólogos o expertos agronómicos.
- Por la política de redistribución de AI-Hub, las imágenes originales de Squash Healthy y Squash Powdery Mildew no se redistribuyen; solo se proporcionan las anotaciones, y el usuario debe obtenerlas directamente de AI-Hub (con registro y aprobación previos).
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y que las obras derivadas se distribuyan bajo la misma licencia.
- Se recomienda validar los modelos con datos representativos del entorno objetivo antes de extraer conclusiones, especialmente en imágenes de campo o invernadero.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de falsos positivos y negativos en segmentación y clasificación fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sangjin99/Self-Training-for-Plant-Disease-Analysis
- Dataset (Zenodo): https://doi.org/10.5281/zenodo.23941775
- PlantVillage (paper): https://doi.org/10.3389/fpls.2016.01419
- Potato Leaf (Healthy and Late Blight), Mendeley Data: https://doi.org/10.17632/v4w72bsts5.1
- AI-Hub, Facility crop disease diagnosis images: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=153
- AI-Hub, Open-field crop disease diagnosis images: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=147
