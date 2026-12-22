# rizamohamed/kinetic-knot

## Resumen

Kinetic Knot es un clasificador neuronal de dos ramas desarrollado por rizamohamed para la deteccion de fallos fisicos en ciclos de atornillado roboticos. A partir de trazas de par, esfuerzo (wrench) y corriente capturadas por un robot UR3e, el modelo predice cuatro clases: operacion normal, tornillo danado, pieza extra o tornillo ausente. No es un modelo de lenguaje: es un detector de series temporales orientado a mantenimiento predictivo y control de calidad en linea de montaje.

El modelo se distribuye como un kit offline de NumPy puro (sin dependencias de frameworks de deep learning), lo que permite inferencia en CPU con requisitos minimos. Se entrena sobre datos derivados del dataset FactoryNet/AURSAD, con 1.103 ciclos de entrenamiento y 376 ciclos de evaluacion. Su relevancia actual radica en que demuestra un enfoque ligero y reproducible para inspeccion automatizada de procesos de ensamblaje, aunque su rendimiento en la clase de tornillo danado es muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador neuronal de dos ramas; cada rama promedia tres redes con 64 unidades ocultas y entradas lineales a trozos |
| Parametros totales | no disponible (pesos exportados en `model.npz`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 1.000 muestras a 100 Hz (10 s) |
| Tipos de cuantizacion | no disponible (inferencia en NumPy con pesos en punto flotante) |
| Idiomas soportados | en (documentacion); el modelo procesa senales numericas, no texto |
| Licencia | MIT |
| Formato de pesos | NumPy (`.npz`), acompanado de `config.json` |

## Arquitectura y entrenamiento

Kinetic Knot emplea una arquitectura de dos ramas especializadas. La rama de dano examina el timing relativo y las cargas pico para detectar tornillos danados. La segunda rama utiliza patrones locales de par y carga para puntuar piezas extra y tornillos ausentes. Cada rama promedia las salidas de tres redes neuronales de 64 unidades ocultas con activaciones lineales a trozos (piecewise linear), lo que reduce la varianza de la prediccion individual.

El entrenamiento utiliza 1.103 ciclos del dataset FactoryNet (conversion AURSAD), con 14 canales a 100 Hz. Las cuantiles de caracteristicas, los pesos y los umbrales de alarma se calcularon exclusivamente con los folds de entrenamiento, evitando fuga de datos. El runner selecciona una ventana de 1.000 muestras que comienza 50 muestras antes del primer cambio en el esfuerzo de la herramienta, repitiendo muestras de borde si es necesario. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion de series temporales de sensores roboticos en cuatro clases: normal, tornillo danado, pieza extra y tornillo ausente.
- Deteccion de anomalias fisicas en ciclos de atornillado mediante dos ramas especializadas.
- Inferencia en CPU con NumPy puro, sin GPU ni frameworks de deep learning.
- Procesamiento de ventanas de 1.000 muestras a 100 Hz con 14 canales en el orden y unidades del dataset FactoryNet AURSAD.
- Puntuacion no calibrada por clase, util para ranking interno de fallos.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision, audio, tool calling ni capacidades de agentes.

## Casos de uso

- Control de calidad en linea de montaje: el modelo puede evaluar cada ciclo de atornillado de un UR3e y marcar posibles tornillos ausentes o piezas extra antes de que la pieza avance a la siguiente estacion, gracias a su inferencia en CPU y a la ventana fija de 10 segundos.
- Mantenimiento predictivo experimental: permite monitorizar patrones de par y corriente para detectar desviaciones en el proceso, aunque su uso debe ser solo como senal complementaria dado el bajo recall en tornillos danados.
- Prototipado rapido de detectores de anomalias: al distribuirse como kit NumPy con `run.py`, sirve como base reproducible para investigadores que quieran sustituir el modelo por otro clasificador sobre los mismos 14 canales.
- Analisis offline de registros historicos: el script `run.py cycle.npy` permite procesar ciclos grabados y comparar predicciones con etiquetas conocidas para auditar la linea de produccion.
- Educacion y demostracion de series temporales: el modelo ilustra un pipeline completo (ventana deslizante, dos ramas, umbrales) en un caso industrial concreto sin requerir GPU.
- Benchmark interno de detectores: al compartir los mismos 376 ciclos de evaluacion que otros experimentos Kinetic, permite comparar variantes de arquitectura en igualdad de condiciones.

## Benchmarks y rendimiento

Resultados de evaluacion sobre 376 ciclos retenidos (mismos que experimentos Kinetic previos):

| Condicion retenida | Correctos |
|---|---:|
| Tornillo ausente | 48/49 |
| Pieza extra | 11/23 |
| Tornillo danado | 3/34 |
| Normal | 265/270 |

Resumen: 62/106 fallos identificados correctamente y 5/270 falsos positivos. La rama de dano rankeo el dano por encima de los otros dos fallos en 32 de 34 tornillos danados, pero solo tres superaron su umbral. Comparativa con otros detectores sobre el mismo conjunto:

| Modelo | Fallos identificados | Alarmas |
|---|---:|---:|
| Kinetic Knot | 62 | 5 |
| Kinetic Temporal | 63 | 7 |
| Kernel baseline | 88 | 9 |

## Requisitos de hardware

- VRAM: no aplica; inferencia en CPU con NumPy.
- GPU recomendadas: ninguna; el modelo no requiere GPU.
- Cabe en cualquier CPU consumer; el coste principal es cargar `model.npz` y procesar ventanas de 1.000 x 14.
- Opciones de despliegue: script `run.py` con Python 3.12 y NumPy; descarga via Hugging Face CLI (`hf download`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Fallos detectados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinetic Knot | no disponible (3 redes x 64 unidades por rama) | 1.000 muestras a 100 Hz | 62/106 (5 alarmas) | MIT | Hugging Face |
| Kinetic Temporal | no disponible | no disponible | 63/106 (7 alarmas) | no disponible | Hugging Face |
| Kernel baseline | no disponible | no disponible | 88/106 (9 alarmas) | no disponible | referenciado en model card |

## Limitaciones y advertencias

- Bajo recall en tornillo danado: solo 3 de 34 casos detectados; el modelo no es apto para decisiones de seguridad ni aceptacion automatica de piezas.
- La primera prediccion del ejemplo incluido es un falso negativo (tornillo danado clasificado como normal).
- Los scores de salida no estan calibrados.
- Generalizacion a otros robots distinta del UR3e es desconocida.
- Requiere que la entrada respete exactamente el orden de canales y unidades del dataset FactoryNet AURSAD; cualquier desviacion invalida la prediccion.
- Solo documentado en ingles y orientado a senales numericas; no aplica a tareas de texto.
- Licencia MIT para codigo y modelo, pero los datos AURSAD subyacentes estan bajo CC BY 4.0 y requieren atribucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rizamohamed/kinetic-knot
- Kit offline: https://huggingface.co/rizamohamed/kinetic-knot/resolve/main/kinetic-knot.zip?download=true
- Configuracion: https://huggingface.co/rizamohamed/kinetic-knot/blob/main/config.json
- Comparativa de detectores: https://rizamohamed.com/kinetic/#physical-faults
- Predicciones completas (376): https://github.com/rizamohamedt/kinetic/blob/main/diagnosis/aursad/knot.csv
- Codigo de entrenamiento y exportacion: https://github.com/rizamohamedt/kinetic/tree/main/diagnosis/aursad
- Coleccion Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Modelo Kinetic Temporal: https://huggingface.co/rizamohamed/kinetic-temporal
- Dataset FactoryNet: https://huggingface.co/datasets/Forgis/FactoryNet
- Dataset AURSAD: https://doi.org/10.5281/zenodo.4559556
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
