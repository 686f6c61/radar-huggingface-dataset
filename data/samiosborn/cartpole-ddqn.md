# samiosborn/cartpole-ddqn

## Resumen

`samiosborn/cartpole-ddqn` es un par de redes Q entrenadas con Double DQN para la tarea de equilibrio de un péndulo sobre un carro (CartPole) en un simulador propio. Lo publica el usuario `samiosborn` en Hugging Face y su interés no es tanto el rendimiento absoluto como el experimento controlado sobre observabilidad parcial: ambos agentes tienen la misma arquitectura y el mismo entrenamiento, pero el primero observa solo el angulo y la velocidad angular del péndulo (2 estados) mientras el segundo observa tambien la posicion y la velocidad del carro (4 estados).

El resultado principal es que el agente de 2 estados nunca supera el 76 % de exito en horizontes de 30 s, aunque logra el 100 % en el horizonte de entrenamiento de 7,5 s, porque no puede detectar ni corregir la deriva del carro. El agente de 4 estados alcanza el 100 % en ambos horizontes. La red es diminuta: perceptron multicapa con 256 y 128 unidades ocultas, entrenada durante 300 000 pasos de entorno.

El modelo es relevante como material didactico y reproducible sobre DQN, Double DQN y el papel de la observabilidad en aprendizaje por refuerzo, no como componente de produccion. La licencia MIT permite su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa): entrada (2 o 4), 256 y 128 unidades con LeakyReLU, salida de 2 valores Q |
| Parametros totales | No disponible de forma explicita; orden de 100 000 (estimado a partir de las capas descritas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de RL, sin ventana de contexto textual) |
| Tipos de cuantizacion | No aplica (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pytorch) |

## Arquitectura y entrenamiento

Se trata de un agente de aprendizaje por refuerzo tabular-free basado en Double DQN con experiencia de replay, red objetivo (target network) y exploracion epsilon-greedy. La red online selecciona la siguiente accion y la red objetivo la evalua, lo que mitiga el sesgo de sobreestimacion del DQN clasico. La red es un MLP con 256 y 128 unidades ocultas y activaciones LeakyReLU, con dos salidas correspondientes a las acciones "empujar a la izquierda" (0) y "empujar a la derecha" (1), con 50 N de fuerza a 100 Hz.

El entrenamiento se realizo en un simulador propio de CartPole con fisica donde las aceleraciones del carro y del pendulo dependen del estado del pendulo y de la fuerza aplicada, pero no de la posicion ni de la velocidad del carro. Se ejecutaron 300 000 pasos de entorno con factor de descuento 0,99 (tambien se probo 0,97), episodios de hasta 7,5 s y estados iniciales uniformes en ±0,10 m, ±0,05 m/s, ±0,05 rad y ±0,05 rad/s. La funcion de recompensa vale aproximadamente 1 cuando el pendulo esta vertical y quieto, y -5 al fallar. Se considera fallo que el centro del carro pase de 2 m respecto al centro o que el pendulo se incline mas de 60°. Se entrenaron tres semillas por configuracion y se eligio el checkpoint por supervivencia en validacion.

## Capacidades

- Control discreto de una accion binaria (empujar izquierda/derecha) en el entorno CartPole del simulador propio.
- Politica greedy entrenada para equilibrar el pendulo hasta 30 s de supervivencia.
- Observabilidad parcial: variante de 2 estados (angulo y velocidad angular) y variante de 4 estados (mas posicion y velocidad del carro).
- Sin soporte de tool calling, function calling ni agentes multi-paso.
- Sin capacidades multilingues (no procesa texto).
- Sin modo de razonamiento explicito ni vision ni audio.
- Inferencia sobre CPU con pesos safetensors cargables via `huggingface_hub`.

## Casos de uso

