# OneScience-Group/OneForecast

## Resumen

OneForecast es un framework universal para predicción meteorológica anidada global-regional basado en redes neuronales de grafos (GNN). Lo desarrolla el equipo del profesor Xiaomeng Huang, del Departamento de Ciencia del Sistema Terrestre de la Universidad de Tsinghua, en colaboración con varias instituciones, y su artículo ha sido aceptado en ICML 2025. No es un modelo de lenguaje: es un modelo científico de predicción numérica del tiempo (AI4S) entrenado con datos de reanálisis ERA5.

El objetivo central es resolver el compromiso que afrontan los modelos meteorológicos de IA existentes entre la predicción global de baja resolución y la predicción regional de alta resolución, así como el problema de sobresuavizado en la predicción de eventos extremos. La propuesta de OneForecast es una arquitectura de grafos que anida la malla regional de alta resolución dentro de la malla global de baja resolución, permitiendo un intercambio de información entre ambas escalas.

Este repositorio de Hugging Face (OneScience-Group/OneForecast) es una reproducción del artículo original dentro del ecosistema OneScience. Incluye el código de entrenamiento, ajuste fino, inferencia y visualización, así como un protocolo de datos basado en ERA5 en formato HDF5. Los pesos entrenados sobre ERA5 están anunciados en la model card, pero todavía no se han publicado en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) con esquema de anidamiento global-regional |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia de lenguaje; opera sobre campos meteorológicos de malla) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh (documentación y model card) |
| Licencia | MIT |
| Formato de pesos | checkpoints en `.tar` (`model_bak.tar`, `model_finetuned.tar`); datos de entrenamiento en HDF5 |
| Framework | PyTorch (DDP para entrenamiento multi-GPU/DCU) |
| Dataset de entrenamiento | ERA5 (reanálisis), repositorio `OneScience-Group/ERA5` |
| Hardware recomendado | GPU o DCU (los usuarios de DCU requieren DTK 25.04.2 o superior) |
| Descargas en Hugging Face | 26 |
| Fecha de creación | 2026-08-18 |

## Arquitectura y entrenamiento

OneForecast se basa en redes neuronales de grafos aplicadas a campos meteorológicos sobre mallas. La innovación principal descrita en la model card es un esquema de predicción anidada global-regional: una malla global de baja resolución se combina con una malla regional de alta resolución, de modo que el modelo puede producir simultáneamente predicciones a escala planetaria y a escala regional sin recurrir a dos modelos independientes. El artículo aborda explícitamente el problema de sobresuavizado que afecta a los modelos de IA en la predicción de eventos extremos.

El entrenamiento se realiza sobre datos de reanálisis ERA5 en formato HDF5. El repositorio proporciona scripts para entrenamiento de un solo paso (`scripts/train.py`), entrenamiento distribuido con `torchrun --nproc-per-node=4`, ajuste fino desde un checkpoint previo (`scripts/finetune.py`), inferencia sobre el año de test (`scripts/inference.py`) y visualización de resultados (`scripts/result.py`). El entrenamiento parte por defecto de inicialización aleatoria. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos no tienen sentido en el contexto de un modelo de predicción meteorológica y no se detallan.

## Capacidades

- Predicción meteorológica global de baja resolución y regional de alta resolución de forma anidada en un único modelo.
- Predicción de eventos extremos con mitigación del sobresuavizado característico de otros modelos de IA.
- Entrenamiento de un modelo de un solo paso sobre datos ERA5 en HDF5.
- Ajuste fino a partir de checkpoints preentrenados.
- Entrenamiento distribuido en múltiples GPU o DCU mediante PyTorch DDP y `torchrun`.
- Inferencia por lotes sobre años de test con escritura de predicciones en disco.
- Visualización de resultados de predicción.
- Validación rápida del protocolo de datos y del flujo de entrenamiento mediante datos sintéticos.
- Ejecución en entornos ModelScope y OneCode.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso en el sentido de los modelos de lenguaje; su ámbito es la predicción científica.

## Casos de uso

