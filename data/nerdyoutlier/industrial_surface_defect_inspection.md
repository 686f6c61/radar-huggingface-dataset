# nerdyoutlier/Industrial_Surface_Defect_Inspection

## Resumen

Industrial Surface Defect Inspection es un repositorio de Hugging Face publicado por el usuario nerdyoutlier que contiene un pipeline de visión por computador de extremo a extremo para la detección y localización automática de defectos superficiales en componentes industriales. El proyecto se apoya en el conjunto de datos MVTec AD, concretamente en la categoría `metal_nut`, un benchmark estándar de detección de anomalías no supervisada en inspección industrial.

El repositorio no distribuye pesos de un modelo de lenguaje ni de un modelo fundacional preentrenado: su contenido es código fuente (módulos de validación de datos, preprocesado, clasificación y localización), un cuaderno de exploración del dataset y una aplicación Gradio para demostración. El tamaño del repositorio es de aproximadamente 0,2 GB y la licencia declarada es MIT.

Su relevancia radica en que ilustra un flujo completo y reproducible de inspección visual industrial: descarga y validación del dataset, análisis de tipos de defecto y máscaras de verdad terreno, entrenamiento e inferencia de clasificación y localización. No obstante, al tratarse de un proyecto incipiente sin descargas ni likes, la información técnica disponible en la model card es limitada y no incluye detalles sobre la arquitectura concreta del detector ni métricas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de detección de anomalías; no se especifica el modelo concreto) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de visión, no lingüística) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene código y estructura de proyecto, no pesos publicados) |

## Arquitectura y entrenamiento

La model card describe un pipeline modular organizado en `src/` con cuatro componentes: `data_validation.py` (comprobación de integridad del dataset), `preprocessing.py` (preprocesado de imágenes), `classification.py` (clasificación de defectos) y `localization.py` (localización mediante máscaras). El flujo de trabajo propuesto incluye exploración del dataset en un cuaderno Jupyter, validación de datos, y entrenamiento e inferencia con los módulos citados.

No se especifica en la información disponible qué arquitectura de red se emplea para la clasificación ni para la localización (por ejemplo, autoencoders, modelos basados en embeddings de características preentrenados tipo PatchCore o PaDiM, o segmentadores). Tampoco se detallan el número de imágenes de entrenamiento, la composición exacta del dataset más allá de la categoría `metal_nut` de MVTec AD, ni si se aplican técnicas de aumento de datos, validación cruzada o ajuste de hiperparámetros. No hay información sobre el uso de RLHF, DPO ni innovaciones técnicas destacables.

## Capacidades

- Detección de anomalías superficiales en imágenes de componentes industriales (categoría `metal_nut` de MVTec AD).
- Clasificación de imágenes como correctas o defectuosas mediante el módulo `classification.py`.
- Localización de defectos mediante mapas o máscaras generadas por `localization.py`.
- Validación de integridad del dataset de entrada con `data_validation.py`.
- Preprocesado de imágenes configurable en `preprocessing.py`.
- Demostración interactiva mediante una aplicación Gradio (`app.py`).
- Exploración y análisis del dataset a través de un cuaderno Jupyter.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión generativa, audio o modo thinking: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Inspección de roscas y tuercas metálicas en línea de producción: el pipeline se entrenaría con imágenes correctas de la categoría `metal_nut` y clasificaría piezas nuevas como conformes o defectuosas, señalando la región del defecto mediante el módulo de localización.
- Control de calidad previo al ensamblaje: integración del módulo de clasificación en una estación de visión para descartar componentes con abolladuras, arañazos o deformaciones antes de que entren en la cadena de montaje.
- Prototipado rápido de sistemas de inspección: el repositorio sirve como plantilla reproducible (validación, preprocesado, clasificación y localización) para adaptar el flujo a otras categorías de MVTec AD o a datasets propios.
- Demostración interactiva para stakeholders: la aplicación Gradio permite cargar imágenes y visualizar el resultado de la inspección sin necesidad de escribir código, útil en presentaciones técnicas o validación con operarios.
- Investigación en detección de anomalías no supervisada: el cuaderno de exploración y la estructura modular facilitan experimentar con distintos enfoques de clasificación y localización sobre el mismo dataset de referencia.
- Formación y docencia: el proyecto ejemplifica un caso completo de visión industrial con separación clara de responsabilidades (datos, preprocesado, modelo, localización), adecuado para cursos de visión por computador aplicada.
- Auditoría de calidad de datos: el módulo `data_validation.py` puede reutilizarse para verificar la integridad de lotes de imágenes antes de reentrenar el sistema en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el modelo concreto ni su tamaño).
- GPU recomendadas: no disponible; al tratarse de un pipeline de visión sobre imágenes de tamaño moderado (MVTec AD), es probable que funcione en GPU de gama media, pero no se confirma en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; no se indica si cabe en tarjetas como RTX 3060, RTX 4090 u otras.
- Opciones de despliegue: aplicación Gradio (`app.py`) incluida en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de pipeline).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye detalles sobre la arquitectura ni métricas que permitan comparar este pipeline con alternativas como PatchCore, PaDiM, FastFlow o modelos de segmentación supervisada sobre MVTec AD.

## Limitaciones y advertencias

- El repositorio no publica pesos entrenados; solo contiene código y estructura de proyecto, por lo que no puede usarse directamente como modelo listo para inferencia.
- La model card no detalla la arquitectura del clasificador ni del localizador, lo que dificulta evaluar su idoneidad técnica y reproducir resultados.
- El pipeline está diseñado y validado únicamente sobre la categoría `metal_nut` de MVTec AD; su generalización a otras categorías o a imágenes industriales reales no está demostrada.
- No se han publicado métricas de rendimiento (precisión, recall, AUROC, IoU de localización), por lo que no es posible valorar su calidad frente a alternativas del estado del arte.
- Riesgo de sobreajuste al dataset de referencia: al no documentarse la estrategia de validación ni el número de imágenes, no puede descartarse un ajuste excesivo a las condiciones de MVTec AD.
- Sesgos conocidos: no disponibles; en visión industrial, el sesgo vendría determinado por la distribución de imágenes de entrenamiento (iluminación, ángulo de cámara, tipo de pieza), no documentada.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene revisar las licencias de las dependencias de `requirements.txt` y del propio dataset MVTec AD antes de un despliegue comercial.
- Proyecto sin descargas ni interacción de la comunidad (0 descargas, 0 likes), lo que sugiere ausencia de validación externa y escaso mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nerdyoutlier/Industrial_Surface_Defect_Inspection
- Dataset MVTec AD (referencia citada en la model card): no se incluye enlace explícito en la información proporcionada.
