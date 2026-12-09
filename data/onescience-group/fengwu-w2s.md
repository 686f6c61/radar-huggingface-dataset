# OneScience-Group/FengWu-W2S

## Resumen

FengWu-W2S (FengWu Weather-to-Subseasonal) es un modelo de aprendizaje profundo para predicción meteorológica global que extiende el horizonte temporal desde el corto plazo hasta la escala subestacional (hasta 42 días). Lo desarrolla el grupo OneScience, que publica esta implementación como reproducción independiente del método descrito en el artículo arXiv 2411.10191; el repositorio no representa el código ni los pesos oficiales de los autores originales del paper. El modelo se enmarca en la familia FengWu, un linaje de modelos de predicción del tiempo basados en redes neuronales entrenados con reanálisis ERA5.

La propuesta técnica central es un modelo acoplado atmósfera-océano-tierra con 78 canales de entrada y salida, que opera con un paso temporal de seis horas y realiza predicciones autorregresivas de hasta 42 días. Para mejorar la habilidad en el rango extendido incorpora perturbaciones de diversidad, una técnica habitual en predicciones de conjunto (ensemble) que busca capturar incertidumbre en horizontes largos. El repositorio incluye una implementación compacta de las interfaces de acoplamiento, orientada a la verificación reproducible del flujo de trabajo más que a la predicción operativa.

Es relevante ahora porque la predicción subestacional (entre 2 semanas y 2 meses) es un nicho históricamente difícil para los modelos numéricos tradicionales y donde los enfoques de aprendizaje profundo están empezando a mostrar ventajas. El modelo se distribuye con licencia Apache 2.0 y está integrado en el ecosistema OneScience, con soporte para GPU y aceleradores DCU. Cabe señalar que los pesos entrenados aún no están disponibles en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda acoplada atmósfera-océano-tierra (detalles internos de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción autorregresiva de hasta 42 días con paso de 6 horas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (`.pth`); pesos aún no publicados |
| Canales de entrada/salida | 78 (variables atmosféricas, oceánicas y terrestres) |
| Resolución de rejilla | 721 x 1440 (configuración por defecto) |
| Framework | PyTorch (DistributedDataParallel) |
| Datos de entrenamiento | ERA5 (dataset OneScience/ERA5) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal profunda que acopla tres ramas especializadas: atmósfera, océano y tierra. Cada paso de inferencia consume y produce 78 canales de variables globales en una rejilla de 721 x 1440 puntos, con espaciado temporal de seis horas. El acoplamiento entre ramas se define mediante índices de grupo configurados en `conf/config.yaml`, que asignan cada canal a su rama correspondiente. La predicción es autorregresiva: la salida de un paso alimenta el siguiente, permitiendo extender el horizonte hasta 42 días.

El entrenamiento utiliza el reanálisis ERA5 distribuido por la comunidad OneScience, que debe contener los 78 canales completos con espaciado de seis horas. El modelo incorpora perturbaciones de diversidad para generar miembros de conjunto y mejorar la habilidad en el rango extendido. El repositorio ofrece scripts para entrenamiento en una GPU (`scripts/train.py`), entrenamiento distribuido con `torchrun`, ajuste fino (`--finetune`) y evaluación con métricas de RMSE por canal, RMSE normalizado y ACC de anomalías. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente en modelos meteorológicos).

## Capacidades

- Predicción meteorológica global autorregresiva con paso de seis horas y horizonte de hasta 42 días.
- Predicción subestacional (subseasonal) que cubre el continuo desde el corto plazo hasta varias semanas.
- Modelado acoplado de atmósfera, océano y tierra mediante 78 canales de variables.
- Generación de conjuntos (ensembles) mediante perturbaciones de diversidad, activable con el flag `--stochastic`.
- Entrenamiento y ajuste fino sobre datos ERA5 con soporte multi-GPU mediante PyTorch DDP.
- Evaluación integrada: RMSE por canal, RMSE normalizado y ACC de anomalías, con generación de figuras comparativas.
- Ejecución en entornos GPU y aceleradores DCU (requiere DTK 25.04.2 o superior).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje; es un modelo numérico de predicción.

## Casos de uso

