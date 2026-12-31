# SAyyeedd/Living-Brain-CartPole

## Resumen

Living-Brain-CartPole es un agente de aprendizaje por refuerzo profundo (DQN) publicado por el usuario SAyyeedd en Hugging Face. Resuelve la tarea de control `CartPole-v1`, un entorno clasico de equilibrio de un poste sobre un carro, mediante una red neuronal de tres capas totalmente conectadas (`4 -> 64 -> 64 -> 2`) con activacion ReLU que aproxima la funcion Q.

Su rasgo diferencial es la variante de entrenamiento denominada "Error-Aware Experience Replay": el buffer de experiencias prioriza los estados en los que el agente cometio errores, de modo que la fase de revision del reentrenamiento se concentra en los casos fallidos. Segun la model card, esta estrategia le permite alcanzar 487 puntos de 500 en el entorno de simulacion.

Es relevante ahora porque, pese a su tamano minimo (4 entradas, 2 salidas, menos de 10 000 parametros entrenables), sirve como referencia pedagogica reproducible para estudiar aprendizaje continuo, replays priorizados por error y control de un grado de libertad. No es un modelo de lenguaje ni un transformer: es un agente de RL tabular/neural clasico empaquetado en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP totalmente conectado (`4 -> 64 -> 64 -> 2`) con activacion ReLU (agente DQN) |
| Parametros totales | 4 674 (4*64 + 64 + 64*64 + 64 + 64*2 + 2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (estado de 4 dimensiones por paso; sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en `float32` por defecto en PyTorch) |
| Idiomas soportados | no disponible (el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch `.pth` con clave `model_state_dict` |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa (MLP) tipico como aproximador de la funcion Q en DQN. La entrada son las cuatro observaciones del entorno `CartPole-v1` (posicion del carro, velocidad del carro, angulo del poste y velocidad angular), dos capas ocultas de 64 neuronas con ReLU y una capa de salida de 2 unidades correspondientes a las acciones discretas (empujar a la izquierda o a la derecha). En inferencia se selecciona la accion con mayor Q-valor (`argmax`), como es habitual en el modo de explotacion de DQN.

El entrenamiento se describe como continuo, con aprendizaje de un "error-aware replay": las transiciones donde el agente perdio el equilibrio reciben mayor prioridad en el muestreo del buffer. Se trata, por tanto, de una variante de prioritized experience replay orientada por error. No se indica en la model card el numero exacto de episodios, el metodo de actualizacion de prioridades, la presencia de red objetivo (target network) o el uso de Double DQN, epsilon-decay u otras tecnicas. El resultado declarado por el autor es 487 puntos de 500 en `CartPole-v1`.

## Capacidades

- Control discreto de dos acciones sobre el entorno `CartPole-v1` a partir de observaciones de 4 dimensiones.
- Politica determinista en modo explotacion (`argmax` sobre los dos Q-valores de salida).
- Reentrenamiento continuo con experiencia priorizada por error (requiere codigo y bucle de entrenamiento propios; no viene incluido en el repo).
- No procesa texto, imagen ni audio.
- No dispone de tool calling, function calling ni soporte de agentes multi-paso.
- No dispone de capacidades multilingues.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia en control y refuerzo: usar el checkpoint como ejemplo minimo y reproducible de DQN funcional en `CartPole-v1` para ilustrar el ajuste de Q-valores con un MLP.
- Estudio de prioritized experience replay: comparar el efecto de reponderar por error los replay buffers frente a un replay uniforme con el mismo entorno y la misma arquitectura.
- Linea base de comparacion en investigacion de RL: al resolver con 487 puntos y una red de 4 674 parametros, sirve como referencia sencilla frente a variantes mas complejas (Double DQN, PER con sum-tree, rainbow).
- Pruebas de aprendizaje continuo: ejecutar el agente en un bucle de entrenamiento con repeticion de episodios fallidos para observar la evolucion de la recompensa media por episodio.
- Validacion de infraestructura de inferencia de RL: probar pipelines de carga de checkpoints `.pth` con `huggingface_hub` y `torch` en `map_location="cpu"`.
- Prototipado de entornos propios de bajo coste: reutilizar la arquitectura como plantilla para tareas discretas con dos acciones y observaciones de baja dimension, reentrenando desde cero con los propios datos.

## Benchmarks y rendimiento

Unico dato publicado por el autor en la model card:

| Entorno | Metrica | Valor |
|---|---|---|
| `CartPole-v1` | Recompensa declarada por el autor | 487 / 500 |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje. Tampoco se ofrecen medias por episodio, desviacion estandar, numero de episodios de evaluacion ni semillas.

## Requisitos de hardware

- VRAM estimada en inferencia: practicamente nula. Con 4 674 parametros en `float32` (mas los buffers de gradiente si se entrena) el no menos de decenas de kilobytes.
- GPU recomendadas: innecesaria. El consumo en CPU es de milisegundos por paso; puede ejecutarse en CPU en entornos de `gymnasium`/`gym` de forma trivial.
- GPU consumer: cabe en cualquier GPU consumer y tambien en Raspberry Pi y similares.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `load_state_dict`); no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponible en la informacion proporcionada; dado su tamano, es inferior al microsegundo-milisegundo en CPU para una pasada forward.

## Comparativa con modelos similares

No se han publicado modelos directamente comparables en la informacion proporcionada. A modo de referencia generica de la categoria DQN en `CartPole-v1`, la libreria de referencia `stable-baselines3` incluye una `DQN` estandar con arquitectura MLP similar que tambien resuelve el entorno; sin embargo, no se dispone de checkpoints publicados ni cifras comparativas verificables en la busqueda.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Living-Brain-CartPole | 4 674 | no aplica | 487/500 (declarado) | no disponible | Hugging Face, 0 descargas, 0 likes |
| DQN de stable-baselines3 (referencia) | Configurable | no aplica | no disponible | MIT (libreria) | `pip install stable-baselines3` |

## Limitaciones y advertencias

- Sesgos: al entrenarse solo en `CartPole-v1`, el agente esta especializado en una recompensa concreta (mantener el poste durante un numero limitado de pasos). No es util en otros entornos sin reentrenamiento.
- Alucinacion: no aplica como modelo generativo; el riesgo equivalente es la seleccion de acciones suboptimas por sobreajuste del buffer de errores a trayectorias concretas.
- Contexto/idioma: no procesa texto ni idiomas. La "ventana" es la observacion puntual de 4 valores; no hay historial en la entrada (aunque el estado incluye velocidades que reflejan dinamica reciente).
- Licencia: no disponible. No puede asumirse uso comercial libre; es imprescindible confirmar con el autor antes de redistribuir o integrar en productos.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en la misma fecha (2026-12-31): la reproducibilidad de la cifra de 487/500 no esta verificada por terceros.
- El tamano del repo en Hugging Face es 0,0 GB (reportado); conviene comprobar que el archivo `living_brain_cartpole.pth` se descarga integro.
- No se documenta el checkpoint completo de entrenamiento (optimizador, epsilon, numero de pasos) ni la metodologia de evaluacion, lo que limita la reproduccion exacta del resultado.
- Uso en produccion: no es un modelo de lenguaje; no debe emplearse en tareas de generacion, razonamiento o dialogo.

## Enlaces

- Hugging Face: https://huggingface.co/SAyyeedd/Living-Brain-CartPole
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
