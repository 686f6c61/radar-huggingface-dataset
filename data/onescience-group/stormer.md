# OneScience-Group/Stormer

## Resumen

Stormer es un modelo de prediccion meteorologica de medio plazo basado en una arquitectura Vision Transformer (ViT) estándar, desarrollado conjuntamente por investigadores del Argonne National Laboratory y la University of California, Los Angeles (UCLA). Su articulo fundacional, "Scaling Transformer Neural Networks for Skillful and Reliable Medium-Range Weather Forecasting", se publico en NeurIPS 2024. El modelo aborda el problema de la prediccion meteorologica determinista a escala global a partir de datos de reanalisis ERA5, ofreciendo una alternativa basada en aprendizaje profundo a los modelos numericos tradicionales de prediccion del tiempo (NWP).

El repositorio de Hugging Face `OneScience-Group/Stormer` es una reproduccion del paper original integrada en el ecosistema OneScience, orientada a entrenamiento, validacion e inferencia sobre datos ERA5 en formato HDF5. No se trata de un modelo de lenguaje: es un modelo cientifico de dominio especifico (Earth Science) que opera sobre campos atmosfericos gridados, no sobre tokens de texto.

La relevancia actual radica en la creciente adopcion de modelos de IA para prediccion meteorologica (junto a propuestas como GraphCast, Pangu-Weather o FourCastNet) y en la disponibilidad de un pipeline reproducible con soporte para GPU y aceleradores DCU. No obstante, en el momento de redactar esta ficha los pesos preentrenados aun no estan publicados en el repositorio; el autor indica que se estan preparando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) estandar |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre rejillas espaciales, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles; documentacion y model card) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint PyTorch, `model_bak.pth`); pesos preentrenados pendientes de publicacion |

## Arquitectura y entrenamiento

Stormer emplea una arquitectura Vision Transformer estandar adaptada a la prediccion meteorologica: los campos atmosfericos de ERA5 se tratan como imagenes multibanda sobre una rejilla latitud-longitud, y el transformer aprende la evolucion temporal de esos campos. El articulo original (arXiv 2312.03876) describe el escalado de redes transformer para prediccion meteorologica de medio plazo, con enfasis en la habilidad predictiva y la fiabilidad a horizontes de varios dias. El repositorio no detalla el numero de capas, dimensiones ocultas ni numero de parametros.

El entrenamiento se realiza sobre datos de reanalisis ERA5 en formato HDF5, proporcionados por la comunidad OneScience (repositorio `OneScience-Group/ERA5`). El repositorio incluye un slice de datos autocontenido por limitaciones de tamano, y el pipeline permite entrenamiento en una GPU (`scripts/train.py`) o multi-GPU/multi-proceso con `torchrun`. No se especifican en la informacion disponible el numero de tokens equivalentes, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF/DPO (no aplicables en este dominio). Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion meteorologica determinista de medio plazo a escala global sobre campos ERA5.
- Entrenamiento y ajuste del modelo con datos ERA5 en formato HDF5.
- Validacion rapida local con datos sinteticos (carga de datos, entrenamiento, inferencia y visualizacion).
- Ejecucion de scripts de inferencia (`scripts/inference.py`) con salida en `result/output/`.
- Evaluacion y visualizacion de resultados (`scripts/result.py`).
- Entrenamiento multi-GPU mediante `torchrun --nproc_per_node=8`.
- Soporte de aceleradores GPU y DCU (requiere DTK 25.04.2 o superior en el caso de DCU).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Prediccion meteorologica de medio plazo: entrenar Stormer sobre ERA5 para generar pronosticos deterministas a horizontes de varios dias, sustituyendo o complementando pipelines de NWP clasico en entornos de investigacion.
- Reproduccion de resultados cientificos: el repositorio permite reproducir el paper de NeurIPS 2024 con el slice de datos incluido, util para validar metodologias de escalado de transformers en ciencias de la Tierra.
- Validacion rapida del pipeline: usar datos sinteticos para comprobar la carga de datos, el entrenamiento, la inferencia y la visualizacion antes de lanzar experimentos costosos.
- Entrenamiento distribuido en clusters: lanzar entrenamiento multi-GPU con `torchrun` sobre 8 procesos para acelerar la convergencia en clusters con GPU o DCU.
- Investigacion en AI4S (AI for Science): servir como base para experimentos de Vision Transformers aplicados a campos fisicos gridados, con posibilidad de adaptar la rejilla y las variables.
- Evaluacion comparativa de modelos meteorologicos: usar los scripts de evaluacion y visualizacion para contrastar pronosticos de Stormer con otros modelos o con reanalisis de referencia.
- Formacion y docencia: entorno reproducible con dependencias empaquetadas (`onescience[earth-gpu]` o `onescience[earth-dcu]`) para cursos de aprendizaje profundo aplicado a ciencias del clima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de metricas (RMSE, ACC, etc.) ni comparaciones cuantitativas con otros modelos; el articulo original (arXiv 2312.03876) es la referencia para los resultados reportados por los autores.

