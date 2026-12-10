# OneScience-Group/ML-MODIS

## Resumen

ML-MODIS es una reproducción en código abierto del flujo de trabajo de aprendizaje automático sobre datos satelitales propuesto por Chen et al. (2022) en el artículo "Machine learning reveals climate forcing from aerosols is dominated by increased cloud cover", publicado en Nature Geoscience. A diferencia de un modelo de lenguaje, se trata de un conjunto de bosques aleatorios (random forests) entrenados por mes y por variable objetivo que estiman propiedades nubosas contrafactuales —sin la perturbación de aerosoles volcánicos de 2014— a partir de condiciones meteorológicas de ERA5, para diagnosticar el efecto de los aerosoles sobre las nubes y su contribución al forzamiento radiativo de onda corta.

El desarrollo corre a cargo de OneScience-Group, que empaqueta el método original del equipo de investigación de la Universidad de Exeter, el Met Office, ETH Zúrich, la Universidad de Cambridge, el NASA Goddard Space Flight Center, la Universidad de Leeds y la Universidad Ludwig Maximilian de Múnich, entre otras instituciones. La implementación combina productos de nubes MODIS Collection 6.1 con datos meteorológicos ERA5, alineados por año, mes, plataforma Terra/Aqua y coordenadas, excluyendo las muestras de 2014 del entrenamiento.

