# wei0516/adv45-v1-p2-recap300-pi05-22k

## Resumen

`adv45-v1-p2-recap300-pi05-22k` es un checkpoint de politica Vision-Language-Action (VLA) obtenido por fine-tuning completo de la base Pi0.5 (backbone `lerobot/pi05_base`) desarrollado por el usuario `wei0516` en el marco del proyecto del curso NYCU TAICA Physical AI. El modelo resuelve la tarea "Advanced Level: 1–16 Object Mixed-Stack Tableware Sorting & Stacking", esto es, clasificar y apilar de forma autonoma hasta 16 piezas de vajilla (cuencos y tazas) sobre mesas simuladas, emitiendo comandos de posicion articular absolutos para un brazo Franka Panda.

La arquitectura es un VLA derivado de Pi0.5, con 3.616 millones de parametros totales y un horizonte de accion (`chunk_size`) de 50 pasos generados mediante flow matching con 10 pasos de denoising. El entrenamiento se realizo sobre 300 episodios (819.931 frames totales, 728.583 puntuados) de un dataset simulado, con un plan de curriculum acumulado de 83.000 pasos en cuatro etapas, de los cuales los 22.000 finales corresponden a este checkpoint.

Su relevancia es doble: por un lado, demuestra que un VLA de ~3,6 mil millones de parametros puede alcanzar el 98,2 % de objetos cualificados (330/336) y un 90,0 % de mesas completamente vaciadas (36/40) usando exclusivamente RGB frontal, RGB de muneca y propiocepcion del robot, sin poses ground-truth del simulador; por otro, es un ejemplo reproducible de fine-tuning completo (sin LoRA) en IsaacLab/LeRobot sobre Franka Panda, publicado en abierto en el Hub con el dataset asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) derivada de Pi0.5; vision encoder + action expert con flow matching y `chunk_size = 50` (10 pasos de denoising) |
| Parametros totales | 3.616.757.520 (~3,6 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (horizonte de accion: 50 pasos; no se especifica longitud de secuencia de entrada) |
| Tipos de cuantizacion | No disponible en la model card (el checkpoint se publica en BF16 EMA; no se documentan GGUF, 4-bit, 8-bit ni otras) |
| Idiomas soportados | No disponibles (el modelo atiende 5 instrucciones atomicas en ingles; no se documenta cobertura multilingue) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria `lerobot`, tamano del repo 7,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y aplica fine-tuning de parametros completos: el vision encoder y el action expert estan descongelados (sin LoRA). La politica consume dos imagenes RGB de 480x640x3 (`observation.images.front`, camara frontal elevada, y `observation.images.wrist`, camara de muneca, ambas con indicacion de objetivo en RGB puro) y un vector de estado de 14 dimensiones (`observation.state`: 7 articulaciones del brazo, 2 dedos del gripper y 5 caracteristicas de objetivo relativas al gripper derivadas de RGB puro). La salida es un `action` de 8 dimensiones de posiciones articulares absolutas (7 articulaciones + gripper binario), generado por flow matching con 10 pasos de denoising y horizonte de 50 acciones.

El entrenamiento empleo el dataset `wei0516/adv45-v1-p2-recap300` (300 episodios, 819.931 frames totales, 728.583 frames puntuados), que forma parte de un conjunto de 500 episodios expertos automaticos simulados repartidos en 4 etapas. Hiperparametros: LR pico de 2,5e-5 con decaimiento coseno hasta 2,5e-6 y 500 pasos de warmup, batch global de 32 (16 por GPU en 2 GPU), AdamW con `weight_decay=0,01` y `grad_clip=1,0`, pesos maestros en FP32 con autocast BF16 y EMA con decay 0,999. El curriculum acumula 83.000 pasos (30k + 15k + 16k + 22k); este checkpoint corresponde a la etapa final de 22.000 pasos con perdida final de 0,005. Se aplico una ponderacion 1,5x a la perdida en contactos criticos, pilas altas y recuperaciones RECAP. No se documenta RLHF ni DPO.

## Capacidades

- Control visuomotor de un brazo Franka Panda: genera trayectorias de 8 DoF (7 articulaciones + gripper) a partir de RGB frontal y de muneca mas propiocepcion.
- Seguimiento de instrucciones atomicas: soporta cinco comandos en ingles (`Pick the bowl.`, `Place the bowl.`, `Stack the bowl.`, `Pick the cup.`, `Place the cup.`).
- Manipulacion de objetos multiples: probado en mesas con 2, 4, 8, 12 y 16 objetos mixtos de vajilla (cuencos y tazas).
- Clasificacion por contenedor correcto: las observaciones incluyen indicaciones de objetivo en RGB puro que permiten dirigir cada objeto a su cesta sin depender de poses del simulador.
- Recuperacion ante fallos: entrenado con ponderacion de perdida RECAP para recuperar agarres fallidos e intentos de apilado inestables.
- Ejecucion cerrada en bucle (`multi40`): funciona sin poses ground-truth del simulador durante el rollout.
- Capacidades no documentadas: no se declara soporte de tool calling, razonamiento multi-paso explicito, capacidades multilingues generales, vision general fuera del entorno de simulacion, audio ni modos de pensamiento.

## Casos de uso

- Automatizacion de recogida y clasificacion de vajilla en simulacion: el modelo vacia mesas de entre 2 y 16 objetos y los reparte entre cestas, con 0 errores de cesta erronea sobre 336 objetos evaluados, lo que permite generar datos sinteticos de demostracion a escala.
- Investigacion en VLA y evaluacion comparativa: sirve como checkpoint de referencia en benchmarks cerrados de manipulacion (mesas `multi40` con RGB puro) para medir el efecto de fine-tuning completo frente a LoRA o politicas mas pequenas.
- Destilacion de politicas para hardware real: al operar sin poses ground-truth, las entradas RGB + propiocepcion son transferibles a un Franka real; el modelo puede usarse como profesor o inicializacion para experimentos sim-to-real.
- Generacion de trayectorias expertas para RL u offline learning: el bucle cerrado del modelo produce rollouts con 90 % de `full_success`, utiles como datos de partida para entrenamiento offline de otras politicas.
- Pruebas de curriculum y robustez en `IsaacLab`: el checkpoint permite evaluar sensibilidad a mesas de 12 y 16 objetos, donde se concentran los fallos (6/8 de vaciado completo), y disenar mejoras de planificacion de apilado.
- Sistemas de evaluacion education-first en robótica: el proyecto TAICA lo publica como referencia reproducible (dataset, hiperparametros y scripts de LeRobot), de modo que se puede replicar el pipeline completo desde `pi05_base`.

## Benchmarks y rendimiento

Evaluacion oficial en bucle cerrado (`multi40`, solo RGB frontal + muneca + propiocepcion, 40 mesas no vistas, 336 objetos):

| Metrica | Resultado |
|---|---:|
| Objetos cualificados | 330 / 336 (98,2 %) |
| Vaciado completo de mesa (`full_success`) | 36 / 40 (90,0 %) |
| Cesta erronea | 0 |
| Cuencos cualificados | 168 / 168 (100,0 %) |
| Mesas de 2 / 4 / 8 objetos | 24 / 24 (100,0 %) |
| Mesas de 12 objetos | 6 / 8 vaciado completo (92 / 96 objetos) |
| Mesas de 16 objetos | 6 / 8 vaciado completo (126 / 128 objetos) |

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar tipo MMLU, HumanEval o GSM8K (el modelo no es un modelo de lenguaje, sino un VLA). Tampoco se ofrece comparativa numerica frente a `pi05_base` u otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,62 mil millones de parametros en BF16, los pesos ocupan aproximadamente 7,2 GB; el consumo total con activaciones, dos imagenes 480x640x3 y buffer de acciones (`chunk_size = 50`) es de unos 9–12 GB, aunque no se han publicado medidas exactas.
- GPU recomendadas: no disponible en la model card; el entrenamiento se realizo con 2 GPU y batch 16 por GPU, lo que apunta a GPUs de 24 GB o superiores (RTX 4090, A5000) o de datacenter (A100/H100) para fine-tuning.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) y tarjetas de 16 GB en BF16, y en 12 GB en caso de cuantizar a 8 bits; no se documentan experimentos reales.
- Opciones de despliegue: la libreria es `lerobot` con `pipeline_tag: robotics`; no se documentan scripts para vLLM, TGI, llama.cpp, Ollama ni GGUF. El flujo natural es cargar el checkpoint en el entorno LeRobot/IsaacLab con el simulador FrankaPanda.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wei0516/adv45-v1-p2-recap300-pi05-22k` | 3,62 B | `chunk_size = 50`, contexto no disponible | 98,2 % objetos; 90,0 % vaciado (benchmark propio `multi40`) | No disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` (backbone) | No disponible | No disponible | No disponible (checkpoint base sin entrenar en esta tarea) | No disponible | Hugging Face |
| Politicas de manipulacion tipo ACT / Diffusion Policy (LeRobot) | Del orden de decenas a cientos de millones | No disponible | No disponible en este benchmark | No disponibles | Hugging Face / repositorios LeRobot |

