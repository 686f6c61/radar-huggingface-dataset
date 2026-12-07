# OneScience-Group/FourCastNet

## Resumen

FourCastNet (Fourier Forecasting Neural Network) es un modelo de predicción meteorológica global de alta resolución basado en AFNO (Adaptive Fourier Neural Operator), una arquitectura que combina operadores neuronales en el dominio de la frecuencia con bloques transformer. Fue desarrollado originalmente por NVIDIA junto con varias instituciones académicas y descrito en el artículo de Pathak et al. (2022). El repositorio `OneScience-Group/FourCastNet` es una reproducción independiente de esa arquitectura, publicada por la comunidad OneScience dentro de su ecosistema de herramientas para ciencia (AI4S).

El modelo resuelve el problema de la predicción meteorológica a corto y medio plazo a partir de datos de reanálisis ERA5, sustituyendo parte del coste de los modelos numéricos tradicionales (NWP) por inferencia sobre redes neuronales entrenadas con series históricas. Está pensado para investigación: permite entrenar modelos estilo FourCastNet con datos ERA5 en formato HDF5 y ejecutar inferencia sobre pesos preentrenados.

Es relevante ahora porque el paquete incluye scripts completos de entrenamiento (mono y multi-GPU con `torchrun`), inferencia, evaluación (RMSE, ACC) y visualización, además de soporte para GPU y aceleradores DCU. La model card advierte de que los pesos entrenados en ERA5 se subirán "pronto" y que, por limitaciones de tamaño, el repositorio de datos contiene solo una porción del conjunto completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AFNO (Adaptive Fourier Neural Operator) sobre bloques tipo transformer con mezcla en dominio de Fourier |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de rejilla espacio-temporal, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`) |
| Idiomas soportados | en, zh (documentación y model card; el modelo no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model_bak.pth`); datos de entrenamiento en HDF5 (ERA5) |

## Arquitectura y entrenamiento

FourCastNet se basa en el Adaptive Fourier Neural Operator (AFNO), que aplica transformadas de Fourier para realizar la mezcla de tokens en el dominio de la frecuencia, lo que reduce la complejidad computacional frente a la atención estándar y permite operar sobre rejillas globales de alta resolución. El modelo predice el estado atmosférico futuro a partir de campos de variables meteorológicas en una rejilla global, y está diseñado para horizontes de predicción de corto a medio plazo.

El entrenamiento se realiza sobre datos de reanálisis ERA5 en formato HDF5, con un pipeline que incluye carga de datos, entrenamiento (mono-GPU o multi-GPU con `torchrun`), inferencia y evaluación con métricas RMSE y ACC. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino como RLHF o DPO (no aplicables en este dominio). Tampoco detalla innovaciones adicionales como decodificación especulativa; la innovación central es el propio operador AFNO. El repositorio es una reproducción independiente, no los pesos oficiales de NVIDIA.

## Capacidades

- Predicción meteorológica global a corto y medio plazo sobre rejilla de alta resolución a partir de campos ERA5.
- Entrenamiento reproducible con datos ERA5 en HDF5, con scripts de entrenamiento mono-GPU y multi-GPU (`torchrun`).
- Inferencia sobre pesos preentrenados (carpeta `weights/`, con subida pendiente según la model card).
- Evaluación integrada con métricas RMSE y ACC, y generación de gráficas comparativas por fecha y variable.
- Validación rápida con datos sintéticos para comprobar carga de datos, entrenamiento, inferencia y scripts de resultados.
- Soporte de ejecución en GPU y en aceleradores DCU (requiere DTK 25.04.2 o superior).
- Integración con el ecosistema OneScience y ejecución en ModelScope / OneCode.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo científico de predicción numérica, no un LLM.

## Casos de uso

- Investigación en predicción meteorológica global: entrenar un modelo estilo FourCastNet con datos ERA5 anuales en HDF5 para estudiar horizontes de predicción de corto y medio plazo y comparar con líneas base numéricas.
- Reproducción de resultados académicos: usar los scripts de entrenamiento e inferencia para replicar experimentos del artículo original de Pathak et al. (2022) y analizar la sensibilidad a hiperparámetros.
- Validación rápida de pipelines: emplear datos sintéticos para verificar la carga de datos, los puntos de entrada de entrenamiento, la inferencia y los scripts de resultados antes de lanzar entrenamientos costosos.
- Entrenamiento distribuido en clúster: lanzar entrenamiento multi-GPU con `torchrun --nproc_per_node=8` para escalar sobre ERA5 completo y reducir tiempos de iteración.
- Evaluación y visualización de pronósticos: ejecutar `scripts/result.py` para generar mapas de RMSE y ACC y gráficas comparativas por fecha y variable, útiles en informes de investigación.
- Despliegue en infraestructura DCU: ejecutar entrenamiento e inferencia en aceleradores DCU con DTK 25.04.2 o superior, aprovechando el paquete `onescience[earth-dcu]` para entornos HPC nacionales.
- Docencia y formación en AI4S: usar el paquete autocontenido y el entorno OneCode para que estudiantes ejecuten un flujo completo de entrenamiento e inferencia sin montar infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU o DCU recomendados; la CPU solo sirve para importación y verificación de conectividad a pequeña escala (entrenamiento e inferencia completos muy lentos).
- VRAM estimada para inferencia: no disponible (la model card no indica tamaño de pesos ni resolución de rejilla).
- GPU recomendadas: no disponible de forma explícita; el flujo multi-GPU usa `torchrun` con 8 procesos por nodo, lo que sugiere nodos con 8 GPU (A100/H100 u equivalentes) para entrenamiento a escala.
- DCU: requiere DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster).
- Entorno: Python 3.11, paquete `onescience[earth-gpu]` o `onescience[earth-dcu]` desde el mirror de OneScience.
- Opciones de despliegue: scripts propios (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FourCastNet (OneScience) | no disponible | no aplica | AFNO sobre ERA5 | Apache 2.0 | Pesos pendientes de subida |
| FourCastNet original (NVIDIA) | no disponible | no aplica | AFNO sobre ERA5 | no disponible en la informacion | Repositorio oficial NVIDIA |
| Otros modelos data-driven de tiempo (p. ej. GraphCast, Pangu-Weather) | no disponible en la informacion | no aplica | Grafos / transformer sobre ERA5 | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a enfoque y licencia.

## Limitaciones y advertencias

- Los pesos entrenados en ERA5 aún no están disponibles en el repositorio; la model card indica que se subirán "pronto", por lo que la inferencia out-of-the-box no es posible todavía.
- El repositorio de datos ERA5 contiene solo una porción del conjunto completo por límites de tamaño; el entrenamiento a escala requiere descargar el dataset completo.
- Es una reproducción independiente, no los pesos oficiales de NVIDIA; los resultados pueden diferir de los del artículo original.
- Modelo científico de predicción: no procesa lenguaje, no soporta tool calling ni agentes; los idiomas declarados (en, zh) se refieren a la documentación.
- Riesgo de error acumulado en horizontes largos inherente a los modelos data-driven; no se documentan métricas de rendimiento en la model card.
- Posibles sesgos derivados de ERA5 (cobertura, resolución, período histórico) que condicionan la generalización.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales sobre los datos ERA5 subyacentes; conviene verificar los términos de ERA5 antes de uso en producción.
- No se documentan requisitos de VRAM ni latencias, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/FourCastNet
- Dataset ERA5 (OneScience): https://huggingface.co/datasets/OneScience-Group/ERA5
- Artículo original: https://arxiv.org/abs/2202.11214
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
