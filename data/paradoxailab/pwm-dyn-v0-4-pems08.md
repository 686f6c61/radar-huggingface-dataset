# paradoxailab/pwm-dyn-v0.4-pems08

## Resumen

PWM-Dyn v0.4 (PEMS08) es un modelo de prediccion de series temporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model. Se trata de un modelo compacto, con 318.148 parametros, entrenado especificamente para predecir los siguientes 12 pasos de flujo de trafico a partir de datos del conjunto PEMS08 (Caltrans PeMS District 8, San Bernardino; 170 sensores, julio-agosto de 2016). No es un modelo de lenguaje ni un transformer generativo: es un modelo de forecasting espaciotemporal orientado a una unica tarea y a un unico conjunto de datos.

El modelo se distribuye como un unico checkpoint de PyTorch (`01_pwm-dyn_v0.4_PEMS08.pt`, aproximadamente 1,3 MB) que incluye pesos, configuracion, metadatos y registros de resultados. La version v0.4 introduce pistas de evaluacion ParadoxBench-1 y calibracion conformal por split, con una mejora reportada en cobertura de lluvia al 80% del 54,7% al 84,7% respecto a v0.3. Su relevancia es acotada: sirve como referencia reproducible y ligera para experimentos de prediccion de trafico y de calibracion de incertidumbre, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de series temporales espaciotemporales; codigo en repositorio GitHub del autor) |
| Parametros totales | 318.148 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tarea: prediccion de los siguientes 12 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, state dict dentro de un checkpoint con claves `meta`, `weights`, `results`, `cfg`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna; indica que el codigo corresponde a la version publicada en el repositorio GitHub de paradox-world-model y que la configuracion de entrenamiento esta almacenada en el propio checkpoint bajo la clave `cfg`. Por los tags y la descripcion, se trata de un modelo espaciotemporal para forecasting de trafico con 170 sensores como entrada y un horizonte de 12 pasos. El numero de parametros (318.148) sugiere una red pequena, adecuada para entrenamiento en notebooks (la model card cita un notebook de Kaggle, version 364310290, del 1 de noviembre de 2026).

Los datos de entrenamiento no se incluyen en el repositorio; la model card remite a `DATA_SOURCES.md` para fuentes y terminos. El conjunto es PEMS08 (Caltrans PeMS District 8, San Bernardino; 170 sensores, julio-agosto de 2016). La version v0.4 anade pistas de evaluacion ParadoxBench-1 y calibracion conformal por split, lo que explica la mejora reportada en cobertura de lluvia al 80% (de 54,7% a 84,7% frente a v0.3). No se especifica si hubo tecnicas de regularizacion, aumento de datos o ajuste fino adicional.

## Capacidades

- Prediccion de los siguientes 12 pasos de flujo de trafico para 170 sensores del conjunto PEMS08.
- Forecasting espaciotemporal sobre series multivariantes con estructura de grafo (sensores de una red viaria).
- Calibracion de incertidumbre mediante calibracion conformal por split, con cobertura reportada para el percentil 80 de lluvia.
- Evaluacion reproducible mediante ParadoxBench-1 Track A.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- No es multilingue ni tiene modo de pensamiento: es un modelo numerico de una unica tarea.

## Casos de uso

- Prediccion de trafico a corto plazo en corredores urbanos: el modelo genera los 12 pasos siguientes de flujo para los 170 sensores de PEMS08, util para sistemas de gestion de trafico que necesitan horizontes de minutos.
- Calibracion de intervalos de prediccion: gracias a la calibracion conformal por split, puede usarse para producir intervalos con cobertura controlada en escenarios con lluvia, donde v0.4 mejora la cobertura al 80% del 54,7% al 84,7%.
- Referencia reproducible en investigacion: el checkpoint incluye resultados, registros de ejecucion y configuracion (`ck['meta']`, `ck['results']`, `ck['cfg']`), lo que facilita replicar experimentos de ParadoxBench-1 Track A.
- Baseline ligero para comparativas: con 318.148 parametros y 1,3 MB, sirve como linea base en estudios de forecasting espaciotemporal antes de probar modelos mayores.
- Prototipado en entornos sin GPU: el checkpoint se carga en CPU con `torch.load(..., map_location="cpu")`, adecuado para pruebas rapidas en portatiles o notebooks.
- Deteccion de anomalias en sensores: comparando la prediccion a 12 pasos con las lecturas reales puede senalarse desviaciones en sensores concretos de la red PEMS08.
- Educacion y docencia: ejemplo compacto de pipeline completo (datos, entrenamiento en notebook, evaluacion y publicacion de checkpoint) para cursos de series temporales.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1 Track A (test) | MAE | 14,53 | Ensamble de 3 semillas; este archivo es la semilla 0 |
| Cobertura de lluvia al 80% | Cobertura | 84,7% | Frente a 54,7% en v0.3, con calibracion conformal por split |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 1.299.673 bytes y el modelo tiene 318.148 parametros, por lo que cabe holgadamente en CPU y en cualquier GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `huggingface_hub.hf_hub_download`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, la inferencia en CPU deberia ser de milisegundos, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.4 (PEMS08) | 318.148 | 12 pasos | Forecasting de trafico PEMS08 | Apache-2.0 | Hugging Face y GitHub |
| PWM-Dyn v0.4 (PEMS04) | no disponible | no disponible | Forecasting de trafico PEMS04 | Apache-2.0 | Hugging Face (serie #02) |
| Resto de la serie Paradox World Model | no disponible | no disponible | Distintas tareas de forecasting | Apache-2.0 | Hugging Face (series 01-59) |

No se dispone de datos publicados de modelos comparables de terceros en la informacion proporcionada. La comparativa mas directa es con el resto de la serie Paradox World Model, que comparte familia, licencia y formato de publicacion.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice flujo de trafico en PEMS08 con horizonte de 12 pasos; no generaliza a otras tareas ni a otros conjuntos sin reentrenamiento.
- Entrenado con datos de julio-agosto de 2016 en San Bernardino; el rendimiento fuera de ese periodo, region o red de sensores no esta garantizado.
- Los datos de entrenamiento no se distribuyen; las condiciones de uso dependen de las fuentes citadas en `DATA_SOURCES.md`.
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de entrenamiento.
- La cobertura de lluvia al 80% es del 84,7%, no del 100%; los intervalos conformales no garantizan cobertura perfecta en todos los regimenes.
- El resultado de MAE 14,53 corresponde a un ensamble de 3 semillas; este archivo es solo la semilla 0, por lo que su rendimiento individual puede diferir del valor reportado.
- La arquitectura no esta documentada en la model card; depende del codigo del repositorio GitHub, lo que anade una dependencia externa para reproducir el modelo.
- El repositorio en Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por terceros.
- La ruta citada en la model card (`PARADOXAIlabs/pwm-dyn-v0.4-pems08`) difiere en mayusculas del ID de Hugging Face (`paradoxailab/pwm-dyn-v0.4-pems08`); conviene verificar al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.4-pems08
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- ParadoxBench v0.4: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.4-paradoxbench/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo siguiente de la serie (#02, PEMS04): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4-pems04
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
