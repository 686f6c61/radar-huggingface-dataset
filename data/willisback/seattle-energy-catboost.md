# WillisBack/seattle-energy-catboost

## Resumen

Seattle energy catboost es un artefacto de machine learning compuesto por dos regresores CatBoost entrenados para predecir el consumo de energia anual y las emisiones de gases de efecto invernadero de edificios no residenciales de la ciudad de Seattle a partir de 17 caracteristicas morfologicas del inmueble. Lo desarrolla William Derue como proyecto de formacion del itinerario AI Engineer de OpenClassrooms (etapa P5, "Despliegue un modelo de Machine Learning"), con un cliente ficticio denominado Futurisys.

No es un modelo de lenguaje ni una red neuronal: es un par de modelos de gradient boosting sobre datos tabulares, con dos salidas numericas continuas (regresion multi-objetivo). Resuelve el problema de estimar el rendimiento energetico de un edificio antes de que la medicion oficial este disponible, ya que el inventario publico de Seattle se publica con uno o dos anos de retraso.

La relevancia es acotada y de caracter didactico: el repositorio contiene unicamente los pesos entrenados, mientras que el resto del sistema (API FastAPI, PostgreSQL, MLflow, Grafana, interfaz Gradio, CI/CD) reside en un repositorio GitHub aparte. La metrica de seleccion del proyecto es MedAPE, robusta frente a la fuerte asimetria de las variables objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles de decision (CatBoost, dos regresores independientes) |
| Parametros totales | no disponible (el numero de arboles y profundidad no se detalla en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada fija de 17 features por fila) |
| Tipos de cuantizacion | no disponible (CatBoost soporta exportacion a formato binario propio; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (no procesa texto libre; las features categoricas estan en ingles) |
| Licencia | MIT |
| Formato de pesos | formato nativo de CatBoost (libreria `catboost`); no se especifica si se incluye exportacion a ONNX u otros formatos |

## Arquitectura y entrenamiento

El modelo son dos regresores CatBoost entrenados de forma separada, uno para la energia anual (kBtu/ano) y otro para las emisiones (t CO2e/ano). CatBoost es una implementacion de gradient boosting sobre arboles de decision con soporte nativo para variables categoricas y valores faltantes, lo que aqui se aprovecha de forma explicita: las seis features categoricas con valor ausente se rellenan con la cadena "UNKNOWN" y las numericas se dejan como `NaN`.

Los datos provienen del dataset abierto Building Energy Benchmarking Data del Ayuntamiento de Seattle. El conjunto de entrenamiento son 1.668 filas del ano 2016, con split 80/20; el conjunto de test son 310 edificios de 2016 no vistos. Los anos 2017 a 2019 (238 edificios consultables) se usan como demostracion de generalizacion temporal, tras una capa de armonizacion de esquema porque esos anos usan nombres de columna y agrupaciones de tipo de edificio distintos. Quedan excluidos los edificios residenciales (`Multifamily*`) y cualquier fila con una feature obligatoria ausente.

El pretratamiento es minimo: no hay transformacion de features (ni logaritmos, ni ratios, ni imputacion), solo normalizacion del nombre de barrio y sustitucion de `NumberofBuildings == 0` por 1. Las dos variables objetivo si se entrenan sobre `log1p(y)` y la prediccion se revierte con `expm1` en inferencia. No se documenta uso de RLHF, DPO ni tecnicas de calibracion adicionales.

## Capacidades

- Regresion tabular multi-objetivo: predice simultaneamente consumo energetico anual y emisiones de GEI a partir de 17 features.
- Manejo nativo de variables categoricas de alta cardinalidad (tipo de edificio, uso principal, barrio) sin codificacion one-hot manual.
- Tolerancia nativa a valores faltantes en features numericas, sin imputacion previa.
- Modelado de hasta tres usos de suelo por edificio (uso principal, segundo y tercero, con sus superficies).
- Indicadores de presencia de gas natural y de vapor como features binarias.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo generativo.
- No procesa imagenes, audio ni lenguaje natural libre.

## Casos de uso

- Estimacion previa a la certificacion energetica: dado un edificio no residencial de Seattle con sus 17 features, el modelo devuelve un orden de magnitud de consumo y emisiones antes de que el inventario oficial se publique, lo que permite priorizar auditorias.
- Evaluacion de rehabilitaciones hipoteticas: simulando cambios en `YearBuilt`, superficies o usos, se puede comparar el impacto esperado en consumo y emisiones entre escenarios de reforma.
- Filtrado y triaje de carteras inmobiliarias: aplicar el modelo a un listado de edificios para identificar los candidatos con mayor consumo estimado y dirigir ahi los recursos de inspeccion.
- Analisis urbanistico por barrio: agregando predicciones por `Neighborhood` y `PrimaryPropertyType` se obtienen perfiles de intensidad energetica que apoyan decisiones de planificacion municipal.
- Integracion en un servicio de API: el repositorio GitHub del proyecto incluye un servicio FastAPI con PostgreSQL, MLflow y Grafana, de modo que el modelo se puede desplegar como endpoint de prediccion con trazabilidad de experimentos y supervision.
- Demostracion interactiva para formacion o validacion de stakeholders: la interfaz Gradio alojada en Hugging Face Spaces permite introducir las features de un edificio y ver la prediccion sin escribir codigo.
- Deteccion de anomalias en facturacion: comparar la prediccion con la medicion real de un edificio y marcar desviaciones grandes como candidatas a revision.

## Benchmarks y rendimiento

Evaluacion sobre el split de test de 2016 (310 edificios no vistos), en unidades reales:

| Objetivo | Modelo | R² | MAE | MedAE | MedAPE |
|---|---|---:|---:|---:|---:|
| Energia (kBtu/ano) | CatBoost | 0,236 | 5.171.124 | 857.047 | 35,0 % |
| Energia (kBtu/ano) | Kumo-Tabular (zero-shot) | 0,447 | 4.710.104 | 883.031 | 35,1 % |
| Emisiones (t CO2e/ano) | CatBoost | 0,106 | 146 | 19,0 | 43,7 % |
| Emisiones (t CO2e/ano) | Kumo-Tabular (zero-shot) | 0,207 | 137 | 24,2 | 48,3 % |

El propio autor advierte de que el R² bajo no debe leerse como fallo del modelo: la varianza esta dominada por unos pocos edificios extremos, y la metrica de seleccion del proyecto es MedAPE. Con un MedAPE del 35 % en energia, el error tipico es de un factor aproximado de 1,5. En emisiones, el MedAPE es del 43,7 %. Frente a Kumo-Tabular en modo zero-shot, CatBoost obtiene peor R² y MAE en energia, pero mejor MedAPE en ambas salidas y mejor MAE en emisiones.

## Requisitos de hardware

- Inferencia en CPU: CatBoost esta optimizado para CPU y este modelo, con 1.668 filas de entrenamiento y 17 features, es de tamano muy reducido; no requiere GPU.
- VRAM estimada: no aplica en la practica; el modelo cabe holgadamente en memoria RAM convencional (el repositorio ocupa 0,0 GB segun Hugging Face).
- GPU recomendadas: no aplica; no se documenta entrenamiento ni inferencia en GPU.
- Cabe en cualquier portatil de consumo: no se requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: libreria `catboost` en Python, servicio FastAPI (segun el repositorio GitHub del proyecto), interfaz Gradio en Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos tabulares.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo se espera latencia de milisegundos por fila en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | R² energia | MedAPE energia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Seattle energy catboost | CatBoost multi-objetivo | no disponible | no aplica | 0,236 | 35,0 % | MIT | Hugging Face |
| Kumo-Tabular | Modelo tabular (zero-shot) | no disponible | no aplica | 0,447 | 35,1 % | no disponible | citado en la model card |
| LightGBM / XGBoost | Gradient boosting | no disponible | no aplica | no disponible | no disponible | MIT / Apache 2.0 | ampliamente disponible |

La unica comparacion con datos publicados es frente a Kumo-Tabular en modo zero-shot. Frente a LightGBM o XGBoost no hay resultados en la informacion disponible, aunque son las alternativas naturales de la misma familia de algoritmos.

## Limitaciones y advertencias

- Rendimiento modesto: R² de 0,236 en energia y 0,106 en emisiones; el modelo da ordenes de magnitud, no valores aptos para verificar facturas.
- Ambito geografico restringido a Seattle y a edificios no residenciales; no cubre `Multifamily*` ni otras ciudades sin reentrenamiento.
- Entrenado solo con datos de 2016; los anos 2017 a 2019 se usan como demostracion y requieren armonizacion de esquema, lo que introduce riesgo de desviacion.
- Fuerte sensibilidad a edificios extremos: la MAE esta dominada por unos pocos inmuebles muy grandes, de ahi la eleccion de MedAPE como metrica.
- Riesgo de extrapolacion: al no haber transformado las features, valores fuera del rango de entrenamiento pueden producir predicciones poco fiables.
- Dependencia de la calidad de las 17 features: campos ausentes en categoricas se sustituyen por "UNKNOWN", lo que puede degradar la prediccion sin aviso.
- Licencia MIT, permisiva para uso comercial, pero el modelo es un proyecto de formacion con cliente ficticio; no hay validacion en produccion real documentada.
- No es un modelo de lenguaje: no admite entradas en texto libre, no soporta agentes ni tool calling, y no debe presentarse como tal.
- El repositorio contiene solo los pesos; el codigo de servicio, la base de datos y la supervision viven en el repositorio GitHub, por lo que el despliegue completo exige ese segundo repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WillisBack/seattle-energy-catboost
- Codigo fuente del proyecto: https://github.com/WillIsback/OC-AIE-P5-Deployez-un-modele-de-Machine-Learning
- Demo Gradio: https://willisback-seattle-energy-demo.hf.space
- Itinerario AI Engineer de OpenClassrooms: https://openclassrooms.com/fr/paths/1011-ai-engineer
- Dataset de origen (Seattle): https://data.seattle.gov/b/65db-xm6k
