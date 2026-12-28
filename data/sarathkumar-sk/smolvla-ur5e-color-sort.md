# sarathkumar-sk/smolvla-ur5e-color-sort

## Resumen

SmolVLA para clasificación de colores con un brazo UR5e es un modelo de vision-language-action (VLA) afinado a partir de `lerobot/smolvla_base` por el usuario sarathkumar-sk. El modelo recibe dos imagenes de camara (vista cenital y camara de muneca, 256 x 256 en color), el estado del robot (6 angulos articulares y apertura de la pinza) y una instruccion textual en ingles del tipo "put the blue cube in the blue bin", y produce una secuencia de 50 movimientos planificados con 5 valores cada uno (x, y, z, rotacion y pinza) a 10 movimientos por segundo.

Se trata de un afinado de imitacion entrenado sobre 3.900 demostraciones generadas por un profesor de aprendizaje por refuerzo en el simulador MuJoCo. Su relevancia practica es acotada pero clara: demuestra un flujo completo de entrenamiento VLA de bajo coste (unas nueve horas y media en una T4 gratuita de Kaggle), con un modelo de 450 millones de parametros que puede ejecutarse sin GPU con unos 4 GB de memoria libre.

El modelo esta pensado exclusivamente para simulacion y para una tarea muy restringida: tres colores, una forma de cubo y una pinza que siempre apunta hacia abajo. Su valor principal es como referencia reproducible de un pipeline VLA, no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; vision + lenguaje + politica de accion |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (instruccion textual breve, una sola frase con un color) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un afinado de `lerobot/smolvla_base`, un VLA que combina un codificador visual, un modulo de lenguaje para procesar la instruccion textual y una cabeza de politica que emite acciones continuas. La entrada visual son dos imagenes RGB de 256 x 256 (camara cenital y camara de muneca); la entrada de estado son 6 angulos articulares mas la apertura de la pinza; la entrada de texto es una instruccion con un color. La salida es un chunk de 50 movimientos de 5 dimensiones (x, y, z, rotacion y apertura de pinza) a 10 Hz.

El entrenamiento se hizo en rondas sobre el dataset `sarathkumar-sk/ur5e-color-sort`, con la parte visual descongelada a partir de la segunda ronda. La ultima ronda utilizo las 3.900 demostraciones durante 23.600 pasos con tamano de lote 8, en aproximadamente nueve horas y media sobre una GPU T4 gratuita de Kaggle. Las demostraciones proceden de un profesor de aprendizaje por refuerzo. No se detalla en la model card el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas en espacio de articulaciones/espacio de tarea a partir de imagenes y texto.
- Comprension de instrucciones en ingles con un color ("put the blue cube in the blue bin" y variantes).
- Percepcion visual conjunta de dos camaras (cenital y de muneca).
- Generalizacion a iluminacion, tonos y posicion de camara cambiados (85 de 100 escenarios nuevos resueltos).
- Generalizacion a frases nunca vistas en entrenamiento (76 de 100 resueltas).
- Ejecucion de tareas encadenadas de tres cubos si el brazo vuelve a la posicion inicial entre tareas (76 de 100).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (politica de imitacion de un solo paso por instruccion).
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Investigacion en imitation learning: uso como linea base reproducible para comparar tecnicas de fine-tuning VLA sobre un dataset pequeno (3.900 demostraciones) y con un presupuesto de computo minimo.
- Validacion de pipelines LeRobot: el modelo sirve para comprobar de extremo a extremo la carga de checkpoints, la lectura de observaciones (dos imagenes, estado articular y texto) y la ejecucion de chunks de accion a 10 Hz.
- Prototipado de tareas pick-and-place en simulacion: permite probar instrucciones por color en MuJoCo antes de trasladar el diseno a un manipulador UR5e real.
- Experimentos de robustez visual: con 85 de 100 aciertos bajo cambios de iluminacion, tonos y camara, es util para estudiar sensibilidad al dominio visual en politicas VLA.
- Evaluacion de generalizacion linguistica: las pruebas con frases no vistas (76 de 100) permiten medir cuanto depende el modelo de plantillas fijas de instruccion.
- Educacion y demostraciones: se ejecuta sin GPU con unos 4 GB de memoria libre, lo que facilita clases y talleres sobre robotica y aprendizaje por imitacion en equipos domesticos.
- Generacion de datos sinteticos de referencia: combinado con el profesor RL y el dataset original, sirve para estudiar tecnicas de destilacion de politicas en robotica.

