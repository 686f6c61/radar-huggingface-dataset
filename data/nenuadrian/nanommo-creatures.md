# nenuadrian/nanoMMO-creatures

## Resumen

nanoMMO-creatures es un conjunto de tres políticas de control motor entrenadas mediante aprendizaje por refuerzo (PPO) para criaturas simuladas en MuJoCo: una araña de 8 patas y 24 articulaciones, un Bone Hound de 4 patas y 12 articulaciones y un esqueleto de 2 piernas y 10 articulaciones. Lo publica el autor nenuadrian como parte del proyecto nanoMMO, un MMORPG de código abierto escrito desde cero en C++.

El problema que resuelve es el de generar locomoción bípeda y cuadrúpede/octópoda estable a partir de comandos de velocidad y dirección, sin controladores escritos a mano. Las políticas se entrenaron con la librería C++ Hades Neural Engine sobre diez cuerpos simultáneos, con presupuestos de 30 millones de pasos (araña y Bone Hound) y 50 millones (esqueleto), y se distribuyen como ficheros JSON de redes fully-connected con activación ELU.

Es relevante para desarrolladores e investigadores interesados en RL aplicado a robótica y videojuegos: el entrenamiento completo cabe en un Apple M4 Pro en 13-20 minutos por criatura, las políticas se ejecutan en Python con NumPy y en C++ con el visor incluido, y todo el código, los cuerpos y las recompensas son abiertos bajo licencia MIT. No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (MLP) con activación ELU; capas de 256 y 128 unidades más una salida por articulación; entrenada con PPO |
| Parametros totales | No disponible de forma agregada; por criatura, la red tiene capas de 256, 128 y una salida por articulación (24 en la araña, 12 en el Bone Hound, 10 en el esqueleto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; observación de tamaño fijo por paso: 87 (araña), 51 (Bone Hound), 45 (esqueleto); frecuencia de actuación de 50 Hz |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en JSON con coma flotante y la inferencia de referencia se hace en NumPy y C++ |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | JSON (`spider/policy.json`, `bone-hound/policy.json`, `skeleton/policy.json`) con `obs_norm`, `clip_observations`, `activation` y `layers` (pesos por filas y sesgos) |

## Arquitectura y entrenamiento

Cada criatura tiene su propia política: una MLP con activación ELU entre capas, capas ocultas de 256 y 128 unidades y una salida por articulación (24, 12 y 10 respectivamente). La observación incluye, en este orden, el vector unitario de "hacia abajo" en el marco del cuerpo (3), velocidad (3), giro (3), ángulos articulares, velocidades articulares, última acción, comando de movimiento (3), altura sobre el suelo (1) y fase de la marcha (2, seno y coseno). Las observaciones se normalizan con la media y la varianza registradas en entrenamiento y se recortan a un límite de 10.

El entrenamiento se realizó con PPO sobre diez cuerpos a la vez, usando Hades Neural Engine (librería C++ de RL) y LibTorch en el entrenador. Presupuestos: 30 millones de pasos para araña y Bone Hound, 50 millones para el esqueleto; tiempos de 15, 13 y 20 minutos respectivamente en un Apple M4 Pro. Los cuerpos, las recompensas y los ajustes de PPO están en el directorio `machine-learning/` del repositorio nanoMMO. No se documentan datos sobre composición de dataset ni técnicas de RLHF/DPO porque no aplica a este dominio.

## Capacidades

- Locomoción simulada en MuJoCo para tres morfologías: araña (8 patas, 24 articulaciones), Bone Hound (4 patas, 12 articulaciones) y esqueleto (2 piernas, 10 articulaciones).
- Seguimiento de comandos de velocidad forward/left y giro, con altura objetivo y fase de marcha como entradas.
- Actuación a 50 Hz con acciones escaladas (una acción de 1 equivale a medio radián respecto al centro del rango articular).
- Ejecución reproducible en Python con NumPy mediante `policy.py`; la diferencia frente al código C++ es inferior a 0,00003 en 50 observaciones por criatura.
- Visor interactivo en C++ (`nanommo_rl_view`) con control W A S D, Q/E para girar y R para reiniciar.
- No soporta tool calling, agentes multi-paso, capacidades multilingües, visión ni audio: es un controlador motor, no un modelo generativo de texto.

## Casos de uso

- Prototipado de controladores en robótica simulada: cargar `policy.json` en MuJoCo y evaluar el seguimiento de comandos antes de transferir la política a un robot real o a un simulador propio.
- Desarrollo de videojuegos con locomoción procedural: integrar `policy.py` o el visor C++ como controlador de NPCs y criaturas sin escribir animaciones a mano.
- Investigación en RL reproducible: reproducir el entrenamiento PPO con Hades Neural Engine y el entrenador LibTorch para estudiar sensibilidad a recompensas y curvas de aprendizaje.
- Benchmark de simulación ligera en portátiles: entrenar una política en menos de 20 minutos en un Apple M4 Pro permite iterar sobre recompensas y morfologías sin clúster GPU.
- Educación y demostraciones: el visor permite mostrar en tiempo real cómo una política aprende a caminar y comparar checkpoints de 0 a 50 millones de pasos.
- Validación de formatos de exportación: el JSON con `obs_norm`, `clip_observations` y `layers` sirve como referencia para implementar inferencia en otros lenguajes y verificar equivalencia numérica frente a NumPy y C++.
- Base para entrenar criaturas nuevas: reutilizar el flujo de entrenamiento y las definiciones de cuerpo (`spider.cc`, `bone_hound.cc`, `skeleton.cc`) como plantilla para añadir morfologías propias al MMORPG.

## Benchmarks y rendimiento

Los datos publicados son métricas de seguimiento de comandos, no benchmarks de modelos de lenguaje:

| Criatura | Pasos de entrenamiento | Tiempo en M4 Pro | Velocidad solicitada | Velocidad alcanzada |
|---|---|---|---|---|
| Araña | 30 millones | 15 minutos | 0,6 m/s | 0,57 m/s |
| Bone Hound | 30 millones | 13 minutos | 1,2 m/s | 1,13 m/s |
| Esqueleto | 50 millones | 20 minutos | 1,2 m/s | 1,18 m/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: las políticas son MLP pequeñas (capas de 256 y 128 unidades) y se ejecutan en NumPy o C++ sin GPU; el requisito práctico es tener MuJoCo para la simulación y el visor.
- Entrenamiento: 13-20 minutos por criatura en un Apple M4 Pro con LibTorch y Hades Neural Engine; no se especifican requisitos de VRAM ni GPU para entrenamiento.
- GPU dedicadas: no disponibles datos de rendimiento en A100, H100 o RTX 4090; el cuello de botella es la simulación MuJoCo, no la red.
- Despliegue: ejecución directa con Python (`policy.py`) y con el binario `nanommo_rl_view`; no hay integración documentada con vLLM, llama.cpp, Ollama o TGI porque no es un modelo de lenguaje.
- Latencia y throughput: la política actúa 50 veces por segundo (20 ms por paso) por diseño; no se publican mediciones de throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Morfologías | Pasos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanoMMO-creatures | Políticas PPO para MuJoCo | 3 (araña, Bone Hound, esqueleto) | 30-50 millones | MIT | Hugging Face y GitHub |
| Políticas de referencia de MuJoCo (no disponible en la información) | Controladores RL para MuJoCo | No disponible | No disponible | No disponible | No disponible |
| Controladores escritos a mano de nanoMMO | Control procedural | Araña | No aplica | MIT | Repositorio nanoMMO |

No se dispone de datos comparativos de rendimiento frente a otras políticas RL publicadas en la información proporcionada.

## Limitaciones y advertencias

- El suelo de entrenamiento era plano o con irregularidades de hasta 4 cm; las políticas no conocen escaleras ni obstáculos.
- El esqueleto es lento en desplazamiento lateral: 0,12 m/s cuando se le piden 0,2 m/s.
- La pata R1 de la araña baja aproximadamente el doble de veces de lo que pide la marcha.
- Cada política está ajustada a su propio cuerpo, cuyos pesos, muelles y límites están definidos en `spider.cc`, `bone_hound.cc` y `skeleton.cc`; no hay garantía de transferencia a morfologías distintas.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento simbólico, tool calling ni multilingüismo.
- La licencia MIT permite uso comercial, pero el proyecto no ofrece garantías de robustez en entornos físicos reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repositorio figura como 0.0 GB; conviene verificar la integridad de los ficheros al descargar.
- Las dos últimas limitaciones de la model card (lateralidad del esqueleto y frecuencia de la pata R1) indican que el rendimiento de seguimiento de comandos es aproximado, no exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nenuadrian/nanoMMO-creatures
- Web y documentación del proyecto: https://nanommo.github.io
- Documentación de aprendizaje por refuerzo: https://nanommo.github.io/ai/reinforcement-learning/
- Documentación de la araña: https://nanommo.github.io/ai/spiders/
- Guía de compilación y pruebas: https://nanommo.github.io/getting-started/#3-build-and-test
- Código fuente: https://github.com/nanoMMO/nanoMMO
- Directorio de machine learning: https://github.com/nanoMMO/nanoMMO/tree/main/machine-learning
- README del entrenador: https://github.com/nanoMMO/nanoMMO/blob/main/machine-learning/README.md
- Hades Neural Engine: https://github.com/nenuadrian/hades-neural-engine
- MuJoCo: https://github.com/google-deepmind/mujoco
- Jugar en el navegador: https://nanommo.github.io/play/
- Contribución: https://github.com/nanoMMO/nanoMMO/blob/main/CONTRIBUTING.md
- Issues: https://github.com/nanoMMO/nanoMMO/issues
- Serie de vídeos: https://www.youtube.com/playlist?list=PLJcOiy0pkaG4
- Discord: https://nanommo.github.io/discord
- Modelo relacionado (storyteller): https://huggingface.co/nenuadrian/nanoMMO-storyteller
