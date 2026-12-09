# OneScience-Group/PseudoTimePINN-BackwardFacingStep

## Resumen

PseudoTimePINN-BackwardFacingStep es un paquete de investigacion publicado por OneScience-Group que reproduce el experimento de flujo sobre un escalon orientado a contracorriente (backward-facing step) a numero de Reynolds 800, descrito en el articulo "When PINNs Go Wrong: Pseudo-Time Stepping Against Spurious Solutions" (arXiv:2604.23528). No es un modelo de lenguaje: es una red neuronal informada por la fisica (PINN) que aproxima el campo estacionario de velocidad y presion a partir de coordenadas espaciales `(x, y)`.

El modelo emplea un MLP con caracteristicas de Fourier y un optimizador SOAP, entrenado con un esquema adaptativo de pseudo-time stepping disenado para evitar soluciones espurias, un fallo conocido en el entrenamiento de PINNs. El paquete incluye dos checkpoints: `best_model.pth`, seleccionado en el paso 47.200 mediante una puntuacion de validacion fisica sin etiquetas, y `last_model.pth`, correspondiente al paso 100.000.

Su relevancia es metodologica: sirve como referencia reproducible para evaluar tecnicas de estabilizacion de PINNs en un caso clasico de dinamica de fluidos computacional, con un campo de referencia SU2 de 31.265 puntos que se usa exclusivamente para evaluacion, nunca para actualizaciones supervisadas de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP con caracteristicas de Fourier (PINN con pseudo-time stepping adaptativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 2 dimensiones: `x`, `y`) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | en (documentacion y model card; el modelo no procesa lenguaje) |
| Licencia | other |
| Formato de pesos | `.pth` (PyTorch: `weight/best_model.pth`, `weight/last_model.pth`) |

## Arquitectura y entrenamiento

La red es un perceptron multicapa con codificacion de caracteristicas de Fourier que toma coordenadas `(x, y)` y predice velocidad y presion del campo estacionario. El entrenamiento combina la residuacion de las ecuaciones de Navier-Stokes (puntos PDE generados por codigo) con condiciones de contorno, sin usar el campo de referencia SU2 como supervision. La innovacion central es el pseudo-time stepping adaptativo, que reformula el problema de optimizacion para escapar de soluciones espurias que satisfacen la PDE de forma trivial pero no representan el flujo fisico.

El run incluido completo 100.000 pasos sobre una unica DCU (acelerador de fabricacion china) con el optimizador SOAP. El checkpoint `best_model.pth` se selecciono en el paso 47.200 mediante una puntuacion de validacion puramente fisica, sin etiquetas. El entrenamiento completo requiere un nodo de computo Slurm asignado; la configuracion no recurre silenciosamente a CPU. El paquete ocupa 0,1 GB.

## Capacidades

- Prediccion de campos estacionarios de velocidad y presion en geometria de escalon orientado a contracorriente a Re=800.
- Resolucion de las ecuaciones de Navier-Stokes en forma residual (formulacion PINN), sin datos supervisados durante el entrenamiento.
- Evaluacion comparativa contra un campo de referencia SU2 de 31.265 puntos.
- Seleccion de checkpoint mediante metrica de validacion fisica no supervisada.
- Reproduccion de un experimento publicado con scripts de entrenamiento, inferencia y analisis de resultados.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio; no es un modelo generativo de lenguaje.

## Casos de uso

- Reproduccion de resultados de investigacion: ejecutar `scripts/train.py` e `scripts/inference.py` para verificar el error relativo L2 en `u` reportado (0,003582 en el mejor checkpoint) frente al 0,002320 del articulo, en una unica ejecucion.
- Benchmark de metodos de estabilizacion de PINNs: usar el caso Re=800 como prueba controlada para comparar pseudo-time stepping con otras tecnicas (curriculum learning, weighting adaptativo de perdidas) sobre la misma geometria y referencia SU2.
- Validacion de pipelines de CFD con aprendizaje automatico: emplear el campo SU2 de 31.265 puntos como ground truth para medir la calidad de aproximaciones neuronales en flujos separados.
- Estudio de soluciones espurias: analizar la diferencia entre `best_model.pth` (L2 0,003582) y `last_model.pth` (L2 0,093482) para caracterizar el fenomeno de sobreajuste a soluciones triviales de la PDE que motiva el articulo.
- Docencia en metodos numericos y PINNs: el paquete incluye dependencias, datos y scripts suficientes para un ejercicio practico de resolucion de PDE con redes neuronales en un entorno GPU/DCU.
- Punto de partida para extensiones geometricas: reutilizar el codigo de generacion de puntos PDE y contorno para adaptar el esquema a otras geometrias o numeros de Reynolds, sustituyendo la referencia de evaluacion.

