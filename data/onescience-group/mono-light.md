# OneScience-Group/MoNo-light

## Resumen

MoNo-light es un modelo de operador neuronal (neural operator) especializado en la resolución de la ecuacion de Darcy, un problema canonico de flujo en medios porosos. Desarrollado por el grupo OneScience, el modelo predice el campo de presion a partir de un campo de permeabilidad definido sobre una malla de 85x85, y se distribuye como paquete reproducible del experimento MoNo-light recogido en la tabla 3 del articulo MoNo (arXiv:2608.09764). No es un modelo de lenguaje: es un surrogate numerico entrenado para aproximar la solucion de una EDP eliptica.

El modelo emplea variables latentes multiescala junto con transporte de Sinkhorn, una innovacion que lo aleja de los operadores neuronales clasicos tipo Fourier (FNO) o DeepONet. El checkpoint publicado corresponde a una unica semilla, 500 epocas de entrenamiento y un conjunto de 1.000 muestras de entrenamiento y 200 de test. La relevancia actual reside en su caracter reproducible: el paquete incluye pesos, scripts de inferencia y evaluacion, y alcanza un error relativo L2 medio de 0,00693725 en test, practicamente identico al 0,0070 reportado en el paper.

El repositorio tiene un tamano de 0,1 GB y se distribuye bajo licencia Apache 2.0. Los datos crudos (dos ficheros MAT de 421x421) no se incluyen y deben descargarse por separado desde ModelScope.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal con variables latentes multiescala y transporte de Sinkhorn (MoNo-light) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; entrada 85x85) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento, fichero .pth) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth); checkpoint `weight/best_model.pth` |

## Arquitectura y entrenamiento

MoNo-light es un operador neuronal que mapea el campo de permeabilidad de entrada (malla 85x85) al campo de presion de salida. La arquitectura combina representaciones latentes multiescala con un mecanismo de transporte de Sinkhorn, que impone una estructura de acoplamiento entre las distribuciones latentes en distintas escalas. El resultado es un surrogate capaz de capturar dependencias de largo alcance en el dominio sin recurrir a la transformada de Fourier que caracteriza a FNO.

El entrenamiento se realizo con una unica semilla durante 500 epocas sobre 1.000 muestras de entrenamiento y 200 de test, derivadas de los ficheros `piececonst_r421_N1024_smooth1.mat` y `piececonst_r421_N1024_smooth2.mat`, submuestreados con stride de cinco sobre la malla original de 421x421. No se documenta el uso de tecnicas de ajuste fino por preferencias ni de datos sinteticos adicionales. El autor advierte que las condiciones de hardware, software y del kernel de Sinkhorn difieren de las del paper, por lo que la ligera mejora numerica no debe interpretarse como superioridad estricta en condiciones identicas.

## Capacidades

- Prediccion del campo de presion a partir de la permeabilidad en problemas de flujo de Darcy sobre malla 85x85.
- Aproximacion rapida de la solucion de una EDP eliptica, sustituyendo al solver numerico en bucles de simulacion.
- Generalizacion a nuevos campos de permeabilidad dentro de la distribucion del dataset de entrenamiento (medios porosos con inclusiones de coeficiente constante).
- Inferencia por lotes mediante scripts de Python (`scripts/inference.py`) y evaluacion de metricas (`scripts/result.py`).
- Soporte de ejecucion en GPU y DCU (aceleradores AMD) mediante los extras `onescience[cfd-gpu]` y `onescience[cfd-dcu]`.
- Reproducibilidad completa del experimento: pesos, configuracion de entrenamiento y scripts incluidos.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues, al no ser un modelo generativo de lenguaje.

## Casos de uso

