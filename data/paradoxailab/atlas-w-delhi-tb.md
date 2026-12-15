# paradoxailab/atlas-w-delhi-tb

## Resumen

Atlas-W Delhi (T-B, real forecasts) es un modelo de prediccion de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo numero 51 de 56 publicados. Su tarea es predecir las proximas 24 horas de concentracion de PM2.5 en estaciones de monitorizacion de la calidad del aire en Delhi (India), combinando observaciones historicas con predicciones meteorologicas de ECMWF obtenidas el dia anterior.

El modelo tiene 985.216 parametros por checkpoint y se distribuye como un fichero PyTorch de 7,9 MB que contiene dos checkpoints (B y C, identicos en este fichero) correspondientes a las etapas de entrenamiento registradas para esta version. La relevancia de esta version radica en que confirma que la mejora aportada por las variables meteorologicas se mantiene cuando se utilizan predicciones meteorologicas reales en lugar de datos perfectos: MAE de 28,19 frente a 31,27 del modelo sin meteorologia (-9,85%, p = 0,0009).

Se trata de un modelo muy especializado, de proposito especifico y tamano minimo, orientado a forecasting espaciotemporal de calidad del aire, no a tareas generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting espaciotemporal; codigo en el repositorio GitHub del autor) |
| Parametros totales | 985.216 por checkpoint; el fichero contiene 2 checkpoints (B y C, identicos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de prediccion de 24 horas) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision nativa) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt, state dict dentro de un diccionario con claves meta, weights, results y cfg) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna; indica que el codigo de arquitectura de esta version esta en el repositorio GitHub del autor y que la configuracion de entrenamiento se almacena en el propio fichero bajo la clave `cfg`. Dado el tamano (985.216 parametros) y la tarea, se trata de una red neuronal pequena de forecasting espaciotemporal orientada a series horarias de PM2.5 en 39 estaciones de Delhi.

Los datos de entrenamiento provienen de los informes horarios de calidad del aire de Delhi (OpenCity, 39 estaciones continuas de CPCB) y de predicciones meteorologicas de ECMWF del dia anterior via Open-Meteo (previous runs). El entrenamiento se realizo el 2026-11-16 en Kaggle (run atlas-tb-s320) y se libero el 2026-11-17. La evaluacion se realizo sobre el invierno de Delhi 2024-25 con 3 semillas (stage B), comparando el modelo con meteorologia frente a la variante Atlas sin meteorologia. No se especifica el numero de tokens ni el regimen de optimizacion, ni si hubo tecnicas de regularizacion adicionales mas alla de las mencionadas en la serie.

## Capacidades

- Prediccion de las proximas 24 horas de PM2.5 en estaciones de monitorizacion de Delhi.
- Forecasting espaciotemporal multivariante sobre 39 estaciones continuas.
- Incorporacion de variables meteorologicas externas (predicciones ECMWF del dia anterior).
- Comparativa interna con la variante sin meteorologia (Atlas base) mediante resultados registrados en el propio fichero.
- Evaluacion reproducida con 3 semillas y prueba estadistica reportada (p = 0,0009).
- No soporta tool calling, agentes, generacion de texto, codigo, vision ni capacidades multilingues.

## Casos de uso

- Prediccion operativa de calidad del aire en Delhi: el modelo genera las proximas 24 horas de PM2.5 por estacion, lo que permite a gestores ambientales y ciudadanos anticipar episodios de contaminacion extrema en invierno, periodo critico en la region.
- Sistemas de alerta temprana: integrado en un pipeline horario que consume las predicciones ECMWF del dia anterior y emite alertas cuando la concentracion prevista supera umbrales regulatorios.
- Planificacion de salud publica: los hospitales y autoridades sanitarias pueden usar las predicciones para dimensionar recursos en episodios de alta contaminacion, dado que el MAE de 28,19 microgramos por metro cubico es el mejor reportado en la serie con meteorologia real.
- Investigacion sobre el impacto meteorologico en la calidad del aire: la comparativa registrada (MAE 28,19 frente a 31,27 sin meteorologia) sirve como evidencia cuantitativa del valor predictivo de las variables meteorologicas en este dominio.
- Validacion de modelos de contaminacion atmosferica: el modelo puede actuar como baseline ligero (menos de 1 millon de parametros) para comparar con modelos fisicos o de mayor tamano en estudios academicos.
- Despliegue en entornos con recursos muy limitados: al ocupar 7,9 MB y ejecutarse en CPU, es viable en dispositivos edge o en cuadernos de investigacion sin GPU, lo que facilita su uso en laboratorios con poca infraestructura.

## Benchmarks y rendimiento

| Metrica | Atlas-W Delhi (con meteorologia) | Atlas sin meteorologia | Diferencia |
|---|---|---|---|
| MAE (invierno Delhi 2024-25, stage B, 3 semillas) | 28,19 | 31,27 | -9,85% (p = 0,0009) |

No se han publicado resultados adicionales de benchmarks (por ejemplo, RMSE, MAPE o comparativas con modelos externos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el fichero pesa 7,9 MB y el modelo tiene menos de 1 millon de parametros por checkpoint.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `map_location="cpu"`), descarga via `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-W Delhi (T-B) | 985.216 por checkpoint | 24 horas | MAE 28,19 (invierno Delhi 2024-25) | Apache-2.0 | Hugging Face (paradoxailab/atlas-w-delhi-tb) |
| Atlas W10r (#53, mismo autor) | 10M + meteorologia, regularizado | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face (PARADOXAIlabs/atlas-w10r) |
| Atlas-5K v1 (#55, mismo autor) | no disponible | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face (PARADOXAIlabs/atlas-5k-v1) |
| Modelos externos de forecasting de calidad del aire | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos externos de la misma categoria.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice PM2.5 en estaciones de Delhi; no es transferible sin reentrenamiento a otras ciudades, contaminantes u horizontes temporales.
- El fichero contiene dos checkpoints (B y C) identicos, lo que puede generar confusion al seleccionar pesos; la model card lo advierte explicitamente.
- Los datos de entrenamiento no se incluyen en el repositorio; solo se documentan sus fuentes y terminos en DATA_SOURCES.md, lo que limita la reproducibilidad completa.
- El resultado reportado (MAE 28,19) corresponde a una unica region y temporada (invierno de Delhi 2024-25) con 3 semillas; no hay validacion en otras regiones o periodos.
- No se documentan sesgos especificos, pero al depender de estaciones CPCB y predicciones ECMWF, el rendimiento puede degradarse si la cobertura de estaciones o la calidad de las predicciones meteorologicas cambia.
- No hay informacion sobre calibracion de incertidumbre ni intervalos de prediccion.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero se recomienda citar segun CITATION.cff.
- El modelo no es un modelo de lenguaje: no admite prompts en lenguaje natural ni generacion de texto; la interfaz es numerica via PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paradoxailab/atlas-w-delhi-tb
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- README del proyecto Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#53 Atlas W10r): https://huggingface.co/PARADOXAIlabs/atlas-w10r
- Modelo siguiente (#55 Atlas-5K v1): https://huggingface.co/PARADOXAIlabs/atlas-5k-v1
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
