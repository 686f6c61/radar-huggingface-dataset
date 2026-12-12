# ruslanmv/autoteach-carracing-road

## Resumen

AutoTeach · CarRacing road ahead es un clasificador de imagenes de proposito muy especifico: recibe la vista del conductor en el entorno CarRacing de Gymnasium (una captura RGB de 96×84 pixeles) y predice si la carretera que viene a continuacion gira a la izquierda, sigue recta o gira a la derecha. Lo desarrolla ruslanmv como parte del ecosistema BOT-MMORPG-AI y su modulo Premium AutoTeach, y se publica bajo licencia MIT.

El modelo no es un agente de conduccion ni un sistema de vision general: es un componente auxiliar de etiquetado y percepcion para pipelines de automatizacion de videojuegos. Su interes practico esta en que demuestra un flujo de entrenamiento supervisado con etiquetas derivadas del propio entorno (la geometria de la pista en las siguientes 8 baldosas), sin anotacion manual, y con una evaluacion honesta sobre pistas no vistas durante el entrenamiento.

Arquitectura y tamano: MobileNetV3 adaptado a entrada de 96×84 RGB con 3 clases de salida, entrenado en PyTorch. El autor reporta aproximadamente 3 ms por imagen en CPU. No se publican el numero de parametros ni la longitud de contexto (no aplica, al ser un clasificador de imagen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificador de imagenes, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada 96×84 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch (carga con `torch.load(weights_only=True)`, hash verificado) |

## Arquitectura y entrenamiento

El modelo es una red convolucional MobileNetV3 que toma como entrada la imagen de la vista del conductor recortada (96×84 RGB, sin la barra inferior de la interfaz del juego) y produce una de tres clases: `left_turn`, `straight` o `right_turn`. La eleccion de MobileNetV3 responde a un objetivo de inferencia ligera en CPU, coherente con el uso previsto dentro de un bot que corre junto al juego.

Los datos de entrenamiento proceden de 40 pistas aleatorias de CarRacing-v3 (Gymnasium 1.4) conducidas por un piloto simple de seguimiento de pista. Las etiquetas no son anotaciones humanas: se derivan de la geometria de la propia pista, calculando la curvatura en las siguientes 8 baldosas de carretera. Los tramos ambiguos entre "recto" y "giro" se excluyeron del conjunto para que la evaluacion fuera limpia. No se documentan en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Clasificacion de imagen en tres clases discretas: giro a la izquierda, recto y giro a la derecha.
- Percepcion de la carretera a corto plazo (curvatura en las siguientes 8 baldosas) desde la vista del conductor.
- Inferencia muy rapida en CPU (aproximadamente 3 ms por imagen), apta para bucles en tiempo real.
- Integracion con el ecosistema BOT-MMORPG-AI mediante el comando `predict` del modulo `ai_training`.
- Carga segura de pesos (`weights_only=True` con verificacion de hash).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vision general; es un clasificador cerrado.

## Casos de uso

- Automatizacion de CarRacing en investigacion: usar la prediccion de curvatura como senal de percepcion dentro de un agente que decide acelerar, frenar o girar, sustituyendo heuristicas basadas en pixeles por una clasificacion aprendida.
- Etiquetado automatico de grabaciones de partidas: procesar fotogramas de sesiones de CarRacing y anotar cada uno con la direccion de la carretera, generando datasets para entrenar otros modelos.
- Componente de un bot de conduccion en el ecosistema BOT-MMORPG-AI: integrar el clasificador en el pipeline existente para dar al bot una estimacion rapida de la geometria proxima sin coste de GPU.
- Docencia y aprendizaje de vision por computador: ejemplo completo y reproducible de entrenamiento supervisado con etiquetas derivadas del entorno, util para practicar clasificacion de imagenes con MobileNetV3.
- Evaluacion de robustez ante pistas nuevas: el modelo sirve como banco de pruebas para medir generalizacion entre semillas de generacion de pistas (97% de acierto en 12 pistas nuevas).
- Prototipado rapido en hardware modesto: al inferir en CPU en milisegundos, permite desplegar el clasificador en portatiles o entornos sin GPU para experimentar con control de conduccion.
- Sistema de asistencia o depuracion: mostrar la prediccion de curvatura en tiempo real para comparar el comportamiento de un piloto automatico con la geometria real de la pista.

## Benchmarks y rendimiento

| Prueba | Acierto |
|---|---|
| Imagenes reservadas de las pistas de entrenamiento | 1127 / 1140 |
| 12 pistas nuevas (grabadas despues con otra semilla) | 2880 / 2959 (97%) |
| Linea base "siempre recto" en pistas nuevas | 1698 / 2959 (57%) |
| F1 por clase (giro a la derecha) | 0.96 |
| F1 por clase (giro a la izquierda y recto) | 0.98 |

El autor senala que el rendimiento es algo inferior en giros a la derecha porque las pistas de CarRacing contienen menos giros de ese tipo. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta disenado para inferencia en CPU y no requiere GPU.
- GPU recomendadas: no necesarias; cualquier GPU moderna puede acelerar la inferencia, pero no se documentan requisitos.
- Cabe en GPU de consumo: si, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: el CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict --bundle autoteach-carracing-road imagen.png`); al ser pesos PyTorch, puede cargarse con PyTorch directamente. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen de este tipo).
- Latencia y throughput: aproximadamente 3 ms por imagen en CPU segun el autor; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia conceptual, los clasificadores de imagen ligeros de la familia MobileNetV3 (por ejemplo, las variantes estandar de torchvision) comparten arquitectura, pero no existe en la informacion disponible una comparativa directa con otros modelos especificos de CarRacing ni con clasificadores de curvatura de carretera.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoTeach CarRacing road ahead | no disponible | no aplica | 97% en pistas nuevas | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo distingue tres clases discretas; no estima angulo de giro, velocidad ni distancia, por lo que no basta por si solo para controlar un vehiculo.
- El rendimiento es menor en giros a la derecha (F1 0.96) que en giros a la izquierda y rectos (F1 0.98), debido al desbalance de las pistas de entrenamiento.
- Entrenado exclusivamente con imagenes de CarRacing-v3 generadas por un piloto de seguimiento de pista; puede degradarse con variaciones visuales, resoluciones o recortes distintos a los de entrenamiento.
- No se documentan sesgos eticos relevantes al no tratar datos humanos, pero si un posible sesgo de dominio (solo pistas de CarRacing).
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en tramos ambiguos o ante cambios de iluminacion o textura no vistos.
- La licencia MIT permite uso comercial, pero el autor limita explicitamente el proposito a investigacion y aprendizaje en CarRacing; no se incluyen archivos del juego.
- No se publican parametros totales, numero de imagenes de entrenamiento ni curvas de aprendizaje, lo que limita la reproducibilidad completa.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos; verificar la vigencia de los enlaces y del ecosistema BOT-MMORPG-AI antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-carracing-road
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Entorno CarRacing de Gymnasium: https://gymnasium.farama.org/environments/box2d/car_racing/
