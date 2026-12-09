# OneScience-Group/ClimODE

## Resumen

ClimODE es un modelo de predicción meteorológica y climática presentado en 2024 por investigadores de la Universidad de Aalto y colaboradores, y adaptado al ecosistema OneScience por el grupo OneScience-Group. A diferencia de los grandes modelos de lenguaje, ClimODE es un modelo científico de dominio específico que representa la evolución atmosférica como un sistema dinámico de tiempo continuo mediante ecuaciones diferenciales ordinarias neuronales (neural ODE) con un sesgo inductivo físico basado en transporte.

El modelo está diseñado para predicción global, mensual y regional, y se entrena sobre datos ERA5 del Centro Europeo de Predicciones Meteorológicas a Medio Plazo (ECMWF). Trabaja con cinco variables atmosféricas (geopotencial `z`, temperatura `t`, temperatura a 2 m `t2m` y componentes del viento a 10 m `u10` y `v10`), rejillando los campos originales de 721x1440 a una malla de 32x64.

Es relevante ahora porque ofrece una alternativa interpretable y físicamente informada a los modelos puramente data-driven de predicción meteorológica, y porque su publicación en el ecosistema OneScience facilita la reproducción y el entrenamiento distribuido en clústeres con GPU y DCU. La licencia Apache 2.0 permite uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neural ODE con sesgo inductivo físico basado en transporte (physics-informed) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de series temporales atmosféricas, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y código) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (`.pth`); pesos oficiales aún no publicados en el momento de la consulta |

## Arquitectura y entrenamiento

ClimODE modela la evolución atmosférica como un sistema dinámico de tiempo continuo. En lugar de predecir el siguiente estado mediante una red discreta, integra una neural ODE en la que la función de derivada incorpora un sesgo inductivo físico basado en transporte. Esto permite un avance temporal continuo y coherente con las leyes de conservación aproximadas de la atmósfera, y facilita la generalización a horizontes temporales no vistos durante el entrenamiento.

El entrenamiento se realiza sobre datos ERA5 siguiendo el protocolo de cinco variables del proyecto. La adaptación de OneScience incluye scripts de entrenamiento en GPU única (`scripts/train.py`) y multi-GPU con PyTorch DistributedDataParallel vía `torchrun --nproc_per_node=8`. También ofrece fine-tuning desde un checkpoint existente (`--mode finetune`) y la posibilidad de usar un checkpoint preentrenado oficial (`--use-pretrained`). El repositorio incluye un generador de datos sintéticos (`scripts/fake_data.py`) para validar el pipeline completo sin ERA5 real, aunque esos datos no reproducen las métricas del paper. No se dispone de información sobre el número exacto de tokens o muestras de entrenamiento en la documentación proporcionada.

## Capacidades

- Predicción meteorológica global a escala mensual y regional sobre datos ERA5.
- Modelado de cinco variables atmosféricas: geopotencial, temperatura, temperatura a 2 m y viento zonal y meridional a 10 m.
- Rejillado de campos de alta resolución (721x1440) a la malla del modelo (32x64).
- Estimación de incertidumbre en las predicciones (la inferencia escribe predicciones, estimaciones de incertidumbre y objetivos).
- Evaluación integrada con métricas RMSE ponderado por latitud, ACC y CRPS.
- Entrenamiento y fine-tuning en GPU única y multi-GPU (DistributedDataParallel).
- Soporte de ejecución en entornos DCU con DTK 25.04.2 o superior.
- Generación de datos sintéticos para validación del pipeline.
- Visualización de resultados por variable en `result/output/figures/`.
- No soporta tool calling, agentes, visión ni generación de texto: es un modelo científico de predicción numérica.

## Casos de uso