- Docencia en aprendizaje por refuerzo: demostrar la diferencia entre DQN y Double DQN usando un entorno minimo reproducible en CPU y con pesos publicados.
- Estudio de observabilidad parcial: comparar sistematicamente un agente con estado completo frente a uno con estado reducido y cuantificar la degradacion de exito (100 % frente a 76 %).
- Analisis de sensibilidad a checkpoints: reproducir el proceso de seleccion de checkpoint por validacion y evaluar la inestabilidad del entrenamiento.
- Desarrollo de simuladores propios: validar la formulacion fisica de un entorno de tipo CartPole comparando la politica aprendida con una politica aleatoria de referencia.
- Investigacion sobre desalineacion recompensa-objetivo: el agente de 4 estados no centra el carro porque la recompensa no depende de su posicion, lo que sirve como caso de estudio para disenar funciones de recompensa.
- Integracion en pipelines de evaluacion continua de politicas RL en CPU, usando el script `code/evaluate.py` del repositorio del autor.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre 100 estados iniciales no usados en entrenamiento ni en seleccion de checkpoint. Los valores son medias sobre episodios.

| Politica | Horizonte | Exito | Supervivencia | Retorno | Angulo medio | Desplazamiento RMS | Desplazamiento maximo |
|---|---|---|---|---|---|---|---|
| Aleatoria | 7,5 s | 0 % | 2,07 s | 139,1 | 15,71° | 0,28 m | 0,60 m |
| 2 estados | 7,5 s | 100 % | 7,50 s | 746,9 | 0,07° | 0,23 m | 0,37 m |
| 4 estados | 7,5 s | 100 % | 7,50 s | 740,8 | 0,73° | 0,51 m | 0,98 m |
| Aleatoria | 30 s | 0 % | 2,07 s | 139,1 | 15,71° | 0,28 m | 0,60 m |
| 2 estados | 30 s | 76 % | 27,87 s | 2776,3 | 0,03° | 0,70 m | 1,19 m |
| 4 estados | 30 s | 100 % | 30,00 s | 2958,3 | 0,78° | 0,66 m | 1,10 m |

El 24 % de fallos del agente de 2 estados se debe integramente a que el carro sale de la pista. El horizonte de entrenamiento era de 7,5 s, por lo que la evaluacion a 30 s prueba los agentes durante cuatro veces mas tiempo del visto en entrenamiento. Las desviaciones estandar por metrica estan en `metrics.json` de cada carpeta.

## Requisitos de hardware

- Inferencia factible en CPU: la model card indica explicitamente que la evaluacion corre en CPU.
- VRAM estimada: por debajo de 1 MB en safetensors (modelo de ~100 000 parametros en precision estandar); no disponible cifra exacta publicada.
- GPU recomendadas: innecesarias; cualquier GPU moderna ejecutaria la red, pero no aporta ventaja apreciable.
- Cabe sobradamente en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) y en CPUs convencionales.
- Opciones de despliegue: script de evaluacion del repositorio (`code/evaluate.py`), carga directa con `huggingface_hub` + `safetensors`. No se publican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el cuello de botella es la simulacion fisica, no la red.

## Comparativa con modelos similares

| Modelo | Parametros | Observacion | Exito 30 s | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `samiosborn/cartpole-ddqn` (2 estados) | ~1e5 (estimado) | 2 estados | 76 % | MIT | Hugging Face + GitHub |
| `samiosborn/cartpole-ddqn` (4 estados) | ~1e5 (estimado) | 4 estados | 100 % | MIT | Hugging Face + GitHub |
| Otros agentes DQN publicados para CartPole | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion disponible modelos comparables de terceros con resultados publicados para contrastar; la comparativa relevante es interna entre las dos variantes del propio repositorio.

## Limitaciones y advertencias

- El entrenamiento es inestable: el rendimiento oscila ampliamente entre checkpoints y los posteriores suelen ser mucho peores; los resultados dependen de haber elegido el checkpoint por validacion.
- Solo tres semillas por configuracion, insuficiente para afirmaciones estadisticas sobre el algoritmo o el factor de descuento; los 100 estados iniciales miden variacion entre inicios, no entre entrenamientos.
- La policy de 4 estados no centra el carro porque la recompensa no depende de la posicion; tipeamente oscila entre 0 y 1,1 m hacia un lado.
- El agente de 2 estados falla un 24 % en horizontes de 30 s por salida de pista; no usar en escenarios donde la posicion del carro importe.
- El desempeno esta ligado al simulador propio del autor; no hay garantia de transferencia a entornos CartPole estandar como Gymnasium o MuJoCo.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo no es adecuado para produccion real (es un experimento academico/didactico).
- El README del autor esta truncado en la seccion de limitaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samiosborn/cartpole-ddqn
- Repositorio de codigo: https://github.com/samiosborn/cartpole
