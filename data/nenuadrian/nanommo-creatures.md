# nenuadrian/nanoMMO-creatures

## Resumen

nanoMMO-creatures es un conjunto de tres politicas de aprendizaje por refuerzo (PPO) que controlan la locomocion de criaturas simuladas en MuJoCo: una arana de 8 patas y 24 articulaciones, un Bone Hound de 4 patas y 12 articulaciones y un esqueleto de 2 patas y 10 articulaciones. Lo publica el autor nenuadrian como parte de nanoMMO, un MMORPG de codigo abierto escrito desde cero en C++.

Las politicas se entrenaron con PPO usando Hades Neural Engine, una libreria de C++ para aprendizaje por refuerzo, simulando diez cuerpos en paralelo. Cada politica es una red neuronal pequeña de tipo MLP con capas de 256, 128 y una salida por articulacion, serializada en JSON. El conjunto es relevante porque demuestra un flujo completo de entrenamiento de controladores de locomocion en un entorno de videojuego real, reproducible en minutos en un portatil Apple M4 Pro y ejecutable tanto en C++ como en Python con NumPy.

No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto. Su interfaz es un vector de observacion de 45 a 87 numeros (segun la criatura) y una accion por articulacion a 50 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) con activacion ELU; capas de 256, 128 y una salida por articulacion |
| Parametros totales | No disponible de forma explicita; estructura de capas 256-128-salidas por articulacion (del orden de decenas de miles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 87 (arana), 51 (Bone Hound) o 45 (esqueleto) observaciones |
| Tipos de cuantizacion | No disponible; pesos en JSON en precision completa |
| Idiomas soportados | No aplica (modelo de control, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | JSON (`policy.json`), con pesos por filas, sesgos, medias y varianzas de normalizacion |

## Arquitectura y entrenamiento

Cada criatura tiene su propia politica, una red MLP con activacion ELU entre capas y dimensiones 256, 128 y el numero de articulaciones como salida (24 para la arana, 12 para el Bone Hound y 10 para el esqueleto). La entrada se normaliza con la media y la varianza de las observaciones recogidas durante el entrenamiento y se recorta a 10 unidades normalizadas. Las observaciones incluyen vector de gravedad, velocidad, giro, angulos y velocidades articulares, ultima accion, comando de movimiento, altura sobre el suelo y fase de la marcha. La accion se emite 50 veces por segundo y un valor de 1 equivale a 0,5 radianes respecto al centro del rango de la articulacion.

El entrenamiento se realizo con PPO mediante Hades Neural Engine, entrenando diez cuerpos simultaneamente. La arana y el Bone Hound se entrenaron 30 millones de pasos (15 y 13 minutos respectivamente en un M4 Pro); el esqueleto, 50 millones de pasos (20 minutos). El suelo de entrenamiento fue plano o con irregularidades de hasta 4 cm.

## Capacidades

- Locomocion bípeda, cuadrupeda y octopoda en MuJoCo siguiendo comandos de velocidad hacia delante, lateral y giro.
- Control articular continuo a 50 Hz con acciones acotadas por articulacion.
- Adaptacion a terreno plano y a irregularidades de hasta 4 cm.
- Normalizacion de observaciones integrada en el propio archivo de politica.
- Ejecucion en C++ mediante el visor `nanommo_rl_view` (control manual con W A S D, Q/E y R) y en Python con `policy.py` y NumPy, con una discrepancia inferior a 0,00003 en 50 observaciones frente al codigo C++.
- No dispone de capacidades de lenguaje, vision, tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Prototipado de controladores de locomocion en videojuegos: sustituir animaciones por politicas entrenadas para criaturas con fisica articulada, integrando `policy.json` en el motor C++ de nanoMMO o en cualquier proyecto que use MuJoCo.
- Investigacion educativa en aprendizaje por refuerzo: el repositorio incluye cuerpos, funcion de recompensa, hiperparametros de PPO y curvas de entrenamiento, lo que permite reproducir el flujo completo en menos de una hora en un portatil.
- Comparacion de algoritmos de RL: las politicas actuan como referencia base para evaluar PPO frente a otros algoritmos sobre los mismos cuerpos y recompensas.
- Validacion cruzada de implementaciones: `policy.py` sirve para verificar que una reimplementacion de inferencia en otro lenguaje (C++, Rust, ONNX) coincide con la referencia NumPy dentro de una tolerancia de 3e-5.
- Generacion de datos sinteticos de movimiento: las politicas a 50 Hz pueden registrar trayectorias articulares para entrenar modelos de imitacion o controladores predictivos.
- Demostraciones interactivas: el visor con controles W A S D permite mostrar el comportamiento de cada criatura en tiempo real durante charlas o talleres.
- Investigacion en morfologia y control: los tres cuerpos con distinto numero de articulaciones y observaciones (87, 51 y 45) permiten estudiar como escala el aprendizaje con la complejidad del cuerpo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta metricas de entrenamiento especificas por criatura:

| Criatura | Articulaciones | Observaciones | Pasos de entrenamiento | Tiempo en M4 Pro | Velocidad alcanzada (de la solicitada) |
|---|---|---|---|---|---|
| Arana | 24 | 87 | 30 millones | 15 minutos | 0,57 de 0,6 m/s |
| Bone Hound | 12 | 51 | 30 millones | 13 minutos | 1,13 de 1,2 m/s |
| Esqueleto | 10 | 45 | 50 millones | 20 minutos | 1,18 de 1,2 m/s |

## Requisitos de hardware

- Inferencia en Python: solo requiere NumPy y el paquete `huggingface_hub`; funciona en CPU sin requisitos de VRAM.
- Inferencia en C++: el visor requiere compilar con CMake en el preset `machine-learning` y descarga MuJoCo; el entrenamiento y el visor usan LibTorch, con GPU recomendada pero no obligatoria.
- Entrenamiento: los tiempos reportados (13 a 20 minutos) corresponden a un Apple M4 Pro; en GPU dedicada no se han publicado mediciones.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; las opciones son el visor C++ de nanoMMO o `policy.py` en Python.
- Latencia: la politica actua a 50 Hz por diseno, es decir, un paso de inferencia cada 20 ms; el tiempo real de ejecucion no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanoMMO-creatures | Politicas PPO para locomocion en MuJoCo | MLP 256-128-salidas por articulacion | 45 a 87 observaciones | MIT | Hugging Face y GitHub |
| Comparativa con otros modelos de locomocion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El terreno de entrenamiento fue plano o con irregularidades de hasta 4 cm; las politicas no conocen escaleras ni obstaculos.
- El esqueleto es lento en desplazamiento lateral: 0,12 m/s cuando se le piden 0,2 m/s.
- La pata R1 de la arana baja aproximadamente el doble de lo que pide la marcha.
- Cada politica esta ajustada a un cuerpo concreto cuyos pesos, muelles y limites estan definidos en `spider.cc`, `bone_hound.cc` y `skeleton.cc`; no es transferible a otros cuerpos sin reentrenamiento.
- Al ser un modelo de control, no tiene sesgos de lenguaje ni riesgo de alucinacion en el sentido habitual, pero si puede generalizar mal fuera de la distribucion de observaciones vista en entrenamiento.
- La licencia MIT permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales.
- El repositorio de Hugging Face tiene 0 joyas de descarga y 0,0 GB reportados, lo que sugiere que los pesos pueden estar en el repositorio de GitHub en lugar del hub; conviene verificar que `snapshot_download` con la revision `v1` devuelve los archivos `policy.py` y las carpetas `spider/`, `bone-hound/` y `skeleton/`.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/nenuadrian/nanoMMO-creatures)
- [Sitio web de nanoMMO](https://nanommo.github.io)
- [Documentacion de aprendizaje por refuerzo](https://nanommo.github.io/ai/reinforcement-learning/)
- [Documentacion sobre aranas](https://nanommo.github.io/ai/spiders/)
- [Guia de compilacion y pruebas](https://nanommo.github.io/getting-started/#3-build-and-test)
- [Jugar en el navegador](https://nanommo.github.io/play/)
- [Repositorio de codigo nanoMMO](https://github.com/nanoMMO/nanoMMO)
- [Carpeta machine-learning del repositorio](https://github.com/nanoMMO/nanoMMO/tree/main/machine-learning)
- [README del entrenador](https://github.com/nanoMMO/nanoMMO/blob/main/machine-learning/README.md)
- [Hades Neural Engine](https://github.com/nenuadrian/hades-neural-engine)
- [MuJoCo](https://github.com/google-deepmind/mujoco)
- [Guia de contribucion](https://github.com/nanoMMO/nanoMMO/blob/main/CONTRIBUTING.md)
- [Issues abiertos](https://github.com/nanoMMO/nanoMMO/issues)
- [Discord](https://nanommo.github.io/discord)
- [Serie de videos en YouTube](https://www.youtube.com/playlist?list=PLJcOiy0pkaG4)
