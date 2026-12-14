# paradoxailab/atlas-5k-v2a

## Resumen

Atlas-5K v2a es un modelo de prediccion espacio-temporal de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente la entrega numero 53 de 56 publicadas. Su tarea es predecir las siguientes 24 horas de cinco variables meteorologicas —temperatura, punto de rocio, direccion del viento, velocidad del viento y presion a nivel del mar— en estaciones meteorologicas, a partir de datos horarios.

El modelo es extremadamente compacto: 968.672 parametros (menos de un millon), lo que lo situa en la categoria de modelos ligeros para forecasting tabular/secuencial. Se entreno sobre WEATHER-5K (ICML 2026), un conjunto de 5.672 estaciones meteorologicas de todo el mundo con datos horarios entre 2014 y 2023. La version v2a corresponde a un incremento de 150.000 pasos de entrenamiento respecto a la version anterior (v1) y se publica en estado "validation only", es decir, validada pero aun no evaluada en test.

La relevancia de este modelo radica en su enfoque de "crecimiento" incremental (paper "Grow, Don't Restart") y en su salida cuantilica (3 cuantiles por variable), que permite obtener intervalos de incertidumbre ademas de la prediccion puntual (la mediana). Su licencia Apache-2.0 facilita su reutilizacion en entornos de investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clase `Atlas` del repositorio paradox-world-model; modelo de forecasting espacio-temporal) |
| Parametros totales | 968.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de prediccion de 24 horas; entrada configurable segun `run_atlas_5k.py`) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `state_dict`, checkpoint `.pt`) |
| Idiomas soportados | no aplica (modelo de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`) con claves `meta`, `weights`, `results`, `cfg` |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion proporcionada; se sabe que el modelo se instancia con la clase `Atlas` del repositorio `paradox-world-model/atlas` y que su firma de inferencia es `model(yc, mc, uc, uf, geo, None, static)`, lo que sugiere entradas condicionales (contexto observado, mascaras, variables futuras conocidas, geografia y variables estaticas). La salida `q` tiene forma `[batch, 32 estaciones, 24 horas, 5 variables, 3 cuantiles]`, es decir, prediccion cuantilica a 24 horas para 32 estaciones y 5 variables. La mediana (`q[..., 1]`) es el pronostico puntual.

El entrenamiento se realizo sobre WEATHER-5K (ICML 2026), con 5.672 estaciones globales y datos horarios de 2014 a 2023. La version v2a anade 150.000 pasos de entrenamiento respecto a v1 y se asocia al paper "Grow, Don't Restart", que describe una metodologia de crecimiento incremental del modelo en lugar de reentrenamiento desde cero. El resultado registrado en validacion es E = 0,28869 frente a 0,29292 de la version anterior (mejora del 1,44%). No se menciona uso de RLHF, DPO ni tecnicas de alineacion, lo cual es coherente con un modelo de forecasting.

## Capacidades

- Prediccion de las siguientes 24 horas de temperatura, punto de rocio, direccion del viento, velocidad del viento y presion a nivel del mar en estaciones meteorologicas.
- Salida cuantilica con 3 cuantiles por variable y horizonte, lo que permite estimar incertidumbre ademas del valor puntual.
- Procesamiento conjunto de multiples estaciones (hasta 32 estaciones por lote en la firma documentada) con informacion geografica y variables estaticas.
- No es un modelo linguistico: no soporta generacion de texto, codigo, tool calling ni agentes.
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no aplica.

## Casos de uso

- Prediccion meteorologica a corto plazo en redes de estaciones: el modelo genera pronosticos a 24 horas para 32 estaciones simultaneamente, adecuado para agregadores que operan redes regionales de sensores.
- Rellenado de huecos en series historicas: dada la ventana observada, el modelo puede estimar valores faltantes en las 24 horas siguientes, util para pipelines de calidad de datos meteorologicos.
- Gestion de incertidumbre en operaciones sensibles al clima: los 3 cuantiles de salida permiten alimentar sistemas de decision que necesitan bandas de confianza (por ejemplo, planificacion de energia eolica o solar).
- Investigacion en modelos de mundo (world models): el checkpoint incluye `meta`, `results` y logs de entrenamiento, lo que lo hace util como referencia reproducible en estudios de crecimiento incremental de modelos.
- Integracion ligera en dispositivos con recursos limitados: con menos de un millon de parametros y checkpoint de ~3,9 MB, puede ejecutarse en CPU para inferencia por lotes.
- Validacion de metodologias de forecasting espacio-temporal: el modelo sirve como baseline compacto frente a arquitecturas mas pesadas en tareas de series temporales con variables geograficas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion E (v2a) | 0,28869 |
| Validacion E (v1) | 0,29292 |
| Mejora relativa | -1,44% |
| Test | no realizado ("not yet tested") |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para inferencia en FP32 (968.672 parametros, ~3,9 MB de checkpoint); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer: si, en todas las actuales y en muchas integradas.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + clase `Atlas` del repositorio GitHub). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atlas-5K v2a | 968.672 | 24 h, 5 variables, 32 estaciones | Apache-2.0 | Hugging Face + GitHub |
| Atlas-5K v1 | no disponible | 24 h, 5 variables | Apache-2.0 | Hugging Face |
| Atlas-5K v2c (adoptado) | no disponible | 24 h, 5 variables | Apache-2.0 | Hugging Face |

No se dispone de datos sobre modelos comparables de terceros en la informacion proporcionada. La comparativa natural es dentro de la propia serie Atlas, donde v2c figura como version adoptada frente a v2a (validacion only).

## Limitaciones y advertencias

- Estado "validation only": el modelo no ha sido evaluado en test, por lo que su rendimiento fuera de validacion es incierto.
- Entrenado exclusivamente sobre WEATHER-5K; su generalizacion a estaciones o periodos fuera de 2014-2023 no esta verificada.
- Salida limitada a 5 variables meteorologicas y horizonte de 24 horas; no cubre otras variables ni horizontes mas largos.
- Los datos de entrenamiento no se incluyen en el repositorio; solo se referencian sus fuentes en `DATA_SOURCES.md`.
- El modelo requiere clonar el repositorio GitHub para instanciar la clase `Atlas`; no es autocontenido con solo el checkpoint.
- Al ser un modelo de forecasting sin alineacion, puede heredar sesgos de las estaciones con mayor densidad de datos en WEATHER-5K (posible sesgo geografico).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de predicciones poco fiables en regimenes extremos no representados en entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-5k-v2a
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Paper "Grow, Don't Restart": https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/paper4/Atlas5K_growth_preprint.pdf
- README de la serie Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Version anterior (v1): https://huggingface.co/PARADOXAIlabs/atlas-5k-v1
- Version siguiente (v2c, adoptada): https://huggingface.co/PARADOXAIlabs/atlas-5k-v2c
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Web del laboratorio: https://paradoxailab.com
