# OneScience-Group/RainRunoff-LSTM

## Resumen

RainRunoff-LSTM es una reproducción de ingeniería del modelo de predicción de caudal diario descrito en el artículo "Rainfall–runoff modelling using Long Short-Term Memory (LSTM) networks" (Kratzert et al., HESS, 2018), propuesto originalmente por investigadores de la Universidad de Recursos Naturales y Ciencias de la Vida de Viena. El repositorio lo publica OneScience-Group como parte de su colección de modelos de ciencias de la Tierra, y resuelve el problema de simular la escorrentía superficial (streamflow) diaria a partir de series meteorológicas históricas de cada cuenca.

Técnicamente es una red LSTM estándar de PyTorch, no un transformer: no hay parámetros de atención, ni longitud de contexto en tokens, ni pesos publicados en formato safetensors o GGUF. El modelo se entrena con datos CAMELS Daymet (precipitación, temperatura mínima y máxima, radiación de onda corta, presión de vapor y caudal observado), lo que lo sitúa en el ámbito de la hidrología computacional y no en el de los modelos de lenguaje.

Su relevancia actual es limitada fuera de ese nicho: el repositorio no incluye pesos entrenados (`weight/` está vacío), la model card indica que el artículo original no publica un checkpoint oficial cargable y el número de descargas es de 35. Es útil como plantilla reproducible de entrenamiento e inferencia para experimentos de rainfall-runoff, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (red recurrente, PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencias de meteorología diaria; longitud no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se incluyen pesos en `weight/`) |

## Arquitectura y entrenamiento

La arquitectura es una LSTM recurrente que recibe como entrada una secuencia de variables meteorológicas diarias por cuenca y produce como salida el caudal diario. Según la model card, las variables de entrada son precipitación, temperatura mínima, temperatura máxima, radiación de onda corta y presión de vapor procedentes de CAMELS Daymet, junto con el caudal observado como objetivo de entrenamiento. El repositorio contempla tres regímenes experimentales: modelo específico por cuenca, modelo regional (una sola red compartida entre cuencas) y preentrenamiento regional con ajuste fino posterior por cuenca.

No se especifican en la información disponible el número de capas, unidades ocultas, tokens de entrenamiento ni la composición exacta del conjunto de cuencas CAMELS utilizado. Tampoco se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, que no aplican a este tipo de modelo. La innovación metodológica relevante es la del artículo original: demostrar que una LSTM entrenada con datos meteorológicos y de caudal puede igualar o superar a modelos hidrológicos conceptuales calibrados por cuenca, y que un modelo regional entrenado con muchas cuencas generaliza mejor que modelos individuales.

## Capacidades

- Predicción de caudal diario (streamflow) a partir de series meteorológicas históricas.
- Simulación rainfall-runoff por cuenca individual (entrenamiento basin-specific).
- Entrenamiento regional con una red compartida entre múltiples cuencas.
- Preentrenamiento regional seguido de ajuste fino por cuenca.
- Ejecución en GPU, DCU (ROCm/DTK) o CPU para validación de conectividad con la configuración de muestra pequeña.
- Scripts de extremo a extremo: generación de datos sintéticos (`fake_data.py`), entrenamiento (`train.py`), entrenamiento distribuido con `torchrun`, inferencia (`inference.py`) y postprocesado de resultados (`result.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos académicos de rainfall-runoff: el repositorio permite replicar la metodología del artículo de Kratzert et al. con los scripts de entrenamiento e inferencia, útil para grupos de investigación que quieran validar resultados sin partir de cero.
- Evaluación de modelos regionales frente a modelos por cuenca: entrenando con `train.py` en modo regional y comparando con el modo basin-specific se puede medir la ganancia de compartir representación entre cuencas con regímenes hidrológicos distintos.
- Ajuste fino sobre cuencas con pocos datos: el preentrenamiento regional sirve de inicialización para cuencas con series cortas, un escenario habitual en redes de aforo con registros incompletos.
- Docencia en hidrología computacional: la configuración de muestra pequeña con datos sintéticos (`fake_data.py`) permite ejecutar el pipeline completo en CPU y explicar el flujo de datos meteorológicos a caudal sin depender de CAMELS.
- Prototipado de sistemas de alerta temprana de avenidas: una LSTM de este tipo puede integrarse en un servicio que consuma pronósticos meteorológicos diarios y emita estimaciones de caudal, siempre que se entrene con pesos propios.
- Investigación en transferencia entre cuencas: el código sirve de base para estudiar cómo se transfiere el comportamiento aprendido en cuencas con mucha instrumentación a cuencas no aforadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (NSE, KGE, RMSE) ni comparaciones numéricas con el artículo original, y el repositorio no incluye pesos entrenados con los que reproducirlas.

## Requisitos de hardware

- VRAM estimada: no disponible; una LSTM de este tipo es de tamaño reducido y cabe holgadamente en cualquier GPU consumer, pero no se publican cifras de parámetros ni de memoria.
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica que se recomienda GPU o DCU.
- GPU consumer: previsiblemente sí, dado el tamaño típico de una LSTM hidrológica, aunque no hay confirmación numérica en la información disponible.
- Aceleradores DCU: requiere DTK 25.04.2 o versión compatible recomendada por OneScience.
- Despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI; el repositorio usa PyTorch con scripts propios y `torchrun` para entrenamiento distribuido.
- Latencia y throughput: no disponibles.
- Entorno: Python 3.11, paquete `onescience[earth-gpu]` o `onescience[earth-dcu]` desde el mirror de OneScience.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | Pesos publicados | Disponibilidad |
|---|---|---|---|---|---|
| RainRunoff-LSTM (este repositorio) | LSTM | Meteorología diaria CAMELS Daymet | apache-2.0 | No | Hugging Face, 35 descargas |
| LSTM original de Kratzert et al. (2018) | LSTM | Meteorología diaria CAMELS | CC BY 4.0 (paper) | No (checkpoint oficial no publicado) | Artículo HESS |
| Modelos hidrológicos conceptuales calibrados (p. ej. HBV, SAC-SMA) | Conceptual, no neuronal | Precipitación y temperatura | Variable según implementación | No aplica | Implementaciones diversas |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye pesos entrenados: `weight/` está vacío y el artículo original no publica un checkpoint cargable, por lo que el modelo no es utilizable tal cual sin entrenarlo.
- Es una reproducción independiente de una especificación pública, no una implementación oficial de los autores del artículo.
- El dominio es exclusivamente hidrológico y en inglés; no es un modelo de lenguaje y no procesa texto libre.
- Depende de datos CAMELS Daymet, con sus propios términos de uso, distintos de la licencia apache-2.0 del repositorio.
- El rendimiento fuera de las cuencas CAMELS de entrenamiento no está documentado; la extrapolación a otras regiones requiere validación propia.
- Riesgo de sobreajuste por cuenca si se entrena con series cortas sin regularización ni validación temporal adecuada.
- No hay información sobre sesgos, calibración de incertidumbre ni métricas de error en la información disponible.
- La licencia apache-2.0 permite uso comercial del código, pero no cubre los datos CAMELS ni el contenido del paper original (CC BY 4.0).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OneScience-Group/RainRunoff-LSTM
- Artículo original (HESS): https://doi.org/10.5194/hess-22-6005-2018
- Mirror de paquetes OneScience: http://mirrors.onescience.ai:3141/pypi/simple/
- Dataset CAMELS: no disponible en la información proporcionada
