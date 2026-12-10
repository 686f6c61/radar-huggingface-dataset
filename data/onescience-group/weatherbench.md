# OneScience-Group/WeatherBench

## Resumen
WeatherBench es un repositorio de reproduccion tecnica del benchmark homonimo publicado en el articulo "WeatherBench: A Benchmark Data Set for Data-Driven Weather Forecasting" (arXiv:2002.00469), propuesto originalmente por equipos de la Universidad Tecnica de Munich, ECMWF, la Universidad de Estocolmo, la Universidad de Washington y la Universidad de Toronto. El repositorio, mantenido por OneScience-Group, no contiene un modelo de lenguaje generativo, sino una implementacion en PyTorch de la red neuronal convolucional de cinco capas descrita en el paper, orientada a la evaluacion de prediccion meteorologica global a medio plazo.

El modelo predice las variables Z500 (geopotencial a 500 hPa) y T850 (temperatura a 850 hPa) sobre una rejilla global de 32x64 puntos, de forma directa o iterativa con pasos de seis horas, y se compara contra lineas base como persistencia, climatologia, regresion lineal y el modelo operativo IFS del ECMWF. La relevancia actual reside en que proporciona un pipeline reproducible de entrenamiento, inferencia y evaluacion con metricas ponderadas por latitud (RMSE y ACC), ademas de soporte para entrenamiento distribuido con `torchrun` en GPUs y aceleradores DCU.

