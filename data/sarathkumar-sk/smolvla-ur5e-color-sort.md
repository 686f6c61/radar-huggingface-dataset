# sarathkumar-sk/smolvla-ur5e-color-sort

## Resumen
SmolVLA para clasificacion de cubos por color con un brazo robotico UR5e en simulacion. Lo desarrolla el usuario sarathkumar-sk como fine-tune de lerobot/smolvla_base, un modelo vision-language-action (VLA) de la libreria LeRobot. El modelo recibe dos imagenes de camara (vista cenital y de muneca, 256x256), el estado de las articulaciones y una instruccion textual del tipo "pon el cubo azul en la caja azul", y produce una secuencia de 50 movimientos cartesianos con apertura de pinza.

Resuelve el problema de mapear lenguaje natural e imagenes a acciones de control continuas mediante aprendizaje por imitacion, entrenado sobre 3.900 demostraciones generadas por un profesor de reinforcement learning. Es relevante como ejemplo reproducible de fine-tuning de un VLA en hardware modesto: la ultima ronda se completo en aproximadamente nueve horas y media sobre una T4 gratuita de Kaggle. El modelo es de simulacion exclusivamente y nunca ha controlado un robot fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), fine-tune de lerobot/smolvla_base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos consumidos via libreria lerobot y hf download) |

Entradas y salidas del modelo:

| Campo | Valor |
|---|---|
| Imagenes | Camara cenital y camara de muneca, 256 x 256 en color |
| Estado | 6 angulos articulares y apertura de la pinza |
| Texto | Una instruccion que nombra un color |
| Salida | 50 movimientos planificados de 5 numeros (x, y, z, rotacion, pinza) a 10 movimientos por segundo |

## Arquitectura y entrenamiento
SmolVLA es una arquitectura vision-language-action de la familia LeRobot que combina un codificador visual, un modulo de lenguaje y una cabeza de accion que emite trayectorias de control. El modelo parte de lerobot/smolvla_base y se ha fine-tuneado en rondas sucesivas; a partir de la segunda ronda se descongelo la parte de vision. La ronda final uso las 3.900 demostraciones completas durante 23.600 pasos con tamano de lote 8, en aproximadamente nueve horas y media sobre una GPU T4 de Kaggle.

Las demostraciones provienen de un profesor de reinforcement learning, por lo que el entrenamiento es de aprendizaje por imitacion sobre trayectorias generadas por un agente experto en el simulador MuJoCo. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a este tipo de modelo de accion.

## Capacidades
- Generacion de acciones roboticas continuas: 50 movimientos de 5 grados de libertad efectivos (x, y, z, rotacion, pinza) a 10 Hz.
- Comprension de instrucciones en lenguaje natural que nombran un color.
- Percepcion visual multimodal con dos camaras simultaneas (cenital y de muneca).
- Generalizacion a cambios de iluminacion, tonos de color y posicion de camara: 85 de 100 escenarios resueltos frente a 87 de 100 en condiciones familiares.
- Generalizacion a frases nunca vistas en entrenamiento: 76 de 100 escenarios resueltos.
- Control de un brazo UR5e simulado en MuJoCo con pinza siempre orientada hacia abajo.
- No se documenta soporte de tool calling, agentes multi-paso, matematicas, codigo ni otras capacidades de texto.

## Casos de uso
- Investigacion en aprendizaje por imitacion para robotica: sirve como referencia reproducible de fine-tuning de un VLA sobre un dataset propio de demostraciones, con un pipeline completo en GitHub y un coste de entrenamiento de horas en GPU gratuita.
- Simulacion de tareas pick-and-place en MuJoCo: el modelo ejecuta la tarea de recoger un cubo y depositarlo en la caja de su color, util como banco de pruebas para algoritmos de planificacion o de control.
- Evaluacion de robustez visual de modelos VLA: los resultados publicados con cambios de iluminacion, tonos y camara permiten comparar variantes del modelo frente a perturbaciones controladas.
- Generacion de datos sinteticos o politicas expertas en simulacion: la politica aprendida puede usarse para recolectar trayectorias adicionales o como linea base frente a un profesor de reinforcement learning.
- Docencia y prototipado de robotica: el modelo funciona sin GPU con unos 4 GB de memoria libre, lo que permite ejecutar demos en portatiles para explicar el ciclo percepcion-lenguaje-accion.
- Pruebas de integracion con LeRobot: validar el formato de observaciones (dos imagenes, estado articular e instruccion) y el bucle de control a 10 Hz antes de trasladar el pipeline a otro brazo o a otro conjunto de objetos.