- Investigación en predicción subestacional: el modelo permite entrenar un sistema acoplado de 78 canales con datos ERA5 cada seis horas, sirviendo de base para estudiar la predictibilidad en el rango de 2 a 6 semanas, donde los modelos numéricos tradicionales pierden habilidad rápidamente.
- Validación local rápida del flujo de trabajo: con datos sintéticos HDF5 de rejilla pequeña (por ejemplo, 32 x 64 y 12 pasos temporales) se puede verificar el entrenamiento, el ajuste fino, la inferencia y la visualización sin necesidad de descargar el dataset completo ni de disponer de hardware de gran escala.
- Experimentos de predicción por conjuntos: activando `--stochastic` se generan miembros perturbados que permiten estudiar la dispersión del ensemble y la calibración de la incertidumbre en horizontes extendidos.
- Ajuste fino sobre dominios o periodos específicos: el script de entrenamiento con `--finetune` y una tasa de aprendizaje reducida permite adaptar un checkpoint base a un subconjunto de datos o a una región concreta.
- Evaluación comparativa de habilidades: el script `scripts/result.py` calcula RMSE y ACC de anomalías por canal, lo que facilita comparar el rendimiento del modelo con referencias numéricas o con otras variantes de FengWu en un mismo conjunto de inicializaciones.
- Docencia y formación en IA para ciencias de la Tierra: el paquete autocontenido, con datos sintéticos y scripts de extremo a extremo, sirve para ilustrar el ciclo completo de un modelo AI4S (entrenamiento, inferencia, evaluación y visualización) en un entorno controlado.
- Despliegue en clústeres con aceleradores DCU: la instalación mediante `pip install onescience[earth-dcu]` permite ejecutar el flujo en infraestructura nacional o académica basada en DCU, no solo en GPU convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los pesos entrenados aún no se han subido y que los datos sintéticos no representan la calidad de predicción del artículo. El paper asociado (arXiv 2411.10191) contiene los resultados originales, pero no se reproducen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La rejilla por defecto de 721 x 1440 con 78 canales implica tensores de gran tamaño por paso; se recomienda GPU con memoria amplia, aunque no se especifica una cifra.
- GPU recomendadas: no se detallan modelos concretos. La documentación indica que se recomienda GPU o DCU y que la CPU solo sirve para verificación de importación y conectividad.
- Cabe en GPU de consumo: no confirmado. Dado el tamaño de la rejilla completa, es probable que requiera GPUs de centro de datos, pero no hay dato oficial.
- Aceleradores DCU: soportados, con DTK 25.04.2 o superior.
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`), con soporte de `torchrun` para multi-GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Entorno: Python 3.11, paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`, instalable desde el mirror de OneScience.

## Comparativa con modelos similares

| Modelo | Tipo | Horizonte | Acoplamiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| FengWu-W2S | Predicción meteorológica profunda | Hasta 42 días (paso 6 h) | Atmósfera, océano, tierra (78 canales) | Apache 2.0 | Anunciados, aún no publicados |
| FengWu (original) | Predicción meteorológica profunda | Corto-medio plazo | Atmósfera | No disponible en esta información | No disponible en esta información |
| Modelos numéricos (p. ej., IFS) | Asimilación y física | Medio plazo | Atmósfera (y océano en acoplados) | Propietaria / operativa | No aplica |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones detalladas de los modelos comparables que permitan una comparación cuantitativa rigurosa. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Los pesos entrenados no están disponibles todavía; el repositorio anuncia que se subirán "en un futuro próximo". Sin pesos, no es posible reproducir las predicciones del paper.
- El repositorio es una reproducción independiente del método y no representa el código, los pesos ni los resultados oficiales de los autores originales. La calidad de la implementación no está avalada por el paper.
- Los datos sintéticos generados con `scripts/fake_data.py` sirven únicamente para validar el flujo de trabajo y no representan el reanálisis ERA5 ni la calidad de predicción real.
- La configuración por defecto exige los 78 canales completos con espaciado de seis horas; un dataset incompleto o con otro espaciado provocará fallos o resultados inválidos.
- El modelo está entrenado y documentado en inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación en sentido estricto no aplica, pero sí existe riesgo de predicciones con error creciente en horizontes largos, inherente a la predicción autorregresiva; la habilidad subestacional es limitada por la predictibilidad física del sistema.
- No se detallan sesgos del dataset ERA5 ni posibles sesgos regionales del modelo.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos publicados ni validación externa, no se recomienda su uso en producción sin una evaluación propia.
- El soporte de DCU requiere instalar DTK previamente; la instalación desde el mirror de OneScience puede requerir configuración de red específica.
- No se especifican requisitos de memoria ni latencia, lo que dificulta la planificación de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/FengWu-W2S
- Paper: https://arxiv.org/abs/2411.10191
- Dataset ERA5 de OneScience: https://huggingface.co/datasets/OneScience-Group/ERA5
- Repositorio principal en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio principal en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
