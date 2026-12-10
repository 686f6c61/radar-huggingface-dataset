# OneScience-Group/NNCAM-Stable

## Resumen

NNCAM-Stable es un modelo de parametrización neuronal para un modelo de circulación general (GCM) atmosférico: sustituye la física húmeda atmosférica y los procesos radiativos de CAM5.2 por redes neuronales, con el objetivo de permitir simulaciones climáticas acopladas estables durante varios años. Lo desarrollan equipos de la Universidad de Tsinghua y del Scripps Institution of Oceanography, y se documenta en el artículo publicado en *Geoscientific Model Development* (2022). El repositorio de Hugging Face es una reproducción de ingeniería independiente de las especificaciones públicas del modelo, no los pesos originales.

El modelo no es un LLM: es un emulador de parametrizaciones atmosféricas que, a partir de 122 entradas por columna atmosférica, predice 68 objetivos (tendencias de humedad y energía estática seca en 30 niveles verticales, más flujos radiativos). Su relevancia radica en que las parametrizaciones neuronales suelen desestabilizar las simulaciones acopladas a largo plazo; este trabajo demuestra que es posible mantener estabilidad multianual con redes entrenadas sobre datos de SPCAM.

El repositorio incluye código de entrenamiento, inferencia y evaluación, con soporte para GPU, DCU (aceleradores chinos) y CPU para validación de conectividad. No incluye pesos preentrenados listos para cargar: el archivo de pesos debe generarse entrenando con los datos de SPCAM enlazados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de parametrizacion (tres redes independientes: fisica humeda, radiacion y una tercera no detallada); no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 122 caracteristicas por columna) |
| Tipos de cuantizacion | no disponible (formato nativo PyTorch, sin cuantizacion documentada) |
| Idiomas soportados | en (documentacion y codigo; el modelo no procesa lenguaje) |
| Licencia | Apache 2.0 (repositorio); datos SPCAM y codigo original sujetos a sus propias licencias |
| Formato de pesos | PyTorch (.pt); no se incluyen pesos preentrenados en el repositorio |

## Arquitectura y entrenamiento

La arquitectura sustituye dos bloques de parametrizacion fisica de CAM5.2 (fisica humeda y radiacion) por redes neuronales entrenadas de forma supervisada sobre salidas de SPCAM (Super-Parameterized CAM). La entrada son 122 caracteristicas por columna atmosferica y la salida son 68 objetivos: 30 tendencias de humedad, 30 tendencias de energia estatica seca y 8 flujos radiativos (superficie y techo de la atmosfera). La model card menciona tres redes de parametrizacion independientes, pero no detalla la topologia interna (capas, anchuras, funciones de activacion) de cada una.

El entrenamiento usa dos anos de datos de SPCAM con 30 niveles verticales. El repositorio incluye un generador de datos sinteticos (`scripts/fake_data.py`) que preserva las dimensiones completas y las tres redes, pero reduce numero de muestras, anchura y epocas para validacion rapida. No se documenta en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO (no aplica en este dominio). Tampoco se detalla ninguna innovacion de decodificacion o atencion, al no ser un modelo generativo de texto.

## Capacidades

