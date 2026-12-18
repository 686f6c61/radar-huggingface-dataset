# XLRoboticsLab-XiaZhi/button_push_1208

## Resumen

`XLRoboticsLab-XiaZhi/button_push_1208` es un conjunto de checkpoints de inferencia para robotica basados en OpenPI (pi0.5), obtenidos mediante ajuste fino con LoRA sobre el modelo base `pi05_base`. El modelo resuelve una tarea concreta de manipulacion: pulsar el boton de la cisterna de un inodoro a partir de tres vistas RGB (frontal, muneca y superior) y un estado TCP9 absoluto. Lo desarrolla el usuario XLRoboticsLab-XiaZhi y se publica como derivado de pi05_base/PaliGemma/Gemma bajo licencia Gemma.

El repositorio incluye los tres mejores checkpoints de una ejecucion de 24.000 actualizaciones LoRA entrenada con 139 demostraciones (130 de entrenamiento y 9 de validacion). El checkpoint recomendado por el criterio de MSE de validacion predefinido es el paso 3000, seguido de los pasos 24000 y 21000. El tamano del repositorio es de 16,3 GB y la salida del modelo son 30 objetivos TCP9 absolutos.

Es relevante porque muestra un flujo completo de ajuste fino de un modelo de politica visual-lenguaje-accion (VLA) con JAX/Flax sobre un modelo fundacional de robotica, incluyendo exportacion de checkpoints de inferencia, contrato de camaras y metricas de validacion offline reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (OpenPI): columna vertebral Gemma 2B con experto de accion de 300M, adaptada con LoRA |
| Parametros totales | no disponible (base pi05_base; LoRA sobre Gemma 2B y experto de 300M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion JAX en punto flotante; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (prompt fijo en ingles: "Press the toilet flush button.") |
| Licencia | Gemma (LICENSE_GEMMA.txt, incluida la seccion 3.2 y la Gemma Prohibited Use Policy); codigo OpenPI bajo Apache 2.0 |
| Formato de pesos | exportacion de inferencia OpenPI JAX (`checkpoints/<step>/params` y `assets`); no es un adaptador Transformers/PEFT |

## Arquitectura y entrenamiento

El modelo parte de los pesos base `gs://openpi-assets/checkpoints/pi05_base/params` en el commit de OpenPI `215abfb217dbac7d5f1273282331b9b1866c0479`. El ajuste fino aplica LoRA sobre la columna vertebral Gemma 2B y sobre el experto de accion de 300M, manteniendo congelado el codificador de imagen. El entrenamiento se ejecuto con JAX 0.5.3 y Flax 0.10.2, con tamano de lote 32, horizonte de accion 30 y semilla 42, durante 24.000 actualizaciones.

El conjunto de datos es `XLRoboticsLab-XiaZhi/button_261203` (revision `b4631cb62ffd55950c1121933e7d6b304dbea28f`), con 139 demostraciones divididas en 130 episodios de entrenamiento y 9 de validacion, sin conjunto de test independiente. Las entradas son tres imagenes RGB de 640x480 (`cam_front`, `cam_wrist`, `cam_top`) y un estado TCP9 no normalizado; las salidas son 30 objetivos TCP9 absolutos. El preprocesado recorta a 480x480 y redimensiona bilateralmente a 224x224, con recortes distintos para muneca (x=[80,560)) y frontal/superior (x=[0,480)). Durante el entrenamiento se aplica un dropout independiente del 20% en las vistas frontal y superior, manteniendo siempre la de muneca. Los objetivos son poses TCP observadas posteriores, no acciones comandadas grabadas.

## Capacidades

- Generacion de trayectorias de accion: produce 30 objetivos TCP9 absolutos (xyz en metros mas columnas 0 y 1 de la matriz de rotacion) a partir de observaciones visuales y de estado.
- Politica visual-lenguaje-accion condicionada por prompt: el prompt fijo es "Press the toilet flush button.".
- Procesamiento multimodal de tres camaras RGB simultaneas con geometria y recortes especificos.
- Inferencia en JAX/Flax mediante `serve_policy.py` con 10 pasos de inferencia por defecto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Automatizacion de tarea de pulsacion de boton en entorno controlado: el modelo recibe las tres vistas RGB y el estado TCP9 y devuelve 30 objetivos absolutos, adecuado para un bucle de control de frecuencia fija en un banco de pruebas con geometria de camaras identica a la de entrenamiento.
- Investigacion en imitacion visual-motora: sirve como referencia reproducible para comparar estrategias de ajuste fino LoRA sobre pi0.5 con el mismo dataset y metrica de validacion.
- Evaluacion de checkpoints intermedios: los tres checkpoints (3000, 24000, 21000) permiten estudiar el compromiso entre sobreajuste y error de traslacion/rotacion en validacion offline.
- Prototipado de politicas de horizonte corto: el horizonte de 30 acciones encaja en tareas de manipulacion de un solo gesto como pulsar un boton.
- Integracion en pipelines de robotica con OpenPI: el contrato de camaras y el servicio HTTP permiten desplegar el checkpoint en un entorno JAX fijado.
- Estudio de robustez a oclusion de camaras: el dropout de vistas frontal/superior durante el entrenamiento permite analizar el comportamiento con vistas parcialmente ausentes.

## Benchmarks y rendimiento

Metricas de validacion offline (MSE TCP9 normalizado sobre las nueve dimensiones reales, promedio por episodio y luego entre episodios; traslacion en mm y rotacion en grados; 10 pasos de inferencia):

| Rank | Step | MSE | Translation mm | Rotation degrees |
|---:|---:|---:|---:|---:|
| 1 | 3000 | 0.268112 | 35.764 | 2.656 |
| 2 | 24000 | 0.271568 | 32.127 | 2.612 |
| 3 | 21000 | 0.273583 | 32.654 | 2.643 |
| 4 | 15000 | 0.274738 | 32.472 | 2.627 |
| 5 | 18000 | 0.280496 | 32.985 | 2.670 |
| 6 | 6000 | 0.281157 | 32.451 | 2.660 |
| 7 | 12000 | 0.286637 | 32.360 | 2.695 |
| 8 | 9000 | 0.288634 | 32.734 | 2.685 |

Solo se incluyen los tres mejores checkpoints; `scores.json` contiene la evaluacion de los ocho. Estas metricas son de imitacion offline y no tasas de exito medidas en robot real. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 16,3 GB en disco.
- GPU recomendadas: no disponible; el entorno es JAX 0.5.3 y Flax 0.10.2, sin requisitos de GPU documentados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servicio OpenPI mediante `python serve_policy.py --bundle <ruta> --step 3000 --port 8000`, con el entorno JAX fijado y los scripts de preprocesado incluidos; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| button_push_1208 (este) | LoRA sobre Gemma 2B + experto 300M | no disponible | MSE 0.268112 en validacion offline (step 3000) | Gemma | Hugging Face, repo de 16,3 GB |
| pi05_base (upstream) | no disponible | no disponible | no disponible | Gemma | OpenPI assets (gs://openpi-assets) |
| Otros checkpoints OpenPI pi0.5 | no disponible | no disponible | no disponible | Gemma | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (pulsar el boton de la cisterna) con un prompt fijo; no es un modelo generalista.
- Requiere geometria de camaras, convenciones TCP y marco de referencia identicos a los de entrenamiento; el contrato incluido registra el alcance de la confirmacion de marco historica.
- Las metricas son de imitacion offline; no hay tasas de exito en robot real ni conjunto de test independiente.
- Los objetivos son poses TCP observadas posteriores, no acciones comandadas, lo que puede introducir sesgos respecto al comportamiento real del controlador.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia Gemma: uso y redistribucion sujetos a `LICENSE_GEMMA.txt`, incluida la seccion 3.2 y la Gemma Prohibited Use Policy; el codigo OpenPI mantiene Apache 2.0.
- No se incluye el estado del optimizador; el bundle es solo de inferencia.
- No es un adaptador Transformers/PEFT; no puede cargarse con herramientas estandar de PEFT.

## Enlaces

- Hugging Face: https://huggingface.co/XLRoboticsLab-XiaZhi/button_push_1208
- Dataset: https://huggingface.co/datasets/XLRoboticsLab-XiaZhi/button_261203
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
