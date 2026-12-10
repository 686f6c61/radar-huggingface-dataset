# OneScience-Group/GenCast

## Resumen

GenCast es un modelo de predicción meteorológica global probabilística desarrollado originalmente por Google DeepMind, cuyo artículo se publicó como portada de la revista *Nature* el 4 de diciembre de 2024. El repositorio OneScience-Group/GenCast es una reproducción de ese trabajo original, empaquetada para su entrenamiento y ejecución dentro del ecosistema OneScience, con datos ERA5 en formato HDF5 y scripts de entrenamiento, inferencia y visualización.

El modelo combina redes neuronales de grafos (GNN) con modelos de difusión para generar pronósticos de conjunto (ensemble) a medio plazo. Según la model card, superó al ENS del ECMWF, el sistema de predicción por conjuntos de referencia del Centro Europeo de Predicciones Meteorológicas a Plazo Medio, en un conjunto amplio de evaluaciones. Está implementado en JAX y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque ofrece una alternativa abierta a los sistemas operativos de predicción por conjuntos, con un protocolo de datos definido (ERA5), soporte de entrenamiento multi-GPU mediante `pmap` de JAX y un paquete reproducible para AI4S. No obstante, el repositorio aún no incluye pesos preentrenados: la model card indica que se están preparando y se subirán próximamente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) combinada con modelo de difusión para ensemble forecasting |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (checkpoints JAX); datos de entrenamiento en HDF5 (ERA5) |

## Arquitectura y entrenamiento

GenCast es un modelo de predicción probabilística construido con graph neural networks y diffusion models. En lugar de producir una única trayectoria determinista, genera muestras de un ensemble mediante un proceso de difusión, lo que permite estimar la distribución de estados futuros de la atmósfera. El modelo opera sobre datos ERA5 en formato HDF5 que cumplen el protocolo de datos de GenCast, y la implementación del repositorio está escrita en JAX, con soporte de entrenamiento en paralelo de datos mediante `pmap` sobre múltiples GPU o aceleradores en un único host.

El repositorio OneScience incluye scripts para entrenamiento (`scripts/train.py`), generación de datos sintéticos para validación rápida (`scripts/fake_data.py`), inferencia (`scripts/inference.py`) y evaluación/visualización (`scripts/result.py`). Los pesos entrenados se guardan en `data/checkpoints/model_bak.npz`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO, dado que no se trata de un modelo de lenguaje.

## Capacidades

- Predicción meteorológica global probabilística mediante ensembles.
- Generación de múltiples miembros de ensemble para estimar incertidumbre.
- Pronóstico a medio plazo sobre variables atmosféricas representadas en ERA5.
- Entrenamiento sobre datos ERA5 en HDF5 conforme al protocolo GenCast.
- Validación local rápida con datos sintéticos para comprobar carga de datos, entrenamiento, inferencia y visualización.
- Entrenamiento multi-GPU con `pmap` de JAX en un solo host.
- Ejecución en entornos GPU y DCU (con DTK 25.04.2 o superior).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step en el sentido de los LLM: es un modelo científico de predicción, no un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos de predicción meteorológica: se puede reentrenar GenCast sobre datos ERA5 en HDF5 que cumplan el protocolo, útil para investigación en AI4S y para adaptar el modelo a resoluciones o variables específicas.
- Validación rápida de pipelines: con `scripts/fake_data.py` se generan datos sintéticos para verificar la carga de datos, el entrenamiento, la inferencia y la visualización antes de lanzar experimentos costosos con datos reales.
- Predicción por conjuntos a medio plazo: el modelo genera ensembles que permiten estimar la incertidumbre del pronóstico, adecuado para estudios de predictibilidad y evaluación de riesgos meteorológicos.
- Investigación en modelos generativos para ciencias de la Tierra: la combinación de GNN y difusión sirve como base para experimentos sobre generación de campos atmosféricos y comparación con sistemas operativos como ENS.
- Despliegue en clústeres con aceleradores heterogéneos: la instalación `onescience[earth-dcu]` y el soporte de DTK permiten ejecutar en GPUs y DCUs, facilitando su uso en infraestructuras nacionales de cómputo.
- Reproducción de resultados científicos: al ser una reproducción del artículo original con scripts incluidos, permite replicar experimentos y comparar con las evaluaciones publicadas frente a ENS.
- Formación y docencia: el paquete autocontenido y los scripts de ejemplo facilitan demostraciones prácticas de entrenamiento e inferencia de modelos meteorológicos en cursos de AI4S.

## Benchmarks y rendimiento

La model card indica que GenCast superó al ENS del ECMWF en un conjunto amplio de evaluaciones, pero no se proporcionan tablas con métricas numéricas (por ejemplo, RMSE, ACC o CRPSS) en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Se recomienda GPU o DCU para entrenamiento e inferencia; una CPU solo sirve para comprobaciones de importación y conectividad con configuración mínima, y el entrenamiento e inferencia completos serán lentos.
- Usuarios de DCU deben instalar DTK previamente; se recomienda DTK 25.04.2 o superior, o la versión recomendada por OneScience compatible con el clúster.
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12`, e instalación de `onescience[earth-gpu]`.
- Entorno DCU: Python 3.11 con `onescience[earth-dcu]`.
- Entrenamiento multi-GPU: `CUDA_VISIBLE_DEVICES=0,1 python scripts/train.py --config conf/config.yaml --parallel-mode pmap --num-devices 2 --global-batch-size 2`; el batch global debe ser divisible por el número de GPUs.
- VRAM estimada para inferencia: no disponible.
- GPU concretas recomendadas (A100, H100, RTX 4090, etc.): no disponible.
- Opciones de despliegue: scripts propios del repositorio (`train.py`, `inference.py`, `result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Desarrollador | Enfoque | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenCast (OneScience) | OneScience-Group (reproducción de Google DeepMind) | GNN + difusión, ensemble probabilístico | ERA5, medio plazo | Apache 2.0 | Pesos pendientes de subida; scripts disponibles |
| ENS (ECMWF) | ECMWF | Ensemble operativo numérico | Medio plazo | No aplica (servicio) | Operativo, acceso vía ECMWF |
| GenCast original | Google DeepMind | GNN + difusión, ensemble probabilístico | ERA5, medio plazo | No disponible en la información | No disponible en la información |

No se dispone de datos de benchmarks numéricos para una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Los pesos preentrenados aún no están disponibles en el repositorio; la model card indica que se están preparando y se subirán próximamente, por lo que la inferencia con pesos reales no es posible todavía.
- El repositorio es una reproducción del artículo original, no la implementación oficial de Google DeepMind; pueden existir diferencias de comportamiento y resultados.
- El modelo está orientado a predicción meteorológica sobre ERA5 y no es un modelo de lenguaje: no soporta generación de texto, código, tool calling ni agentes.
- Idioma declarado: inglés; la documentación y los scripts están en inglés y chino.
- El repositorio de datos ERA5 contiene solo una porción autocontenida por limitaciones de tamaño, no el dataset completo.
- Riesgo de sesgos y errores propios de los datos ERA5 subyacentes y de la reproducción; no se documentan análisis de sesgo específicos.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta planificar despliegues en producción.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los datos ERA5 y de las dependencias de OneScience por separado.
- El uso en producción requiere validación adicional frente a sistemas operativos como ENS y una evaluación de la incertidumbre del ensemble en el dominio de aplicación concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OneScience-Group/GenCast
- Dataset ERA5 de OneScience: https://huggingface.co/datasets/OneScience-Group/ERA5
- Paper GenCast (arXiv): https://arxiv.org/abs/2312.15796
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