- Entrenamiento de modelos globales de predicción meteorológica: el repositorio permite entrenar el modelo de un solo paso con datos ERA5 en HDF5, lo que sirve como base para reproducir los resultados del artículo o adaptarlos a otros periodos.
- Predicción regional de alta resolución anidada en la global: el esquema de grafos anidados permite obtener simultáneamente campos globales y regionales, útil para servicios meteorológicos que necesitan detalle local sin renunciar a la coherencia planetaria.
- Predicción de eventos extremos: la arquitectura se concibe para evitar el sobresuavizado, por lo que encaja en flujos de alerta temprana de fenómenos como ciclones, olas de calor o precipitaciones intensas.
- Validación rápida de pipelines: los datos sintéticos generados con `scripts/fake_data.py` permiten verificar el protocolo de datos, la construcción del modelo, el entrenamiento, la inferencia y la visualización antes de lanzar un entrenamiento costoso.
- Entrenamiento distribuido en clústeres con GPU o DCU: el soporte de PyTorch DDP y `torchrun` permite escalar el entrenamiento en infraestructuras de cálculo científico, incluidos aceleradores DCU con DTK 25.04.2 o superior.
- Ajuste fino sobre dominios o periodos concretos: el script de ajuste fino parte de un checkpoint previo, lo que facilita adaptar el modelo a reanálisis específicos, resoluciones regionales o variables de interés.
- Reproducción de investigación en AI4S: al ser una reproducción del artículo con licencia MIT, sirve como base para experimentos académicos en ciencia del sistema terrestre y para comparar arquitecturas GNN frente a transformers en predicción meteorológica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo (arXiv:2502.00338) para la evaluación, pero no incluye tablas de métricas en el repositorio.

## Requisitos de hardware

- GPU o DCU recomendados; la CPU solo es apta para importación y verificación de conectividad a pequeña escala, con entrenamiento e inferencia muy lentos.
- Los usuarios de DCU deben instalar DTK 25.04.2 o superior, o la versión recomendada por OneScience para su clúster.
- Entorno Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12` en el caso de GPU.
- Instalación de dependencias mediante `pip install onescience[earth-gpu]` o `onescience[earth-dcu]` desde el mirror de OneScience.
- Entrenamiento multi-GPU mediante `torchrun --nproc-per-node=4 scripts/train.py`.
- No se especifican en la información disponible la VRAM concreta, las GPU recomendadas por modelo ni las cifras de latencia y throughput.

## Comparativa con modelos similares

| Modelo | Enfoque | Resolución global/regional | Licencia | Disponibilidad |
|---|---|---|---|---|
| OneForecast | GNN con anidamiento global-regional | Sí, ambas escalas en un modelo | MIT | Repositorio HF con código; pesos anunciados pero aún no publicados |
| Modelos meteorológicos de IA basados en transformer | Transformer sobre mallas o rejillas | Predicción global de baja resolución; la regional suele requerir modelos aparte | Varía según el modelo | no disponible en la información proporcionada |
| Modelos regionales de alta resolución | Arquitecturas específicas de área limitada | Solo regional | Varía según el modelo | no disponible en la información proporcionada |

No se dispone en la información proporcionada de datos de parámetros, contexto ni rendimiento de los modelos alternativos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Los pesos entrenados sobre ERA5 están anunciados en la model card, pero todavía no se han publicado; el repositorio incluye principalmente código y protocolo de datos.
- El repositorio es una reproducción del artículo original; pueden existir diferencias respecto a los resultados publicados por los autores.
- El dataset ERA5 incluido es solo una porción del conjunto completo por límites de tamaño de archivo; el entrenamiento a gran escala requiere descargar datos adicionales.
- Los datos sintéticos generados con `scripts/fake_data.py` solo validan el flujo del programa y no representan calidad científica de predicción.
- No se detallan sesgos, tasas de alucinación ni limitaciones idiomáticas en el sentido de los modelos de lenguaje; el ámbito del modelo es la predicción meteorológica y su evaluación debe hacerse con métricas científicas.
- La licencia MIT permite uso comercial, pero la model card no especifica restricciones adicionales sobre los datos ERA5 de terceros que puedan afectar a la redistribución de modelos entrenados.
- No se especifican requisitos de VRAM ni cifras de rendimiento, lo que dificulta planificar el despliegue en producción sin pruebas previas.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/OneForecast
- Artículo (arXiv): https://arxiv.org/abs/2502.00338
- Dataset ERA5 en Hugging Face: https://huggingface.co/datasets/OneScience-Group/ERA5
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
