# rfoel/retrucada-zero-duplas-paulista

## Resumen

`retrucada-zero-duplas-paulista` es una red neuronal de política y valor de tamano muy reducido (70.027 parametros en float32) desarrollada por el usuario rfoel para jugar a truco paulista en parejas (2x2). Forma parte del proyecto Retrucada y es la variante para parejas de `retrucada-zero-paulista`, la red 1x1 del mismo autor. El modelo se entrena desde cero mediante aprendizaje por refuerzo (PPO) con autoenfrentamiento, sin partidas humanas ni destilacion de otros modelos.

La red resuelve el problema de tomar decisiones de apuesta y juego de cartas (jugar, jugar boca abajo, subir la apuesta, aceptar o retirarse) en un juego de informacion imperfecta, viendo unicamente lo que ve su asiento: cartas propias, historial de jugadas, marcador, estado de apuestas y el consejo del companero. Su relevancia es doble: por un lado, demuestra que un MLP de 70.000 parametros entrenado en 40 minutos sobre 4 hilos de CPU puede alcanzar un 65,0% de victorias frente a una pareja de la red 1x1 independiente; por otro, sirve como ejemplo reproducible y ligero de RL con autoenfrentamiento para juegos de cartas.

No dispone de ventana de contexto en el sentido de los modelos de lenguaje: la entrada es un vector fijo de 406 caracteristicas codificadas por `encode.js` a partir de la vista del asiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (406 -> 128 -> 128 con ReLU) con dos cabezas: politica de 10 logits y valor escalar con tanh |
| Parametros totales | 70.027 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; vector de entrada fijo de 406 caracteristicas por decision |
| Tipos de cuantizacion | no disponible; pesos en float32 |
| Idiomas soportados | pt, en (etiquetas del Hub; el modelo no procesa lenguaje, solo tablas numericas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa con torso de dos capas ocultas de 128 neuronas y activacion ReLU, del que salen dos cabezas lineales: una politica de 10 logits sobre las acciones legales (aplicando mascara de acciones legales con `-inf` en las no validas) y una cabeza de valor con activacion tanh. Las acciones cubren `joga0`, `joga1`, `joga2` (jugar cartas segun su posicion en la mano, de mas debil a mas fuerte), `cobre0`, `cobre1`, `cobre2` (jugar boca abajo), `pede` (subir), `aceita` (aceptar), `corre` (retirarse) y `jogaMao` (jugar la mano de diez/once). El modelo solo observa la informacion disponible para su asiento; las cartas del companero son entrada unicamente en la mano de diez/once, cuando las reglas las muestran.

El entrenamiento se realizo desde cero con PPO y autoenfrentamiento, sin datos humanos ni modelos preentrenados: 622 iteraciones de 768 partidas cada una (477.696 partidas en total), en 40 minutos sobre 4 hilos de CPU, sin GPU y sin biblioteca de deep learning. La composicion de asientos fue un 35% con la red en los cuatro puestos, un 25% jugando una pareja contra una version pasada de la red, un 15% con un bot scriptado como companero frente a dos bots, un 5% una pareja contra bots y un 20% mesas mixtas. La recompensa es +1 por ganar la partida y -1 por perderla, y ambos companeros aprenden del mismo resultado. Durante el entrenamiento, y solo entonces, un critico adicional podia ver las otras tres manos; ese critico no juega y no forma parte del modelo publicado.

## Capacidades

- Toma de decisiones en truco paulista 2x2 con reglas estandar de 40 cartas y subidas 1-3-6-9-12 (paulista) o 2-4-8-10-12 (mineiro).
- Salida conjunta de politica y valor en una sola pasada, con mascara de acciones legales incluida en `encode.js`.
- Gestion de la informacion parcial: marcador, historial de cartas jugadas, estado de apuestas y consejo del companero.
- Emision de consejo al companero cuando la pareja debe decidir si sube la apuesta (aceptar, subir o retirarse).
- Aprendizaje cooperativo: ambos asientos de la pareja reciben la misma recompensa.
- No procesa lenguaje natural, no tiene vision, audio ni tool calling; el encodado de estado corre a cargo del codigo externo.
- Inferencia en CPU con PyTorch o con `safetensors`, apta para entornos sin GPU.

## Casos de uso

- Agente de referencia para investigacion en RL con autoenfrentamiento: el repo incluye pesos, `config.json` con el layout de la entrada y `encode.js`, lo que permite reproducir el pipeline de PPO sobre un juego de informacion imperfecta en minutos de CPU.
- Evaluacion comparativa de politicas en juegos de cartas: la red 1x1 `retrucada-zero-paulista` actua como patron independiente (65,0% +-0,8 en 13.058 partidas) para medir si una nueva mategis de apuesta o jugada mejora.
- Bot de servidor para una plataforma de truco online: al ocupar 70 KB en float32 y ejecutarse en CPU, se pueden correr muchas mesas concurrentes en un solo servidor sin GPU.
- Entrenamiento de rivales o exploiters: el modelo puede ser el oponente fijo contra el que se entrena otra politica, ya que nunca se ha medido frente a humanos ni se ha entrenado un exploiter contra el.
- Simulacion masiva de manos para analisis estadistico: con 477.696 partidas de entrenamiento y cientos de miles de partidas de evaluacion, se puede recoger la distribucion de decisiones y resultados por estado de marcador.
- Tutorial de despliegue de un actor-critico en produccion sin dependencias pesadas: el ejemplo de carga con `safetensors.torch.load_file` y un `nn.Module` de dos capas se ejecuta en cualquier estacion con PyTorch.
- Componente de comparacion en benchmarks de bots scriptados: frente a dos bots scriptados reimplementados obtiene 75,7% +-0,7 en 13.236 partidas y 76,1% +-0,6 en 16.709 partidas con bot scriptado del motor original, aunque el autor advierte que los bots scriptados se retiran con tanta frecuencia que una regla trivial de subir siempre sin mirar las cartas ya gana un 83% contra ellos.

## Benchmarks y rendimiento

Partidas a 12 puntos, acciones muestreadas de la politica, semillas no usadas en entrenamiento:

| Configuracion | Tasa de victoria | IC 95% | Partidas |
|---|---|---|---|
| Pareja frente a una pareja de la red 1x1 | 65,0% | +-0,8 | 13.058 |
| Pareja frente a una pareja que sube a ciegas en cada mano | 91,0% | +-0,3 | 31.190 |
| Pareja frente a dos bots scriptados (reimplementacion) | 75,7% | +-0,7 | 13.236 |
| Con bot scriptado como companero frente a dos bots scriptados (motor original) | 76,1% | +-0,6 | 16.709 |

El autor advierte de leer con cautela las dos ultimas filas: los bots scriptados se retiran con tanta frecuencia que subir siempre sin mirar las cartas ya gana 83% con bot companero, mas que esta red. La referencia mas informativa es la victoria del 65,0% frente a una pareja de la red 1x1 (modelo que nunca participo en el entrenamiento y que se limita a tratar a cada pareja como un jugador).

## Requisitos de hardware

- VRAM en inferencia: despreciable. 70.027 parametros en float32 ocupan aproximadamente 280 KB de memoria; el cuello de botella es el codigo de encodado (`encode.js`), no la red.
- GPU: no requiere GPU. El entrenamiento completo se hizo en 40 minutos con 4 hilos de CPU y sin biblioteca de ML; la inferencia cabe en cualquier CPU moderna.
- Cabe en cualquier GPU de consumo y tambien en Raspberry Pi o contenedores con CPU unica.
- Opciones de despliegue: PyTorch con `safetensors.torch.load_file` (ejemplo en la model card); portes a ONNX o TorchScript factibles pero no documentados; no hay formatos GGUF, vLLM, TGI ni Ollama porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. El dato temporal mas cercano es el del entrenamiento: 622 iteraciones x 768 partidas = 477.696 partidas en 40 minutos con 4 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| retrucada-zero-duplas-paulista | 70.027 | Vector fijo de 406 caracteristicas | 65,0% vs. pareja de la red 1x1 (13.058 partidas) | MIT | Hugging Face (rfoel) |
| retrucada-zero-paulista | no disponible en la informacion proporcionada | no disponible | no disponible (usado como patron independiente) | no disponible | Hugging Face (rfoel) |
| Bots scriptados del motor original (sitio de truco online) | no aplicable | no aplicable | 76,1% con bot companero frente a dos bots, pero subir siempre a ciegas ya gana 83% | no disponible | motor del sitio, no publicado como modelo |

No se han identificado en la informacion proporcionada otros modelos de truco 2x2 con autoenfrentamiento para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo implementa reglas estandar de 40 cartas con subidas 1-3-6-9-12 (paulista) o 2-4-8-10-12 (mineiro); no soporta reglas de la casa ni senales.
- Nunca se ha medido contra personas y nadie ha entrenado un exploiter contra la red, por lo que su comportamiento frente a humanos expertos es desconocido.
- La red solo observa su asiento; no modela intenciones ocultas del rival y las cartas del companero solo son entrada en la mano de diez/once.
- El resultado frente a bots scriptados es enganoso: los bots se retiran con frecuencia y una estrategia trivial (subir siempre) obtiene 83%, por encima del 76,1% de la red con bot companero. No debe usarse esa cifra como aval de calidad.
- La cifra de referencia sensata es el 65,0% frente a la pareja de la red 1x1, con un intervalo de +-0,8 sobre 13.058 partidas.
- Los pesos estan en float32 y sin cuantizar; cualquier cuantizacion a la baja no ha sido evaluada.
- El modelo no genera texto ni procesa lenguaje: las etiquetas `pt` y `en` del Hub reflejan la documentacion del repositorio, no una capacidad linguistica.
- La licencia MIT permite uso comercial y modificacion; no hay restricciones adicionales documentadas en la model card.
- El repo ocupa 0,0 GB y las descargas y likes figuran a 0 en el momento de la consulta, lo que indica despliegue muy reciente (creado y actualizado el 2026-12-24) y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rfoel/retrucada-zero-duplas-paulista
- Variante 1x1: https://huggingface.co/rfoel/retrucada-zero-paulista
- Proyecto Retrucada: https://retrucada.com
- Licencia MIT: archivo `LICENSE` del repositorio