- Simulacion de yacimientos y acuiferos: el modelo predice el campo de presion dado un mapa de permeabilidad en milisegundos, lo que permite explorar miles de escenarios geologicos en el tiempo que un solver clasico tardaria en resolver unos pocos.
- Aceleracion de pipelines de CFD en medios porosos: se puede insertar como surrogate en un bucle de optimizacion o de calibracion de parametros, reduciendo el coste computacional de las iteraciones intermedias.
- Generacion de datasets sinteticos etiquetados: al ser rapido, permite producir pares (permeabilidad, presion) para entrenar o validar otros operadores neuronales o modelos de mayor fidelidad.
- Validacion de metodologias de operadores neuronales: el paquete reproduce un resultado de la tabla 3 del paper MoNo, por lo que sirve como referencia reproducible para comparar implementaciones de Sinkhorn o de latentes multiescala.
- Docencia e investigacion en aprendizaje cientifico: el repositorio incluye scripts de entrenamiento e inferencia y un dataset publico, lo que facilita su uso en cursos o trabajos de fin de master sobre neural operators.
- Prototipado de gemelos digitales en ingenieria geotecnica: la inferencia rapida permite integrar el modelo en paneles o servicios que estimen presiones en tiempo casi real a partir de datos de permeabilidad.

## Benchmarks y rendimiento

| Metrica | MoNo-light (este checkpoint) | MoNo-light (paper, tabla 3) | Diferencia |
|---|---|---|---|
| Error relativo L2 medio en test | 0,00693725 | 0,0070 | ~0,9 % |

No se han publicado en la informacion disponible resultados adicionales (tiempo de inferencia, throughput, comparacion con FNO u otros operadores) mas alla del error relativo L2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa una fraccion del repositorio de 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer con 8 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA o acelerador DCU (AMD) compatible con PyTorch; el autor menciona explicitamente GPU/DCU asignada.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Memoria RAM: los ficheros MAT crudos suman aproximadamente 3,39 GB; conviene reservar RAM suficiente para la primera carga y el cacheo local.
- Opciones de despliegue: scripts de PyTorch incluidos (`scripts/inference.py`, `scripts/result.py`, `scripts/train.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto / malla | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MoNo-light (este) | Operador neuronal con Sinkhorn | no disponible | 85x85 | L2 rel. 0,00693725 | Apache 2.0 | Hugging Face |
| FNO (Fourier Neural Operator) | Operador neuronal espectral | no disponible | 421x421 en el dataset original | no disponible en esta ficha | no disponible | Referencia en el paper; pesos no incluidos aqui |
| DeepONet | Operador neuronal basado en ramas/troncos | no disponible | variable | no disponible en esta ficha | no disponible | Implementaciones publicas de terceros |
| PINN para Darcy | Red neuronal informada por fisica | no disponible | variable | no disponible en esta ficha | no disponible | Multiples implementaciones publicas |

La comparacion cuantitativa con FNO, DeepONet o PINN no esta disponible en la informacion proporcionada; solo se dispone del resultado frente al valor del paper MoNo.

## Limitaciones y advertencias

- El modelo esta entrenado para una unica tarea (Darcy en malla 85x85) y no generaliza a otras EDP, geometrias o resoluciones sin reentrenamiento.
- El resultado se obtuvo con una sola semilla; no se reporta varianza entre semillas ni intervalos de confianza.
- El autor advierte que las condiciones de hardware, software y del kernel de Sinkhorn difieren de las del paper, por lo que la comparacion con el 0,0070 no es estrictamente equivalente.
- El repositorio no incluye los datos crudos; hay que descargarlos desde ModelScope y verificar los terminos de la fuente original (FNO Darcy files) antes de redistribuirlos.
- La licencia Apache 2.0 cubre el codigo y los pesos del repositorio, pero no necesariamente los datos de terceros.
- No dispone de documentacion sobre sesgos, calibracion fuera de distribucion ni robustez ante permeabilidades anomalas.
- Al ser un surrogate, puede producir predicciones fisicamente inconsistentes en regimenes alejados del dataset de entrenamiento; conviene validar con un solver clasico antes de usarlo en produccion critica.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/MoNo-light
- Paper MoNo: https://arxiv.org/pdf/2608.09764v1
- Dataset en ModelScope: https://www.modelscope.cn/datasets/OneScience/HNO-Darcy
- Datos originales FNO Darcy: https://drive.google.com/drive/folders/1UnbQh2WWc6knEHbLn-ZaXrKUZhp7pjt-
- Repositorio del autor: no disponible
- Demo: no disponible
