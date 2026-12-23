# samiosborn/cartpole-ddqn

## Resumen

CartPole Double DQN es un paquete de agentes de aprendizaje por refuerzo entrenados con el algoritmo Double DQN para resolver una variante personalizada del entorno CartPole: mantener una vara en equilibrio sobre un carro que se desplaza por una vía de 4 m. Lo desarrolla el usuario samiosborn y contiene dos politicas entrenadas de forma identica que se diferencian unicamente en su espacio de observacion: una variante de dos estados (angulo y velocidad angular de la vara) y otra de cuatro estados (anade posicion y velocidad del carro).

El paquete es relevante como demostracion empirica de observabilidad parcial en RL: la politica de dos estados logra mantener la vara vertical pero no puede corregir el desplazamiento del carro, y falla en el 24 % de los episodios a 30 s al salirse de la via, mientras que la de cuatro estados alcanza el 100 % de exito. Cada agente es una red Q pequena (dos capas ocultas de 256 y 128 unidades con LeakyReLU y dos salidas) entrenada durante 300 000 pasos de entorno con un horizonte de 7.5 s por episodio.

Se distribuye en formato safetensors bajo licencia MIT, con el codigo de entrenamiento y evaluacion publicado en GitHub. No es un modelo generativo ni de lenguaje: no procesa texto, no tiene ventana de contexto y no soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red Q feedforward (MLP): entrada -> 256 -> 128 (LeakyReLU) -> 2 salidas |
| Parametros totales | no disponible (el repo ocupa 0.0 GB; red de ~90-100k parametros estimados, dato no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en precision de entrenamiento (safetensors PyTorch) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Cada agente es una red neuronal fully connected con dos capas ocultas de 256 y 128 unidades, activacion LeakyReLU y dos salidas correspondientes a dos acciones discretas: empujar a la izquierda (salida 0) o a la derecha (salida 1) con una fuerza de 50 N aplicada 100 veces por segundo en un simulador de CartPole propio. El entrenamiento usa Double DQN con experiencia de replay, red objetivo (target network) y exploracion epsilon-greedy; la red online selecciona la siguiente accion y la red objetivo la evalua. Se entreno durante 300 000 pasos de entorno con factor de descuento 0.99, episodios de hasta 7.5 s y estados iniciales muestreados uniformemente en ±0.10 m, ±0.05 m/s, ±0.05 rad y ±0.05 rad/s.

La recompensa es cercana a 1 con la vara vertical y quieta, y -5 al fallar (el centro del carro supera 2 m respecto al centro de la via o la vara se inclina mas de 60 grados); alcanzar el limite temporal no se trata como fallo, de modo que el objetivo de aprendizaje sigue bootstrapeando. La entrada del agente de dos estados recibe el angulo de la vara (dividido por pi/3 rad) y la velocidad angular (dividida por 5 rad/s); la del agente de cuatro estados anade posicion del carro (entre 2 m) y velocidad (entre 3 m/s), conservando el mismo orden para las dos variables de la vara. Por cada variante se ejecutaron tres semillas de entrenamiento y factores de descuento 0.97 y 0.99, evaluando la politica greedy cada 10 000 pasos sobre 20 estados de validacion durante 30 s; el checkpoint final seleccionado fue el paso 240 000 para `2-state` (semilla 2) y el paso 100 000 para `4-state` (semilla 2).

## Capacidades

- Control de politica de un solo entorno: equilibrado de una vara sobre un carro con dos acciones discretas (empuje izquierda/derecha).
- Generacion de texto: no aplica (no es un modelo de lenguaje).
- Razonamiento, codigo y matematicas: no aplica.
- Vision, audio o multimodalidad: no aplica.
- Soporte de tool calling / function calling: no dispone.
- Soporte de agentes y razonamiento multi-paso: no dispone; se trata de una politica reactiva de un unico paso.
- Multilingue: no aplica.
- Capacidades especiales: variante con observabilidad parcial (2 estados) que sirve como banco de pruebas para estudiar la diferencia entre politicas observables y no observables; evaluacion reproducible mediante `metrics.json` con desviaciones tipicas.

## Casos de uso

- Docencia e investigacion en RL con observabilidad parcial: la comparacion `2-state` frente a `4-state` proporciona un caso limpio y reproducible de como una politica que no observa la velocidad del carro no puede corregir su deriva, adecuado para asignaturas de aprendizaje por refuerzo.
- Educacion sobre tecnicas de RL profundo: el codigo de entrenamiento y evaluacion con Double DQN, replay buffer, target network y epsilon-greedy sirve como implementacion didactica en PyTorch con configuracion en YAML.
- Baseline de referencia en experimentos de control: los pesos preentrenados permiten comparar nuevas politicas contra un resultado publicado en 100 estados iniciales no usados en entrenamiento (76 % y 100 % de exito a 30 s).
- Analisis de sensibilidad al espacio de observacion: se puede sustituir la entrada del modelo por subconjuntos de variables y medir el impacto en supervivencia y retorno, usando `metrics.json` como referencia.
- Evaluacion en CPU sin GPU: el agente infiere en CPU con una sola llamada de red de dos capas, lo que lo hace util en entornos de laboratorio sin acelerador.
- Reproduccion de resultados academicos: las instrucciones de `git clone`, `uv sync` y `python code/evaluate.py --pretrained` permiten reproducir las metricas de la model card con los checkpoints fijados antes de la evaluacion.
- Ejemplo de gestion de checkpoints y validacion: documenta un flujo donde factor de descuento, semilla y checkpoint se eligen por supervivencia en validacion, util como plantilla metodologica.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre 100 estados iniciales no usados en entrenamiento ni en seleccion de checkpoints. Los valores son medias por episodio; exito significa alcanzar el horizonte sin que caiga la vara ni el carro salga de la via.

| Politica | Horizonte | Exito | Supervivencia | Retorno | Angulo medio de la vara | RMS de desplazamiento | Desplazamiento maximo |
|---|---|---|---|---|---|---|---|
| Random | 7.5 s | 0 % | 2.07 s | 139.1 | 15.71° | 0.28 m | 0.60 m |
| `2-state` | 7.5 s | 100 % | 7.50 s | 746.9 | 0.07° | 0.23 m | 0.37 m |
| `4-state` | 7.5 s | 100 % | 7.50 s | 740.8 | 0.73° | 0.51 m | 0.98 m |
| Random | 30 s | 0 % | 2.07 s | 139.1 | 15.71° | 0.28 m | 0.60 m |
| `2-state` | 30 s | 76 % | 27.87 s | 2776.3 | 0.03° | 0.70 m | 1.19 m |
| `4-state` | 30 s | 100 % | 30.00 s | 2958.3 | 0.78° | 0.66 m | 1.10 m |

Los 24 fallos del agente `2-state` a 30 s corresponden todos a salida del carro de la via. El horizonte de entrenamiento era de 7.5 s, por lo que la evaluacion a 30 s prueba las politicas cuatro veces mas tiempo que cualquier episodio de entrenamiento. No hay benchmarks de MMLU, HumanEval ni GSM8K porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; la red de dos capas oculta (256 y 128 unidades) cabe holgadamente en memoria RAM de CPU y no requiere GPU cuda.
- GPU recomendadas: no necesita GPU; el propio README indica que la evaluacion `--pretrained` se ejecuta en CPU. Cualquier GPU con soporte PyTorch puede ejecutarla, pero no aporta ventaja relevante.
- GPU de consumo: el modelo cabe en cualquier GPU consumer o incluso sin GPU, dado su tamano (repo de 0.0 GB) y su arquitectura.
- Opciones de despliegue: evaluacion con el script `code/evaluate.py` del repositorio (PyTorch) o carga directa de pesos con `huggingface_hub.hf_hub_download` y `safetensors.torch.load_file("samiosborn/cartpole-ddqn", "4-state/model.safetensors")`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; se trata de inferencias de lote individual en un simulador de 100 Hz, por lo que el coste por llamada es despreciable frente al bucle de simulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samiosborn/cartpole-ddqn (`2-state` / `4-state`) | red MLP 256-128, total no disponible | no aplica | 76 % / 100 % de exito a 30 s sobre 100 estados iniciales | MIT | Hugging Face y GitHub |
| Alternativas publicas de CartPole con DQN o Double DQN | no disponible | no aplica | no disponible | no disponible | no disponible |
| PPO o DQN de librerias estandar en CartPole-v1 de Gymnasium | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de comparativas con modelos equivalentes en la informacion proporcionada; el unico baseline documentado por el autor es una politica aleatoria incluida en la tabla de resultados.

## Limitaciones y advertencias

- Entrenamiento inestable: el rendimiento oscilo ampliamente entre checkpoints y los posteriores fueron a menudo mucho peores, por lo que los resultados dependen de la seleccion de checkpoint por validacion.
- Pocas semillas: solo se ejecutaron tres semillas por configuracion, insuficientes para afirmaciones estadisticas sobre el algoritmo o el factor de descuento.
- Evaluacion con desempates a posteriori: el criterio de desempate por menor desplazamiento del carro se adopto despues de haber visto resultados previos, motivo por el que la evaluacion final se hizo sobre un conjunto nuevo de estados iniciales (semillas 40000 a 40099).
- Observabilidad limitada en `2-state`: no ve la posicion ni la velocidad del carro, por lo que puede derivar hasta salirse de la via aunque la vara permanezca vertical; 24 de 100 episodios a 30 s terminan asi.
- Sin centrado del carro: ni `2-state` ni `4-state` tienen recompensa que dependa de la posicion, por lo que `4-state` oscila tipicamente entre 0 y 1.1 m a un lado en lugar de mantenerse en el centro.
- Transferencia limitada: se entreno en un simulador propio con condiciones especificas (50 N, 100 Hz, vía de 4 m, umbral de fallo de 60 grados); los pesos no son directamente compatibles con CartPole-v0/v1 de Gymnasium sin adaptar la interfaz.
- Sin soporte de idioma ni de tareas generativas: no procesa texto y no admite tool calling ni planificacion multi-paso.
- Restricciones de licencia: MIT permite uso comercial con atribucion; debe conservarse el aviso de copyright y de permiso.
- Produccion: el modelo no esta pensado para control real; la informacion no documenta robustez frente a perturbaciones del entorno, ruido en sensores o cambios de dinamica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samiosborn/cartpole-ddqn
- Codigo de entrenamiento y evaluacion: https://github.com/samiosborn/Reinforcement-Learning (rama `feature/cartpole-refactor` para el flujo de evaluacion con `--pretrained`)
- Paper: no disponible
- Blog o demo: no disponible
- Otros enlaces: no disponibles
