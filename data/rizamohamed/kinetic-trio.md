# rizamohamed/kinetic-trio

## Resumen

Kinetic Trio es un ensamblado (ensemble) de tres modelos —Knot, Kernel y Phase— desarrollado por rizamohamed para la deteccion de fallos en ciclos de atornillado robotico con un robot UR3e. El sistema recibe trazas de par (torque), fuerza/par externo (wrench) y corriente electrica muestreadas a 100 Hz en 14 canales, y clasifica cada ciclo en cuatro categorias: operacion normal, tornillo danado, pieza extra o tornillo ausente. No es un modelo de lenguaje: es un clasificador de series temporales orientado a mantenimiento predictivo y control de calidad en lineas de montaje.

El modelo se distribuye como pesos en formato NumPy (`model.npz`) junto con un `config.json` y un script de inferencia (`run.py`), disenado para ejecutarse en CPU sin dependencias de frameworks de deep learning (solo NumPy). El repositorio ocupa 0.0 GB y la licencia es MIT. Su relevancia actual es limitada pero concreta: demuestra un flujo completo de deteccion de fallos fisicos en robotica industrial con un modelo ligero, reproducible y ejecutable en hardware modesto, aunque con un rendimiento desigual segun el tipo de fallo.

El modelo es experimental y el propio autor advierte explicitamente que no es apto para decisiones de seguridad ni para aceptacion automatizada de piezas. La generalizacion a otros robots distintos del UR3e es desconocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres modelos (Knot, Kernel, Phase) para clasificacion de series temporales; arquitectura interna de cada componente no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 1.000 muestras a 100 Hz (10 s) seleccionada 50 muestras antes del primer cambio en el esfuerzo de la herramienta |
| Tipos de cuantizacion | no disponible (pesos en NumPy float, sin cuantizacion documentada) |
| Idiomas soportados | en (la model card declara ingles; la tarea es numerica, no linguistica) |
| Licencia | MIT |
| Formato de pesos | NumPy (`model.npz`) con `config.json` y `run.py` |

## Arquitectura y entrenamiento

Kinetic Trio combina tres detectores: Knot, Kernel y Phase. La puntuacion final de ranking se calcula con un 50 % de Kernel, un 30 % de Phase y un 20 % de Knot; Kernel ya utiliza Phase internamente. Ademas, existe una comprobacion independiente de dano que combina el margen de una red neuronal con el soporte de los otros dos modelos para distinguir dano frente a normal. Las comprobaciones de pieza extra y tornillo ausente usan reglas separadas. Las puntuaciones mostradas son entradas de ranking y cada prediccion depende tambien de un umbral de fallo especifico.

El entrenamiento se apoyo en cinco folds sobre 1.103 ciclos de entrenamiento para guiar la regla de decision. Los datos provienen de la conversion FactoryNet AURSAD (14 canales a 100 Hz) y las cuatro ventanas de sensores alineadas estan adaptadas de AURSAD (Leporowski, Tola, Hansen e Iosifidis, CC BY 4.0). No se documenta en la informacion disponible el numero de tokens, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO (no aplicables a este tipo de modelo). La arquitectura interna concreta de cada componente (Knot, Kernel, Phase) no esta disponible en la informacion proporcionada.

## Capacidades

- Clasificacion de ciclos de atornillado robotico en cuatro clases: normal, tornillo danado, pieza extra y tornillo ausente.
- Deteccion de anomalias en series temporales multivariantes de 14 canales (torque, wrench, corriente) a 100 Hz.
- Inferencia en CPU usando unicamente NumPy, sin GPU ni frameworks de deep learning.
- Seleccion automatica de ventana de 1.000 muestras a partir del primer cambio en el esfuerzo de la herramienta, con repeticion de muestras de borde si es necesario.
- Soporte de mantenimiento predictivo y control de calidad en lineas de montaje.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, tool calling, capacidades de agente ni modo de razonamiento explicito.
- Capacidad multilingue no aplicable: la entrada es numerica.

## Casos de uso

