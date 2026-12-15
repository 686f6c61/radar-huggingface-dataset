# paradoxailab/pwm-dyn-v0.4-pems04

## Resumen

PWM-Dyn v0.4 (variante PEMS04) es un modelo de predicción de series temporales espacio-temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 02 de los 56 liberados de una serie numerada del 01 al 59. Su tarea específica es predecir los próximos 12 pasos de flujo de tráfico a partir de datos del conjunto PEMS04 (Caltrans PeMS District 4, área de la bahía de San Francisco, 307 sensores, enero-febrero de 2018).

El modelo es extremadamente compacto: 335.684 parámetros, con un único fichero de pesos de 1.369.177 bytes en formato PyTorch (`.pt`). Se distribuye bajo licencia Apache-2.0 y la model card reporta un MAE de 19,21 en el test de ParadoxBench-1 Track A (media de un ensemble de 3 semillas; el fichero publicado corresponde a la semilla 0). La versión v0.4 introduce pistas de ParadoxBench-1 y calibración split-conformal, mejorando la cobertura del 80 % en lluvia del 54,7 % al 84,7 % respecto a v0.3.

Es relevante porque ilustra una línea de trabajo de modelos de mundo ligeros y reproducibles para forecasting espacio-temporal, con trazabilidad completa del entrenamiento (notebook de Kaggle, hashes SHA-256, logs de resultados) y una licencia permisiva que facilita su reutilización en investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal en PyTorch; la configuración se guarda en `ck['cfg']`) |
| Parametros totales | 335.684 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (horizonte de prediccion: 12 pasos) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, state dict en `ck['weights']`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna; indica que el codigo de la arquitectura esta en el repositorio de GitHub de ParadoxAI Lab y que la configuracion de entrenamiento se almacena dentro del propio fichero de pesos en la clave `ck['cfg']`. El modelo pertenece a la familia PWM-Dyn ("Paradox World Model", rama dinamica) y esta especializado en forecasting espacio-temporal sobre grafos de sensores de trafico.

El entrenamiento se realizo el 1 de noviembre de 2026 en un notebook de Kaggle (identificador 0387a11c3a, version 364310290) y el modelo se publico el 17 de noviembre de 2026. Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y terminos se documentan en `DATA_SOURCES.md` del repositorio de GitHub. La innovacion destacada de esta version es la incorporacion de pistas de evaluacion ParadoxBench-1 y la calibracion split-conformal para intervalos de prediccion, que eleva la cobertura nominal del 80 % en condiciones de lluvia del 54,7 % (v0.3) al 84,7 % (v0.4).

## Capacidades

- Prediccion de series temporales espacio-temporales: genera los próximos 12 pasos de flujo de tráfico a partir de una ventana de observaciones.
- Forecasting multivariante sobre 307 sensores del conjunto PEMS04.
- Intervalos de prediccion calibrados mediante split-conformal (cobertura nominal del 80 %).
- Evaluacion integrada en ParadoxBench-1 Track A.
- Capacidades de generacion de texto, codigo, vision, audio, tool calling o agentes: no disponibles (el modelo es exclusivamente numerico y de forecasting).
- Capacidades multilingues: no aplica.

## Casos de uso

- Prediccion de trafico en tiempo real en corredores urbanos: el modelo proyecta los próximos 12 pasos de flujo a partir de las lecturas de 307 sensores, adecuado para sistemas de gestion de trafico en el area de la bahia de San Francisco.
- Planificacion de rutas y estimacion de tiempos de llegada: los intervalos split-conformal permiten ofrecer al usuario bandas de confianza sobre la prediccion, utiles en navegadores y planificadores de viaje.
- Deteccion temprana de congestiones: la prediccion a 12 pasos permite activar alertas antes de que se materialice un atasco en un sensor concreto.
- Investigacion en modelos de mundo espacio-temporales: el modelo es un punto de partida reproducible (335.684 parametros, codigo abierto, hashes verificables) para comparar arquitecturas en ParadoxBench-1 Track A.
- Evaluacion de robustez frente a condiciones meteorologicas: la mejora de cobertura conformal en lluvia (54,7 % a 84,7 %) lo hace util en estudios de incertidumbre bajo condiciones adversas.
- Integracion en pipelines de simulacion de trafico: al ser un checkpoint PyTorch de 1,37 MB, puede cargarse en CPU y embeberse en simuladores o gemelos digitales sin requisitos de GPU.
- Benchmarking de metodos de calibracion conformal: la implementacion de split-conformal sirve como referencia para comparar tecnicas de intervalos de prediccion en series temporales.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ParadoxBench-1 Track A (test) | MAE | 19,21 (ensemble de 3 semillas; el fichero publicado es la semilla 0) |
| Cobertura conformal al 80 % en lluvia | Cobertura empirica | 84,7 % (v0.4) frente a 54,7 % (v0.3) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo no es linguistico. No hay comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el checkpoint ocupa 1,37 MB y el modelo tiene 335.684 parametros, por lo que cabe holgadamente en CPU y en cualquier GPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (incluso integradas) es suficiente. Funciona en CPU.
- Cabe en consumer GPU: si, en cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: carga directa con `torch.load` y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card referencia otros modelos de la misma serie (PWM-Dyn v0.4 PEMS08 como modelo #01 y PWM-Dyn v0.4 IMD Central India como modelo #03), pero no incluye sus metricas ni especificaciones para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.4 PEMS04 | 335.684 | no disponible | MAE 19,21 (ParadoxBench-1 Track A) | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.4 PEMS08 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.4 IMD Central India | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado especificamente sobre PEMS04 (307 sensores del area de la bahia de San Francisco, enero-febrero de 2018); su generalizacion a otras redes de sensores o periodos no esta documentada.
- Horizonte corto: solo predice 12 pasos hacia delante.
- Sin datos de entrenamiento incluidos en el repositorio; las fuentes y terminos estan en `DATA_SOURCES.md`, lo que limita la reproducibilidad completa del pipeline de datos.
- La arquitectura no se describe en la model card; hay que consultar el repositorio de GitHub y la clave `ck['cfg']` del checkpoint.
- El MAE reportado (19,21) corresponde a un ensemble de 3 semillas, mientras que el fichero publicado es solo la semilla 0; el rendimiento individual de la semilla 0 no se detalla.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de entrenamiento (condiciones meteorologicas extremas, incidentes viales).
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; revisar `CITATION.cff` para citacion correcta.
- El repositorio en Hugging Face figura con 0 descargas y 0 likes y un tamano de repo de 0.0 GB reportado, lo que puede indicar metricas no actualizadas; el fichero real pesa 1.369.177 bytes.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.4-pems04
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- ParadoxBench v0.4: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.4-paradoxbench/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (PEMS08): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4-pems08
- Modelo siguiente (IMD Central India): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4-imd_central_india
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio web: https://paradoxailab.com
