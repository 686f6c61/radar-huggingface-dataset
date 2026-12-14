# paradoxailab/atlas-p

## Resumen

Atlas-P (physics decoder) es un modelo de prediccion de series temporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model (numero 48 de la serie, modelo 45 de 56 publicados). Su tarea concreta es predecir las siguientes 24 horas de concentracion de PM2.5 en estaciones de monitorizacion de calidad del aire en India, utilizando datos de la red CPCB (14 redes, 263 estaciones) procedentes del conjunto de Kaggle "Time Series Air Quality Data of India (2010-2023)".

El modelo tiene 978.507 parametros, una arquitectura de tipo physics decoder y se distribuye como un unico archivo PyTorch (`.pt`) de aproximadamente 3,9 MB que contiene los pesos, la configuracion de entrenamiento, los metadatos y los registros de resultados. Es relevante como ejemplo de modelado fisico aplicado a forecasting espacio-temporal, aunque su estado oficial es "not adopted": en validacion obtuvo 9.227 frente a 9.104 de la version de referencia, por lo que no fue adoptado en la serie.

Se trata de un modelo de nicho, experimental y de muy pequeno tamano, orientado a investigacion en prediccion de contaminacion atmosferica y no a tareas generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Physics decoder (red neuronal en PyTorch; detalles internos no disponibles) |
| Parametros totales | 978.507 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de prediccion de 24 horas sobre series horarias) |
| Tipos de cuantizacion | No disponible (pesos en precision original PyTorch) |
| Idiomas soportados | No aplica / no disponible (modelo numerico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`, state dict dentro de un diccionario con claves `meta`, `weights`, `results`, `cfg`) |

## Arquitectura y entrenamiento

Atlas-P es un "physics decoder" segun la model card, entrenado para la prediccion a 24 horas de PM2.5 en estaciones de la red CPCB de India. El archivo distribuido incluye el state dict de PyTorch (`ck["weights"]`), la configuracion de entrenamiento (`ck["cfg"]`), metadatos (`ck["meta"]`) y los registros de resultados (`ck["results"]`). El codigo de arquitectura reside en el repositorio GitHub del proyecto (paradoxailab/paradox-world-model), no en la model card.

El entrenamiento se realizo el 15 de noviembre de 2026 en el entorno de Kaggle `atlas-indiap-s400`, y el modelo se publico el 17 de noviembre de 2026. Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y terminos se documentan en `DATA_SOURCES.md` del repositorio GitHub. No se dispone de informacion sobre numero de tokens, composicion del dataset, tecnicas de regularizacion ni procesos de RLHF/DPO (no aplicables a este tipo de modelo). La innovacion tecnica declarada es precisamente el decodificador fisico, cuyo test resulto negativo en esta version.

## Capacidades

- Prediccion de series temporales: genera las siguientes 24 horas de PM2.5 por estacion.
- Modelado espacio-temporal: entrenado sobre 14 redes y 263 estaciones de India.
- Inferencia en PyTorch: carga mediante `torch.load` y `huggingface_hub.hf_hub_download`.
- Reproducibilidad: el checkpoint incluye configuracion, metadatos y registros de resultados.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni tool calling.
- No dispone de modo de razonamiento ni etiquetas think.
- No es multilingue en sentido linguistico: opera sobre datos numericos.

## Casos de uso

- Prediccion operativa de calidad del aire: el modelo estima PM2.5 a 24 horas en estaciones CPCB, util para sistemas de alerta temprana en ciudades indias con red de monitorizacion.
- Investigacion en modelos fisicos aplicados a forecasting: sirve como baseline experimental para comparar decodificadores fisicos frente a modelos puramente estadisticos.
- Evaluacion de arquitecturas ligeras: con menos de 1 millon de parametros, es adecuado para estudiar el equilibrio entre coste computacional y precision en series espacio-temporales.
- Integracion en pipelines de datos de Kaggle: el formato `.pt` y la carga via `hf_hub_download` facilitan su uso en notebooks y entornos de analisis.
- Analisis de redes de sensores: permite estudiar correlaciones entre estaciones y redes (14 redes, 263 estaciones) en la prediccion a corto plazo.
- Docencia y prototipado: su tamano reducido (3,9 MB) y su licencia Apache-2.0 lo hacen apto para ejercicios de forecasting con datos reales de contaminacion.
- Reproduccion de experimentos: al incluir `cfg` y `results` en el checkpoint, facilita la replicacion de resultados negativos y el analisis de por que no se adopto.

## Benchmarks y rendimiento

| Metrica | Atlas-P | Referencia (version previa) |
|---|---|---|
| Validacion (error, unidad no especificada) | 9.227 | 9.104 |
| Estado | No adoptado | Adoptado |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El unico dato registrado es la comparacion de validacion indicada en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 3,9 MB y el modelo tiene 978.507 parametros.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `hf_hub_download`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera inferencia en milisegundos en CPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Atlas-P (physics decoder) | 978.507 | Forecasting PM2.5 24 h | No disponible | Apache-2.0 | No adoptado (validacion 9.227) |
| Atlas v1.4n (neighbours only) | No disponible | Forecasting PM2.5 | No disponible | No disponible | Version previa de la serie (#47) |
| Atlas S2 (3M parameters) | 3.000.000 | Forecasting | No disponible | No disponible | Version siguiente de la serie (#49) |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado "not adopted": el modelo no supero a la version de referencia en validacion (9.227 frente a 9.104), por lo que no debe usarse como modelo principal en produccion.
- Ambito geografico restringido: entrenado exclusivamente con datos de India (CPCB, 14 redes, 263 estaciones); su generalizacion a otras regiones no esta validada.
- Horizonte limitado: solo predice las siguientes 24 horas de PM2.5.
- Datos de entrenamiento no incluidos: las fuentes y terminos estan en `DATA_SOURCES.md`; es responsabilidad del usuario verificar el cumplimiento de las condiciones de uso de los datos originales de Kaggle.
- Sin informacion sobre sesgos, alucinacion o robustez ante datos fuera de distribucion.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se distribuye sin garantias y en estado experimental.
- No es un modelo de lenguaje: no soporta tareas de texto, codigo ni dialogos.
- La carga del checkpoint utiliza `weights_only=False`, lo que implica ejecutar codigo potencialmente no seguro; debe hacerse solo con archivos de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-p
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Version previa (#47 Atlas v1.4n): https://huggingface.co/PARADOXAIlabs/atlas-v1.4n
- Version siguiente (#49 Atlas S2): https://huggingface.co/PARADOXAIlabs/atlas-scale-3m
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del laboratorio: https://paradoxailab.com
