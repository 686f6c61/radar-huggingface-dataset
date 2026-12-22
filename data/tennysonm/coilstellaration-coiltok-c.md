# TennysonM/coilstellaration-coiltok-c

## Resumen

CoilTok-C es un modelo neuronal de tipo "corrector sin bucle" (loop-free corrector) desarrollado por TennysonM para el diseno de bobinas magneticas (coilsets) en reactores de fusion de tipo stellarator. El modelo parte de una primera aproximacion de las bobinas y aplica exactamente cuatro pasos de correccion aprendidos dentro del propio grafo computacional, evaluando en cada paso el error de campo magnetico, las distancias de separacion entre bobinas y la curvatura de las mismas, sin emplear optimizadores, gradientes ni busqueda de candidatos. Esta especializado en el problema de CoilStellaration del dataset `proxima-fusion/coilstellaration`.

La arquitectura es un transformer de aproximadamente 20,8 millones de parametros (width 512, cinco bloques de atencion mas MLP), donde cada bobina se representa como un token y los pesos son compartidos entre todas las bobinas y todas las formas. El modelo se distribuye como un unico archivo ONNX de 40,9 MiB con pesos en float16 y computo en float32, lo que permite inferencia en CPU (unos 5,5 ms por diseno en 8 hilos). Es relevante porque demuestra que se puede resolver un problema de fisica inversa con restricciones duras (factibilidad estricta) mediante una red puramente feed-forward con fisica embebida en el grafo, sin optimizacion iterativa externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 5 bloques de atencion + MLP (width 512) y 4 pasos de correccion aprendidos; cada bobina es un token |
| Parametros totales | 20,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa un token por bobina) |
| Tipos de cuantizacion | no disponible (pesos en float16, computo en float32) |
| Idiomas soportados | no disponible (modelo de fisica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (un unico archivo de 40,9 MiB) |

## Arquitectura y entrenamiento

El modelo opera con un token por bobina. La entrada de cada token es el contorno del plasma visto desde el angulo toroidal de esa bobina (sus coeficientes de Fourier desfasados a la bobina), junto con los cuatro requisitos del problema, el numero de periodos de campo y el numero de bobinas. Cinco bloques de atencion mas MLP (width 512) y una capa lineal producen una primera aproximacion: cada bobina como una deformacion de un circulo en su propio marco, mas su corriente. A continuacion, cuatro pasos de correccion calculan, dentro del grafo, el error de campo con signo mediante una suma de Biot-Savart gruesa (32 puntos por bobina), tablas de distancias (a la siguiente bobina, a la anterior, a cualquier otra y al plasma) y la curvatura a lo largo de la bobina, todo relativo a los requisitos. Cada paso convierte estas magnitudes en un cambio de las bobinas mediante una capa lineal, un bloque de atencion mas MLP y otra capa lineal. El grafo no contiene bucles, condicionales ni scans: todas las entradas ejecutan las mismas operaciones.

El entrenamiento uso unicamente el split `train` de CoilStellaration: 12.314 contornos con sus vectores de requisitos, reservando 702 contornos para desarrollo y el resto para una comprobacion final. La perdida se calcula a partir de las bobinas predichas tras la primera aproximacion y tras cada paso (error de campo, distancias bobina-bobina, distancia bobina-plasma y curvatura frente a los requisitos, con un pequeno margen, sobre rejillas desplazadas aleatoriamente). Durante el primer 35 % del entrenamiento se anadio un termino que empuja la salida de muestras sin modificar hacia el coilset propio del split de entrenamiento. Se aplico aumento de datos con la simetria exacta de desplazamiento de medio periodo, mezclas de contornos de entrenamiento y pequenos pasos a lo largo de la diferencia de dos contornos. El optimizador fue Muon + AdamW, con 40.246 pasos de 4 x 512 muestras, 3,0 horas en una RTX A5000 y semilla 0.

## Capacidades

- Diseno de bobinas para stellarators: genera coilsets completos (geometria de cada bobina y su corriente) a partir de un contorno de plasma y un vector de requisitos.
- Evaluacion fisica embebida en el grafo: calcula error de campo magnetico con signo, distancias entre bobinas, distancia al plasma y curvatura dentro del propio modelo.
- Correccion iterativa fija: aplica exactamente cuatro pasos de correccion aprendidos, sin optimizador externo ni busqueda de candidatos.
- Generalizacion entre formas: los mismos pesos sirven para todas las bobinas y todas las formas del problema CoilStellaration (17 formas, segun el titulo de la model card).
- Soporte de dos pistas (tracks): un unico archivo ONNX sirve tanto para `fixed_shape` como para `variable_shape`.
- Ejecucion determinista y sin ramificaciones: no hay `Loop`, `If` ni `Scan`, lo que facilita el despliegue en entornos con restricciones de control de flujo.
- Inferencia en CPU: aproximadamente 5,5 ms por diseno en 8 hilos de CPU de portatil.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Diseno rapido de bobinas en exploracion de disenos de fusion: dado un contorno de plasma y unos requisitos de campo, separacion y curvatura, el modelo produce un coilset factible en milisegundos, lo que permite barrer miles de configuraciones antes de validar con codigos de equilibrio mas costosos.
- Filtrado previo en pipelines de optimizacion: el modelo sirve como generador de candidatos iniciales que luego se refinan con optimizadores clasicos, reduciendo el numero de iteraciones necesarias al partir de una solucion cercana a factible.
- Evaluacion de factibilidad en tiempo real: al ejecutarse en CPU en unos 5,5 ms por diseno, puede integrarse en herramientas interactivas que muestren al ingeniero si un contorno y unos requisitos dados admiten un coilset factible.
- Generacion de datasets sinteticos de coilsets: el modelo puede producir grandes volumenes de coilsets etiquetados con sus metricas de factibilidad para entrenar otros modelos o validar heuristicas.
- Despliegue en entornos con hardware limitado: al ser un unico ONNX de 40,9 MiB con computo en float32, puede ejecutarse en portatiles o nodos de CPU sin GPU, util en laboratorios o entornos de simulacion donde no hay aceleradores.
- Verificacion de disenos en dos pistas: el mismo archivo sirve para problemas de forma fija y de forma variable, lo que simplifica el mantenimiento de una unica dependencia en produccion.
- Estudio de sensibilidad a requisitos: variando el vector de requisitos (por ejemplo, separacion minima o curvatura maxima) se puede medir de forma rapida como cambia la factibilidad del coilset generado.

## Benchmarks y rendimiento

Resultados locales publicados en la model card sobre contornos reservados del split de entrenamiento (no oficiales). La tabla de comprobacion final corresponde a 709 contornos nunca usados para ninguna eleccion, evaluados con las metricas del benchmark sobre los equilibrios almacenados (8.064 filas de 708 contornos; el ultimo se excluye por duplicado de forma). Error estandar de 0,007 (`fixed_shape`) y 0,004 (`variable_shape`).

| Track | loose | medium | tight | all | mean score |
|---|---|---|---|---|---|
| fixed_shape | 0,947 | 0,726 | 0,733 | 0,809 | 0,953 |
| variable_shape | 0,964 | 0,789 | 0,696 | 0,815 | 0,951 |

Resultados en la mitad de los 702 contornos de desarrollo (evaluador en float32, distancia al plasma respecto al contorno de entrada):

| Track | loose | medium | tight | all | rows |
|---|---|---|---|---|---|
| fixed_shape | 0,937 | 0,761 | 0,762 | 0,820 | 1.328 |
| variable_shape | 0,961 | 0,797 | 0,689 | 0,819 | 4.058 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es linguistico. No hay comparacion publicada con otras entradas del leaderboard en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU el archivo ONNX ocupa 40,9 MiB, por lo que la huella de memoria es muy reducida (del orden de decenas de MiB en float32).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; el entrenamiento se realizo en una RTX A5000, pero la inferencia es viable en GPU consumer de gama baja.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: aproximadamente 5,5 ms por diseno en 8 hilos de CPU de portatil, segun la model card.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La model card menciona que se conocian resultados publicos de otras entradas del leaderboard durante el desarrollo y que la idea de evaluar imagenes de simetria dentro del kernel de campo sigue a `fast.py` de `phanerozoic/coilstellaration-direct` (MIT), pero no se aportan cifras de esos modelos para construir una comparativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoilTok-C | 20,8 M | no disponible | factibilidad 0,809 / 0,815 (all) | MIT | ONNX en Hugging Face |
| phanerozoic/coilstellaration-direct | no disponible | no disponible | no disponible | MIT (segun la model card) | no disponible |
| Otras entradas del leaderboard | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entreno solo con el split `train` de CoilStellaration; su comportamiento fuera de la distribucion de contornos y requisitos de ese dataset no esta caracterizado.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede producir coilsets que no cumplen los requisitos; la factibilidad estricta ronda el 0,81 en la comprobacion final, por lo que aproximadamente uno de cada cinco disenos no es factible.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni tiene ventana de contexto. El numero de bobinas y de periodos de campo forma parte de la entrada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; no se indican restricciones adicionales en la model card.
- Caveats para produccion: el modelo aplica constantes fijas a los objetivos antes de que la red los vea (distancia bobina-bobina x 1,15, curvatura x 0,96, error de campo x 0,90), elegidas sobre la mitad de los contornos de desarrollo; estos valores pueden no ser optimos para otros regimenes. Los pesos son el ultimo paso del entrenamiento, sin seleccion de checkpoint. El calculo de campo usa una suma de Biot-Savart gruesa (32 puntos por bobina), por lo que las metricas internas son aproximadas y la evaluacion final debe hacerse con el evaluador del benchmark. No se uso ningun contorno de evaluacion para entrenamiento, ajuste ni seleccion, pero si se leyeron identificadores y formas publicas del split de evaluacion para excluir duplicados.
- El modelo no incluye optimizador ni comprobacion del resultado: toda entrada ejecuta las mismas operaciones y no hay mecanismo interno para rechazar un coilset no factible.

## Enlaces

- Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coiltok-c
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Referencia citada en la model card: `phanerozoic/coilstellaration-direct` (archivo `fast.py`, licencia MIT); no se proporciona URL en la informacion disponible.
- No se proporcionan enlaces a papers, blogs, repositorios de codigo ni demos en la informacion disponible.
