# Zhenyu-Liu/SurgTide

## Resumen

SurgTide es un modelo fundacional de vídeo quirúrgico desarrollado por Zhenyu Liu, orientado a tareas de clasificación de vídeo e imagen segmentada en el dominio de cirugía. Según la model card, el modelo se basa en la familia V-JEPA 2.1 de Meta AI, lo que lo sitúa en la línea de los modelos de predicción en el espacio latente (JEPA) para representaciones de vídeo auto-supervisadas.

El modelo se presenta como un foundation model capaz de aprender dinámicas latentes a lo largo de múltiples escalas temporales (de ahí el nombre "SurgTide"), lo que resulta relevante para el análisis de procedimientos quirúrgicos donde coexisten eventos rápidos (movimientos de instrumentos) y procesos lentos (fases de la operación). Se distribuye con licencia Apache 2.0 y pesos en PyTorch.

La información pública disponible es muy limitada: la model card indica que el informe técnico se publicará próximamente y no detalla parámetros, contexto, datasets de entrenamiento ni resultados numéricos de benchmarks. El repositorio ocupa 2,9 GB, lo que sugiere un modelo de tamaño considerable, pero no permite inferir la arquitectura exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en V-JEPA 2.1 (predicción en espacio latente para vídeo); detalles específicos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (etiqueta `language: en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repositorio de 2,9 GB); no se indica GGUF ni safetensors explícitamente |

## Arquitectura y entrenamiento

La model card indica que SurgTide se construye sobre los modelos y el código de V-JEPA 2.1 de Meta AI (repositorio `facebookresearch/vjepa2`). V-JEPA es una familia de modelos que entrenan representaciones de vídeo mediante predicción en el espacio latente, es decir, prediciendo características latentes de fotogramas futuros en lugar de píxeles. El nombre y la descripción de SurgTide ("Learning Latent Dynamics Across Multiple Time Spans") sugieren una adaptación de este paradigma al dominio quirúrgico con objetivos que abarcan varias escalas temporales.

No se dispone de información sobre el número de tokens o clips de entrenamiento, la composición del dataset quirúrgico, el uso de RLHF/DPO (poco habitual en modelos de representación visual) ni innovaciones técnicas concretas más allá de la herencia de V-JEPA 2.1. Tampoco se especifica si el modelo se entrena de forma totalmente auto-supervisada o con supervisión adicional en las tareas downstream.

## Capacidades

- Clasificación de vídeo quirúrgico (por ejemplo, fases de una intervención), mediante fine-tuning de encoder y cabeza de tarea.
- Segmentación de imagen en el dominio quirúrgico, también mediante fine-tuning.
- Aprendizaje auto-supervisado de representaciones de vídeo (etiqueta `self-supervised-learning`).
- Extracción de características espacio-temporales a múltiples escalas temporales, según la descripción del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card solo declara inglés.
- Capacidades especiales (modo de razonamiento, visión, audio): visión (vídeo quirúrgico); no se mencionan otras.

## Casos de uso

- Reconocimiento de fases quirúrgicas: fine-tuning del encoder con una cabeza de clasificación para identificar en qué fase de una operación se encuentra el vídeo en cada momento, útil para sistemas de asistencia en quirófano y auditoría de procedimientos.
- Segmentación de instrumentos y tejidos: usar el modelo como backbone para segmentar instrumentos quirúrgicos o regiones anatómicas en fotogramas de vídeo, con aplicaciones en navegación asistida y realidad aumentada quirúrgica.
- Análisis retrospectivo de vídeo quirúrgico: extraer representaciones de vídeos archivados para agrupar procedimientos, detectar anomalías o medir tiempos por fase en estudios clínicos.
- Control de calidad y formación de cirujanos: comparar la dinámica de una intervención con representaciones de referencia para señalar desviaciones del protocolo estándar.
- Indexación y búsqueda de vídeo quirúrgico: generar embeddings de clips para recuperar intervenciones similares en un archivo hospitalario, facilitando la revisión de casos.
- Investigación en modelos fundacionales médicos: servir como punto de partida para experimentos de representación auto-supervisada en vídeo quirúrgico, aprovechando la licencia Apache 2.0 para uso académico y comercial.
- Detección de eventos en tiempo casi real: con fine-tuning adecuado, clasificar clips cortos para alertar sobre eventos relevantes durante la cirugía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una figura de resultados "across six downstream task families" (`assets/SurgTide-result.png`), pero no incluye cifras numéricas en el texto proporcionado, y el informe técnico está pendiente de publicación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de 2,9 GB sugiere pesos del orden de varios cientos de millones a pocos miles de millones de parámetros, pero no se confirma.
- GPU recomendadas: no disponible. Para modelos basados en V-JEPA de tamaño medio-alto suelen emplearse A100 o H100 en fine-tuning; no hay datos específicos para SurgTide.
- ¿Cabe en GPU de consumo? No disponible. No se especifican requisitos mínimos.
- Opciones de despliegue: el repositorio proporciona scripts de PyTorch (`examples/finetune.py`) para fine-tuning y evaluación; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables habituales a modelos de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados numéricos de SurgTide ni de una comparativa publicada en la información proporcionada. Como referencia cualitativa de la línea de modelos en la que se apoya:

| Modelo | Base | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| SurgTide | V-JEPA 2.1 | Vídeo quirúrgico (clasificación y segmentación) | Apache 2.0 | Hugging Face (`Zhenyu-Liu/SurgTide`) |
| V-JEPA 2 / 2.1 (Meta AI) | JEPA para vídeo | Representaciones generales de vídeo | No disponible en la información proporcionada | Código en `facebookresearch/vjepa2` |
| Otros modelos quirúrgicos | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Información técnica muy escasa: no hay datos públicos de parámetros, contexto, datos de entrenamiento ni resultados numéricos; el informe técnico aún no se ha publicado.
- Sesgos conocidos: no disponibles; al entrenarse presumiblemente con vídeo quirúrgico, puede heredar sesgos de los centros, tipos de cirugía y poblaciones representadas en esos datos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero en clasificación y segmentación puede producir predicciones erróneas en dominios quirúrgicos no vistos; no debe usarse como única fuente en decisiones clínicas.
- Limitaciones de contexto o idioma: la model card declara solo inglés; no se especifica ventana temporal máxima de vídeo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia de los modelos y datos de V-JEPA 2.1 en los que se basa.
- Caveat para producción: al ser un modelo recién publicado (creado el 27 de diciembre de 2026), con 0 descargas y 0 likes, carece de validación comunitaria; cualquier uso en entorno clínico requeriría validación propia y cumplimiento regulatorio (por ejemplo, normativa de dispositivos médicos).

## Enlaces

- Hugging Face: https://huggingface.co/Zhenyu-Liu/SurgTide
- Repositorio de V-JEPA 2 (Meta AI): https://github.com/facebookresearch/vjepa2
- Informe técnico de SurgTide: pendiente de publicación según la model card (no disponible)
