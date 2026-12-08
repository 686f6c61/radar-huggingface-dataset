# station124512/connectailab-rl-station124512-v1-lunarlander

## Resumen

connectailab-rl-station124512-v1-lunarlander es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo DQN (Deep Q-Network) para resolver el entorno LunarLander-v3 de Gymnasium, en el que un modulo lunar debe aterrizar de forma controlada sobre una plataforma. Lo desarrolla el usuario station124512 en el marco de la colaboracion entre CONNECT AI LAB y AI CITY BUILDERS, dentro de un curso de aprendizaje por refuerzo, y no es un modelo de lenguaje: es una politica neuronal de pequeno tamano que mapea un vector de estado de 8 dimensiones a una de 4 acciones discretas.

La red es un perceptron multicapa (MLP) con dos capas ocultas de 128 neuronas y activacion ReLU, entrenado durante 200.000 pasos con un factor de descuento de 0,99, tasa de aprendizaje de 0,0005, exploracion del 30 por ciento y sincronizacion de la red objetivo cada 500 pasos. El resultado declarado por el autor es una recompensa media de 215,6 en 10 episodios no vistos, por encima del umbral de 200 que el entorno considera exito.

Su relevancia es principalmente educativa y de referencia: sirve como ejemplo minimo y reproducible de un pipeline DQN completo sobre un entorno clasico de control, y como artefacto de demostracion para talleres de aprendizaje por refuerzo. No debe confundirse con un modelo fundacional ni usarse fuera del entorno para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) con Q-learning profundo (DQN): 8 -> 128 -> 128 -> 4, activacion ReLU |
| Parametros totales | Aproximadamente 18.500 (8x128 + 128 + 128x128 + 128 + 128x4 + 4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de refuerzo con estado de 8 dimensiones) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en precision nativa) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`, cargado con `torch.load` y `state_dict`) |

## Arquitectura y entrenamiento

El agente es una red neuronal totalmente conectada que aproxima la funcion de valor Q(s, a) para el entorno LunarLander-v3. La entrada son 8 variables continuas (posicion x e y, velocidad x e y, angulo, velocidad angular e indicadores de contacto de la pata izquierda y derecha) y la salida son 4 valores Q correspondientes a las acciones discretas: no hacer nada, encender motor izquierdo, encender motor principal y encender motor derecho. La accion seleccionada en inferencia es la del maximo valor Q (`argmax`).

El entrenamiento se realizo durante 200.000 pasos totales con tamano de lote de 128, tasa de aprendizaje de 0,0005, factor de descuento gamma de 0,99, una fraccion de exploracion epsilon del 0,3 y actualizacion de la red objetivo cada 500 pasos. No se documenta el uso de tecnicas adicionales como doble DQN, prioritized experience replay, dueling networks ni redes recurrentes; la model card solo describe el bucle DQN estandar con red objetivo.

## Capacidades

- Control discreto en el entorno LunarLander-v3: selecciona una de cuatro acciones de propulsion a partir del estado de 8 numeros.
- Politica de aterrizaje entrenada: el autor reporta una recompensa media de 215,6 en 10 episodios no vistos, superando el umbral de exito de 200.
- Inferencia en CPU: el modelo es lo bastante pequeno para ejecutarse en CPU sin GPU.
- Reproducibilidad del pipeline: el codigo de carga y uso se incluye en la model card con `hf_hub_download` y `torch.load`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbolico, generacion de texto, codigo, matematicas ni vision. Es un agente especifico de un unico entorno.

## Casos de uso

- Material didactico en cursos de aprendizaje por refuerzo: sirve como ejemplo completo y ejecutable de un DQN entrenado, con hiperparametros documentados, para que los alumnos comparen sus propias implementaciones contra una referencia con recompensa conocida.
- Demostracion en talleres y charlas: permite mostrar en vivo la carga de un `state_dict`, la construccion de la red y la seleccion de acciones en el entorno LunarLander-v3 sin necesidad de GPU ni dependencias pesadas.
- Punto de partida para experimentos de mejora: al ser un DQN basico, es un baseline natural para probar variantes como Double DQN, Dueling DQN o prioritized replay y medir la mejora sobre la recompensa de 215,6.
- Pruebas de integracion de pipelines de RL: util para validar herramientas de evaluacion, registro de episodios o sistemas de despliegue de agentes en entornos Gymnasium antes de escalar a entornos mas costosos.
- Benchmark interno de entornos de control: sirve para verificar que una instalacion de Gymnasium, PyTorch y el entorno LunarLander-v3 funciona correctamente con un agente que deberia superar el umbral de exito.
- Ejemplo de publicacion de artefactos en Hugging Face: demuestra como empaquetar un agente de RL con model card, model-index y script de carga, util para equipos que quieran estandarizar la publicacion de sus propios agentes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Entorno | Metrica | Valor | Umbral de exito |
|---|---|---|---|---|
| Aprendizaje por refuerzo | LunarLander-v3 | Recompensa media en 10 episodios no vistos | 215,6 | 200 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo ocupa menos de 1 MB en memoria (unos 18.500 parametros en float32).
- GPU recomendadas: no requiere GPU; funciona en CPU sin problemas. Cualquier GPU, incluida una RTX 4090 o una A100, es sobredimensionada para esta carga.
- Cabe en cualquier GPU de consumo, e incluso en dispositivos embebidos y microcontroladores con PyTorch o una reimplementacion ligera.
- Opciones de despliegue: PyTorch nativo (`torch.load`), exportacion a TorchScript u ONNX, o reimplementacion manual de las tres capas lineales en cualquier lenguaje.
- Latencia y throughput: no se han publicado mediciones; por el tamano de la red, la inferencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Recompensa declarada | Licencia |
|---|---|---|---|---|---|
| connectailab-rl-station124512-v1-lunarlander | DQN (MLP) | LunarLander-v3 | ~18.500 | 215,6 | No disponible |
| Agentes DQN de referencia de la literatura (p. ej. variantes Double/Dueling DQN) | DQN | LunarLander-v2/v3 | Orden similar (MLP pequeno) | Habitualmente por encima de 200, con variacion segun semilla | Codigo abierto en la mayoria de implementaciones |
| Agentes PPO para LunarLander | PPO (MLP) | LunarLander-v3 | Orden similar | Alcanzan el umbral de exito con entrenamiento suficiente | Codigo abierto en la mayoria de implementaciones |

No se dispone de datos verificados de terceros para una comparacion cuantitativa rigurosa; los valores de las alternativas son cualitativos y dependen de la implementacion y la semilla.

## Limitaciones y advertencias

- Especificidad total al entorno: la politica solo es valida para LunarLander-v3 con la misma definicion de estado y acciones; no generaliza a otros entornos ni a variaciones del espacio de observacion.
- Resultado no verificado: la recompensa de 215,6 procede del autor y no ha sido validada de forma independiente; puede variar con la semilla y la version exacta del entorno.
- Sin informacion de licencia: la model card no indica licencia, por lo que el uso comercial queda en situacion juridica incierta y requiere contactar con el autor.
- Sin informacion de sesgos ni robustez: no se documentan evaluaciones de robustez ante perturbaciones del estado ni analisis de fallos.
- Sensibilidad a la version de Gymnasium: cambios en la dinamica o en la recompensa de LunarLander entre versiones pueden degradar el rendimiento.
- No apto para produccion fuera de su dominio: no procesa lenguaje, no soporta tool calling y no debe presentarse como un modelo de proposito general.
- Documentacion parcial: la model card esta mayoritariamente en coreano y no detalla el proceso de evaluacion ni el numero de semillas empleadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/station124512/connectailab-rl-station124512-v1-lunarlander
- CONNECT AI LAB (repositorio): https://github.com/wonseokjung/connect-tycoon
- AI CITY BUILDERS, curso de aprendizaje por refuerzo: https://www.aicitybuilders.com/robot
- Entorno LunarLander-v3 de Gymnasium: no disponible en la informacion proporcionada.