## Benchmarks y rendimiento
Cada prueba uso los mismos 100 escenarios nuevos en MuJoCo y el modelo volvio a observar cada 3 movimientos.

| Prueba | Resueltos | Intervalo de confianza al 95% | Errores de color |
|---|---|---|---|
| Frases familiares | 87 de 100 | 79% a 92% | 4 |
| Iluminacion, tonos y posicion de camara cambiados | 85 de 100 | 77% a 91% | 6 |
| Frases nunca usadas en entrenamiento | 76 de 100 | 67% a 83% | 15 |
| Tres cubos en fila | 4 de 100 | 2% a 10% | 17 |

La prueba de tres cubos falla porque el brazo inicia el siguiente trabajo por encima de una caja, donde no ve el cubo siguiente. El codigo del proyecto devuelve ahora el brazo a su posicion inicial tras cada cubo, lo que resolvio 5 de 6 escenarios en una primera comprobacion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto en la informacion disponible.

## Requisitos de hardware
- Inferencia sin GPU: funciona en CPU, pero necesita unos 4 GB de memoria libre y se detiene unos segundos en cada nueva observacion.
- VRAM estimada: no disponible. El modelo base y el fine-tune se ejecutan en T4 (16 GB) durante el entrenamiento; no se publica el consumo de VRAM en inferencia.
- GPU recomendadas: cualquier GPU consumer con memoria suficiente para el modelo base de SmolVLA; el autor no especifica modelos concretos.
- Despliegue: la via documentada es el repositorio colorsort del proyecto (python -m colorsort.watch) tras descargar los pesos con hf download. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato de modelo de accion.
- Latencia y throughput: el control se ejecuta a 10 movimientos por segundo; el modelo replanifica 50 movimientos cada vez que observa. En CPU la observacion introduce pausas de varios segundos; no hay cifras de latencia en GPU.

## Comparativa con modelos similares
No se dispone de resultados comparativos en la informacion proporcionada. El modelo base lerobot/smolvla_base es el punto de partida, pero no se publican cifras de rendimiento en la misma tarea (URI de tarea UR5e color sort) que permitan una comparacion cuantitativa. Otras familias VLA como pi0 u OpenVLA no aparecen mencionadas en la informacion disponible.

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sarathkumar-sk/smolvla-ur5e-color-sort | Este modelo | no disponible | no disponible | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | Modelo base | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo simulacion: nunca ha controlado un robot real; la transferencia a hardware fisico no esta validada.
- Alcance restringido: tres colores, una sola forma de cubo y una pinza que siempre apunta hacia abajo.
- Una instruccion corresponde a un unico cubo, siempre dirigido a la caja del mismo color.
- Riesgo de alucinacion / error de accion: entre 4 y 17 errores de color sobre 100 escenarios segun la prueba, y hasta un 24% de fallos con frases fuera de distribucion.
- Encadenamiento de tareas: el rendimiento cae a 4 de 100 en tareas de tres cubos sin el retorno a posicion inicial; requiere el parche de reseteo del brazo.
- Idiomas: solo ingles en las instrucciones (no se documentan otros idiomas); la ficha de Hugging Face no declara idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo solo opera en el simulador UR5e de MuJoCo y fuera de ese entorno su utilidad practica es limitada.
- Datos de entrenamiento provenientes de un profesor de reinforcement learning: puede heredar sesgos de la politica experta en distribuciones de color, posicion y fraseo.
- Sin datos publicados de parametros, cuantizacion ni benchmarks de texto: no es posible estimar coste de despliegue ni comparar con alternativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sarathkumar-sk/smolvla-ur5e-color-sort
- Repositorio de codigo: https://github.com/sarathkumar-sk/ur5e-color-sort-vla
- Articulo con la historia completa: https://github.com/sarathkumar-sk/ur5e-color-sort-vla/blob/main/docs/ARTICLE.md
- Instrucciones de ejecucion: https://github.com/sarathkumar-sk/ur5e-color-sort-vla#run-it-yourself
- Dataset de entrenamiento: https://huggingface.co/datasets/sarathkumar-sk/ur5e-color-sort
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Demo animada: https://raw.githubusercontent.com/sarathkumar-sk/ur5e-color-sort-vla/main/docs/media/vla3_success.gif
