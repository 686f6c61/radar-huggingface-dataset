# OneScience-Group/ACE2-Seasonal

## Resumen

ACE2-Seasonal es una reproducción de ingeniería del experimento de hindcast estacional global descrito en el artículo "Skilful global seasonal predictions from a machine learning weather model trained on reanalysis data" (npj Climate and Atmospheric Science, 2025). El modelo subyacente, ACE2, es un modelo de predicción meteorológica basado en aprendizaje automático entrenado con la reanálisis ERA5 por equipos del Met Office, la Universidad de Exeter y Ai2. Esta ficha corresponde al repositorio publicado por OneScience-Group, que empaqueta los scripts de entrenamiento, inferencia y evaluación para ejecutar el experimento estacional sobre infraestructura GPU o DCU.

El sistema realiza una autoregresión con paso de seis horas sobre estados atmosféricos inicializados desde ERA5, manteniendo persistentes las anomalías de temperatura superficial del mar (SST) y de hielo marino como forzamiento de contorno. A partir de ahí construye un ensemble rezagado de 64 miembros orientado a la predicción estacional global, en particular del invierno boreal (DJF), y a la evaluación de la oscilación del Atlántico Norte (NAO), las teleconexiones con ENSO y la relación entre dispersión y habilidad del ensemble.

Es relevante porque traslada al ámbito estacional una metodología de modelos meteorológicos neuronales que hasta ahora se aplicaba sobre todo a plazos medios, y porque el repositorio ofrece un pipeline reproducible (datos sintéticos, entrenamiento, inferencia y métricas) pensado para validación técnica. No es un modelo de lenguaje: es un modelo geoespacial de regresión sobre rejillas atmosféricas, y debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo neuronal de predicción meteorológica (ACE2), autoregresivo con paso de 6 horas; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte estacional (predicción DJF) con pasos de 6 horas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | apache-2.0 (repositorio); paper original CC BY 4.0; código ACE2, pesos y datos ERA5 sujetos a sus propias licencias |
| Formato de pesos | checkpoint PyTorch (`.pt`), guardado en `result/checkpoints/ace2_seasonal.pt` |
| Framework | PyTorch |
| Tamaño del ensemble | 64 miembros (ensemble rezagado) |
| Resolución de salida (demo) | tensor `[64,12,8,16,16]` en la ejecución de ingeniería con datos sintéticos |
| Aceleración | GPU o DCU (DTK 25.04.2 o compatible); CPU solo para validación de conectividad |

## Arquitectura y entrenamiento

ACE2 es un modelo neuronal de predicción meteorológica entrenado con la reanálisis ERA5, que aprende la transición de estado atmosférico a intervalos de seis horas y se despliega de forma autoregresiva. En el experimento estacional, los estados iniciales provienen de ERA5 y las condiciones de contorno oceánicas (anomalías de SST y de hielo marino) se mantienen persistentes durante toda la integración, lo que constituye una aproximación de forzamiento constante habitual en hindcasts estacionales. El ensemble se genera mediante rezago de miembros hasta alcanzar 64 componentes, lo que permite estimar dispersión y habilidad.

El repositorio de OneScience no documenta el número de parámetros, la composición exacta del dataset de entrenamiento ni si hubo ajuste por refuerzo; estos datos deben consultarse en el artículo original. La innovación destacable es metodológica: aplicar un modelo meteorológico neuronal entrenado en reanálisis a escala estacional y demostrar habilidad en la predicción de la NAO con un ensemble de 64 miembros. El paquete incluye un modo de datos sintéticos que preserva el protocolo de rejilla global, las variables de contorno, el orden de seis horas y el ensemble de 64 miembros, y que ha sido verificado en ejecuciones de una y dos GPU con DDP vía `torchrun`.

## Capacidades

- Predicción estacional global, con foco en el invierno boreal (DJF).
- Generación de ensembles rezagados de 64 miembros con paso temporal de seis horas.
- Forzamiento de contorno persistente: anomalías inicializadas de SST y hielo marino.
- Predicción y evaluación de la NAO (correlación de la media del ensemble y dispersión).
- Análisis de teleconexiones con ENSO.
- Análisis de la relación dispersión-habilidad (spread-skill) del ensemble.
- Entrenamiento multi-GPU/multi-proceso mediante `torchrun` y DDP.
- Pipeline de validación con datos sintéticos, inferencia y generación de métricas estacionales y visualizaciones.
- No soporta tool calling, agentes ni capacidades multimodales en el sentido de los modelos de lenguaje; su salida son campos geoespaciales.

## Casos de uso