- Prediccion de tendencias de humedad en 30 niveles verticales (fisica humeda).
- Prediccion de tendencias de energia estatica seca en 30 niveles verticales.
- Emulacion de flujos radiativos: 8 flujos de superficie y techo de la atmosfera.
- Parametrizacion en linea dentro de CAM5.2 para simulaciones climaticas acopladas.
- Validacion de estabilidad en simulaciones multianuales.
- Entrenamiento multi-GPU mediante `torchrun`.
- Ejecucion en GPU, DCU (con DTK 25.04.2) y CPU para validacion de conectividad.
- Evaluacion con RMSE global y generacion de perfiles de salida y visualizaciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Emulacion de fisica humeda en GCM: el modelo sustituye el esquema de microfisica y conveccion de CAM5.2, prediciendo tendencias de humedad y energia estatica seca en 30 niveles; adecuado para acelerar simulaciones donde el coste de la fisica parametrizada es dominante.
- Emulacion radiativa: reemplaza el calculo de transferencia radiativa de CAM5.2 por inferencia neuronal de 8 flujos, reduciendo el coste computacional del bloque radiativo en cada paso temporal.
- Simulacion climatica multianual estable: permite validar que una GCM con parametrizaciones neuronales no diverge tras varios anos de integracion acoplada, un requisito previo para usar emuladores en produccion climatica.
- Investigacion de hibridacion fisica-ML: sirve como banco de pruebas para estudiar como las redes entrenadas fuera de linea se comportan en linea dentro de un modelo acoplado, incluyendo deriva y sesgos.
- Reproduccion y validacion de resultados cientificos: el repositorio permite regenerar datos sinteticos, reentrenar y comparar metricas RMSE con las del articulo original.
- Docencia y formacion en ciencias de la Tierra computacionales: el flujo completo (datos, entrenamiento, inferencia, evaluacion, visualizacion) es ejecutable en CPU con la configuracion de muestra pequena, lo que facilita practicas sin GPU.
- Integracion en pipelines de investigacion con aceleradores DCU: el soporte de DTK 25.04.2 permite desplegar el entrenamiento en infraestructura con aceleradores domesticos chinos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la evaluacion reporta RMSE global y genera una figura de perfil de salida, pero no incluye cifras numericas ni comparaciones con otros emuladores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del modelo no se documenta y los pesos no se incluyen en el repositorio.
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica que se recomienda GPU o DCU.
- Cabe en GPU de consumo: no disponible; al no conocerse el numero de parametros, no puede confirmarse. La configuracion de muestra pequena puede ejecutarse en CPU.
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`), entrenamiento multi-proceso con `torchrun`, paquete `onescience` con extras `earth-gpu` y `earth-dcu`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Aceleradores DCU: requieren DTK 25.04.2 o version compatible recomendada por OneScience.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros emuladores de parametrizaciones atmosfericas con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no incluye pesos preentrenados: hay que entrenar desde cero con los datos de SPCAM enlazados (DOI 10.5281/zenodo.5625616) o generar datos sinteticos, lo que limita su uso inmediato.
- Es una reproduccion de ingenieria independiente, no la publicacion oficial del modelo; puede haber divergencias con los resultados del articulo original.
- Entrenado con dos anos de datos de SPCAM: puede no generalizar a regimenes climaticos fuera de la distribucion de entrenamiento (por ejemplo, climas futuros con forzamiento distinto).
- Riesgo de deriva y desestabilizacion en simulaciones acopladas largas, precisamente el problema que el trabajo aborda; la estabilidad demostrada no garantiza estabilidad en todas las configuraciones.
- Solo documentado en ingles; el modelo no procesa lenguaje, por lo que no aplican sesgos linguisticos, pero si posibles sesgos inheritos a los datos de SPCAM.
- La licencia Apache 2.0 cubre el repositorio, pero SPCAM v2, el codigo NNCAM original, los artefactos del modelo y los datos de entrenamiento y prueba quedan sujetos a las licencias y terminos de sus archivos respectivos; verificar antes de uso comercial.
- Requiere dependencias especificas (`onescience[earth-gpu]` o `earth-dcu`) instaladas desde un mirror propio, lo que puede complicar despliegues en entornos restringidos.
- No es adecuado para tareas de generacion de texto, codigo, vision o agentes; su ambito es exclusivamente la emulacion de parametrizaciones atmosfericas.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/NNCAM-Stable
- Articulo (GMD, 2022): https://doi.org/10.5194/gmd-15-3923-2022
- Codigo original (Zenodo): https://doi.org/10.5281/zenodo.5596273
- Datos de entrenamiento (Zenodo): https://doi.org/10.5281/zenodo.5625616
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
