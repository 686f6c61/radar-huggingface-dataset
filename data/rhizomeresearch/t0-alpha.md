# RhizomeResearch/t0-alpha

## Resumen

t0-alpha es un modelo fundacional de series temporales desarrollado por The Forecasting Company, publicado originalmente en su repositorio de Hugging Face y redistribuido aqui en formato JAX/Equinox por RhizomeResearch como parte de la libreria Meristax. El modelo produce pronosticos probabilisticos multi-horizonte y opera de forma nativa sobre multiples covariables, lo que lo diferencia de aproximaciones univariantes mas simples. Esta es la primera iteracion publica del modelo T0 y se distribuye con licencia Apache 2.0.

La relevancia de esta ficha concreta reside en que el repositorio `RhizomeResearch/t0-alpha` no es el lanzamiento oficial, sino una conversion independiente de los pesos originales al layout de parametros de Meristax, una libreria de modelos multimodales escrita en JAX y Equinox. El checkpoint pesa 406,6 MB en safetensors y contiene 101.641.536 parametros totales. La model card advierte explicitamente de que el soporte de T0 en Meristax es experimental.

El modelo esta pensado para forecasting con contexto: recibe valores preprocesados de varias variables, una mascara por celda con el motivo del enmascaramiento, identificadores de agrupacion por muestra y un rol por variable (objetivo, historico o futuro). No es un modelo de lenguaje ni un modelo multimodal generalista, sino un transformer especializado en prediccion de series temporales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para series temporales (familia T0 de The Forecasting Company) |
| Parametros totales | 101.641.536 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32; la carga admite `dtype=` para otra precision) |
| Idiomas soportados | no aplica (modelo de series temporales, no linguistico) |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

T0 es un modelo fundacional basado en transformer disenado por The Forecasting Company para pronostico de series temporales con contexto. La arquitectura opera sobre una representacion por celdas de la forma variates × time, con cuatro entradas: `values` (float32, valores preprocesados de cada variable), `mask` (int8, motivo del enmascaramiento por celda), `group_ids` (int32, identificador de agrupacion por muestra) y `variate_type` (int32, rol de cada variable: objetivo, historico o futuro). Esta estructura permite manejar de forma nativa multiples covariables y horizontes de prediccion sin reformatear los datos en un formato univariante.

Los pesos redistribuidos en este repositorio se obtuvieron convirtiendo el checkpoint upstream `theforecastingcompany/t0-alpha` (revision `f8727c2357e0d81f1d9f56fe3aaac43068b5fc72`) desde un archivo Equimo 2.0.0 de `poiretclement/equimo` al layout de parametros JAX/Equinox de Meristax. La conversion verifica cada archivo descargado contra su digest SHA-256. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el paper de referencia es arXiv:2609.24559.

## Capacidades

- Pronostico probabilistico multi-horizonte de series temporales.
- Operacion nativa con multiples covariables y roles diferenciados por variable (objetivo, historico, futuro).
- Manejo de mascaras por celda con motivo de enmascaramiento, lo que permite datos incompletos o irregulares.
- Agrupacion de muestras mediante `group_ids` para controlar que series se procesan conjuntamente.
- Carga en precision alternativa y en acelerador mediante los argumentos `dtype=` y `device=` de Meristax.
- Ejecucion vectorizada por lotes mediante `jax.vmap` (el modelo recibe un ejemplo no batcheado).
- No dispone de capacidades de generacion de texto, codigo, vision ni tool calling; es un modelo exclusivamente de series temporales.

## Casos de uso

- Pronostico de demanda en retail: el modelo puede predecir ventas multi-horizonte por producto y tienda usando covariables como precio, promociones o estacionalidad, aprovechando su soporte nativo de multiples variables con roles historicos y futuros.
- Planificacion de capacidad en infraestructura: forecasting de metricas de carga (CPU, memoria, peticiones por segundo) con horizonte multiple para dimensionar recursos y anticipar saturaciones.
- Prediccion de series financieras: generacion de distribuciones probabilisticas de retorno o volumen a varios horizontes, util para gestion de riesgo cuando se necesita una medida de incertidumbre y no solo un punto estimado.
- Gestion energetica: pronostico de consumo electrico o generacion renovable incorporando covariables meteorologicas como variables futuras conocidas.
- Monitorizacion industrial y mantenimiento predictivo: prediccion de sensores de planta con datos faltantes o irregulares, aprovechando la mascara por celda para tratar huecos en la telemetria.
- Investigacion en modelos fundacionales de series temporales: el layout JAX/Equinox de Meristax permite integrar el modelo en pipelines de investigacion con diferenciacion automatica y aceleracion en TPU/GPU.
- Evaluacion comparativa de metodos de forecasting: al ser una conversion reproducible con verificacion SHA-256, sirve como referencia para replicar resultados del paper original en un stack JAX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 101,6 millones de parametros en float32, el checkpoint ocupa aproximadamente 406,6 MB; en memoria de trabajo con estados intermedios conviene reservar al menos 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente por tamano; para lotes grandes o `jax.vmap` sobre muchas series, se recomienda RTX 3090/4090, A100 o H100.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (GTX 1660 en adelante) puede alojar los pesos; el cuello de botella sera el tamano de lote y la longitud de las series.
- Aceleradores alternativos: al ser JAX/Equinox, el modelo puede ejecutarse en TPU sin cambios de codigo.
- Opciones de despliegue: la libreria Meristax (`meristax.timeseries.models.t0_alpha` o `meristax.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| t0-alpha (esta ficha) | 101.641.536 | no disponible | Apache 2.0 | safetensors (JAX/Equinox) | Hugging Face, conversion Meristax |
| theforecastingcompany/t0-alpha | no disponible | no disponible | Apache 2.0 | checkpoint original Equimo | Hugging Face (upstream oficial) |
| Otros modelos fundacionales de series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos competidores que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Esta distribucion es una conversion independiente de RhizomeResearch, no un lanzamiento oficial de The Forecasting Company; no implica respaldo de los autores originales.
- El soporte de T0 en Meristax esta marcado como experimental, por lo que la API y el comportamiento pueden cambiar.
- La licencia Apache 2.0 se hereda del modelo upstream y puede cambiar en origen; conviene consultar la version vigente antes de uso comercial. Los archivos `LICENSE` y `NOTICE` del repositorio recogen los terminos y la atribucion requerida.
- El modelo no es linguistico: no admite prompts en lenguaje natural ni genera texto; requiere datos preprocesados en el formato de cuatro tensores documentado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (en el sentido de pronosticos erroneos) ni limites de contexto; la evaluacion de calidad predictiva debe hacerse con datos propios.
- El modelo recibe un unico ejemplo no batcheado; el batching requiere `jax.vmap`, lo que anade complejidad de integracion frente a modelos con API de lote nativa.
- El checkpoint se distribuye en float32; el uso de `dtype=` para reducir precision no esta validado en la informacion disponible y podria afectar a la calidad del pronostico.
- La fecha de creacion del repositorio (2026-12-10) y el volumen de descargas y likes (cero) indican que se trata de una publicacion muy reciente y sin validacion comunitaria todavia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RhizomeResearch/t0-alpha
- Modelo upstream: https://huggingface.co/theforecastingcompany/t0-alpha
- Paper: https://arxiv.org/abs/2609.24559
- Codigo upstream de T0: https://github.com/theforecastingcompany/tfc-t0
- Licencia upstream: https://github.com/theforecastingcompany/tfc-t0/blob/main/LICENSE
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