- Hindcast estacional de invierno boreal: ejecutar el modelo desde estados iniciales ERA5 con SST y hielo persistentes para reproducir la predicción DJF y comparar con observaciones, aprovechando el ensemble de 64 miembros para estimar incertidumbre.
- Predicción de la NAO a escala estacional: calcular la media del ensemble y su correlación con la NAO observada, además de analizar la dispersión entre miembros para calibrar la confianza de la señal.
- Estudio de teleconexiones ENSO: emplear las integraciones estacionales para examinar cómo las anomalías persistentes de SST modulan la circulación extratropical en escenarios ENSO contrastados.
- Análisis spread-skill: usar la dispersión del ensemble como proxy del error esperado y evaluar si el sistema está infra o sobredisperso en distintas regiones y variables.
- Validación de pipelines de ciencia de la Tierra: ejecutar `fake_data.py`, `train.py`, `inference.py` y `result.py` para verificar de extremo a extremo la infraestructura (DDP, checkpoints, métricas) antes de lanzar experimentos con datos reales.
- Investigación reproducible en instituciones con GPU o DCU: desplegar el entorno `onescience[earth-gpu]` o `onescience[earth-dcu]` y reproducir el experimento estacional en clústeres con `torchrun`, facilitando comparaciones entre hardware.
- Docencia y formación técnica: utilizar el modo de datos sintéticos, que conserva el protocolo de rejilla global y el ensemble de 64 miembros, para enseñar entrenamiento distribuido y evaluación de ensembles sin depender de ERA5 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo (https://doi.org/10.1038/s41612-025-01198-3) para las métricas de habilidad estacional; no se incluyen cifras de MMLU, HumanEval, GSM8K ni equivalentes, que no aplican a este tipo de modelo.

## Requisitos de hardware

- GPU o DCU recomendadas; la CPU solo se contempla para validación de conectividad con la configuración de muestra pequeña por defecto.
- Usuarios de DCU deben instalar DTK 25.04.2 o una versión compatible recomendada por OneScience antes de instalar `onescience[earth-dcu]`.
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12`, más `onescience[earth-gpu]`.
- Entrenamiento distribuido verificado con `torchrun --nproc_per_node=2 --nnodes=1` (DDP de dos procesos).
- VRAM estimada: no disponible (no se publican parámetros ni tamaño de checkpoint).
- GPUs concretas recomendadas: no disponible; el repositorio no especifica modelos de tarjeta.
- Despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La inferencia de ingeniería ejecuta 12 pasos de pronóstico y produce un tensor `[64,12,8,16,16]` finito, con marcador de cobertura incompleta.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución temporal | Ensemble | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE2-Seasonal (esta ficha) | Modelo neuronal sobre ERA5 para predicción estacional | Paso de 6 h, horizonte estacional | 64 miembros rezagados | apache-2.0 (repo); componentes originales con sus licencias | Hugging Face (OneScience-Group) |
| ACE2 (original, Ai2/Met Office/Exeter) | Modelo neuronal meteorológico sobre ERA5 | Paso de 6 h, plazos medios | no disponible | sujeta a la licencia del proyecto original | Repositorio del proyecto original |
| Modelos dinámicos estacionales (p. ej. sistemas de centros meteorológicos) | Modelos físicos acoplados océano-atmósfera | Paso horario/diario, horizontes estacionales | decenas de miembros | habitualmente propietarias o de acceso restringido | Centros operativos |

La comparación cuantitativa de parámetros, contexto y rendimiento no está disponible en la información proporcionada. La diferencia cualitativa clave frente a modelos dinámicos acoplados es que ACE2-Seasonal no acopla un océano activo: mantiene persistentes las anomalías de SST y hielo, lo que simplifica el sistema pero limita la evolución de las condiciones de contorno.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; su salida son campos geoespaciales.
- El forzamiento oceánico es persistente, no acoplado; la habilidad decae cuando la SST real evoluciona de forma distinta a la anomalía inicial.
- El repositorio se declara como reproducción de ingeniería independiente de las especificaciones públicas; no es la implementación oficial del artículo y puede divergir de ella.
- El pipeline verificado usa datos sintéticos con cobertura incompleta (marcador explícito en la salida); los resultados de la demo no equivalen a habilidad predictiva real.
- No se documentan número de parámetros, datos de entrenamiento ni métricas de sesgo; la evaluación de sesgos requiere consultar el artículo original.
- Riesgo de alucinación no aplica en sentido lingüístico, pero sí existe riesgo de predicciones plausibles sin habilidad real fuera de las regiones y variables validadas.
- Idiomas: la documentación está en inglés y chino; no hay soporte multilingüe relevante para el modelo en sí.
- Licencia: el repositorio es apache-2.0, pero el paper es CC BY 4.0 y el código ACE2, los pesos y ERA5 conservan sus propias licencias y términos; verificar antes de uso comercial o redistribución.
- Dependencia de hardware específico (GPU o DCU con DTK 25.04.2 o compatible) y de un índice de paquetes propio de OneScience (`mirrors.onescience.ai`), lo que puede complicar despliegues en entornos restringidos.
- La CPU solo sirve para validación de conectividad; no es adecuada para entrenamiento ni inferencia real.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/ACE2-Seasonal
- Artículo: https://doi.org/10.1038/s41612-025-01198-3
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
