# OneScience-Group/D-SENO

## Resumen

D-SENO (Pipe-G) es un paquete de reproduccion de un experimento de operador neuronal para ecuaciones diferenciales, concretamente el caso Pipe-G del articulo "Efficient Dilated Squeeze and Excitation Neural Operator for Differential Equations" (arXiv:2601.17407). Lo desarrolla OneScience-Group y no es un modelo de lenguaje: es un operador neuronal entrenado para aproximar la solucion de un campo de flujo en una tuberia curva, mapeando coordenadas espaciales X/Y a la componente horizontal de la velocidad sobre una malla de 129x129.

La arquitectura es un D-SENO de siete bloques y anchura 96, implementado en PyTorch. Se entrenaron tres semillas durante 500 epocas cada una, con 1.000 casos de entrenamiento y 200 de test. El checkpoint publicado (semilla 11) alcanza un error relativo L2 de 0,00292652 en test, coherente con el 0,0030 reportado en el articulo.

Su relevancia es acotada y muy especifica: sirve como referencia reproducible para investigadores que trabajan con operadores neuronales aplicados a CFD (dinamica de fluidos computacional) y como punto de partida para comparar variantes de arquitecturas tipo FNO (Fourier Neural Operator) en problemas de flujo en geometrias curvas. No es un modelo generativo de proposito general ni soporta texto, codigo o vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-SENO (Dilated Squeeze and Excitation Neural Operator), 7 bloques, anchura 96 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (operador neuronal, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | PyTorch checkpoint (`weight/best_model.pth`) |

## Arquitectura y entrenamiento

D-SENO es un operador neuronal basado en bloques de convolucion espectral con mecanismos de squeeze-and-excitation y dilatacion, segun el articulo referenciado. La instancia publicada usa siete bloques con anchura de canal 96 y opera sobre entradas de coordenadas (X, Y) en una malla de 129x129 para predecir la componente horizontal de la velocidad (canal 0 del campo Q). El entrenamiento se realizo con tres semillas independientes, cada una durante 500 epocas, sobre 1.000 casos de entrenamiento y evaluando en 200 casos de test del dataset Geo-FNO Pipe.

Los datos provienen del dataset original Geo-FNO Pipe (2.310 casos en total sobre malla 129x129), distribuido por separado en ModelScope como OneScience/HO-FNO-Pipe; el repositorio de Hugging Face no incluye los datos crudos. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable al no tratarse de un modelo de lenguaje. La innovacion principal es la propia arquitectura D-SENO con dilatacion y squeeze-and-excitation aplicada a operadores neuronales para ecuaciones diferenciales.

## Capacidades

- Aproximacion de soluciones de ecuaciones diferenciales parciales en geometrias de tuberia curva (caso Pipe-G).
- Prediccion de campos de velocidad horizontal a partir de coordenadas espaciales en malla 129x129.
- Reproduccion de resultados experimentales con semillas fijas (semilla 11 incluida).
- Entrenamiento reproducible mediante `scripts/train.py` con soporte de multiples semillas y directorios de salida separados.
- Inferencia por lotes sobre el dataset de test mediante `scripts/inference.py`.
- Soporte de ejecucion en GPU y DCU (aceleradores AMD) a traves de los extras `onescience[cfd-gpu]` y `onescience[cfd-dcu]`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos academicos: sirve para verificar el resultado del articulo (L2 relativo ~0,003) con el checkpoint y los scripts incluidos, util para revisores o grupos que quieran validar la arquitectura D-SENO.
- Baseline en investigacion de operadores neuronales: permite comparar nuevas variantes (FNO, Geo-FNO, DeepONet) contra un resultado publicado y reproducible en el mismo dataset Pipe.
- Prototipado de surrogate models para CFD: el modelo puede usarse como aproximacion rapida del campo de velocidad en tuberias curvas, sustituyendo una simulacion costosa en fases exploratorias.
- Docencia y formacion: ejemplo completo y ligero (0,2 GB) de pipeline de entrenamiento e inferencia de un operador neuronal, adecuado para cursos de ML cientifico.
- Benchmarking de hardware HPC: al soportar GPU y DCU, sirve para medir rendimiento de aceleradores en cargas de operadores neuronales.
- Desarrollo de metodologias de evaluacion: el paquete documenta explicitamente el sesgo de seleccion de checkpoints con el test set, lo que lo hace util como caso de estudio sobre buenas practicas de evaluacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error relativo L2 en test (checkpoint semilla 11, recargado) | 0,00292652 |
| Media de tres semillas (mejor checkpoint) | 0,00289914 |
| Media de tres semillas (ultima epoca) | 0,00307909 |
| Valor reportado en el articulo | 0,0030 |

Nota: los mejores checkpoints se seleccionaron usando el mismo conjunto de test, por lo que esas cifras no constituyen resultados finales independientes. El registro completo esta en `results/three_seed_summary.json`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,2 GB y la malla de entrada es 129x129, por lo que la huella deberia ser modesta, pero no se publican cifras.
- GPU recomendadas: no especificadas; la model card menciona GPU o DCU asignadas y el uso en nodos de computo HPC.
- Compatibilidad con GPU de consumo: probable por el tamano reducido del modelo, aunque no confirmado en la documentacion.
- Opciones de despliegue: scripts propios de PyTorch (`scripts/inference.py`, `scripts/result.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Entorno: Python 3.10, PyTorch, extras `onescience[cfd-gpu]` o `onescience[cfd-dcu]` y `requirements.txt`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| D-SENO (Pipe-G) | Operador neuronal D-SENO | no disponible | no aplica | L2 rel. 0,0029-0,0031 | other | Hugging Face |
| Geo-FNO | Operador neuronal FNO geometrico | no disponible | no aplica | Referencia del dataset original | no disponible | GitHub (neuraloperator/Geo-FNO) |
| FNO estandar | Operador neuronal Fourier | no disponible | no aplica | No disponible en la informacion | no disponible | Multiples repositorios |

No se dispone de cifras comparativas publicadas en la informacion proporcionada para Geo-FNO ni FNO estandar sobre este mismo split.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice el campo de velocidad horizontal del caso Pipe-G; no generaliza a otras geometrias ni a otros campos fisicos sin reentrenamiento.
- Sesgo de seleccion en la evaluacion: los mejores checkpoints se eligieron con el mismo test set, por lo que las cifras optimistas no son independientes.
- Licencia "other": los terminos no estan detallados en la model card; es necesario revisarlos antes de cualquier uso comercial o redistribucion.
- Datos no incluidos: el repositorio no contiene el dataset; hay que descargarlo de ModelScope y verificar los terminos originales de Geo-FNO antes de redistribuirlo.
- Sin soporte de lenguaje, codigo, vision ni capacidades generativas: no es adecuado para tareas de NLP o agentes.
- Dependencia de un entorno especifico (Python 3.10, PyTorch, paquete `onescience`), lo que puede complicar la integracion en stacks existentes.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de predicciones fisicamente inconsistentes fuera del dominio de entrenamiento.
- No se documentan sesgos eticos ni de idioma por la naturaleza del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/D-SENO
- Articulo: https://arxiv.org/pdf/2601.17407
- Dataset en ModelScope: https://www.modelscope.cn/datasets/OneScience/HO-FNO-Pipe
- Repositorio Geo-FNO: https://github.com/neuraloperator/Geo-FNO
