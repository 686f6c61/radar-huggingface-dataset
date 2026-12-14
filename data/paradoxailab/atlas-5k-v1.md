# paradoxailab/atlas-5k-v1

## Resumen

Atlas-5K v1 es un modelo de prediccion de series temporales espacio-temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model. Su tarea concreta es pronosticar las proximas 24 horas de cinco variables meteorologicas —temperatura, punto de rocío, direccion del viento, velocidad del viento y presion a nivel del mar— en estaciones meteorologicas. Es el modelo 52 de 56 de la serie y se entrenó sobre WEATHER-5K (ICML 2026), un conjunto con 5.672 estaciones meteorologicas globales con datos horarios de 2014 a 2023.

Con menos de un millon de parametros (968.672), el modelo es extremadamente compacto y esta pensado para forecasting meteorologico de corto plazo a escala global, no como un LLM. Su relevancia radica en que iguala en error de temperatura y punto de rocío a PhysicsFormer (19,3M parametros), un modelo veinte veces mayor, segun las reglas de evaluacion pre-registradas del benchmark. Se distribuye como un checkpoint PyTorch (`.pt`) bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para forecasting espacio-temporal (clase `Atlas` del repositorio paradox-world-model; detalles internos no disponibles) |
| Parametros totales | 968.672 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada con ventana temporal y 32 estaciones; longitud exacta no especificada) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precision original) |
| Idiomas soportados | No aplica (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`), archivo `55_atlas-5k_v1_weather5k.pt` (3.942.805 bytes) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Atlas de ParadoxAI Lab y se construye con la clase `Atlas` del repositorio `paradox-world-model`. La salida tiene forma `[batch, 32 estaciones, 24 horas, 5 variables, 3 cuantiles]`, lo que indica un modelo probabilistico con prediccion por cuantiles (la mediana `q[..., 1]` es el pronostico). La arquitectura interna exacta (tipo de bloque, mecanismo de atencion o convolucion, etc.) no esta detallada en la informacion disponible.

El entrenamiento se realizo el 2026-11-16 en un run de Kaggle denominado `atlas-w5k-atlas1m-h24`, sobre el dataset WEATHER-5K (5.672 estaciones, datos horarios 2014-2023). El paper asociado es "Grow, Don't Restart" (preprint en el repositorio), lo que sugiere una metodologia de crecimiento progresivo del modelo en lugar de reentrenamiento desde cero. No se especifica el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Pronostico meteorologico a 24 horas de temperatura, punto de rocío, velocidad del viento, direccion del viento y presion a nivel del mar.
- Prediccion probabilistica mediante cuantiles (3 cuantiles por variable y horizonte).
- Forecasting espacio-temporal multiestacion: procesa simultaneamente 32 estaciones con informacion geografica (`geo`) y variables estaticas (`static`).
- Entrada multimodal de features: variables conocidas (`yc`), mascaras (`mc`), variables desconocidas (`uc`), variables futuras conocidas (`uf`), geografia (`geo`) y estaticas (`static`).
- No soporta tool calling, agentes, generacion de texto ni capacidades linguisticas: es un modelo numerico de series temporales.
- No dispone de modo de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Prediccion meteorologica operativa a corto plazo: el modelo genera pronosticos de 24 horas para 5 variables en 32 estaciones simultaneamente, adecuado para alimentar paneles de prevision local con bajo coste computacional.
- Rellenado de series historicas (imputacion): al predecir 24 horas hacia delante con cuantiles, puede usarse para reconstruir huecos en registros horarios de estaciones con datos faltantes.
- Control de riesgo agricola: la prediccion de temperatura, punto de rocío y viento a 24 horas permite anticipar heladas o condiciones de rocio que afectan a cultivos, con la incertidumbre cuantificada por los cuantiles.
- Gestion de energia renovable: la velocidad y direccion del viento a 24 horas son entradas directas para estimar generacion eolica a corto plazo en parques cercanos a las estaciones.
- Aviacion y operaciones de campo: la presion a nivel del mar y el viento a 24 horas sirven para planificacion de operaciones en aerodromos y logistica exterior.
- Investigacion en modelos del mundo: al ser un checkpoint pequeno con resultados registrados y reglas pre-registradas, sirve como linea base reproducible para comparar metodos de forecasting espacio-temporal.
- Integracion en pipelines de investigacion climatica: su tamano (menos de 1M de parametros) permite ejecutarlo en CPU y desplegarlo en entornos con recursos muy limitados para experimentos a gran escala sobre las 5.672 estaciones.

## Benchmarks y rendimiento

Resultados registrados en el test de WEATHER-5K (ano 2023), metrica MAE:

| Variable | MAE Atlas-5K v1 | Referencia PhysicsFormer (19,3M) |
|---|---|---|
| Temperatura (T) | 1,553 | Igualado segun la model card |
| Punto de rocío (Td) | 1,596 | Igualado segun la model card |
| Velocidad del viento (WS) | 1,228 | No disponible |
| Direccion del viento (WD) | 56,46 | No disponible |
| Presion a nivel del mar (SLP) | 1,664 | No disponible |

Segun la model card, el modelo esta "a la altura" de PhysicsFormer (19,3M) en T y Td y "no supera a ninguno bajo las reglas pre-registradas". No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 3,94 MB en disco y el modelo tiene 968.672 parametros, por lo que cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y la clase `Atlas` del repositorio GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-5K v1 | 968.672 | Forecasting meteorologico 24 h, 5 variables | No disponible | Apache-2.0 | Hugging Face + GitHub |
| PhysicsFormer | 19,3M | Forecasting meteorologico (referencia del benchmark) | No disponible | No disponible | No disponible |
| Atlas-W Delhi (serie #54) | No disponible | Forecasting real en Delhi | No disponible | Apache-2.0 | Hugging Face |
| Atlas-5K v2a (serie #56) | No disponible | Version posterior de la familia Atlas-5K | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo muy especializado: solo predice 5 variables meteorologicas a 24 horas en estaciones; no es un modelo de proposito general ni un LLM.
- Horizonte limitado a 24 horas y a 32 estaciones por inferencia; no se documenta soporte para horizontes mayores.
- Segun la propia model card, no supera a PhysicsFormer bajo las reglas pre-registradas; su ventaja es el tamano (20 veces menor), no la precision.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de entrenamiento (estaciones o periodos no representados en WEATHER-5K).
- Los datos de entrenamiento no se incluyen en el repositorio; solo se enlazan sus fuentes y terminos en `DATA_SOURCES.md`, lo que limita la reproducibilidad completa.
- La carga requiere clonar el repositorio GitHub y usar la clase `Atlas`; no hay un pipeline estandar de Hugging Face (`transformers`) para este checkpoint.
- El checkpoint se carga con `weights_only=False`, lo que implica riesgos de seguridad si se usan archivos de origen no confiable.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos de las fuentes de datos en `DATA_SOURCES.md` para uso derivado.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-5k-v1
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- README de la serie Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Paper "Grow, Don't Restart": https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/paper4/Atlas5K_growth_preprint.pdf
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#54): https://huggingface.co/PARADOXAIlabs/atlas-w-delhi-tb
- Modelo siguiente (#56): https://huggingface.co/PARADOXAIlabs/atlas-5k-v2a
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del autor: https://paradoxailab.com
