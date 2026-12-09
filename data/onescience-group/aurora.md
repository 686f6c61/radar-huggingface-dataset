# OneScience-Group/AURORA

## Resumen

AURORA es un modelo fundacional del sistema terrestre desarrollado originalmente por Microsoft Research y reproducido en este repositorio por OneScience-Group. Está diseñado para tareas de predicción del sistema terrestre, principalmente predicción meteorológica global y predicción de contaminación atmosférica. El artículo original se publicó en ICML 2024 y el modelo cuenta con 1.300 millones de parámetros.

La arquitectura combina un codificador 3D Perceiver, un procesador 3D Swin Transformer y un decodificador 3D Perceiver, lo que permite operar sobre datos atmosféricos volumétricos en mallas tridimensionales. El modelo se entrena sobre datos de reanálisis ERA5 en formato HDF5, el estándar de facto en ciencias atmosféricas.

Este repositorio de OneScience no distribuye el modelo original de Microsoft, sino una reproducción con scripts de entrenamiento, ajuste fino, inferencia y visualización sobre el framework OneScience. Es relevante para investigadores que quieran reproducir o adaptar el pipeline de Aurora en infraestructura propia, incluyendo GPU y aceleradores DCU. Los pesos entrenados sobre ERA5 se anuncian como pendientes de subida en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D Perceiver (codificador) + 3D Swin Transformer (procesador) + 3D Perceiver (decodificador) |
| Parametros totales | 1.300 millones (1.3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de campos atmosféricos, no de secuencias de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (documentación y model card; el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (`.pt`); pesos entrenados anunciados como pendientes de publicación |

## Arquitectura y entrenamiento

Aurora emplea una arquitectura de tres etapas. Un codificador 3D Perceiver comprime los campos de entrada en un espacio latente de baja dimensionalidad, un procesador 3D Swin Transformer modela las interacciones espaciales y temporales en ese espacio latente, y un decodificador 3D Perceiver reconstruye los campos de salida en la malla original. Este diseño permite manejar entradas heterogéneas (distintas variables atmosféricas, resoluciones y presiones) de forma unificada, lo que es la base de su carácter de modelo fundacional.

El entrenamiento se realiza sobre datos de reanálisis ERA5 en formato HDF5, proporcionados por la comunidad OneScience (el repositorio de datos contiene un subconjunto del dataset completo por límites de tamaño). El repositorio incluye scripts para generar datos sintéticos que validan el pipeline de extremo a extremo, sin que esos datos representen calidad de predicción. El ajuste fino parte por defecto del checkpoint generado en el entrenamiento (`model_bak.pt`) y la inferencia lee el checkpoint de ajuste fino (`model_finetune.pt`). No se detallan en la información disponible el número de tokens ni la composición exacta del dataset, ni si se emplearon RLHF o DPO (técnicas propias de modelos de lenguaje, no aplicables directamente aquí).

## Capacidades

- Predicción meteorológica global a partir de datos ERA5.
- Predicción de contaminación atmosférica (calidad del aire).
- Entrenamiento y ajuste fino sobre datos de reanálisis ERA5 en HDF5.
- Inferencia sobre campos atmosféricos tridimensionales.
- Evaluación y visualización de resultados de predicción.
- Entrenamiento multi-GPU mediante `torchrun`.
- Ejecución en aceleradores GPU y DCU (con DTK 25.04.2 o superior).
- Validación local del pipeline con datos sintéticos.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (el modelo no procesa texto).

## Casos de uso

- Predicción meteorológica operativa: el modelo genera campos atmosféricos globales a partir de reanálisis ERA5, adecuado para experimentos de predicción a medio plazo en entornos de investigación.
- Predicción de calidad del aire: permite estimar concentraciones de contaminantes atmosféricos, útil para sistemas de alerta temprana en salud pública y planificación urbana.
- Reproducción de investigación: los scripts de entrenamiento y ajuste fino permiten replicar los experimentos del artículo de ICML 2024 sobre infraestructura propia.
- Ajuste fino a dominios regionales: partiendo del checkpoint entrenado, se puede especializar el modelo en una región o conjunto de variables concreto mediante `finetune.py`.
- Validación de pipelines de datos científicos: el script de datos sintéticos permite verificar carga de datos, entrenamiento, inferencia y visualización antes de lanzar experimentos costosos.
- Formación y docencia en AI4S: el flujo completo (descarga, entorno, entrenamiento, evaluación) sirve como ejemplo práctico de modelado científico con PyTorch en GPU y DCU.
- Integración en clústeres con aceleradores DCU: el soporte de DTK y del framework OneScience permite desplegar el modelo en infraestructura no NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Se recomienda GPU o DCU para entrenamiento e inferencia; la CPU solo es viable para importación y verificación de conectividad a pequeña escala.
- VRAM estimada: no disponible en la información proporcionada; con 1.300 millones de parámetros, la inferencia en precisión completa requiere del orden de decenas de GB, pero no se confirma en la documentación.
- GPU recomendadas: no especificadas; el repositorio menciona GPU genéricas y DCU con DTK 25.04.2 o superior.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: scripts propios de OneScience (`train.py`, `finetune.py`, `inference.py`, `result.py`), `torchrun` para multi-GPU y el entorno OneCode en línea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AURORA (OneScience) | 1.3B | No aplica | Predicción meteorológica y calidad del aire | MIT | Pesos pendientes de publicación |
| Aurora (Microsoft Research) | 1.3B | No aplica | Predicción meteorológica y calidad del aire | MIT (con requisitos de contacto para uso comercial) | Pesos disponibles en el sitio oficial de Microsoft |
| Modelos comparables de predicción meteorológica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Los pesos entrenados sobre ERA5 aún no están publicados en el repositorio; se anuncian como disponibles "en el futuro próximo", lo que limita la reproducibilidad inmediata.
- El repositorio de datos ERA5 contiene solo un subconjunto del dataset completo por límites de tamaño, lo que puede afectar a la fidelidad de los resultados.
- Los datos sintéticos solo validan el pipeline y no representan calidad de predicción.
- El modelo no es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento multi-paso, y sus etiquetas de idioma (en, zh) se refieren a la documentación.
- La licencia es MIT, pero la model card indica que para uso comercial o cita se contacte con AIWeatherClimate@microsoft.com y se consulten los requisitos oficiales de Microsoft.
- No se documentan sesgos, tasas de alucinación ni límites de contexto en el sentido habitual de los modelos de lenguaje; estos conceptos no aplican directamente.
- El rendimiento en producción depende de la calidad y cobertura de los datos ERA5 empleados y de la configuración de entrenamiento, no detallada en la información disponible.
- El soporte de DCU requiere DTK 25.04.2 o superior, lo que puede condicionar el despliegue en clústeres con versiones anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/AURORA
- Artículo original (arXiv): https://arxiv.org/abs/2405.13063
- Documentación oficial de Aurora (Microsoft): https://microsoft.github.io/aurora/intro.html
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode en línea: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Dataset ERA5 (OneScience): https://huggingface.co/datasets/OneScience-Group/ERA5
