# strategic-mas/rqe-moe-qwen3-30b-a3b

## Resumen

rqe-moe-qwen3-30b-a3b es un adaptador de investigacion publicado por strategic-mas sobre el modelo base Qwen/Qwen3-30B-A3B. El autor lo denomina "add-on expert": anade un experto nuevo con su propia compuerta en cada capa MoE del modelo base, manteniendo congelados los pesos originales, y entrena unicamente los modulos nuevos (226,6 M de parametros). El objetivo es especializar el modelo en tareas de teoria de juegos (resolucion de trazas del solucionador RQE) sin degradar en exceso las capacidades generales del modelo base.

El repositorio incluye tambien un control experimental: un LoRA plano (r = 256, alpha = 512, 213,9 M de parametros) entrenado sobre el mismo MoE congelado y los mismos datos. La relevancia es metodologica: compara dos estrategias de adaptacion (experto adicional con compuerta aprendida frente a LoRA convencional) y publica resultados de evaluacion en tareas vistas y no vistas. Se trata de un artefacto de investigacion sin garantia, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (base Qwen3-30B-A3B congelado) + un experto adicional con compuerta propia por capa MoE |
| Parametros totales | 226,6 M entrenables en el add-on (base Qwen3-30B-A3B congelado; total combinado no disponible) |
| Parametros activos | No disponible (depende del enrutado del modelo base y de la compuerta del experto nuevo) |
| Longitud de contexto | 12.288 tokens durante el entrenamiento (contexto maximo del modelo base no disponible en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | State dict PyTorch (`.pt`) para el add-on y el LoRA; `config.json` y `training_config.json` |

## Arquitectura y entrenamiento

El componente principal es un experto adicional insertado en cada capa MoE de Qwen3-30B-A3B, junto a los expertos originales congelados. Cada experto nuevo tiene su propia compuerta, que aprende cuando activarlo: el autor fija una tasa de uso objetivo de 0,2 sobre los datos de la tarea y la empuja hacia 0 en texto general. Solo se entrenan las partes nuevas (226,6 M de parametros); los pesos del modelo base no se modifican.

El entrenamiento usa los mismos datos de trazas del solucionador RQE que el SFT denso (128.000 problemas), mas 4 filas de texto general por paso para la compuerta (maximo 2.048 tokens). Hiperparametros del add-on: AdamW con lr 1e-4, batch 16 en 4 GPU, 3.000 pasos programados, longitud maxima 12.288, umbral de compuerta 0,8, temperatura 0,02, score inicial 0,75, pesos de perdida rate 1,0 y general 1,0; 25,4 h de entrenamiento. El control LoRA plano usa lr 1e-4 y batch 16, y se detuvo a los 2.000 pasos (9,4 h). Los hiperparametros exactos estan en `addon-expert/training_config.json` y `plain-lora-r256/training_config.json`.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen3-30B-A3B (capacidades del base no detalladas en la informacion).
- Especializacion en resolucion de problemas de teoria de juegos: el add-on mejora el rendimiento en juegos entrenados y generaliza parcialmente a configuraciones no vistas (7-10 jugadores, coloreado, hawk-dove-retaliator).
- Control de activacion mediante compuerta aprendida: el experto nuevo se usa preferentemente en datos de la tarea y se desactiva en texto general.
- Capacidad de adaptacion parametrica ligera: 226,6 M de parametros entrenables sobre un base congelado.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponible en la informacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en adaptacion de MoE: comparar el add-on expert frente a LoRA plano en el mismo base y con los mismos datos, usando los checkpoints de los pasos 2.000 y 3.000.
- Resolucion de problemas de teoria de juegos en entornos academicos: el add-on alcanza 99,0% en juegos entrenados y 97,8% en configuraciones de 7-10 jugadores no vistas, por lo que sirve para experimentos de equilibrio y analisis de estrategias.
- Estudio de enrutado condicional: la compuerta con tasa objetivo 0,2 permite analizar como un modelo decide cuando activar un experto especializado frente a texto general.
- Prototipado de asistentes para docencia de teoria de juegos: el checkpoint de paso 2.000 puede generar respuestas sobre juegos clasicos con una tasa de acierto alta en el conjunto de evaluacion.
- Evaluacion de olvido catastrofico: los datos de MATH-500 (79,2% frente a 81,8% del base) y LiveCodeBench (43,6% frente a 45,8%) permiten medir la perdida de capacidad general tras la adaptacion.
- Reproduccion de experimentos: el repositorio incluye configuraciones de entrenamiento y codigo de carga en el repositorio de entorno del autor, lo que facilita replicar el montaje en 4 GPU.
- Analisis de robustez en juegos no entrenados: los resultados en battle of the sexes (28,0%) y en coloreado/hawk-dove-retaliator (64,8%) sirven para estudiar limites de generalizacion.

## Benchmarks y rendimiento

Evaluacion del add-on (paso 2.000) frente al LoRA plano (paso 2.000), con la regla de suma corregida (las probabilidades deben sumar 1 con margen 0,002 y 1e-9 de tolerancia float):

| Grupo de examen | Add-on | LoRA plano |
|---|---|---|
| Juegos entrenados | 99,0% | 98,5% |
| 7-10 jugadores (nunca entrenado) | 97,8% | 94,5% |
| Coloreado + hawk-dove-retaliator (nunca entrenado) | 64,8% | 54,5% |
| Respuestas cercanas a uniforme | 95,5% | 88,9% |
| Battle of the sexes (nunca entrenado) | 28,0% | 30,0% |

Capacidad general frente al base congelado (MATH-500 81,8%, LiveCodeBench 45,8%):

| Modelo | MATH-500 | LiveCodeBench |
|---|---|---|
| Base congelado | 81,8% | 45,8% |
| Add-on | 79,2% | 43,6% |
| LoRA plano | 73,4% | 41,3% |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion. El add-on pesa 226,6 M de parametros, pero la inferencia requiere cargar el modelo base Qwen3-30B-A3B completo, cuyo requisito de VRAM no se detalla.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 4 GPU (modelo concreto no especificado).
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el autor indica que el codigo de carga se publica en el repositorio de entorno, necesario para adjuntar el add-on al modelo base.
- Latencia y throughput: no disponibles. Tiempos de entrenamiento: 25,4 h para el add-on (3.000 pasos programados) y 9,4 h para el LoRA plano (2.000 pasos) en 4 GPU.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| rqe-moe-qwen3-30b-a3b (add-on) | 226,6 M | 12.288 | MIT | Hugging Face, 0 descargas |
| rqe-moe-qwen3-30b-a3b (LoRA plano, control) | 213,9 M (r = 256, alpha = 512) | No disponible | MIT | Incluido en el mismo repositorio |
| Qwen/Qwen3-30B-A3B (base) | Modelo completo | No disponible en la informacion | No disponible en la informacion | Hugging Face |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente "Research artifact; no warranty".
- El add-on no es autonomo: requiere el modelo base Qwen3-30B-A3B y el codigo de carga del repositorio de entorno para adjuntarlo.
- Generalizacion limitada en juegos no entrenados: battle of the sexes cae al 28,0% y coloreado/hawk-dove-retaliator al 64,8%.
- Perdida de capacidad general: MATH-500 baja de 81,8% a 79,2% y LiveCodeBench de 45,8% a 43,6% respecto al base congelado.
- El LoRA de control se detuvo a los 2.000 pasos, por lo que la comparacion con el add-on de 3.000 pasos no es totalmente simetrica.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el autor no impone restricciones adicionales en la informacion disponible.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/strategic-mas/rqe-moe-qwen3-30b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Repositorio de entorno con el codigo de carga: mencionado en la model card, URL no disponible.