## Benchmarks y rendimiento

| Metrica | Mejor checkpoint (paso 47.200) | Checkpoint final (paso 100.000) | Articulo (tabla 1) |
|---|---|---|---|
| Error relativo L2 en `u` | 0,003582 | 0,093482 | 0,002320 |

Los datos provienen de una unica ejecucion y el autor no reclama una reproduccion exacta del nivel del articulo. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entrenamiento completo: nodo de computo Slurm con GPU o DCU; el run de referencia uso una unica DCU con DTK y un entorno Conda compatible.
- Inferencia: PyTorch con soporte GPU/DCU; el modelo es un MLP pequeno y el paquete pesa 0,1 GB, por lo que la inferencia cabe en cualquier GPU consumer moderna, aunque no se especifica VRAM exacta.
- La configuracion de entrenamiento no recurre a CPU de forma silenciosa; se requiere acelerador.
- Despliegue: scripts Python propios (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PseudoTimePINN-BackwardFacingStep | PINN con pseudo-time stepping | no disponible | no aplica | L2 en `u`: 0,003582 | other | Hugging Face, ModelScope |
| PINN clasico para BFS Re=800 (referencia del articulo) | PINN estandar | no disponible | no aplica | L2 en `u`: 0,002320 (tabla 1) | no disponible | Articulo arXiv |
| JAXPI2 backward-facing-step | PINN en JAX | no disponible | no aplica | no disponible | consultar repositorio original | GitHub (sifanexisted/jaxpi2) |

No se dispone de datos suficientes para comparar parametros, contexto ni latencia con alternativas; la comparacion se limita a la metrica de error publicada.

## Limitaciones y advertencias

- El checkpoint final es sustancialmente peor que el mejor (L2 0,093482 frente a 0,003582); en cualquier aplicacion debe usarse `best_model.pth`.
- El resultado corresponde a una unica ejecucion y no reproduce exactamente el error del articulo (0,003582 frente a 0,002320).
- El modelo esta especializado en una unica geometria y un unico numero de Reynolds (800); no generaliza a otras configuraciones sin reentrenamiento.
- Requiere el campo de referencia SU2 descargado aparte desde ModelScope (fichero `data/flow.vtu`, SHA256 verificado) para la evaluacion.
- La licencia es "other": deben consultarse los terminos del repositorio original de datos (JAXPI2) y del paquete antes de cualquier uso comercial.
- El entrenamiento exige un nodo Slurm con GPU/DCU y no funciona en CPU con la configuracion incluida.
- Riesgo de soluciones espurias de la PDE incluso con pseudo-time stepping, como demuestra la degradacion del checkpoint final; la validacion fisica sin etiquetas es imprescindible.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y su unico idioma documentado es el ingles.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/OneScience-Group/PseudoTimePINN-BackwardFacingStep)
- [Articulo: When PINNs Go Wrong: Pseudo-Time Stepping Against Spurious Solutions](https://arxiv.org/abs/2604.23528)
- [Dataset de referencia SU2 en ModelScope](https://www.modelscope.cn/datasets/OneScience/BackwardFacingStep-SU2-Re800)
- [Datos de referencia JAXPI2 backward-facing-step](https://github.com/sifanexisted/jaxpi2/tree/main/examples/bfs_flow/data)
- [OneScience en GitHub](https://github.com/onescience-ai/OneScience)
- [OneSkills en GitHub](https://github.com/onescience-ai/oneskills)
- [OneScience en Gitee](https://gitee.com/onescience-ai/onescience)
- [OneSkills en Gitee](https://gitee.com/onescience-ai/oneskills)
