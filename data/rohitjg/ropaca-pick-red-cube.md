# rohitjg/ropaca-pick-red-cube

## Resumen

`rohitjg/ropaca-pick-red-cube` es una politica de control robotico basada en ACT (Action Chunking Transformer) de unos 51,6 millones de parametros, publicada por el usuario rohitjg (GitHub: rohitjg13) como parte del proyecto ropaca. El modelo resuelve una tarea muy acotada: recoger un cubo rojo de 2 a 3 cm sobre una mesa, con hasta dos cubos adicionales alrededor. Es relevante porque propone una abstraccion concreta para la transferencia entre brazos roboticos: la red nunca ve la cinematica del brazo, ya que ropaca sustituye la imagen real por una representacion en la que el brazo se dibuja como una mano simple, y la red solo predice donde debe situarse esa mano; la conversion a articulaciones la realiza ropaca.

El entrenamiento es exclusivamente simulado: 600 episodios generados por programa con cuatro tipos de brazo (SO-101, ReactorX-200, WidowX 250 S y Franka Panda). En evaluacion en simulacion sobre 100 escenas nuevas por brazo obtiene entre 56 y 98 aciertos sobre 100, incluyendo brazos no vistos en entrenamiento (ViperX 300 S, UFACTORY xArm 7, Kinova Gen3 lite y ARX L5). El autor advierte explicitamente de que nadie lo ha probado en un brazo fisico.

