# qisunhui/CartPole-v1

## Resumen

Este repositorio contiene un agente entrenado con el algoritmo REINFORCE (policy gradient con retorno Monte Carlo) para resolver el entorno CartPole-v1 de Gymnasium, un problema clasico de control con acciones discretas (empujar el carro a izquierda o derecha para mantener el poste en equilibrio). Lo publica el usuario qisunhui como parte del curso Deep Reinforcement Learning Course de Hugging Face, concretamente la unidad 4, que introduce los metodos de gradiente de politica.

No se trata de un modelo de lenguaje ni de una red neuronal de gran escala: es una politica neuronal de dimensiones reducidas que mapea el estado de cuatro dimensiones del entorno (posicion y velocidad del carro, angulo y velocidad angular del poste) a una distribucion de probabilidad sobre dos acciones. El repositorio no ocupa practicamente espacio (0.0 GB) y no incluye pesos en formatos estandar de inferencia de texto como safetensors o GGUF, sino los artefactos propios del agente entrenado con la libreria del curso.

Su relevancia es exclusivamente educativa y de referencia: sirve como ejemplo reproducible de un agente REINFORCE funcional sobre CartPole-v1, con un resultado declarado de recompensa media de 101,90 +/- 49,16. No esta pensado para uso en produccion ni como componente de sistemas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (policy network) entrenada con REINFORCE, gradiente de politica con retorno Monte Carlo |
| Parametros totales | no disponible (no se publica el numero; por el entorno CartPole se trata de una MLP pequena, del orden de miles de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; el estado de entrada tiene 4 dimensiones) |
| Tipos de cuantizacion | no disponible (no se ofrecen variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB; no se especifican safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

La arquitectura es una politica neuronal que recibe el vector de observacion de CartPole-v1, de cuatro componentes continuos, y produce logits sobre las dos acciones discretas del entorno. El algoritmo de entrenamiento es REINFORCE puro: se ejecutan episodios completos, se calcula el retorno descontado de cada paso y se actualiza la politica con el gradiente de log-verosimilitud ponderado por ese retorno. Es el metodo de gradiente de politica mas basico, sin linea base aprendida ni actor-critico, lo que explica la alta varianza en la recompensa reportada.

No se detalla en la informacion disponible el numero de episodios de entrenamiento, la tasa de aprendizaje, el tamano de las capas ocultas, el factor de descuento ni si se aplicaron tecnicas de reduccion de varianza como normalizacion de retornos. Tampoco se indica la semilla ni el numero de ejecuciones promediadas. El unico dato concreto de entrenamiento es el resultado declarado en el model-index: recompensa media de 101,90 con desviacion tipica de 49,16, marcado como no verificado.

## Capacidades

- Control de politica en el entorno CartPole-v1: selecciona acciones discretas (izquierda o derecha) a partir de observaciones continuas de cuatro dimensiones.
- Aprendizaje por refuerzo con gradiente de politica: implementa REINFORCE como referencia didactica del curso Deep RL.
- Reproducibilidad educativa: sirve para comparar con otras implementaciones de la unidad 4 del curso.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episodico del propio entorno.
- No tiene capacidades multilingues.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo funcional de REINFORCE en la unidad 4 del curso, comparando la curva de recompensa con la de un actor-critico para ilustrar la diferencia de varianza.
- Verificacion de pipelines de entrenamiento: servir como referencia base para comprobar que un entorno Gymnasium, la recoleccion de episodios y el calculo de retornos estan bien implementados antes de escalar a entornos mas complejos.
- Pruebas de integracion con la libreria del curso: validar que el flujo de carga de un agente desde el Hub y la evaluacion con `evaluate` funcionan correctamente en un entorno controlado.
- Experimentos de ablation: modificar hiperparametros (factor de descuento, tasa de aprendizaje, normalizacion de retornos) y comparar contra la recompensa media declarada de 101,90 para medir el impacto de cada cambio.
- Material de comparacion entre algoritmos: enfrentar este agente REINFORCE con variantes PPO o A2C sobre CartPole-v1 para discutir estabilidad y eficiencia de muestras en clase o en un articulo tecnico.
- Benchmark minimo de infraestructura de RL: al ser un entorno y una politica ligeros, permite medir el coste de sobresalida de frameworks de RL distribuidos sin cargar modelos grandes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Entorno | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| CartPole-v1 | reinforcement-learning | mean_reward | 101,90 +/- 49,16 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible. La desviacion tipica de 49,16 sobre una media de 101,90 indica una politica con alta varianza entre episodios, coherente con REINFORCE sin linea base.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el agente cabe en CPU y en cualquier GPU, incluso integrada.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para inferencia y para reentrenar el agente en minutos.
- Cabe en GPU de consumo: si, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), aunque no aporta ventaja sobre CPU.
- Opciones de despliegue: la libreria del curso Deep RL (basada en Gymnasium y PyTorch), o reimplementacion propia cargando los pesos del agente; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del entorno, la latencia por paso es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| qisunhui/CartPole-v1 | REINFORCE | CartPole-v1 | no disponible | no aplica | 101,90 +/- 49,16 | no disponible | Hugging Face |
| Agentes PPO de referencia del curso Deep RL | PPO | CartPole-v1 | no disponible | no aplica | no disponible en esta informacion | no disponible | Hugging Face |
| Agentes A2C de referencia del curso Deep RL | A2C | CartPole-v1 | no disponible | no aplica | no disponible en esta informacion | no disponible | Hugging Face |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada; la comparacion se limita al algoritmo y al entorno. En la practica, PPO y A2C suelen alcanzar recompensas mas estables que REINFORCE en CartPole-v1, pero no se aportan cifras verificadas aqui.

## Limitaciones y advertencias

- Resultado no verificado: la recompensa media de 101,90 +/- 49,16 la declara el autor y esta marcada como `verified: false`.
- Alta varianza: la desviacion tipica de 49,16 es casi la mitad de la media, lo que sugiere una politica poco estable entre episodios.
- Sin licencia declarada: no se especifica licencia, por lo que no hay garantia de uso comercial ni de redistribucion.
- Sin pesos en formatos estandar: el repositorio ocupa 0.0 GB y no documenta el formato de los artefactos, lo que complica la carga directa sin la libreria del curso.
- Ambito muy restringido: solo resuelve CartPole-v1; no generaliza a otros entornos ni tareas.
- Sin informacion de sesgos ni de alucinacion: no aplica al no ser un modelo generativo de lenguaje, pero tampoco se documenta nada al respecto.
- Sin datos de entrenamiento: no se publican hiperparametros, semillas ni numero de episodios, lo que limita la reproducibilidad.
- No apto para produccion: es un artefacto educativo, no un componente listo para desplegar en sistemas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qisunhui/CartPole-v1
- Curso Deep Reinforcement Learning, unidad 4: https://huggingface.co/deep-rl-course/unit4/introduction
