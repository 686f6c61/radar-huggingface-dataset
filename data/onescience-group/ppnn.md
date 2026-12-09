# OneScience-Group/PPNN

## Resumen

PPNN (Probabilistic Neural Network) es un modelo de posprocesamiento de predicciones meteorológicas por conjuntos (ensemble) orientado a la calibración probabilística de la temperatura a 2 metros a nivel de estación. Convierte las predicciones de un ensemble de 50 miembros y 18 variables, junto con la información de localización y altitud de la estación, en una distribución gaussiana calibrada (media y desviación típica). El repositorio de Hugging Face es una reproducción de ingeniería independiente del método descrito en el artículo "Neural Networks for Postprocessing Ensemble Weather Forecasts" (DOI 10.1175/MWR-D-18-0187.1), desarrollado originalmente por equipos de la Ludwig-Maximilians-Universität München, el Karlsruhe Institute of Technology y el Heidelberg Institute for Theoretical Studies.

El modelo no es un modelo de lenguaje: es una red neuronal probabilística para ciencia de la Tierra, empaquetada dentro del ecosistema OneScience (OneCode) con scripts de entrenamiento, inferencia y evaluación. Trabaja a un plazo de predicción fijo de 48 horas, con inicialización diaria a las 00 UTC, y se entrena con previsiones de ensemble del ECMWF TIGGE y observaciones de estaciones del Deutscher Wetterdienst (DWD). La temperatura se maneja en grados Celsius.

Es relevante para investigadores y desarrolladores que necesiten evaluar flujos de posprocesamiento probabilístico (CRPS gaussiano, CRPSS, calibración PIT y diagnóstico spread-error) sin depender de pesos preentrenados oficiales, que no están disponibles en el repositorio. El repositorio incluye únicamente datos sintéticos de validación del pipeline, no la distribución real de TIGGE/DWD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal probabilística (probabilistic neural network) con salida gaussiana; ensemble de réplicas independientes de la red |
| Parámetros totales | no disponible (depende de la anchura oculta; configuración de ingeniería con hidden width 32 y 2 réplicas; escala del artículo con hidden width 512 y 10 réplicas) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija: 50 miembros de ensemble, 18 variables de predicción, metadatos de 537 estaciones, embedding bidimensional de estación y plazo fijo de 48 h |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (documentación y metadatos; el modelo no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`result/checkpoints/ppnn.pt`); no se incluyen pesos preentrenados en `weight/` |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal probabilística que toma como entrada los momentos del ensemble (50 miembros, 18 variables) junto con la localización y altitud de la estación, representadas mediante un embedding bidimensional de estación, y produce los parámetros de una distribución gaussiana (media y escala) para la temperatura a 2 m. El entrenamiento se realiza con CRPS gaussiano como función de pérdida. El diseño del artículo emplea un ensemble de réplicas independientes de la red (10 en la configuración del paper, 2 en la configuración de ingeniería por defecto) y una anchura oculta de 512 en la escala de entrenamiento larga, reducida a 32 en la configuración por defecto del repositorio.

Los datos de entrenamiento descritos son previsiones de ensemble del ECMWF TIGGE y observaciones de temperatura a 2 m de estaciones del DWD, con inicialización diaria a las 00 UTC y un plazo fijo de 48 horas. El repositorio, sin embargo, incluye únicamente un conjunto reducido de muestras sintéticas generadas con `scripts/fake_data.py` para validar el flujo de entrenamiento, inferencia y evaluación probabilística; estas muestras no representan la distribución, la escala de entrenamiento ni el rendimiento formal del artículo. El entrenamiento multi-GPU se realiza con `torchrun` (8 procesos por nodo en el ejemplo). No se documenta el número total de tokens ni composición del dataset en términos de lenguaje, al no tratarse de un modelo de texto.

## Capacidades

- Posprocesamiento de predicciones de ensemble: genera una distribución gaussiana calibrada de temperatura a 2 m a partir de los momentos del ensemble y de la información de estación.
- Representación de incertidumbre: produce media y escala (desviación típica) para cada estación y muestra, permitiendo pronósticos probabilísticos.
- Entrenamiento probabilístico con CRPS gaussiano sobre los parámetros media y escala.
- Evaluación de calibración: calcula CRPS gaussiano, CRPS del ensemble crudo, CRPSS, calibración PIT y diagnóstico spread-error.
- Visualización de resultados: genera gráficos de calibración PIT y comparación de error probabilístico.
- Entrenamiento multi-GPU mediante `torchrun` con réplicas independientes de la red.
- Ejecución en entornos ModelScope y OneCode, con validación de construcción de features, entrenamiento, inferencia, evaluación y visualización.
- Soporte de GPU y DCU (con DTK 25.04.2 o superior); validación de conectividad en CPU con la configuración de muestra pequeña.
- No soporta tool calling, agentes, visión, audio ni generación de texto; no es un modelo de lenguaje.

