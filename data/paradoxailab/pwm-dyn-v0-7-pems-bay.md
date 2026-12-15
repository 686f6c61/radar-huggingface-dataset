# paradoxailab/pwm-dyn-v0.7-pems-bay

## Resumen

PWM-Dyn v0.7 (PEMS-BAY) es un modelo de prediccion de series temporales espacio-temporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model, concretamente el modelo numero 18 de 56 publicados. Su tarea especifica es predecir los siguientes 12 pasos de trafico viario bajo condiciones de caida de sensores, entrenado sobre el conjunto PEMS-BAY del area de la bahia de San Francisco con 325 sensores.

El modelo es extremadamente compacto: 336.932 parametros en un unico fichero PyTorch de 1,38 MB. Su relevancia radica en que aborda un problema practico poco cubierto por los modelos genericos de forecasting, como es la prediccion robusta cuando parte de la red de sensores deja de reportar datos, algo habitual en infraestructuras reales de trafico.

La version v0.7 introduce un mecanismo de fallback base junto con entrenamiento especifico para caidas reales, lo que segun el autor reduce el error en escenarios de outage real entre un 11 % y un 22 % respecto a v0.6 en cinco redes, con un coste de entre un 0,4 % y un 1,8 % en el error en condiciones limpias. El modelo se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting espacio-temporal; el codigo de arquitectura esta en el repositorio de GitHub del autor) |
| Parametros totales | 336.932 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de prediccion: 12 pasos) |
| Tipos de cuantizacion | no disponible (pesos en precision nativa PyTorch) |
| Idiomas soportados | no aplica (modelo numerico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`, 1.382.243 bytes, SHA-256 `9dfc4376769707ed8cd05dee6fe46e146456adedd5b75473a5158b56eb909337`) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la model card; el autor remite al repositorio de GitHub `paradoxailab/paradox-world-model` para el codigo de arquitectura y a la clave `ck['cfg']` del checkpoint para la configuracion exacta de entrenamiento. Por la naturaleza de la tarea (prediccion de 12 pasos sobre una red de 325 sensores) y el tamano (336.932 parametros), se trata de un modelo compacto disenado para forecasting espacio-temporal de trafico, no de un transformer de lenguaje.

El entrenamiento se realizo el 4 de noviembre de 2026 en un notebook de Kaggle (version 365414722, commit b0f6a08) sobre el dataset PEMS-BAY. La innovacion principal de v0.7 es la combinacion de un "fallback base" con entrenamiento especifico para caidas de sensores (outage training), que mejora la robustez frente a sensores ausentes. El checkpoint distribuido corresponde a la semilla 200 de un ensemble de tres semillas. Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y terminos se documentan en `DATA_SOURCES.md`.

## Capacidades

- Prediccion de los siguientes 12 pasos de trafico viario sobre la red de 325 sensores de PEMS-BAY.
- Forecasting espacio-temporal con manejo de caidas de sensores (sensor outages) mediante fallback base y entrenamiento especifico.
- Evaluacion en dos regimenes: condiciones limpias (track clean) y caidas reales (Track G).
- Inferencia en CPU o GPU mediante PyTorch (`torch.load` con `weights_only=False`).
- Metadatos embebidos en el checkpoint: `meta`, `weights`, `results` y `cfg`, lo que facilita la trazabilidad de resultados y configuracion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Gestion de trafico en tiempo real con sensores defectuosos: el modelo predice los 12 pasos siguientes aun cuando parte de los 325 sensores de PEMS-BAY no reportan, gracias al entrenamiento especifico en outages que reduce el error entre un 11 % y un 22 % frente a v0.6.
- Sistemas de alerta temprana de congestion: con un horizonte de 12 pasos y un MAE de 1,533 en condiciones limpias, se puede integrar en paneles de control de movilidad para anticipar atascos en corredores de la bahia de San Francisco.
- Simulacion y planificacion de infraestructura: el modelo permite evaluar escenarios de trafico bajo distintas configuraciones de sensores, util para estudios de cobertura de la red de medida.
- Benchmarking de modelos de forecasting: al publicar resultados en ParadoxBench-1.2 (clean y Track G), sirve como referencia reproducible para comparar nuevos modelos espacio-temporales.
- Despliegue en dispositivos con recursos limitados: con 336.932 parametros y un fichero de 1,38 MB, cabe en cualquier CPU o GPU consumer, lo que permite inferencia en edge o en entornos embebidos de gestion de trafico.
- Investigacion academica sobre robustez a fallos de sensores: el checkpoint incluye `results` y logs de ejecucion, lo que facilita reproducir y auditar los experimentos de outage training.
- Integracion en pipelines de datos de ciudades: el formato PyTorch y la licencia Apache-2.0 permiten incorporarlo a sistemas de analitica urbana sin restricciones comerciales.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| ParadoxBench-1.2 test MAE (clean) | 1,533 | Ensemble de 3 semillas; este fichero es la semilla 200 |
| ParadoxBench-1.2 test MAE (real outages, Track G) | 1,959 | Ensemble de 3 semillas |
| Mejora vs v0.6 en outages reales | -11 % a -22 % | En cinco redes |
| Coste vs v0.6 en condiciones limpias | +0,4 % a +1,8 % | En error |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos (1,38 MB en disco); el consumo real depende del tamano del batch y del estado del modelo en memoria, pero es despreciable en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier CPU moderna es suficiente. Si se usa GPU, cualquier modelo consumer (RTX 3060, RTX 4090, etc.) o profesional (A100, H100) sirve sin limitacion.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `hf_hub_download`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.7 (PEMS-BAY) | 336.932 | 12 pasos | MAE clean 1,533; outages 1,959 | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.7 (METR-LA) | no disponible | 12 pasos | no disponible | Apache-2.0 | Hugging Face (#17 de la serie) |
| PWM-Dyn v0.6 | no disponible | 12 pasos | Peor en outages (-11 % a -22 % frente a v0.7) | Apache-2.0 | Serie del autor |
| Otros modelos de trafico espacio-temporal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos externos comparables en la informacion proporcionada; la comparativa se limita a versiones de la misma serie del autor.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en PEMS-BAY (325 sensores de la bahia de San Francisco); no se garantiza su transferencia a otras redes sin reentrenamiento.
- El horizonte de prediccion es fijo de 12 pasos; no se documenta soporte para horizontes mayores.
- Los datos de entrenamiento no se distribuyen con el modelo; solo se referencian sus fuentes y terminos en `DATA_SOURCES.md`.
- El checkpoint corresponde a una sola semilla (200) de un ensemble de tres; los resultados reportados (MAE 1,533 y 1,959) son del ensemble, no necesariamente de este fichero individual.
- No hay informacion sobre sesgos, calibracion de incertidumbre ni comportamiento fuera de distribucion.
- La carga requiere `weights_only=False` en `torch.load`, lo que implica ejecutar codigo arbitrario potencialmente; conviene verificar el SHA-256 del fichero antes de cargarlo.
- La arquitectura no esta documentada en la model card; depende del repositorio de GitHub del autor para su reproducibilidad.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero no se ofrece garantia alguna.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.7-pems-bay
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- Documentacion v0.7 realworld: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.7-realworld/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#17): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-metr-la
- Modelo siguiente (#19): https://huggingface.co/PARADOXAIlabs/pwm-w-delhi-v0.1
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del autor: https://paradoxailab.com
