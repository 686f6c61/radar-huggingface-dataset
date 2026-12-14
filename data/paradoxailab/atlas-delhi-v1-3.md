# paradoxailab/atlas-delhi-v1.3

## Resumen

Atlas-Delhi v1.3 es un modelo de forecasting de series temporales espaciotemporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de la serie Paradox World Model, concretamente el modelo 39 de 56 publicados (numeracion de serie 01-59). Su tarea concreta es predecir las siguientes 24 horas de PM2.5 en estaciones de monitorizacion de la calidad del aire en Delhi, India. Se trata de un modelo pequeno (967.632 parametros por checkpoint) orientado a un dominio muy especifico, no a proposito general.

El modelo se entrena en dos fases: primero con datos de pre-entrenamiento de la red CPCB de toda India (14 redes, 263 estaciones, del dataset de Kaggle "Time Series Air Quality Data of India (2010-2023)") y despues con datos de Delhi (39 estaciones continuas de calidad del aire de CPCB, del dataset OpenCity "Delhi Hourly Air Quality Reports"). El checkpoint publicado obtiene un MAE de 28.91 / 25.56 en la evaluacion League v2.0, superando a Moirai 2.0 (30.50) en un 5.2%.

Es relevante porque demuestra que modelos de menos de un millon de parametros, entrenados con datos regionales especificos y en dos fases (pre-entrenamiento nacional y ajuste local), pueden superar a modelos fundacionales de series temporales mucho mayores en tareas de pronostico de contaminacion atmosferica. La licencia Apache-2.0 facilita su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (codigo en repositorio GitHub del autor; configuracion almacenada en `ck['cfg']` del checkpoint) |
| Parametros totales | 967.632 por checkpoint (2 checkpoints en el archivo, B y C, identicos) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible (horizonte de prediccion: 24 horas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de series temporales; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, state dict; 7.830.751 bytes) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la model card ni en la informacion proporcionada; el codigo de la version esta en el repositorio GitHub de ParadoxAI Lab y la configuracion de entrenamiento se guarda dentro del propio archivo (`ck['cfg']`). El modelo pertenece a la familia Atlas, orientada a forecasting espaciotemporal.

El entrenamiento se realizo en dos etapas registradas para esta version: pre-entrenamiento sobre el resto de India (14 redes, 263 estaciones CPCB, datos de 2010-2023) y posterior ajuste sobre Delhi (39 estaciones continuas de calidad del aire). El entrenamiento se ejecuto el 2026-11-13 en Kaggle (run `atlas-v13-s320`) y el modelo se publico el 2026-11-17. No se indica el numero de tokens ni la composicion exacta del dataset, ni si hubo tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). El archivo contiene dos checkpoints (B y C) que son identicos, segun la propia model card.

## Capacidades

- Prediccion de las siguientes 24 horas de PM2.5 en estaciones de monitorizacion de calidad del aire.
- Forecasting de series temporales espaciotemporales con modelado de dependencias entre estaciones.
- Pre-entrenamiento transferible desde redes nacionales (India) a ajuste local (Delhi).
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico, no soporta tool calling ni agentes.
- No soporta vision, audio ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode).

## Casos de uso

- Prediccion horaria de PM2.5 en Delhi: el modelo genera pronosticos a 24 horas para las 39 estaciones continuas, lo que permite a los gestores de calidad del aire emitir alertas tempranas con un horizonte util para la poblacion.
- Sistemas de alerta sanitaria: integrado en un panel municipal, el pronostico de PM2.5 a 24 horas sirve para activar recomendaciones de salud publica (mascarillas, restriccion de actividad exterior) con antelacion.
- Gestion de trafico y restricciones temporales: con la prediccion de contaminacion se pueden planificar restricciones de circulacion o recomendaciones de teletrabajo en funcion de los niveles previstos.
- Investigacion en contaminacion atmosferica: el modelo sirve como baseline regional para comparar tecnicas de forecasting espaciotemporal en un dominio concreto y con datos publicos de CPCB.
- Evaluacion de modelos fundacionales: al superar a Moirai 2.0 en el benchmark League v2.0, se puede usar como referencia para validar modelos de series temporales generales en datos de calidad del aire.
- Planificacion de redes de monitorizacion: al modelar dependencias entre estaciones, los pronosticos ayudan a evaluar que estaciones aportan mas informacion y donde ampliar la red.
- Prototipado en entornos con recursos limitados: con menos de un millon de parametros por checkpoint, el modelo se ejecuta en CPU y en cualquier GPU consumer, lo que facilita despliegues en ayuntamientos o laboratorios con infraestructura modesta.

## Benchmarks y rendimiento

| Modelo | Metrica | Resultado |
|---|---|---|
| Atlas-Delhi v1.3 | League v2.0 MAE | 28.91 / 25.56 |
| Moirai 2.0 | League v2.0 MAE | 30.50 |

Atlas-Delhi v1.3 supera a Moirai 2.0 en un 5.2% segun la model card. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo de forecasting de series temporales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo pesa 7,8 MB en disco y tiene 967.632 parametros por checkpoint.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`), descarga via `huggingface_hub`. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / horizonte | Rendimiento (League v2.0 MAE) | Licencia |
|---|---|---|---|---|---|
| Atlas-Delhi v1.3 | 967.632 | Forecasting PM2.5 24 h | 24 h | 28.91 / 25.56 | Apache-2.0 |
| Moirai 2.0 | No disponible | Forecasting de series temporales general | No disponible | 30.50 | No disponible |
| Atlas v1.3 (pre-training India) | No disponible | Pre-entrenamiento en 13 redes | No disponible | No disponible | Apache-2.0 |

La comparativa directa disponible es con Moirai 2.0, un modelo fundacional de series temporales de proposito general. Atlas-Delhi v1.3, siendo mucho mas pequeno y especializado en un dominio concreto, obtiene un MAE un 5.2% inferior. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice PM2.5 a 24 horas en estaciones de Delhi; no es extrapolable a otras variables ni regiones sin reentrenamiento.
- El archivo contiene dos checkpoints (B y C) que son identicos, por lo que no aporta diversidad de ensamblado.
- No se detalla la arquitectura en la model card; para reproducir o modificar el modelo hay que consultar el repositorio GitHub del autor.
- Los datos de entrenamiento no se incluyen en el repositorio; solo se indican sus fuentes y terminos en `DATA_SOURCES.md`.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero si existe riesgo de pronosticos poco fiables en condiciones atmosfericas extremas o no vistas durante el entrenamiento.
- No se especifican sesgos conocidos ni limitaciones de contexto (no aplica contexto textual).
- Licencia Apache-2.0: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta; el ecosistema de soporte y la comunidad son minimos.
- La fecha de creacion (2026-11-18) y de entrenamiento (2026-11-13) son posteriores a la fecha actual de referencia; conviene verificar la vigencia de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-delhi-v1.3
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro de la version (atlas/README.md): https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos (DATA_SOURCES.md): https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion (CITATION.cff): https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#41 Atlas v1.3 pre-training): https://huggingface.co/PARADOXAIlabs/atlas-india-v1.3-pretrain
- Modelo siguiente (#43 Atlas-W v0): https://huggingface.co/PARADOXAIlabs/atlas-w-v0
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del laboratorio: https://paradoxailab.com