- Control de calidad en linea de montaje: el modelo clasifica cada ciclo de atornillado de un UR3e en tiempo casi real y marca piezas con tornillo ausente (48/49 aciertos en evaluacion) para retirarlas antes de la siguiente estacion.
- Deteccion de pieza extra en ensamblaje: con una tasa de acierto de 12/23, puede usarse como primera capa de filtrado combinada con inspeccion humana para los casos marcados como sospechosos.
- Monitorizacion de desgaste de herramienta: al analizar trazas de torque y corriente, permite detectar patrones anomalos que sugieran fatiga del atornillador, aunque el modelo falla en la mayoria de tornillos danados (3/34) y no debe usarse como unico criterio.
- Prototipado rapido en robotica de investigacion: al ejecutarse solo con NumPy en CPU, es adecuado para validar pipelines de adquisicion y etiquetado de datos antes de entrenar modelos mas complejos.
- Integracion en sistemas embebidos o edge: el formato `model.npz` y la ausencia de dependencias pesadas permiten desplegarlo en controladores industriales o Raspberry Pi junto al robot.
- Reproduccion de experimentos academicos: sirve como linea base reproducible sobre el dataset AURSAD para comparar detectores de fallos fisicos, tal como documenta el autor en su comparativa publica.
- Formacion y demostracion: el cuaderno de Colab y los cuatro ejemplos incluidos permiten ilustrar el funcionamiento de un ensemble de clasificadores de series temporales en un contexto industrial.

## Benchmarks y rendimiento

Resultados en 376 ciclos de evaluacion (condicion held-out):

| Condicion | Aciertos |
|---|---:|
| Tornillo ausente | 48/49 |
| Pieza extra | 12/23 |
| Tornillo danado | 3/34 |
| Normal | 266/270 |

En total, Trio identifico 63 de 106 fallos con cuatro falsas alarmas. En los mismos 376 ciclos, Knot identifico 62 fallos con cinco falsas alarmas y Kernel identifico 88 fallos con nueve falsas alarmas. El autor senala que Trio fallo la mayoria de los tornillos danados y que el primer ejemplo incluido es precisamente un tornillo danado no detectado.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; la inferencia se ejecuta en CPU con NumPy.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier consumer GPU y en CPU de proposito general, incluidos dispositivos edge.
- Opciones de despliegue: script `run.py` con Python 3.12 y NumPy, o descarga mediante `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 0.0 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (376 ciclos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kinetic Trio | Ensemble (Knot + Kernel + Phase) | no disponible | Ventana de 1.000 muestras (10 s a 100 Hz) | 63/106 fallos, 4 falsas alarmas | MIT | Hugging Face |
| Knot | Detector individual | no disponible | no disponible | 62/106 fallos, 5 falsas alarmas | MIT | Hugging Face (`rizamohamed/kinetic-knot`) |
| Kernel | Detector individual | no disponible | no disponible | 88/106 fallos, 9 falsas alarmas | MIT | Hugging Face (coleccion Kinetic) |
| Phase | Detector individual | no disponible | no disponible | no disponible | MIT | Hugging Face (coleccion Kinetic) |

## Limitaciones y advertencias

- El propio autor declara que el modelo es experimental y no es apto para decisiones de seguridad ni para aceptacion automatizada de piezas.
- Rendimiento muy desigual: detecta bien tornillo ausente (48/49) y normal (266/270), pero falla la mayoria de tornillos danados (3/34) y acierta poco mas de la mitad de piezas extra (12/23).
- Las puntuaciones mostradas son entradas de ranking sin calibrar; cada prediccion depende de un umbral de fallo especifico.
- Generalizacion a otros robots distintos del UR3e desconocida.
- Requiere que la entrada respete exactamente el orden de canales y unidades de la conversion FactoryNet AURSAD (14 canales, 100 Hz); entradas mal formateadas produciran resultados invalidos.
- Riesgo de sesgo hacia la clase mayoritaria (normal), dado el desequilibrio entre clases en los datos de evaluacion.
- Restricciones de licencia: MIT permite uso comercial, pero los datos AURSAD subyacentes estan bajo CC BY 4.0 y requieren atribucion.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni usarse para tareas linguisticas.

## Enlaces

- Hugging Face: https://huggingface.co/rizamohamed/kinetic-trio
- Cuaderno de Colab: https://colab.research.google.com/github/rizamohamedt/kinetic/blob/main/diagnosis/aursad/try_trio.ipynb
- Kit offline: https://huggingface.co/rizamohamed/kinetic-trio/resolve/main/kinetic-trio.zip?download=true
- Comparativa de detectores: https://rizamohamed.com/kinetic/#physical-faults
- Predicciones completas (376): https://github.com/rizamohamedt/kinetic/blob/main/diagnosis/aursad/trio.csv
- Codigo de entrenamiento y exportacion: https://github.com/rizamohamedt/kinetic/tree/main/diagnosis/aursad
- Modelo Knot: https://huggingface.co/rizamohamed/kinetic-knot
- Coleccion Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Dataset FactoryNet AURSAD: https://huggingface.co/datasets/Forgis/FactoryNet
- Dataset AURSAD (DOI): https://doi.org/10.5281/zenodo.4559556
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