## Casos de uso

- Posprocesamiento operativo de temperatura a estación: dado un ensemble de 50 miembros y 18 variables con plazo de 48 h, el modelo genera una gaussiana calibrada por estación, adecuada para emitir avisos probabilísticos de temperatura.
- Calibración de ensembles meteorológicos: comparar el CRPS del ensemble crudo con el CRPS gaussiano del modelo y el CRPSS para cuantificar la mejora de la calibración en un plazo fijo.
- Investigación en incertidumbre meteorológica: usar la salida gaussiana (media y escala) para estudiar la dispersión y el error de las predicciones por estación y por muestra.
- Validación de pipelines AI4S: ejecutar el flujo completo (features, entrenamiento, inferencia, evaluación y visualización) en OneCode o ModelScope antes de escalar a datos reales de TIGGE y DWD.
- Entrenamiento distribuido en clústeres: lanzar réplicas independientes de la red con `torchrun` en 8 GPUs por nodo para reproducir la escala del artículo (hidden width 512, 10 réplicas).
- Evaluación de calibración PIT: generar diagramas PIT y diagnósticos spread-error para auditar si la distribución predicha está bien calibrada en estaciones concretas.
- Docencia y reproducción de resultados: emplear los datos sintéticos incluidos para demostrar el protocolo de evaluación probabilística sin acceso a datos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio indica explícitamente que los resultados sobre datos sintéticos validan únicamente el flujo de ingeniería y no representan el rendimiento formal del artículo. Las métricas previstas por el pipeline son CRPS gaussiano, CRPS del ensemble crudo, CRPSS, calibración PIT y spread-error, guardadas en `result/evaluation/metrics.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la configuración de ingeniería (hidden width 32, 2 réplicas) es de tamaño reducido y cabe holgadamente en GPU de consumo, pero no se publican cifras.
- GPU recomendadas: no se especifican modelos concretos; se recomienda GPU o DCU. Para DCU se requiere DTK 25.04.2 o superior.
- CPU: válida para validación de conectividad con la configuración de muestra pequeña por defecto.
- Cabe en GPU de consumo: sí con la configuración de ingeniería por defecto; la escala del artículo (hidden width 512, 10 réplicas, 537 estaciones, 50 miembros, 18 variables) requiere más memoria, sin cifra publicada.
- Despliegue: scripts PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`), entrenamiento multi-GPU con `torchrun`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Plazo | Licencia | Pesos preentrenados |
|---|---|---|---|---|---|
| PPNN (este repositorio) | Red neuronal probabilística con salida gaussiana | 50 miembros, 18 variables, metadatos de 537 estaciones | 48 h fijo | Apache 2.0 | No incluidos |
| PPNN del artículo original (Neural Networks for Postprocessing Ensemble Weather Forecasts) | Red neuronal probabilística | Ensemble TIGGE y observaciones DWD | 48 h fijo | no disponible | No identificados públicamente |
| Modelos de posprocesamiento EMOS clásicos | Regresión paramétrica | Estadísticos del ensemble | Variable | no disponible | no aplica |

No se dispone de datos de rendimiento comparables publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes, visión ni audio; cualquier uso en esos dominios es inadecuado.
- No se incluyen pesos preentrenados oficiales ni checkpoint cargable publicado por los autores del artículo; los checkpoints locales (`result/checkpoints/ppnn.pt`) no deben presentarse como pesos oficiales.
- Los datos incluidos son sintéticos y no representan la distribución real de TIGGE/DWD ni la escala de entrenamiento del artículo; los resultados sobre ellos no son extrapolables.
- El modelo está restringido a un plazo fijo de 48 horas y a temperatura a 2 m en estaciones; no cubre otros plazos, variables ni predicción en rejilla.
- La configuración de ingeniería por defecto reduce la anchura oculta (512 a 32), las réplicas (10 a 2) y los epochs/muestras, por lo que no reproduce el rendimiento del paper.
- Riesgo de calibración deficiente si se aplica fuera de la distribución de entrenamiento (otras regiones, estaciones o regímenes meteorológicos).
- Idiomas: los metadatos declaran únicamente inglés; la documentación y los mensajes están en inglés.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos de los datos TIGGE y DWD, que no se distribuyen con el repositorio.
- Dependencia de hardware específico para DCU (DTK 25.04.2 o superior) y de los mirrors de OneScience para la instalación.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/PPNN
- Artículo: Neural Networks for Postprocessing Ensemble Weather Forecasts — https://doi.org/10.1175/MWR-D-18-0187.1
- OneCode (entorno online): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneSkills en GitHub: https://github.com/onescience-ai/oneskills