El modelo se distribuye como pesos safetensors en un repositorio de 0,2 GB bajo licencia Apache 2.0, integrado en el ecosistema LeRobot, y se invoca mediante la herramienta de linea de comandos `ropaca` (version 0.6.0 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con representacion de mano simplificada |
| Parametros totales | 51.586.694 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo es una politica de imitacion ACT (Action Chunking Transformer), el esquema de LeRobot en el que un transformer predice una secuencia de acciones futuras (chunks) a partir de observaciones de camara y del estado del robot. La innovacion del planteamiento esta en la entrada: ropaca elimina el brazo de la imagen de camara y lo sustituye por un dibujo estandarizado de una mano; la red predice unicamente la posicion y orientacion de esa mano abstraida y ropaca resuelve la cinematica inversa para el brazo concreto. Esto hace que el mismo conjunto de pesos pueda reutilizarse en brazos con cinematica distinta.

El entrenamiento se realizo desde inicializacion aleatoria (el autor indica que no contiene pesos de terceros) con 600 ejemplos simulados generados por programa, cubriendo cuatro tipos de brazo. No se menciona el uso de RLHF, DPO ni ajuste por preferencias; el objetivo es puramente conductual por imitacion. No se detallan el numero de tokens, la composicion exacta del dataset, la resolucion de imagen ni la longitud de los chunks de accion en la informacion disponible.

## Capacidades

- Manipulacion robotica en simulacion: recoger un cubo rojo de 2 a 3 cm sobre una mesa con hasta dos cubos distractores.
- Prediccion de acciones en el espacio de una "mano" abstraida, independiente del brazo, con conversion a articulaciones por parte de ropaca.
- Generalizacion entre brazos: evaluado en 8 brazos simulados, incluidos 4 no vistos en entrenamiento.
- Requisitos de compatibilidad: al menos 5 articulaciones, dos dedos con apertura de 35 mm, camara, y capacidad de apuntar hacia abajo a 17-30 cm de la base del brazo (comprobable con `ropaca check`).
- No tiene capacidades de generacion de texto, codigo, vision general, matematicas, tool calling, agentes ni multilingues: es un modelo de politica robotica de tarea unica.

## Casos de uso

- Prototipado de politicas de agarre en simulacion: ejecutar `ropaca run pick-red-cube --arm <modelo> --sim` para validar un brazo candidato antes de invertir en hardware.
- Evaluacion de transferencia entre morfologias: comparar el exito de la misma politica en brazos de distinta cinematica (SO-101, Franka Panda, ViperX 300 S, xArm 7, etc.) sin reentrenar.
- Filtro de seguridad previo a hardware real: ropaca solo permite mover un brazo fisico de un tipo nuevo si la politica supera al menos la mitad de 20 ensayos simulados, por lo que el modelo actua como test automatico de viabilidad.
- Docencia e investigacion en imitation learning: caso reproducible y ligero (51,6 M de parametros, 0,2 GB) para estudiar generalizacion de politicas ACT con entradas abstraidas.
- Benchmark de pipelines de robotica simulada: servir como referencia base para comparar representaciones de observacion (imagen real frente a mano dibujada) en tareas de pick-and-place.
- Integracion en flujos LeRobot: al estar empaquetado con `library_name: lerobot` y safetensors, puede cargarse en scripts propios de entrenamiento o evaluacion dentro del ecosistema LeRobot.

## Benchmarks y rendimiento

Resultados en simulacion con `ropaca test`, 100 escenas nuevas por brazo (datos de la model card):

| Brazo | Visto en entrenamiento | Aciertos sobre 100 |
|---|---|---|
| ReactorX-200 | si | 98 |
| WidowX 250 S | si | 98 |
| Franka Panda | si | 73 |
| SO-101 | si | 64 |
| ViperX 300 S | no | 97 |
| UFACTORY xArm 7 | no | 94 |
| ARX L5 | no | 88 |
| Kinova Gen3 lite | no | 56 |

El autor matiza que los dos ultimos brazos solo alcanzan estos valores tras dos correcciones en ropaca descubiertas precisamente con esos brazos; antes de ellas obtenian 35 y 7 sobre 100, y con el criterio previamente fijado la respuesta a "funciona con brazos nuevos" era "parcialmente". No se publican benchmarks de MMLU, HumanEval, GSM8K ni equivalentes, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,6 M de parametros en safetensors y un tamano de repositorio de 0,2 GB, el modelo cabe con holgura en cualquier GPU consumer, e incluso en CPU para inferencia de baja frecuencia.
- GPU recomendadas: no hay recomendacion del autor; por tamano, cualquiera de gama media o superior (RTX 3060, RTX 4070, RTX 4090) es suficiente; A100/H100 no son necesarias y solo tendrian sentido para ejecucion masiva en paralelo.
- Cabe en GPU consumer: si, en practicamente todas las actuales, dado que los pesos ocupan del orden de 200 MB.
- Opciones de despliegue: el flujo previsto es la herramienta `ropaca` (instalacion con `uv tool install --python 3.13 ropaca`), que descarga el modelo a peticion; pesos en safetensors compatibles con la libreria `lerobot`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de politica robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| rohitjg/ropaca-pick-red-cube | Politica ACT para pick-and-place en simulacion | 51,6 M | Apache 2.0 | Hugging Face + ropaca 0.6.0+ |
| Otros modelos ACT de LeRobot | Politicas de imitacion por tarea | no disponible | no disponible | no disponible en la informacion proporcionada |
| Politicas VLA genericas | Vision-Language-Action multiuso | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos comparativos fiables de modelos equivalentes en la informacion proporcionada; la comparativa detallada con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Exclusivamente simulado: el autor indica que nadie lo ha probado en un brazo fisico y que solo ha visto imagenes simuladas, por lo que cabe esperar fallos en hardware real.
- Tarea unica: solo recoge un cubo rojo de 2 a 3 cm con hasta dos cubos distractores; no generaliza a otros objetos, colores, alturas ni tareas.
- Rendimiento desigual segun brazo: 56 sobre 100 en Kinova Gen3 lite y 64 sobre 100 en SO-101 en simulacion, ambos por debajo del 70 %.
- Dependencia de correcciones del entorno: parte del buen resultado en brazos no vistos depende de correcciones introducidas en ropaca, no solo de los pesos.
- Restricciones fisicas del brazo: requiere al menos 5 articulaciones, apertura de dedos de 35 mm, camara y capacidad de apuntar hacia abajo a 17-30 cm de la base.
- Riesgo de alucinacion en el sentido habitual no aplica, pero si el de predicciones de accion invalidas fuera de la distribucion simulada.
- Restriccion de version: ropaca 0.6.0 no puede cargar la red con Python 3.14; hay que usar Python 3.13.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantia de idoneidad para entornos fisicos o de seguridad.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohitjg/ropaca-pick-red-cube
- Repositorio ropaca: https://github.com/rohitjg13/ropaca
- Experimento "any-picture": https://github.com/rohitjg13/ropaca/blob/main/experiments/any-picture/README.md
