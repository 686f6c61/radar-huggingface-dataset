# tuboa2/disease-predictor-dpbin

## Resumen

Disease Predictor DPBIN002 es un artefacto binario autocontenido para clasificación tabular orientada al diagnóstico médico diferencial entre 49 clases. Lo desarrolla el usuario tuboa2 y se distribuye a través de Hugging Face como un fichero `local_model.dpbin` de 74,1 MB que empaqueta siete familias de modelos (35 sub-modelos en total) para inferencia local en CPU sin dependencias externas mediante la herramienta `dp_infer`. No es un modelo de lenguaje: es un ensemble supervisado clásico que combina Naive Bayes, regresión logística, LightGBM, CatBoost, XGBoost y dos variantes de perceptrón multicapa residual.

El modelo resuelve el problema de predecir una enfermedad entre 49 posibles a partir de variables tabulares (edad, sexo y códigos de síntomas), inspirado en el dataset sintético DDXPlus. Su relevancia práctica está en el empaquetado: todo el ensemble, incluida la calibración de temperatura y las cabezas neuronales, cabe en un único binario portable que se ejecuta en CPU sin necesidad de Python ni de frameworks de machine learning en producción.

La arquitectura subyacente es un apilado en cuatro niveles (Tier 0 a Tier 4) con ensemble convexo calibrado por temperatura (`T = 1.0066`). El autor reporta sobre el conjunto de test bloqueado un Log-Loss de 0,017878, Macro-F1 de 0,992269, ECE de 0,000341 y Top-3 Recall del 99,997%. No se dispone de información sobre el volumen de datos de entrenamiento ni sobre el proceso de validación más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble apilado de 7 familias (Naive Bayes, regresion logistica L2, LightGBM, CatBoost, XGBoost, ResMLP-EMA, SwiGLU-ResMLP-EMA) con calibracion de temperatura |
| Parametros totales | no disponible (35 sub-modelos; artefacto binario de 74,1 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 3 campos: edad, sexo y lista de codigos de sintomas) |
| Tipos de cuantizacion | no disponible (formato binario propietario `.dpbin`) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | binario propietario `.dpbin` (SHA-256 `cd61ea6118edd45c431ce3252e7133a7b92c962ed45fa317b9d7be6af4412a53`) |
| Pipeline | tabular-classification |
| Libreria | custom-cpp20-dpbin |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El sistema sigue un diseno de apilado jerarquico en cuatro niveles. El Tier 0 aporta una Naive Bayes con KDE sobre la edad como estimador base. El Tier 1 anade una regresion logistica L2 convergida. El Tier 2 combina tres familias de gradient boosting sobre residuos de Naive Bayes: LightGBM con 5 folds, un bag de 10 bosques CatBoost de profundidad 2 con arboles oblivios y XGBoost con 5 folds. El Tier 3 incorpora dos redes neuronales residuales con normalizacion EMA, una de ellas con activacion SwiGLU. Finalmente, el Tier 4 aplica un ensemble convexo calibrado por temperatura que agrega las salidas de los niveles anteriores.

No se especifica en la informacion disponible el numero de ejemplos de entrenamiento, la composicion exacta del dataset ni si se aplico algun esquema de validacion cruzada mas alla de los folds mencionados. La model card indica que el entrenamiento se realizo sobre casos sinteticos de DDXPlus, un dataset generado para investigacion en diagnostico diferencial. La innovacion tecnica destacable es el empaquetado binario autocontenido en C++20 que permite ejecutar los 35 sub-modelos en CPU sin dependencias de Python, lo que simplifica el despliegue en entornos con restricciones.

## Capacidades

- Clasificacion tabular multiclase entre 49 enfermedades a partir de edad, sexo y codigos de sintomas.
- Prediccion calibrada de probabilidades por clase, con ECE reportado de 0,000341.
- Recuperacion Top-3 del 99,997% en el conjunto de test bloqueado segun el autor.
- Inferencia local en CPU sin dependencias externas mediante el binario `dp_infer`.
- Soporte de seleccion de sub-modelo por CLI (`--model ensemble` u otros).
- No soporta generacion de texto, codigo, vision, audio ni tool calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- Multilingue: solo etiquetas y codigos en ingles.

## Casos de uso

