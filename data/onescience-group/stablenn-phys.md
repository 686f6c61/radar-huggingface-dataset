# OneScience-Group/StableNN-Phys

## Resumen

StableNN-Phys es una reproducción de ingeniería de una parametrización física unificada basada en red neuronal para un modelo atmosférico de columna única. El modelo predice de forma continua la evolución del estado termodinámico a intervalos de tres horas a partir de estados de columna y flujos superficiales. Está desarrollado por OneScience-Group y se distribuye con licencia Apache 2.0.

El método original procede de investigadores del Department of Atmospheric Sciences de la University of Washington, publicado en el artículo "Prognostic Validation of a Neural Network Unified Physics Parameterization" (DOI 10.1029/2018GL078510). La red mapea 71 características de entrada (34 niveles de energía estática de agua líquida, 34 niveles de agua total, flujos superficiales de calor sensible y latente, y radiación solar entrante) a 68 tendencias físicas (34 niveles de temperatura y 34 de humedad).

Es relevante porque aborda un problema clásico en la emulación de física atmosférica: mantener estabilidad en integraciones largas sin *teacher forcing*. El repositorio permite validar el flujo completo de entrenamiento, inferencia, evaluación y visualización, aunque no incluye pesos preentrenados oficiales ni reproduce la distribución de datos del artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward (perceptrón multicapa) para parametrización física; no es un transformer ni un LLM |
| Parametros totales | No disponible (la configuración del artículo usa anchura oculta 128; el recuento exacto no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana multistep de T=20 pasos y rollout fijo de 64 pasos (8 días) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | Checkpoint PyTorch (.pt); no se incluyen pesos preentrenados en weight/ |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal densa que actúa como emulador de parametrización física unificada. Recibe 71 entradas por paso temporal (34 niveles de energía estática de agua líquida, 34 niveles de agua total, calor sensible superficial, calor latente superficial y radiación solar entrante) y produce 68 salidas correspondientes a las tendencias de temperatura y humedad en 34 niveles. La integración se realiza de forma autorregresiva con forzamiento advectivo y sin *teacher forcing*, lo que permite evaluar la estabilidad prognóstica.

El entrenamiento utiliza Adam para ajustar secuencias multistep de T=20 pasos. La pérdida por defecto es la MAD ponderada por masa de capa (configuración "paper"). La configuración registrada del artículo emplea tasa de aprendizaje 0.01, tamaño de lote 200, cinco épocas y anchura oculta 128. El repositorio incluye datos sintéticos para validar el flujo de trabajo, pero estos no representan la distribución, la escala de entrenamiento ni el rendimiento formal del artículo. No se proporcionan pesos preentrenados oficiales.

## Capacidades

- Predicción de columna única: evolución continua del estado termodinámico a intervalos de tres horas.
- Emulación de parametrización física: mapeo de 71 características de entrada a 68 tendencias físicas.
- Entrenamiento de parametrizaciones neuronales con ventanas multistep de T=20.
- Validación de estabilidad a largo plazo: integración fija de 64 pasos (ocho días) sin *teacher forcing*.
- Diagnóstico del presupuesto hídrico de columna: precipitación derivada del almacenamiento de agua, flujo de calor latente y convergencia de humedad advectiva.
- Ejecución en entornos Hugging Face y OneCode con flujos de entrenamiento, inferencia, evaluación, visualización y checkpoints.
- Soporte de entrenamiento multi-GPU mediante torchrun y de GPU/DCU (DTK 25.04.2 o superior).

## Casos de uso

- Predicción de columna única: el modelo integra estados termodinámicos de 34 niveles y flujos superficiales para generar la evolución cada tres horas, adecuado para experimentos controlados de física atmosférica.
- Entrenamiento de parametrizaciones neuronales: sirve como base para aprender el mapeo de 71 entradas a 68 tendencias con ventanas de T=20, útil en investigación de emulación de física.
- Validación de estabilidad a largo plazo: el rollout fijo de 64 pasos (ocho días) sin *teacher forcing* permite comprobar si la red diverge en integraciones prolongadas.
- Diagnóstico del presupuesto hídrico: calcula precipitación a partir del almacenamiento de agua de columna, calor latente y convergencia de humedad, con comprobación del residuo del presupuesto.
- Reproducción de resultados académicos: permite replicar el flujo del artículo de referencia en entornos GPU o DCU con datos propios.
- Validación de pipelines AI4S: el repositorio valida entrenamiento, inferencia, evaluación y visualización en Hugging Face o OneCode, útil para probar infraestructura científica antes de escalar.
- Docencia y experimentación: con datos sintéticos y configuración reducida, permite ejecutar el flujo completo en CPU para validación de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explícitamente que los resultados con datos sintéticos validan únicamente el flujo de ingeniería y no representan el rendimiento formal del artículo. La evaluación reporta MAD ponderada por masa y sesgo por lead de longitud 65, y R2 por fuente de datos, pero no se proporcionan valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es una red densa pequeña (anchura oculta 128 en la configuración del artículo), por lo que la huella de memoria es reducida.
- GPU recomendadas: se recomienda GPU o DCU; no se especifican modelos concretos.
- CPU: válida para validación de conectividad con la configuración de muestra pequeña por defecto.
- DCU: requiere DTK 25.04.2 o superior, o la versión recomendada por OneScience para el clúster.
- Despliegue: scripts de entrenamiento (train.py), inferencia (inference.py) y evaluación (result.py); soporte multi-GPU con torchrun (8 procesos por nodo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (emuladores de parametrización física atmosférica) con parámetros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- No incluye pesos preentrenados oficiales; los checkpoints generados con datos sintéticos solo validan el flujo de ingeniería.
- Los datos sintéticos no representan la distribución, la escala de entrenamiento ni el rendimiento formal del artículo.
- El modelo está diseñado exclusivamente para inglés y para un dominio muy específico (columna atmosférica única); no es un modelo de propósito general.
- No es un LLM: no soporta generación de texto, código, tool calling ni agentes.
- Riesgo de divergencia en integraciones largas fuera del régimen de entrenamiento; la validación de estabilidad se limita a 64 pasos.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos oficiales y de métricas reproducidas limita su uso en producción sin entrenamiento propio.
- No se especifican sesgos conocidos ni limitaciones de contexto más allá de la ventana T=20 y el rollout de 64 pasos.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/StableNN-Phys
- Artículo de referencia: https://doi.org/10.1029/2018GL078510
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Repositorio Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills Gitee: https://gitee.com/onescience-ai/oneskills
- Repositorio GitHub: https://github.com/onescience-ai/OneScience