- Predicción meteorológica global: entrenar o evaluar ClimODE sobre ERA5 con el protocolo de cinco variables para generar pronósticos a escala mensual, aprovechando la formulación en tiempo continuo de la neural ODE.
- Validación rápida en local: usar los datos sintéticos ERA5 en HDF5 generados con `scripts/fake_data.py` para comprobar carga de datos, entrenamiento, inferencia, evaluación y visualización antes de lanzar un entrenamiento real.
- Investigación en modelos físicamente informados: comparar el sesgo inductivo de transporte frente a arquitecturas puramente data-driven en tareas de predicción climática.
- Entrenamiento distribuido en clúster: lanzar `torchrun --nproc_per_node=8 scripts/train.py` para escalar el entrenamiento con DistributedDataParallel en nodos con GPU o DCU.
- Fine-tuning sobre dominios regionales: partir de un checkpoint existente con `--mode finetune --checkpoint <ruta>` para adaptar el modelo a una región o periodo concreto.
- Evaluación de incertidumbre: emplear las estimaciones de incertidumbre y el CRPS generados en `result/output/` para cuantificar la fiabilidad de los pronósticos en estudios de riesgo climático.
- Ejecución en entornos OneCode/ModelScope: descargar el paquete autónomo, instalar dependencias y ejecutar los scripts directamente en el entorno en línea de OneCode para prototipado rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica que los pesos están pendientes de subida y que los datos sintéticos no reproducen las métricas del paper, por lo que no se presentan cifras de RMSE, ACC o CRPS verificables.

## Requisitos de hardware

- Se requiere una GPU o DCU reconocida por PyTorch para entrenamiento e inferencia; la CPU solo sirve para generar datos sintéticos e inspeccionar la configuración.
- VRAM estimada: no disponible (depende del tamaño del modelo y del lote, no especificado en la documentación).
- GPU recomendadas: no especificadas por el autor; el entrenamiento multi-GPU usa NCCL con `torchrun --nproc_per_node=8`.
- Compatibilidad con GPU de consumo: no confirmada; la documentación no detalla requisitos mínimos de VRAM.
- Despliegue: scripts PyTorch propios (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Entornos DCU: requieren DTK 25.04.2 o superior, o la versión recomendada por OneScience para el clúster.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Variables / resolución | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| ClimODE (OneScience) | Neural ODE con sesgo físico de transporte | 5 variables ERA5, malla 32x64 | Apache 2.0 | Pendiente de subida |
| FourCastNet | Transformer con atención espectral | Múltiples variables ERA5, alta resolución | No disponible en la información | Pesos públicos en repositorios del autor original |
| GraphCast | Graph Neural Network | Múltiples variables ERA5, 0.25° | No disponible en la información | Pesos públicos en repositorios de DeepMind |
| Pangu-Weather | Transformer 3D | Múltiples variables ERA5, 0.25° | No disponible en la información | Pesos públicos en repositorios de Huawei |

La comparación detallada de parámetros, contexto y rendimiento no está disponible en la información proporcionada. Los modelos citados se incluyen como referencia de categoría (predicción meteorológica global con aprendizaje profundo), no como comparación numérica verificada.

## Limitaciones y advertencias

- El repositorio es una adaptación de OneScience del paper de ClimODE y no la versión oficial de Aalto-QuML; pueden existir diferencias de implementación respecto al original.
- Los pesos entrenados aún no están disponibles en el momento de la consulta, lo que impide reproducir resultados sin entrenar desde cero.
- Los datos sintéticos no representan ERA5 y no reproducen las métricas del paper; solo sirven para validar el pipeline.
- El modelo está limitado a cinco variables atmosféricas y a una malla de 32x64, lo que restringe la resolución espacial frente a otros modelos de predicción.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- La documentación está mayoritariamente en inglés y chino; no hay soporte oficial en castellano.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones físicamente inconsistentes fuera del dominio de entrenamiento (ERA5).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar el paper original y revisar los términos de los datos ERA5, que pueden tener restricciones propias de uso.
- No se especifican sesgos conocidos ni limitaciones de contexto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/ClimODE
- Dataset ERA5 de OneScience: https://huggingface.co/datasets/OneScience-Group/ERA5
- Paper ClimODE (arXiv): https://arxiv.org/abs/2404.10024
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