El repositorio se distribuye bajo licencia Apache 2.0 y esta etiquetado para el dominio de ciencias de la Tierra dentro del ecosistema OneScience. No es un modelo conversacional ni soporta generacion de texto, tool calling ni razonamiento multi-paso; su ambito es exclusivamente la evaluacion de pronostico meteorologico.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CNN totalmente convolucional de cinco capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.pt`) |
| Framework | PyTorch |
| Rejilla de salida | 32x64 (latitud x longitud) |
| Variables objetivo | Z500 y T850 |
| Niveles de presion en el dataset | 13 |
| Periodo de datos ERA5 | 1979-2018 |
| Horizonte de evaluacion | 3 y 5 dias (rollouts de 12 y 20 pasos de 6 h) |

## Arquitectura y entrenamiento
La arquitectura implementada es una CNN totalmente convolucional de cinco capas que opera sobre campos globales en una rejilla de 32x64. El modelo puede generar predicciones de forma directa o iterativa, aplicando pasos sucesivos de seis horas con condiciones de contorno periodicas en la direccion de longitud. La optimizacion se realiza minimizando el error cuadratico medio (MSE) sobre las variables Z500 y T850, y el repositorio verifica el entrenamiento tanto en modo monoproceso como en modo DDP con dos procesos mediante `torchrun`.

Los datos de referencia del benchmark original son el reanálisis ERA5 del periodo 1979-2018, con campos globales multirresolucion y 13 niveles de presion. El repositorio incluye un script de generacion de datos sinteticos (`scripts/fake_data.py`) que preserva la estructura de Z500 y T850 en la rejilla 32x64 y el protocolo iterativo de seis horas, lo que permite validar el pipeline completo sin descargar el dataset real. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento (no aplica en este dominio), la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO, que no tienen sentido en este contexto.

## Capacidades
- Prediccion de campos meteorologicos globales de Z500 y T850 a 3 y 5 dias.
- Generacion de rollouts iterativos de 12 y 20 pasos con paso temporal de seis horas.
- Aplicacion de condiciones de contorno periodicas en longitud durante la inferencia.
- Calculo de metricas de evaluacion ponderadas por latitud: RMSE y ACC.
- Comparacion contra lineas base de persistencia, climatologia, regresion lineal e IFS.
- Entrenamiento distribuido multi-GPU y multi-DCU mediante `torchrun`.
- Ejecucion en CPU para validacion de conectividad con la configuracion de muestra pequena por defecto.
- Soporte de aceleradores DCU con DTK 25.04.2 o version compatible.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso
- Evaluacion de pronostico a medio plazo: el modelo permite calcular RMSE y ACC ponderados por latitud para Z500 y T850 a 3 y 5 dias, lo que sirve para medir la calidad de arquitecturas data-driven frente a lineas base establecidas.
- Comparacion con lineas base climatologicas: al reproducir persistencia y climatologia en el mismo pipeline, se pueden establecer referencias cuantitativas antes de proponer nuevos modelos convolucionales o transformer en el dominio meteorologico.
- Validacion de pipelines de entrenamiento distribuido: el script `torchrun` con dos procesos permite verificar que una configuracion DDP converge correctamente antes de escalar a clusters mayores con GPUs o DCUs.
- Prototipado rapido con datos sinteticos: `scripts/fake_data.py` genera campos sinteticos en la rejilla 32x64 que permiten depurar el codigo de entrenamiento, inferencia y evaluacion sin depender de la descarga completa de ERA5.
- Reproducibilidad de resultados academicos: investigadores que necesiten replicar las cifras del paper original pueden usar este repositorio como punto de partida verificable, con checkpoints guardados en `result/checkpoints/weatherbench_cnn.pt`.
- Docencia y formacion en ciencias de la Tierra computacionales: el pipeline completo (datos, entrenamiento, inferencia, metricas y visualizacion) es un ejemplo autocontenido para ensenar pronostico meteorologico con aprendizaje profundo.
- Integracion en plataformas OneScience/ModelScope: el repositorio esta preparado para ejecutarse dentro del ecosistema OneScience, lo que facilita su uso en entornos gestionados de investigacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (RMSE y ACC ponderados por latitud para Z500 y T850 a 3 y 5 dias) y menciona comparaciones contra persistencia, climatologia, regresion lineal e IFS, pero no incluye cifras numericas concretas de dichas comparaciones.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el modelo es una CNN de cinco capas sobre rejilla 32x64, por lo que la huella deberia ser muy reducida, pero no se documenta una cifra concreta.
- GPU recomendadas: se recomienda GPU o DCU; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada explicitamente, aunque el reducido tamano de la rejilla y la profundidad de la red sugieren que cabria en GPUs de consumo; no se aporta dato oficial.
- CPU: soportada para validacion de conectividad con la configuracion de muestra pequena por defecto.
- Aceleradores DCU: requieren DTK 25.04.2 o version compatible recomendada por OneScience.
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) y `torchrun` para multi-proceso; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto / rejilla | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherBench (OneScience-Group) | CNN convolucional para prediccion meteorologica | no disponible | rejilla 32x64, 13 niveles de presion | Apache 2.0 | Hugging Face |
| IFS (ECMWF) | Modelo fisico operativo | no aplica | global, alta resolucion | propietaria / operativa | no publica como pesos abiertos |
| Persistencia / climatologia | Lineas base estadisticas | no aplica | rejilla WeatherBench | no aplica | implementadas en el propio benchmark |
| Regresion lineal | Linea base estadistica | no disponible | rejilla WeatherBench | no aplica | implementada en el benchmark |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe evaluarse con benchmarks de NLP.
- Solo predice dos variables (Z500 y T850) sobre una rejilla de baja resolucion (32x64); no cubre el conjunto completo de variables meteorologicas ni niveles de presion del reanálisis ERA5.
- El horizonte de evaluacion se limita a 3 y 5 dias; no se documenta comportamiento mas alla de ese rango.
- El repositorio es una reproduccion de ingenieria independiente, no el codigo oficial del paper; los resultados pueden diferir de los publicados originalmente.
- El paper, el codigo original de WeatherBench y los datos ERA5 estan sujetos a sus propias licencias y terminos, que pueden imponer restricciones adicionales al uso comercial aunque el repositorio sea Apache 2.0.
- La model card esta mayoritariamente en ingles y chino; la documentacion en castellano no esta disponible.
- No se documentan sesgos especificos, pero al entrenarse sobre ERA5 (1979-2018) el modelo hereda las limitaciones y sesgos del reanálisis en regiones con cobertura observacional escasa.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las predicciones pueden divergir rapidamente en rollouts largos sin validacion contra observaciones.
- No se especifican requisitos minimos de VRAM ni latencia, lo que dificulta planificar despliegues en produccion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/OneScience-Group/WeatherBench
- Paper WeatherBench: https://arxiv.org/abs/2002.00469
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills OneScience en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills OneScience en Gitee: https://gitee.com/onescience-ai/oneskills
