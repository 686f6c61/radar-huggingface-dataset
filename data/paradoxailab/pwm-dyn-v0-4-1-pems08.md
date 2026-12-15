# paradoxailab/pwm-dyn-v0.4.1-pems08

## Resumen

PWM-Dyn v0.4.1 (checkpoint PEMS08) es un modelo de prediccion de series temporales espacio-temporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model (modelo 5 de 56 publicados). Su tarea concreta es predecir los 12 pasos siguientes de flujo de trafico sobre el conjunto de datos PEMS08 (Caltrans PeMS District 8, San Bernardino, 170 sensores, julio-agosto de 2016). Con 318.148 parametros, es un modelo muy compacto orientado a forecasting tabular/secuencial mas que a generacion de lenguaje.

El modelo se distribuye como un unico fichero PyTorch (`05_pwm-dyn_v0.4.1_PEMS08.pt`, 1.299.775 bytes) que contiene los pesos, la configuracion de entrenamiento (`cfg`), metadatos y los registros de resultados. La version v0.4.1 se selecciono mediante receta de entrenamiento sobre validacion PEMS08 (100 epocas), mejorando la metrica Track B PEMS08 de 14,38 a 14,15.

Es relevante como referencia reproducible de un pipeline de forecasting de trafico de bajo coste computacional, con licencia Apache-2.0 y codigo de arquitectura publicado en GitHub. No es un modelo de lenguaje: no tiene contexto en tokens, ni soporte multilingue, ni capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codigo en repositorio GitHub; configuracion en `ck['cfg']`) |
| Parametros totales | 318.148 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de prediccion: 12 pasos) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo numerico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint con `meta`, `weights`, `results`, `cfg`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna; indica que el codigo de arquitectura de esta version se encuentra en el repositorio de GitHub de ParadoxAI Lab y que la configuracion usada en el entrenamiento esta almacenada en el propio checkpoint (`ck['cfg']`). El pipeline declarado es `time-series-forecasting` y los tags incluyen `spatiotemporal` y `traffic-forecasting`, lo que situa al modelo en la familia de predictores espacio-temporales para redes de sensores de trafico.

El entrenamiento se realizo el 1 de noviembre de 2026 en un notebook de Kaggle (version 364348754) y se libero el 17 de noviembre de 2026. La receta de entrenamiento se selecciono sobre validacion PEMS08 con 100 epocas, lo que produjo una mejora en Track B PEMS08 de 14,38 a 14,15. No se especifican el numero de tokens (no aplica), la composicion del dataset ni el uso de tecnicas como RLHF o DPO (no aplicables a este tipo de modelo). Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y terminos se documentan en `DATA_SOURCES.md`.

## Capacidades

- Prediccion de los 12 pasos siguientes de flujo de trafico a partir de observaciones de 170 sensores de PEMS08.
- Forecasting espacio-temporal sobre grafos de sensores (serie Paradox World Model, familia PWM-Dyn).
- Evaluacion integrada en ParadoxBench-1 Track A y Track B.
- Checkpoint autocontenido con metadatos, configuracion y registros de resultados (`meta`, `weights`, `results`, `cfg`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multilingues (modelo numerico).

## Casos de uso

- Prediccion de trafico a corto plazo en autopistas: el modelo genera los 12 pasos siguientes de flujo para los 170 sensores de PEMS08, util para sistemas de gestion de trafico que necesitan horizontes de decenas de minutos con coste de inferencia minimo (318.148 parametros).
- Alimentacion de paneles de control de movilidad: integrado en un pipeline que descarga lecturas de sensores y llama al checkpoint para producir pronosticos cada intervalo, con despliegue en CPU.
- Evaluacion comparativa de metodos de forecasting: sirve como baseline reproducible en ParadoxBench-1 Track A y Track B para contrastar nuevas arquitecturas espacio-temporales.
- Investigacion academica en series temporales: al publicarse pesos, configuracion y codigo de arquitectura bajo Apache-2.0, permite reproducir el experimento y estudiar variantes de la receta de entrenamiento.
- Prototipado en entornos con recursos limitados: el checkpoint de 1,3 MB cabe en cualquier maquina y se carga con `torch.load` en CPU, adecuado para pruebas rapidas sin GPU.
- Deteccion de anomalias por desviacion: comparar la prediccion de 12 pasos con el flujo observado permite marcar sensores con comportamiento atipico en la red de PeMS District 8.
- Simulacion de escenarios de demanda: usar las predicciones como entrada de modelos de asignacion de trafico o de simulacion de incidentes en el corredor de San Bernardino.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1 Track A (test) | MAE | 14,50 | Ensemble de 3 semillas; este fichero es la semilla 0 |
| ParadoxBench-1 Track B PEMS08 | no especificada en la model card | 14,15 | Mejora respecto a 14,38 de la version anterior |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a este modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en CPU; en GPU, el checkpoint de 1,3 MB ocupa una fraccion minima de memoria (no se publica una cifra oficial).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada, y la inferencia en CPU es viable.
- Cabe en consumer GPU: si, en cualquier GPU con soporte PyTorch; tambien en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `hf_hub_download`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de forecasting).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card referencia versiones adyacentes de la misma serie (PWM-Dyn v0.4 sobre IMD West Coast y PWM-Dyn v0.4.1 sobre PEMS04), pero no incluye metricas de esas versiones para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.4.1 PEMS08 | 318.148 | no disponible (horizonte 12 pasos) | Track A MAE 14,50; Track B PEMS08 14,15 | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.4 (IMD West Coast) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.4.1 PEMS04 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo especifico de un unico dataset (PEMS08, 170 sensores, julio-agosto de 2016): no se garantiza generalizacion a otras redes, periodos o ciudades sin reentrenamiento.
- No es un modelo de lenguaje: no admite prompts en texto ni tareas generativas; cualquier uso fuera de forecasting de trafico requiere adaptacion.
- La arquitectura no esta descrita en la model card; hay que consultar el repositorio de GitHub y `ck['cfg']` para conocerla.
- Los datos de entrenamiento no se distribuyen con el modelo; las condiciones de uso de las fuentes estan en `DATA_SOURCES.md`.
- El resultado Track A (MAE 14,50) corresponde a un ensemble de 3 semillas, mientras que este fichero es solo la semilla 0; el rendimiento individual puede diferir.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto en el sentido habitual de modelos de lenguaje (no aplican).
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales.
- El repositorio en Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, y el autor aparece como `paradoxailab` en el ID pero como `PARADOXAIlabs` en los enlaces de la model card: conviene verificar la ruta canonica antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.4.1-pems08
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- ParadoxBench v0.4: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.4-paradoxbench/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Version anterior (PWM-Dyn v0.4, IMD West Coast): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4-imd_west_coast
- Version siguiente (PWM-Dyn v0.4.1, PEMS04): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4.1-pems04
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del autor: https://paradoxailab.com
