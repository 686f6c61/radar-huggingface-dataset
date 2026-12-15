# paradoxailab/pwm-dyn-v0.7-pems08

## Resumen

PWM-Dyn v0.7 (identificador `paradoxailab/pwm-dyn-v0.7-pems08`) es un modelo de prediccion de series temporales espacio-temporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model. Su tarea concreta es predecir los siguientes 12 pasos de trafico viario a partir de datos de sensores, incluso cuando se producen caidas de sensores (outages). El modelo se entrena sobre el conjunto PEMS08 de Caltrans PeMS District 8 (San Bernardino, 170 sensores, julio-agosto de 2016).

Se trata de un modelo muy compacto, con 317.092 parametros, lo que lo hace adecuado para despliegues ligeros y escenarios de investigacion sobre forecasting espacio-temporal. La version v0.7 introduce un mecanismo de fallback base combinado con entrenamiento especifico para outages, lo que segun la model card reduce el error en outages reales entre un 11% y un 22% frente a v0.6 en cinco redes, a costa de un incremento del 0,4% al 1,8% en el error en condiciones limpias.

La relevancia actual radica en que los modelos de world model aplicados a infraestructura critica (trafico, sensores, redes) necesitan robustez ante fallos de sensores, un problema poco cubierto por los modelos de forecasting clasicos. El modelo se distribuye bajo licencia Apache-2.0 con pesos en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting espacio-temporal; codigo en repositorio GitHub) |
| Parametros totales | 317.092 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de prediccion de 12 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint con claves `meta`, `weights`, `results`, `cfg`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; indica que el codigo de la arquitectura para esta version se encuentra en el repositorio GitHub de ParadoxAI Lab y que la configuracion de entrenamiento esta almacenada en el propio archivo de checkpoint bajo la clave `cfg`. El modelo pertenece a la familia PWM-Dyn (Paradox World Model, rama dinamica) y esta especializado en forecasting espacio-temporal con horizonte de 12 pasos.

El entrenamiento se realizo el 4 de noviembre de 2026 en un notebook de Kaggle (version 365414722, commit b0f6a08) y el modelo se publico el 17 de noviembre de 2026. Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y terminos se documentan en `DATA_SOURCES.md`. La innovacion principal de esta version es la combinacion de un fallback base con entrenamiento especifico para outages, lo que mejora la robustez ante caidas de sensores en cinco redes evaluadas.

## Capacidades

- Prediccion de los siguientes 12 pasos de trafico viario a partir de observaciones de sensores.
- Forecasting espacio-temporal sobre redes de sensores (170 sensores en PEMS08).
- Tolerancia a outages: el modelo mantiene predicciones razonables cuando faltan datos de sensores, gracias al fallback base y al entrenamiento especifico para outages.
- Evaluacion bajo el benchmark ParadoxBench-1.2, con metricas separadas para condiciones limpias (clean) y outages reales (Track G).
- No es un modelo linguistico: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Gestion de trafico en tiempo real con sensores defectuosos: el modelo puede predecir los proximos 12 pasos de trafico aunque algunos sensores de la red esten caidos, gracias a su entrenamiento especifico para outages, lo que permite mantener sistemas de control de trafico operativos durante fallos de instrumentacion.
- Planificacion de infraestructura viaria: con 170 sensores y series de julio-agosto de 2016, el modelo sirve para analizar patrones de congestion en el corredor de San Bernardino y evaluar escenarios de capacidad.
- Investigacion academica en forecasting espacio-temporal: su tamano reducido (317.092 parametros) y licencia Apache-2.0 lo hacen util como linea base reproducible en experimentos de prediccion de trafico.
- Deteccion de anomalias en redes de sensores: comparando la prediccion del modelo con las observaciones reales se pueden identificar desviaciones o fallos en sensores individuales.
- Sistemas de alerta temprana de congestion: integrado en un pipeline que consuma datos de PeMS, el modelo puede generar alertas cuando la prediccion supera umbrales de densidad.
- Benchmarking de robustez: el modelo puede emplearse como referencia para evaluar tecnicas de imputacion o fallback en escenarios de datos faltantes, dado que reporta metricas separadas para clean y outages reales.
- Prototipado en entornos con recursos limitados: al ser un modelo de ~0,3M de parametros, puede ejecutarse en CPU o en GPUs de gama baja para validar ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| ParadoxBench-1.2 test MAE clean | 14,22 | 3-seed ensemble (este archivo es seed 200) |
| ParadoxBench-1.2 test MAE real outages (Track G) | 18,09 | 3-seed ensemble (este archivo es seed 200) |
| Mejora vs v0.6 en outages reales | -11% a -22% | cinco redes |
| Variacion vs v0.6 en condiciones limpias | +0,4% a +1,8% | cinco redes |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 1.304.641 bytes (~1,3 MB) y el modelo tiene 317.092 parametros.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere GPU de datacenter. Funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=False`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo linguistico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card unicamente referencia versiones anteriores y posteriores de la misma serie (PWM-Dyn v0.6 sobre PEMS-Bay y PWM-Dyn v0.7 sobre PEMS04), sin ofrecer metricas de terceros para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PWM-Dyn v0.7 PEMS08 | 317.092 | no disponible (horizonte 12 pasos) | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.6 PEMS-Bay | no disponible | no disponible | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.7 PEMS04 | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en una unica red (PEMS08, San Bernardino) y un unico horizonte (12 pasos); su generalizacion a otras redes o horizontes no esta documentada.
- Los datos de entrenamiento no se incluyen; las fuentes y terminos estan en `DATA_SOURCES.md`, lo que limita la reproducibilidad completa del entrenamiento.
- La model card no detalla la arquitectura interna ni el proceso de entrenamiento (funcion de perdida, optimizador, regimen de RLHF/DPO, etc.), por lo que no se puede evaluar su comportamiento fuera del benchmark reportado.
- El resultado reportado corresponde a un ensemble de 3 semillas, pero el archivo distribuido es solo la semilla 200; el rendimiento individual puede diferir del reportado.
- El modelo no es linguistico: no soporta texto, codigo, vision, audio ni tool calling, y no debe emplearse para tareas fuera del forecasting espacio-temporal.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las predicciones pueden ser poco fiables fuera de la distribucion de entrenamiento o ante outages prolongados no representados en los datos.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; revisar `CITATION.cff` para los terminos de citacion.
- El identificador del autor en la model card difiere en mayusculas/minusculas respecto al ID de Hugging Face (`PARADOXAIlabs` vs `paradoxailab`), lo que puede afectar a scripts de descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.7-pems08
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- Documentacion v0.7 realworld: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.7-realworld/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Version anterior (v0.6): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-pems-bay
- Version siguiente (v0.7 PEMS04): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-pems04
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del autor: https://paradoxailab.com