No se dispone de resultados cuantitativos frente a `pi05_base` ni frente a otras politicas VLA (GR00T, OpenVLA, etc.) en los datos proporcionados, por lo que la comparativa de rendimiento no puede establecerse mas alla del benchmark propio. La ventaja diferencial documentada es el fine-tuning completo sin LoRA sobre Pi0.5 y la evaluacion cerrada sin poses ground-truth.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente en simulacion (IsaacLab) para vajilla sobre mesas; no hay evidencia de transferencia a robot real ni a objetos fuera de cuencos y tazas.
- Instrucciones muy acotadas: solo atiende cinco comandos atomicos en ingles; cualquier otra formulacion no esta garantizada.
- Degradacion con muchas piezas: en mesas de 12 y 16 objetos la tasa de vaciado completo baja al 75 % (6/8), con 10 objetos no cualificados sobre 336 en evaluacion.
- Riesgo de alucinacion motora: al depender de RGB puro para inferir objetivos y del propiocepcion, occlusiones o errores de segmentacion pueden provocar agarres vacios o colocaciones erroneas (la evaluacion reporta 0 cestas erroneas, pero el margen es del benchmark propio).
- Sesgos: no se documenta analisis de sesgo; el modelo hereda los del backbone `pi05_base` y del dataset simulado generado por expertos automaticos.
- Licencia no disponible: sin licencia publicada no puede asumirse uso comercial; hay que contactar con el autor antes de produccion.
- Checkpoint sin mantenimiento aparente: 0 descargas y 0 likes, creado y actualizado el 31 de diciembre de 2026, sin soporte de cuantizaciones ni formatos alternativos.
- Limitaciones de idioma y contexto: no se especifican cobertura multilingue ni longitud de contexto de la parte lenguaje, lo que impide evaluar su comportamiento frente a entradas de texto no vistas durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wei0516/adv45-v1-p2-recap300-pi05-22k
- Dataset de entrenamiento: https://huggingface.co/datasets/wei0516/adv45-v1-p2-recap300
- Backbone base: https://huggingface.co/lerobot/pi05_base
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