Es relevante ahora porque ofrece una implementación reproducible y ejecutable (OneCode, ModelScope, entrenamiento multi-GPU con `torchrun`) de un método publicado en una revista de alto impacto, algo poco habitual en ciencia del clima. Conviene subrayar que no es un modelo neuronal ni un modelo generativo: es un pipeline de bosques aleatorios con 114 predictores por muestra y cuatro objetivos (`Nd`, `reff`, `LWP`, `CF`). No se distribuyen pesos oficiales del artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bosques aleatorios (random forest) independientes por mes y por variable objetivo; no es una red neuronal |
| Parametros totales | no disponible (no aplica; el modelo card no reporta recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 114 predictores por muestra) |
| Tipos de cuantizacion | no disponible (no aplica a bosques aleatorios) |
| Idiomas soportados | en (inglés; documentación y metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (`.pt`) generado localmente en `result/checkpoints/ml_modis.pt`; no se incluyen pesos oficiales |
| Framework | PyTorch (según tags de la model card) |
| Predictores de entrada | 114 campos: 90 provenientes de 9 variables de perfil en 10 niveles de presión y 24 campos de nivel único |
| Variables objetivo | `Nd`, `reff`, `LWP`, `CF` |
| Numero de arboles por bosque | 12 por defecto en la implementación local (el artículo usa 100) |
| Fuentes de datos | MODIS Collection 6.1 (productos de nubes) y ERA5 (meteorología) |
| Descargas en Hugging Face | 23 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo de lenguaje: son bosques aleatorios entrenados de forma independiente por mes (septiembre y octubre en la configuración por defecto) y por cada una de las cuatro propiedades nubosas objetivo. Cada muestra contiene 114 predictores: 90 campos derivados de nueve variables de perfil en diez niveles de presión y 24 campos de nivel único, alineados con las observaciones de MODIS por año, mes, plataforma Terra/Aqua y coordenadas. El entrenamiento excluye explícitamente las muestras de 2014, de modo que el modelo pueda generar después predicciones contrafactuales para ese año y compararlas con las observaciones reales.

La implementación local reduce cada bosque de los 100 árboles del artículo a 12, sin alterar los 114 predictores, los meses, los objetivos ni el protocolo de alineación multimodal. No hay RLHF, DPO ni fine-tuning neuronal: el ajuste es el propio de un random forest (bagging y selección aleatoria de predictores en cada división). La innovación metodológica reside en el uso de contrafactuales meteorológicos para aislar la respuesta de las nubes a los aerosoles volcánicos y descomponer la contribución radiativa relativa de los efectos Twomey, LWP y CF. Los artefactos de entrenamiento se guardan en `result/checkpoints/ml_modis.pt` y `result/training/metrics.json`. El repositorio incluye datos sintéticos (`scripts/fake_data.py`) con relaciones estructuradas solo para validación de ingeniería, que no representan las distribuciones reales de MODIS o ERA5 ni el rendimiento del artículo.

## Capacidades

- Predicción contrafactual de propiedades nubosas: estima `Nd`, `reff`, `LWP` y `CF` no perturbados a partir de meteorología ERA5 y los compara con observaciones de 2014.
- Diagnóstico radiativo: calcula importancia por permutación, habilidad OOB y contribuciones relativas de onda corta de los efectos Twomey, LWP y CF.
- Evaluación estadística: métricas OOB MSE, R² y correlación de Pearson, con respuestas de 2014 ponderadas por área y susceptibilidades.
- Validación de flujo de trabajo local con datos sintéticos estructurados (generación de datos, entrenamiento, restauración de checkpoints, inferencia, evaluación y visualización).
- Ejecución en entornos ModelScope/OneCode para validación de datos, entrenamiento, métricas y visualización.
- Entrenamiento distribuido multi-GPU mediante `torchrun` (configuración de ejemplo con 8 procesos).
- Soporte de hardware GPU y DCU (con DTK 25.04.2 o superior); validación de conectividad en CPU con la configuración de muestra pequeña.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Predicción contrafactual de nubes: se ejecuta `scripts/inference.py` para generar predicciones de las cuatro propiedades nubosas a partir de condiciones ERA5 y compararlas con las observaciones MODIS de 2014, aislando la respuesta al aerosol volcánico.
- Diagnóstico del forzamiento radiativo: se ejecuta `scripts/result.py` para calcular las contribuciones relativas de onda corta de los efectos Twomey, LWP y CF, útil en estudios de sensibilidad climática.
- Interpretación de variables: el cálculo de importancia por permutación permite identificar qué predictores meteorológicos dominan cada propiedad nubosa, adecuado para análisis de atribución.
- Reproducción de resultados publicados: investigadores que quieran replicar el flujo de Chen et al. (2022) disponen de scripts de entrenamiento, inferencia y evaluación con el mismo protocolo de alineación multimodal.
- Validación de pipelines de ciencia de datos: los datos sintéticos de `scripts/fake_data.py` permiten verificar generación de datos, entrenamiento, checkpoints e inferencia antes de disponer de los datos reales de MODIS y ERA5.
- Entrenamiento a escala en clústeres: el soporte de `torchrun` con 8 procesos y de DCU con DTK facilita ejecutar el entrenamiento en infraestructura HPC institucional.
- Docencia y formación en AI4S: el entorno OneCode ofrece ejecución en un clic para experimentar con el flujo completo sin montar la infraestructura localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe las métricas que calcula la implementación (OOB MSE, R², correlación de Pearson, importancia por permutación y contribuciones radiativas relativas) y guarda los resultados en `result/evaluation/metrics.json` y `result/evaluation/comparison.png`, pero no incluye valores numéricos. Los datos sintéticos incluidos no representan el rendimiento del artículo.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser bosques aleatorios sobre datos tabulares, el consumo de memoria depende del tamaño del conjunto de datos y del número de árboles, no de pesos neuronales.
- GPU o DCU recomendadas: la model card recomienda GPU o DCU; para DCU se requiere DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster).
- CPU: válida para validación de conectividad con la configuración de muestra pequeña por defecto.
- Entrenamiento distribuido: soportado con `torchrun --nproc_per_node=8` en un solo nodo.
- Despliegue: scripts de Python (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) sobre el paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ML-MODIS (OneScience-Group) | Bosques aleatorios sobre datos satelitales | no disponible | no aplica | Apache 2.0 | Pesos no incluidos; checkpoint generado localmente |
| Implementación original de Chen et al. (2022) | Bosques aleatorios (100 árboles) | no disponible | no aplica | Código disponible bajo petición al autor | No pública |
| Modelos de emulación climática neuronales | Redes neuronales | variable | no aplica | variable | variable |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se distribuyen pesos oficiales: `weight/` está vacío y no se identificaron checkpoints descargables de los autores del artículo; el checkpoint local es un artefacto de ingeniería sin garantía de compatibilidad con los pesos no publicados.
- La configuración por defecto reduce los bosques de 100 a 12 árboles, lo que puede degradar la calidad respecto al artículo.
- Los datos sintéticos incluidos no representan las distribuciones reales de MODIS o ERA5, ni la escala de entrenamiento, ni el rendimiento del artículo; sirven solo para validación de ingeniería.
- Los experimentos formales requieren datos reales de MODIS y ERA5 y verificación campo a campo contra el material suplementario del artículo.
- El modelo solo procesa inglés en su documentación y está orientado a un dominio muy específico (propiedades nubosas y aerosoles); no es generalizable a otras tareas.
- Riesgo de interpretación incorrecta: los contrafactuales dependen de la calidad y cobertura de ERA5 y de la alineación espaciotemporal con MODIS; errores en la alineación sesgan los diagnósticos radiativos.
- Licencia Apache 2.0 permite uso comercial, pero el método subyacente está publicado en Nature Geoscience y conviene citar el artículo original.
- No aplica riesgo de alucinación en el sentido de los modelos de lenguaje, pero sí riesgo de sobreinterpretar predicciones fuera del dominio de entrenamiento (por ejemplo, otros años o regiones no representadas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/ML-MODIS
- Artículo original (Nature Geoscience): https://doi.org/10.1038/s41561-022-00991-6
- Entorno OneCode (programación AI4S en un clic): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Repositorio de paquetes OneScience (índice pip): http://mirrors.onescience.ai:3141/pypi/simple/