- Prototipado de sistemas de triaje clinico: el modelo puede clasificar un caso a partir de edad, sexo y sintomas codificados, devolviendo las tres enfermedades mas probables para orientar una derivacion inicial en entornos de investigacion.
- Educacion medica y simulacion: util para construir ejercicios interactivos de diagnostico diferencial sobre casos sinteticos de DDXPlus, ya que el binario se ejecuta en cualquier portatil sin instalar frameworks de ML.
- Validacion de pipelines tabulares: sirve como referencia reproducible para comparar el rendimiento de ensembles apilados frente a modelos unicos en tareas de clasificacion medica tabular.
- Despliegue en entornos air-gapped: al ser un binario autocontenido de 74 MB, puede copiarse a maquinas sin red ni Python y ejecutarse directamente, lo que encaja en laboratorios con restricciones de conectividad.
- Investigacion sobre calibracion: el ensemble calibrado por temperatura con ECE muy bajo es un caso de estudio para experimentos de calibracion probabilistica en clasificacion multiclase.
- Benchmarking de tecnicas de apilado: permite reproducir la comparativa entre gradient boosting, Naive Bayes y redes residuales en un mismo problema tabular con 49 clases.
- Integracion en herramientas CLI de diagnostico asistido: mediante el subcomando `--predict` se puede invocar desde scripts de shell para procesar lotes de casos.

## Benchmarks y rendimiento

| Metrica | Valor reportado (test bloqueado) |
|---|---|
| Log-Loss | 0,017878 |
| Macro-F1 | 0,992269 |
| ECE (Expected Calibration Error) | 0,000341 |
| Top-3 Recall | 99,997% |
| Temperatura de calibracion | 1,0066 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- RAM estimada: el binario ocupa 74,1 MB, por lo que cabe holgadamente en cualquier equipo con al menos unos cientos de MB libres.
- GPU recomendadas: no aplica; no se documenta soporte de GPU.
- Cabe en cualquier CPU de consumo moderna (x86-64 con soporte C++20); no se especifican requisitos minimos de instrucciones (AVX, AVX2, etc.).
- Opciones de despliegue: binario `dp_infer` compilado con `make` desde el repositorio `tuboa2/disease-predictor`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un ensemble de 35 sub-modelos tabulares en CPU, se espera latencia de milisegundos por prediccion, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Disease Predictor DPBIN002 | Ensemble tabular (7 familias) | 49 | no aplica | no disponible | Hugging Face + GitHub |
| XGBoost tabular (referencia generica) | Gradient boosting | configurable | no aplica | Apache 2.0 | Amplia |
| LightGBM tabular (referencia generica) | Gradient boosting | configurable | no aplica | MIT | Amplia |
| CatBoost tabular (referencia generica) | Gradient boosting | configurable | no aplica | Apache 2.0 | Amplia |

No se dispone de comparativas publicadas frente a otros modelos de diagnostico diferencial sobre DDXPlus en la informacion proporcionada. La comparativa anterior es estructural (tipo de modelo y licencia) y no de rendimiento.

## Limitaciones y advertencias

- El modelo se entreno sobre casos sinteticos de DDXPlus; no se ha validado con datos clinicos reales.
- La model card incluye un aviso clinico explicito: es un prototipo de investigacion y educacion, no un dispositivo medico certificado.
- Solo acepta tres campos de entrada (edad, sexo y codigos de sintomas); no procesa texto libre, imagenes ni historiales clinicos.
- Solo soporta etiquetas y codigos en ingles; no hay version en castellano ni multilingue.
- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en casos fuera de la distribucion de entrenamiento.
- No se documentan sesgos demograficos ni analisis de equidad por subgrupos de edad o sexo.
- El formato `.dpbin` es propietario y requiere el binario `dp_infer`; no es interoperable con frameworks estandar como scikit-learn, ONNX o TensorFlow.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso o validacion por terceros.
- El SHA-256 del binario se proporciona en la model card, pero no hay firma criptografica ni atestacion de procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/tuboa2/disease-predictor-dpbin
- Repositorio de inferencia: https://github.com/tuboa2/disease-predictor
- Dataset DDXPlus (referencia mencionada): no disponible enlace directo en la informacion proporcionada
- Paper de DDXPlus: no disponible enlace directo en la informacion proporcionada