## Requisitos de hardware

- GPU o DCU recomendados; la CPU solo es viable para comprobaciones de importacion y conectividad con configuracion minima.
- DCU: requiere DTK 25.04.2 o superior (o la version recomendada por OneScience compatible con el cluster).
- VRAM estimada para inferencia: no disponible (el repositorio no publica el tamano del modelo ni sus requisitos de memoria).
- GPU recomendadas: no disponible de forma especifica; el pipeline soporta entrenamiento multi-GPU con `torchrun --nproc_per_node=8`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) y entorno OneCode en linea; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stormer (este repositorio) | no disponible | no aplica | no disponible | MIT | Pesos preentrenados pendientes de publicacion |
| GraphCast (DeepMind) | no disponible en la informacion proporcionada | no aplica | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Pangu-Weather | no disponible en la informacion proporcionada | no aplica | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| FourCastNet | no disponible en la informacion proporcionada | no aplica | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

No se dispone de datos comparativos verificados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Pesos preentrenados no publicados: el repositorio indica que los pesos entrenados en ERA5 se estan preparando y se subiran proximamente; sin ellos, la inferencia depende de entrenar desde cero o de checkpoints propios.
- Reproduccion, no modelo oficial: el repositorio se declara explicitamente como una reproduccion del paper original de Argonne/UCLA; los resultados pueden diferir de los reportados por los autores.
- Datos limitados: por restricciones de tamano, el repositorio contiene solo un slice autocontenido de ERA5, insuficiente para reproducir el entrenamiento a escala completa del paper.
- Dominio restringido: no es un modelo de lenguaje; no admite texto, tool calling ni agentes. Su uso fuera de la prediccion meteorologica sobre rejillas ERA5 no esta soportado.
- Idioma: la documentacion y los recursos estan en ingles; no hay soporte multilingue.
- Riesgo de alucinacion: en el sentido de generar pronosticos fisicamente inconsistentes fuera del dominio de entrenamiento o con datos de entrada mal normalizados; no se documentan garantias de calibracion.
- Sesgos: no documentados en la informacion disponible; los modelos entrenados con ERA5 heredan las limitaciones y sesgos de la reanalisis (resolucion, cobertura espacial, periodo temporal).
- Licencia MIT: permite uso comercial y modificacion, pero el usuario debe verificar las condiciones de los datos ERA5 subyacentes y del paper original.
- Entorno: requiere dependencias especificas (`onescience[earth-gpu]` o `onescience[earth-dcu]`) desde un mirror propio; en DCU es obligatorio instalar DTK previamente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/OneScience-Group/Stormer
- Dataset ERA5 de OneScience: https://huggingface.co/datasets/OneScience-Group/ERA5
- Paper (arXiv): https://arxiv.org/abs/2312.03876
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode (demo en linea): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
