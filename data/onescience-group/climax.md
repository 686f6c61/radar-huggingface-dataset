# OneScience-Group/ClimaX

## Resumen

ClimaX es un modelo fundacional de propósito general para ciencia del clima y meteorología, desarrollado conjuntamente por Microsoft Research y la Universidad de California en Los Ángeles (UCLA) y presentado en ICML 2023. Se trata del primer modelo que unifica el preentrenamiento sobre conjuntos de datos climáticos heterogéneos y la adaptación a tareas posteriores (predicción regional, proyecciones climáticas) dentro de un mismo marco de trabajo.

La arquitectura se basa en un Vision Transformer adaptado a variables climáticas, con un esquema de tokenización específico que permite manejar distintas variables, presiones y resoluciones espaciotemporales. El repositorio publicado por OneScience-Group es una reproducción del trabajo original orientada a entrenamiento e inferencia sobre ERA5 en formato HDF5, con soporte para GPU y aceleradores DCU.

Es relevante ahora porque el repositorio incluye scripts de entrenamiento distribuido con `torchrun`, validación local con datos sintéticos y un paquete de dependencias propio (`onescience[earth-gpu]` / `onescience[earth-dcu]`). No obstante, los pesos preentrenados aún no están disponibles: la model card indica que se están preparando para su subida al directorio `weights/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) adaptado a variables climáticas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint `model_bak.pth`); pesos preentrenados pendientes de publicación |

## Arquitectura y entrenamiento

ClimaX emplea un Vision Transformer en el que las variables climáticas se tratan como canales de entrada y se tokenizan en parches espacio-temporales, con codificaciones posicionales específicas por variable y por nivel de presión. Este diseño permite alimentar el modelo con distintas combinaciones de variables y resoluciones, lo que habilita el preentrenamiento sobre datasets climáticos heterogéneos y la adaptación posterior a tareas concretas mediante ajuste fino.

El repositorio de OneScience reproduce el pipeline de entrenamiento sobre ERA5 en HDF5, con un script `scripts/train.py` para ejecución en una GPU y `torchrun --nproc_per_node=8 scripts/train.py` para entrenamiento multi-GPU. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo de regresión climática). Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Predicción meteorológica a partir de datos ERA5 en formato HDF5.
- Predicción regional mediante ajuste fino sobre dominios geográficos concretos.
- Proyecciones climáticas como tarea posterior de adaptación.
- Preentrenamiento sobre datasets climáticos heterogéneos con un único marco.
- Entrenamiento multi-GPU con `torchrun`.
- Validación local con datos sintéticos para comprobar carga de datos, entrenamiento, inferencia y visualización de resultados.
- Ejecución en entornos GPU y DCU (con DTK 25.04.2 o superior).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step; no es un modelo de lenguaje.

## Casos de uso

- Entrenamiento de predicción meteorológica: se descarga el dataset ERA5 con `hf download --repo-type dataset OneScience-Group/ERA5 --local-dir ./data`, se configura la ruta en `conf/config.yaml` y se lanza `scripts/train.py`; el checkpoint se guarda en `data/checkpoints/model_bak.pth`.
- Validación rápida del pipeline: el uso de datos sintéticos permite comprobar la carga de datos, el entrenamiento, la inferencia y la visualización sin necesidad de descargar ERA5 completo, útil en integración continua o en pruebas de entorno.
- Entrenamiento distribuido en clúster: `torchrun --nproc_per_node=8 scripts/train.py` permite escalar a ocho procesos por nodo, adecuado para clusters con GPU o DCU.
- Investigación en adaptación de modelos fundacionales climáticos: el modelo sirve como base para experimentar con ajuste fino en dominios regionales y comparar estrategias de tokenización de variables climáticas.
- Evaluación y visualización de predicciones: `scripts/result.py` genera resultados en `result/output/`, lo que facilita la inspección cualitativa de las predicciones frente a referencias.
- Desarrollo en entornos OneCode/ModelScope: el paquete independiente con dependencias resueltas permite ejecutar los scripts directamente en el entorno online de OneCode.
- Reproducción académica del paper de ICML 2023: útil para replicar experimentos y verificar resultados sobre ERA5 con una implementación mantenida por la comunidad OneScience.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Se recomienda GPU o DCU para entrenamiento e inferencia; una CPU solo es viable para comprobaciones de importación y conectividad con configuración mínima, con velocidad muy reducida.
- Usuarios de DCU deben instalar DTK previamente, versión 25.04.2 o superior, o la versión recomendada por OneScience compatible con el clúster.
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12`, e instalación de `onescience[earth-gpu]`.
- Entorno DCU: Python 3.11 con `onescience[earth-dcu]`.
- Entrenamiento multi-GPU mediante `torchrun --nproc_per_node=8`.
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- VRAM estimada y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ClimaX (OneScience-Group) | Vision Transformer climático | no disponible | MIT | Repositorio público; pesos preentrenados pendientes |
| ClimaX original (Microsoft Research/UCLA) | Vision Transformer climático | no disponible | no disponible en la información | Paper ICML 2023 (arXiv:2301.10343) |
| Otros modelos fundacionales climáticos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los pesos preentrenados no están disponibles todavía; la model card indica que se están preparando para su subida al directorio `weights/`.
- El repositorio contiene únicamente una porción autocontenida del dataset ERA5 por restricciones de tamaño, no el conjunto completo.
- El modelo está orientado exclusivamente a ciencia del clima y meteorología; no es un modelo de lenguaje y no soporta generación de texto, código ni tool calling.
- Idioma declarado: inglés; la documentación y los recursos están mayoritariamente en inglés y chino.
- No se documentan sesgos específicos, pero al entrenarse sobre ERA5 pueden heredar sesgos de cobertura geográfica y temporal del reanálisis.
- Riesgo de alucinación no aplica en el sentido habitual; el riesgo relevante es la extrapolación fuera de la distribución de entrenamiento en regiones o periodos poco representados.
- La licencia MIT permite uso comercial, pero se trata de una reproducción de la implementación original; conviene verificar los términos del paper y del código original de Microsoft Research/UCLA antes de un despliegue en producción.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta la planificación de recursos sin pruebas propias.
- El soporte para DCU requiere DTK 25.04.2 o superior, lo que puede limitar su uso en infraestructuras con versiones anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/ClimaX
- Dataset ERA5 de OneScience: https://huggingface.co/datasets/OneScience-Group/ERA5
- Paper (arXiv): https://arxiv.org/abs/2301.10343
- Repositorio GitHub de OneScience: https://github.com/onescience-ai/OneScience
- Repositorio de skills de OneScience: https://github.com/onescience-ai/oneskills
- Repositorio Gitee de OneScience: https://gitee.com/onescience-ai/onescience
- Repositorio Gitee de skills: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
