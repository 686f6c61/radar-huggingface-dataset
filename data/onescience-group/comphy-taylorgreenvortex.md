# OneScience-Group/ComPhy-TaylorGreenVortex

## Resumen

ComPhy-TaylorGreenVortex es un paquete de investigacion que reproduce el experimento de aprendizaje con restricciones fisicas (physics-constrained learning) sobre el vórtice de Taylor-Green, presentado en un articulo de ICLR 2026. Lo publica el grupo OneScience-Group y no es un modelo de lenguaje: es una red neuronal pequena entrenada para resolver una PDE de dinamica de fluidos, concretamente las ecuaciones de Navier-Stokes incompresibles en regimen 2D para el flujo de Taylor-Green.

El modelo mapea coordenadas espacio-temporales `(t, x, y)` a las variables de campo `(u, v, p)` (componentes de velocidad y presion) mediante dos redes independientes de dos capas con activacion tanh y anchura 64. El entrenamiento combina la restriccion de la PDE con condiciones iniciales y de contorno, y la solucion analitica se emplea solo para validacion y seleccion de checkpoint, no como supervision interior.

Su relevancia es metodologica: sirve como reproduccion verificable de un resultado publicado, con codigo, configuracion, scripts de entrenamiento e inferencia, resultados registrados y el checkpoint `best_model.pth` incluidos. El repositorio ocupa 0.0 GB, tiene 138 descargas y no registra likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes MLP independientes de dos capas con activacion tanh, anchura 64 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint en `weight/best_model.pth`) |
| Idiomas soportados | en (documentacion y model card) |
| Licencia | other |
| Formato de pesos | PyTorch (`.pth`) |
| Libreria | pytorch |
| Dominio | Dinamica de fluidos computacional (vórtice de Taylor-Green 2D) |
| Entradas | `(t, x, y)` |
| Salidas | `(u, v, p)` |
| Entrenamiento | 100.000 pasos, 1.000 puntos interiores remuestreados por paso |
| Checkpoint seleccionado | paso 97.000 |

## Arquitectura y entrenamiento

La arquitectura es una combinacion de dos perceptrones multicapa (MLP) de dos capas y anchura 64 con activacion tanh, cada uno independiente. El conjunto aproxima la solucion del flujo de Taylor-Green tomando la coordenada temporal y las dos coordenadas espaciales como entrada y devolviendo las dos componentes de velocidad y la presion. Es una formulacion tipica de redes informadas por la fisica (PINN), donde la funcion de perdida agrega terminos de residuo de la PDE, condicion inicial y condicion de contorno.

El entrenamiento se realizo durante 100.000 pasos, remuestreando 1.000 puntos interiores en cada paso (muestreo online, sin dataset externo). La solucion analitica, incluida en `data/tgv_reference.npz`, se uso exclusivamente para validacion y seleccion del checkpoint, no como supervision de los puntos interiores. El mejor checkpoint corresponde al paso 97.000. La configuracion completa del presupuesto de entrenamiento esta en `config/config.yaml`. El paquete incluye codigo del modelo, scripts de entrenamiento, inferencia y visualizacion, resultados registrados y el checkpoint final.

## Capacidades

- Aproximacion de la solucion analitica del vórtice de Taylor-Green 2D en el dominio de entrenamiento.
- Evaluacion puntual del campo `(u, v, p)` para coordenadas `(t, x, y)` arbitrarias dentro del rango cubierto.
- Calculo de residuos de la PDE como parte del entrenamiento physics-constrained.
- Inferencia por lotes mediante `scripts/inference.py` y generacion de visualizaciones con `scripts/result.py`.
- Reproduccion de un experimento publicado con presupuesto de entrenamiento configurable.
- No soporta tool calling, agentes, capacidades multilingues ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de resultados de investigacion: ejecutar `scripts/inference.py` y `scripts/result.py` para verificar las metricas reportadas (error L2 cuadratico de 9,13473e-7 y error absoluto maximo de 0,011698) frente a la referencia analitica incluida.
- Docencia en metodos physics-informed: el paquete sirve como ejemplo minimo y ejecutable de PINN con perdidas de PDE, condicion inicial y contorno, util en asignaturas de aprendizaje automatico cientifico.
- Punto de partida para nuevos experimentos: modificar `config/config.yaml` y `scripts/train.py` para adaptar la arquitectura o el presupuesto a otros flujos 2D.
- Validacion de implementaciones propias: comparar una implementacion de PINN para Taylor-Green contra el checkpoint y las metricas de referencia del repositorio.
- Generacion de campos sinteticos para pruebas: producir campos `(u, v, p)` en el rango entrenado para validar visualizadores o pipelines de postproceso de CFD.
- Estudio de sensibilidad al muestreo: el esquema de remuestreo online de 1.000 puntos por paso permite analizar el efecto del muestreo en la convergencia.

## Benchmarks y rendimiento

| Metrica | Este paquete (medido) | Articulo (Tabla 2) |
|---|---|---|
| Error L2 cuadratico | 9,13473e-7 | 3,619e-5 |
| Error absoluto maximo | 0,011698 | 0,006378 |

La propia model card advierte que la rejilla, la semilla aleatoria y algunos detalles de implementacion no estan confirmados como identicos, por lo que no se trata de una comparacion estricta bajo el mismo protocolo. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; las dos MLP de anchura 64 y dos capas caben holgadamente en cualquier GPU consumer (del orden de pocos MB de pesos).
- GPU recomendadas: cualquier GPU con soporte PyTorch; el entrenamiento original se ejecuto en nodos GPU/DCU de cluster. Para inferencia basta CPU.
- Cabe en GPU consumer: si, en cualquier modelo (por ejemplo, RTX 3060 o superior), e incluso en CPU.
- Opciones de despliegue: PyTorch nativo mediante los scripts incluidos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencias: `torch`, `numpy`, `scipy`, `h5py`, `pyyaml`, `matplotlib`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComPhy-TaylorGreenVortex | PINN (MLP tanh, anchura 64) | no disponible | no aplica | other | Hugging Face, 138 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes.
- Dominio muy restringido: solo el flujo de Taylor-Green 2D en el rango espacio-temporal cubierto por el entrenamiento; fuera de ese rango no hay garantia de validez.
- La comparacion con el articulo no es estricta: rejilla, semilla e implementacion no estan confirmadas como identicas.
- El checkpoint procede de una unica ejecucion completada; otra ejecucion puede dar resultados distintos, como advierte el autor.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; las condiciones de redistribucion del dataset no deben inferirse de la licencia del codigo.
- La documentacion esta en ingles y chino; no hay version en castellano.
- Los scripts Slurm especificos del cluster, si existen, requieren adaptacion fuera del entorno original.
- Riesgo de sobreajuste al esquema de muestreo online concreto empleado; no se documentan pruebas de robustez fuera de la configuracion publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/ComPhy-TaylorGreenVortex
- Articulo (ICLR 2026): https://proceedings.iclr.cc/paper_files/paper/2026/file/10f34ee79b62627b7ebf6279d35ea480-Paper-Conference.pdf