## Benchmarks y rendimiento

Evaluacion en MuJoCo sobre los mismos 100 escenarios nuevos, con reobservacion cada 3 movimientos:

| Prueba | Resueltos | Intervalo 95 % | Errores de color |
|---|---|---|---|
| Frases familiares | 87 de 100 | 79 % a 92 % | 4 |
| Iluminacion, tonos y posicion de camara cambiados | 85 de 100 | 77 % a 91 % | 6 |
| Frases nunca usadas en entrenamiento | 76 de 100 | 67 % a 83 % | 15 |
| Tres cubos seguidos, volviendo al inicio tras cada uno | 76 de 100 | 67 % a 83 % | 10 |
| Tres cubos seguidos, yendo directo al siguiente | 4 de 100 | 2 % a 10 % | 17 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general en la informacion disponible, ya que el modelo esta especializado en control robotico simulado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card indica que funciona sin GPU con aproximadamente 4 GB de memoria libre.
- GPU recomendadas: no especificadas; el entrenamiento se realizo en una T4 de Kaggle.
- Cabe en GPU de consumo: si, segun la indicacion de funcionamiento sin GPU y el requisito de unos 4 GB de memoria.
- Opciones de despliegue: libreria `lerobot` mediante el script `python -m colorsort.watch --vla runs/vla --every 3 --episodes 3`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; en CPU el modelo "pausa unos segundos cada vez que mira" segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sarathkumar-sk/smolvla-ur5e-color-sort | 450.046.176 | Dos imagenes 256 x 256, estado de 7 valores, instruccion de un color | 87/100 en escenarios familiares; 76/100 con frases nuevas | Apache 2.0 | Hugging Face, 37 descargas |
| lerobot/smolvla_base | no disponible en la informacion proporcionada | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo simulacion: el modelo nunca ha controlado un robot real.
- Dominio muy restringido: tres colores, una unica forma de cubo y una pinza que siempre apunta hacia abajo.
- Una sola instruccion por tarea: un cubo por instruccion y siempre hacia la caja del mismo color.
- Encadenamiento deficiente sin retorno al inicio: con tres cubos seguidos y sin volver a la posicion inicial el exito cae a 4 de 100, porque el brazo inicia la siguiente tarea sobre una caja y no ve el cubo siguiente. El codigo del proyecto aplica un movimiento fijo de retorno.
- Errores de color: se registran entre 4 y 17 errores de color por cada 100 escenarios segun la prueba.
- Sensibilidad a la instruccion: con frases no vistas en entrenamiento baja del 87 % al 76 % de exito.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto libre, pero si en la seleccion erronea de color u objetivo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo esta limitado a la tarea simulada descrita y no se ofrece ninguna garantia de transferencia a entornos reales.
- Modelo con muy poca adopcion (37 descargas, 0 likes) y actualizado por ultima vez el 25 de diciembre de 2026: conviene revisar el codigo del repositorio antes de integrarlo en cualquier flujo.

## Enlaces

- Hugging Face: https://huggingface.co/sarathkumar-sk/smolvla-ur5e-color-sort
- Repositorio de codigo: https://github.com/sarathkumar-sk/ur5e-color-sort-vla
- Articulo explicativo: https://github.com/sarathkumar-sk/ur5e-color-sort-vla/blob/main/docs/ARTICLE.md
- Demo (GIF): https://raw.githubusercontent.com/sarathkumar-sk/ur5e-color-sort-vla/main/docs/media/vla3_success.gif
- Dataset de entrenamiento: https://huggingface.co/datasets/sarathkumar-sk/ur5e-color-sort
- Modelo base: https://huggingface.co/lerobot/smolvla_base
