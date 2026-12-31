# SAyyeedd/NeuroChemical-Mesh-Brain-100

## Resumen

NeuroChemical-Mesh-Brain-100 es un modelo de aprendizaje por refuerzo (RL) desarrollado por el usuario SAyyeedd, orientado a conduccion autonoma. No es un modelo de lenguaje: se trata de una red neuronal recurrente de malla completamente interconectada de 100 neuronas, con 7 sensores de entrada y 4 acciones de salida, entrenada para una tarea de control de vehiculo en pista. Su rasgo diferencial es un mecanismo de "quimica neuroquimica" simulado que modula la ganancia neuronal (adrenalina) y el refuerzo de pesos (dopamina) en funcion de las lecturas de sensores.

El modelo se presenta como la cuarta generacion de una arquitectura de "100-Neuron Interconnected Mesh" y se distribuye como checkpoint de PyTorch (`.pth`) con el codigo de la clase `NeuroChemicalMeshBrain` incrustado en la model card. El autor reporta resultados de evaluacion con semilla fija (seed=42) en un entorno de conduccion: 100 % de exito en 20 pruebas deterministas y 94 % (47/50) en 50 pruebas aleatorias, con un analisis de los 3 fallos como situaciones fisicamente irrecuperables.

Es relevante como ejemplo de RL de bajo coste computacional (el repo ocupa 0.0 GB y la red tiene ~100 neuronas) y de diseno de modulacion bioinspirada, aunque la documentacion es escasa y no hay evidencia independiente que respalde los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente de malla completamente interconectada (100 neuronas), con modulacion neuroquimica (adrenalina y dopamina) |
| Parametros totales | No disponible en la model card; por la definicion de capas (`w_in` 7x100, `w_mesh` 100x100, `w_out` 100x4, `leak` 100) el orden de magnitud es de ~11.000 parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de control RL con estado recurrente de 3 pasos de iteracion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint de PyTorch (`.pth`) con `model_state_dict` |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente de malla: una capa de entrada lineal (`w_in`, 7 sensores a 100 neuronas), una capa de interconexion completa (`w_mesh`, 100 a 100) y una capa de salida (`w_out`, 100 a 4 acciones Q). El estado se actualiza durante 3 pasos mediante una regla de fuga con parametro aprendido `leak` (sigmoid del parametro) y activacion `tanh`. Ademas, un modulo `compute_chemistry` deriva dos senales a partir de los sensores: adrenalina (a partir de la claridad frontal, que multiplica la ganancia neuronal en hasta 1.45x) y dopamina (a partir de la seguridad central y la claridad frontal, que se usa como refuerzo). La salida Q de la accion 0 recibe un sesgo proporcional a la adrenalina.

El entrenamiento es de aprendizaje por refuerzo (etiqueta `reinforcement-learning`), aunque la model card no detalla el algoritmo (DQN, PPO, etc.), el numero de episodios, la recompensa ni la composicion del entorno. Tampoco se especifica si hubo tecnicas de estabilizacion como replay buffer, target network o doble Q-learning. La evaluacion reportada usa `epsilon = 0` y semilla fija para comparar modos con y sin adrenalina.

## Capacidades

- Control de conduccion autonoma en un entorno simulado de pista con 7 sensores y 4 acciones.
- Razonamiento reactivo multi-paso mediante estado recurrente (3 iteraciones de malla).
- Modulacion adaptativa de la ganancia neuronal segun la claridad frontal (adrenalina).
- Refuerzo de la politica en funcion de la seguridad central (dopamina).
- Generalizacion a condiciones iniciales aleatorias (reportada al 94 % en 50 pruebas).
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Control de vehiculo en simulador de conduccion: el modelo recibe 7 lecturas de sensores y emite 4 valores Q para seleccionar aceleracion, freno y giro; es adecuado por su bajo coste y su capacidad de reaccion en 3 pasos recurrentes.
- Investigacion en RL bioinspirado: sirve como banco de pruebas para estudiar como la modulacion tipo adrenalina/dopamina afecta la politica y la velocidad de convergencia en tareas de control.
- Prototipado de agentes de bajo coste: al tener ~11.000 parametros, se puede entrenar y ejecutar en CPU, lo que lo hace util para experimentos academicos sin GPU.
- Evaluacion de generalizacion con semilla fija: el diseno de benchmarks con seed=42 y epsilon=0 permite comparar variantes de arquitectura en igualdad de condiciones.
- Analisis de casos limite: el autor documenta fallos por angulos de inicio extremos (`-19.2°`, `-18.7°`, `-16.3°`), util para estudiar limites fisicos de una politica.
- Docencia de redes recurrentes y mallas: la implementacion compacta en PyTorch (menos de 30 lineas) sirve para explicar actualizaciones recurrentes con fuga y ganancia modulada.
- Base para extensiones: el codigo de la model card se puede adaptar a otros entornos con distinto numero de sensores y acciones cambiando `n_sensors` y `n_actions`.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card (seed=42, epsilon=0):

| Modo | Evaluacion fija (20 pruebas) | Pasos medios (fijo) | Generalizacion aleatoria (50 pruebas) | Pasos medios (aleatorio) |
|---|---|---|---|---|
| Adrenalina + Dopamina | 100 % | 114.0 | 94 % (47/50) | 119.5 |
| Sin adrenalina (solo malla) | 100 % | 126.0 | 94 % (47/50) | 126.0 |

Los 3 fallos aleatorios (#3, #11, #48) se atribuyen a condiciones iniciales fisicamente irrecuperables (angulos de -19.2°, -18.7° y -16.3° con velocidad 0.024-0.025). No hay benchmarks independientes ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (~11.000 parametros en float32) mas el estado recurrente (100 neuronas por batch).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier GPU consumer e incluso en microcontroladores o Raspberry Pi.
- Opciones de despliegue: PyTorch nativo (unica opcion documentada); no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; por el tamano, la inferencia es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables y no se han identificado alternativas publicas de la misma categoria (redes recurrentes de malla con modulacion neuroquimica para conduccion autonoma) en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion muy escasa: no se especifica licencia, algoritmo de RL, entorno de entrenamiento, recompensa ni hiperparametros.
- Los resultados (100 % y 94 %) son autoinformados por el autor y no han sido verificados de forma independiente.
- El modelo esta especializado en una unica tarea de conduccion simulada; no generaliza a otros dominios sin reentrenamiento.
- Riesgo de sobreajuste al entorno concreto: la generalizacion se evalua solo con variaciones de condiciones iniciales, no con cambios de pista, fisica o sensores.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision, audio ni multilingues.
- La licencia no esta disponible, por lo que no se puede asumir uso comercial permitido.
- El checkpoint se distribuye como `.pth` de PyTorch, lo que implica ejecucion de codigo arbitrario al cargarlo; conviene auditar el archivo antes de usarlo en produccion.
- El codigo de la model card asume la clase `NeuroChemicalMeshBrain` definida por el usuario; no hay paquete instalable ni versionado.

## Enlaces

- Hugging Face: https://huggingface.co/SAyyeedd/NeuroChemical-Mesh-Brain-100
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
