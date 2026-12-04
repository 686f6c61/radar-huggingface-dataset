# v1nayh3g/rewinding-seven-sisters-sbi

## Resumen

`rewinding-seven-sisters-sbi` es un modelo de inferencia bayesiana basada en simulación (SBI, *simulation-based inference*) entrenado para invertir la evolución dinámica del cumulo abierto de las Pleiades (las "Siete Hermanas"). A partir de cinco observables actuales del cumulo (masa del nucleo, radios r50 y r90/r50, dispersion de velocidades y fraccion de cola) el modelo devuelve la posterior conjunta sobre las condiciones de nacimiento `(M0, r0, Q0)`: masa inicial, radio inicial y ratio virial inicial. Lo desarrolla el usuario independiente `v1nayh3g` y se publica bajo licencia MIT.

Tecnicamente no es un modelo de lenguaje: es un *Neural Spline Flow* (NSF) entrenado con el framework `sbi` mediante *Neural Posterior Estimation* (NPE), empaquetado como un `posterior` serializado en pickle. El repositorio pesa 0,0 GB en el momento de la consulta, lo que sugiere que los pesos no estan subidos o son de tamano despreciable frente a la resolucion de medicion de Hugging Face. El modelo se apoya en un dataset de simulaciones N-body (`v1nayh3g/pleiades-nbody-sbi`) y en un motor fisico publicado en GitHub.

Su relevancia es acotada pero clara para el nicho de astrofisica computacional: demuestra un flujo completo simulacion -> entrenamiento -> inferencia sobre datos reales de Gaia DR3, con validacion ciega en 36 cumulos simulados no vistos y una aplicacion directa al cumulo real. No es un modelo de proposito general ni compite con LLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neural Spline Flow (NSF) con NPE, framework `sbi` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 5 observables) |
| Tipos de cuantizacion | no disponible (pesos en pickle, sin cuantizacion publicada) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | pickle (`sbi_posterior.pkl`) |
| Dimension de entrada | 5 (log10_M_core, r50_pc, r90_r50, sigma_v1d_kms, f_tail) |
| Dimension de salida | 3 (M0, r0, Q0) |
| Libreria | `sbi` |
| Tamano del repo | 0,0 GB (segun Hugging Face) |
| Fecha de creacion | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo es un *normalizing flow* de tipo Neural Spline Flow entrenado con *Neural Posterior Estimation* dentro de la libreria `sbi`. La entrada es un vector de 5 dimensiones con observables presentes del cumulo; la salida es una distribucion de densidad sobre 3 parametros de nacimiento. El NSF modela la posterior mediante transformaciones invertibles con splines racionales, lo que permite muestrear y evaluar densidades de forma eficiente.

El entrenamiento se realiza sobre un dataset de simulaciones N-body del cumulo de las Pleiades (`v1nayh3g/pleiades-nbody-sbi`), generado con un motor fisico propio publicado en GitHub. La model card menciona un esquema de regularizacion (`nsf_regularized`) y una validacion ciega sobre 36 cumulos simulados no vistos. No se especifican en la informacion disponible el numero de simulaciones, la composicion exacta del dataset, ni si se aplico algun tipo de calibracion posterior al entrenamiento (por ejemplo *ensemble* o *sequential*). Tampoco se detalla el numero de parametros de la red ni la profundidad del flow.

## Capacidades

- Inferencia bayesiana inversa: dado un vector de 5 observables, devuelve muestras de la posterior conjunta sobre `(M0, r0, Q0)`.
- Muestreo de la posterior con `posterior.sample((N,), x=obs)`, integrado con la API de `sbi`.
- Evaluacion de densidades y calculo de intervalos creibles (68% y 90% reportados en la model card).
- Manejo de correlaciones entre parametros (la posterior es conjunta, no marginal).
- Aplicacion directa a datos reales de Gaia DR3 para el cumulo de las Pleiades.
- Capacidad de reutilizacion sobre otros cumulos abiertos similares, siempre que los 5 observables se calculen con la misma definicion.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un modelo numerico de un solo paso.

## Casos de uso

- Reconstruccion de condiciones iniciales de cumulos abiertos: dado un cumulo con observables medidos, el modelo devuelve la posterior sobre masa, radio y ratio virial iniciales, permitiendo comparar cumulos entre si con barras de error bayesianas.
- Validacion de simulaciones N-body: las predicciones del modelo pueden contrastarse con los parametros iniciales conocidos de simulaciones controladas, sirviendo como test del motor fisico.
- Analisis de datos de Gaia DR3: el ejemplo incluido en la model card aplica el modelo a las Pleiades reales, obteniendo `M0 = 1.003 M☉`, `r0 = 2.64 pc` y `Q0 = 1.05` con intervalos al 68%.
- Estudio de la evolucion dinamica temprana: el ratio virial inicial `Q0` informa sobre el grado de subvirialidad/virialidad en el nacimiento, relevante para entender la expansion y perdida de estrellas.
- Generacion de priors informados para simulaciones posteriores: las muestras de la posterior pueden usarse como distribuciones iniciales en nuevas campanas de simulacion, reduciendo el espacio de parametros a explorar.
- Docencia y divulgacion: el Hugging Face Space interactivo permite explorar la posterior de las Pleiades en 3D, util para demostrar SBI en astrofisica.
- Benchmark de metodos SBI: el modelo sirve como referencia reproducible para comparar NPE con NSF frente a otras tecnicas (ABC, MCMC aproximado) en un problema fisico concreto.

## Benchmarks y rendimiento

Resultados de validacion ciega sobre 36 cumulos simulados no vistos, segun la model card:

| Parametro | R² held-out | Cobertura 68% | Cobertura 90% |
|---|---|---|---|
| Masa inicial `M0` (M☉) | 0,99 | 69% | 83% |
| Radio inicial `r0` (pc) | 0,85 | 61% | 89% |
| Ratio virial inicial `Q0` | 0,53 | 61% | 81% |

Inferencia sobre Gaia DR3 (Pleiades reales):

| Parametro | Mediana | Intervalo 68% |
|---|---|---|
| `M0` | 1.003 M☉ | [929, 1.076] M☉ |
| `r0` | 2.64 pc | [1.80, 3.63] pc |
| `Q0` | 1.05 | [0.70, 1.30] |

No se han publicado resultados comparativos frente a otros metodos SBI en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio pesa 0,0 GB y el modelo es un NSF de baja dimension (entrada 5, salida 3), por lo que se espera que quepa en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamano del problema, una RTX 3060 o superior es mas que suficiente, y CPU es viable.
- Cabe en GPU consumer: si, con alta probabilidad, dado el tamano despreciable del repositorio.
- Opciones de despliegue: carga via `pickle` + `sbi` en Python; no aplican vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: no disponibles; el muestreo de 4.000 puntos con `posterior.sample` en un NSF de baja dimension es del orden de segundos en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables publicados en Hugging Face para el mismo problema (inversion de condiciones iniciales de las Pleiades via SBI). Alternativas metodologicas del mismo campo serian MCMC aproximado (ABC) o inferencia variacional, pero no se dispone de artefactos publicados comparables con los que tabular.

## Limitaciones y advertencias

- El modelo esta entrenado especificamente para cumulos abiertos de ~120 Myr con la fisica del motor N-body del autor; aplicarlo a cumulos de otra edad o con otra fisica puede invalidar la posterior.
- La cobertura al 68% para `M0` es del 69%, pero la de `r0` y `Q0` cae al 61%, lo que indica una calibracion imperfecta de los intervalos en esos parametros.
- El R² de `Q0` es solo 0,53: la recuperacion del ratio virial inicial es debil y las conclusiones sobre subvirialidad deben tomarse con cautela.
- Los 5 observables deben calcularse con exactamente la misma definicion que en el dataset de entrenamiento; cambios en la estimacion de `r50`, `r90/r50`, `sigma_v1d` o `f_tail` sesgan la inferencia.
- La model card no documenta sesgos, pero al ser un modelo entrenado sobre simulaciones, hereda las aproximaciones del motor fisico (por ejemplo, ausencia de binarias, campo galactico simplificado, etc., no detallados en la informacion disponible).
- El repositorio aparece con tamano 0,0 GB y 0 descargas en el momento de la consulta: verificar que `sbi_posterior.pkl` esta realmente disponible antes de depender de el en produccion.
- Licencia MIT permite uso comercial, pero la validez cientifica del modelo para fines distintos a la investigacion original no esta garantizada.
- No apto para tareas de NLP, vision ni generacion de texto: es un modelo numerico de un solo proposito.

## Enlaces

- Hugging Face: https://huggingface.co/v1nayh3g/rewinding-seven-sisters-sbi
- Dataset de entrenamiento: https://huggingface.co/datasets/v1nayh3g/pleiades-nbody-sbi
- Codigo y motor fisico: https://github.com/v1nayh3g/rewinding-seven-sisters
- Demo interactiva 3D: https://huggingface.co/spaces/v1nayh3g/rewinding-seven-sisters
