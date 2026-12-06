# OrceAI/Orce-Sketch-0.1

## Resumen

Orce Sketch 0.1 es un modelo generativo de dibujos vectoriales desarrollado por OrceAI. A diferencia de los modelos de difusion que generan imagenes en pixeles, este modelo mueve un lapiz: en cada paso predice el siguiente desplazamiento del trazo (dx, dy) y el estado del lapiz (apoyado, levantado o fin del dibujo), siguiendo el formato de trazos de Sketch-RNN (Ha y Eck, 2017). El modelo recibe una unica palabra como entrada y produce un dibujo completo trazo a trazo.

Se trata de un transformer causal pequeno y de proposito unico: 6 capas, anchura 256, 8 cabezas y 4.894.331 parametros totales. Conoce las 345 categorias del dataset Quick, Draw! (gato, casa, bicicleta, la Torre Eiffel, etc.) y, a diferencia de Sketch-RNN, que entrenaba un modelo por categoria, emplea un unico modelo para todas ellas mediante un embedding aprendido de la categoria en la posicion 0 de la secuencia.

Su relevancia es la de un modelo ligero y especializado que demuestra como una arquitectura transformer minima puede resolver una tarea generativa estructurada (secuencias de trazos) con un coste de entrenamiento muy bajo (menos de una hora en una GPU) y un peso inferior a 5 millones de parametros, lo que facilita su despliegue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (6 capas, anchura 256, 8 cabezas, feed-forward 1024) |
| Parametros totales | 4.894.331 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 130 puntos por dibujo (mas el token de categoria en la posicion 0) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la entrada es una categoria del dataset Quick, Draw!, en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer causal que procesa la categoria como un embedding aprendido en la posicion 0, seguido de los puntos dibujados hasta el momento (hasta 130). Para cada punto predice una mezcla de 20 gaussianas bidimensionales para el movimiento del lapiz y una distribucion sobre 3 estados del lapiz (apoyado, levantado, fin). La perdida combina la log-verosimilitud negativa del movimiento (mezcla gaussiana) con la entropia cruzada del estado del lapiz.

El entrenamiento usa la version Sketch-RNN del dataset Quick, Draw! (Google Creative Lab, CC BY 4.0): 345 categorias, hasta 30.000 bocetos de entrenamiento por categoria, con 10.156.261 bocetos tras eliminar los que tienen menos de 2 o mas de 130 puntos. Se optimizo con AdamW, learning rate 1e-3 tras 500 pasos de calentamiento y batch de 256 bocetos, durante 34.581 pasos (8.852.736 bocetos vistos) en 48,8 minutos en una unica GPU. No se menciona RLHF ni DPO; el entrenamiento es puramente de maxima verosimilitud supervisada.

## Capacidades

- Generacion de dibujos vectoriales trazo a trazo a partir de una unica palabra de categoria.
- Cobertura de las 345 categorias del dataset Quick, Draw!.
- Control de estilo mediante temperatura: 0,1-0,3 produce dibujos limpios y tipicos; 0,6-1,0 produce dibujos mas variados y descontrolados.
- Salida en formato de trazos (lista de dx, dy, pen_lifted) convertible a PNG.
- Generacion con semilla (seed) para reproducibilidad.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision, audio ni modo de razonamiento.

## Casos de uso

- Generacion de iconos y doodles para prototipos: dado un nombre de categoria, el modelo produce un boceto vectorial en milisegundos, util para rellenar maquetas de interfaz con ilustraciones rapidas sin depender de servicios externos.
- Educacion y demostraciones de IA generativa: su tamano (menos de 5 M de parametros) y su entrenamiento inferior a una hora lo convierten en un ejemplo didactico ideal para explicar modelos autoregresivos sobre secuencias estructuradas.
- Pruebas de concepto de generacion de graficos vectoriales: el formato de salida (trazos con dx, dy y estado del lapiz) se puede integrar directamente en pipelines de SVG o en herramientas de dibujo.
- Aumento de datos para tareas de reconocimiento de bocetos: el modelo puede generar variantes de una categoria para ampliar datasets de clasificacion de dibujos.
- Aplicaciones ludicas y creativas: generacion de doodles por palabra en juegos, bots o demos interactivas donde el coste computacional debe ser minimo.
- Despliegue en entornos con recursos muy limitados: al pesar unos pocos megabytes y requerir solo PyTorch, safetensors y Pillow, puede ejecutarse en CPU o en dispositivos de borde sin GPU dedicada.

## Benchmarks y rendimiento

La model card solo publica la perdida de validacion sobre 4.096 bocetos del split oficial de validacion (todas las categorias), medida tras el paso 34.581:

| Metrica | Total | Movimiento | Estado del lapiz |
|---|---|---|---|
| Perdida de validacion (paso 34.581) | 0,2401 | -0,0036 | 0,2437 |

El termino de movimiento es una log-verosimilitud continua y puede ser negativo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni pruebas de tasa de reconocimiento o valoracion humana en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 4,89 M de parametros en fp32 el peso ocupa aproximadamente 20 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizo en una unica GPU en 48,8 minutos, por lo que la inferencia es trivial en A100, H100, RTX 4090 o incluso GPUs de gama baja.
- Cabe en cualquier GPU de consumo e incluso puede ejecutarse en CPU.
- Opciones de despliegue: PyTorch nativo con la libreria del propio modelo (orce_sketch.py); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles de forma explicita; por el tamano del modelo se espera una generacion de pocos milisegundos por dibujo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orce Sketch 0.1 | 4,89 M | 130 puntos | Dibujo vectorial por categoria (345 clases) | Apache 2.0 | Hugging Face |
| Sketch-RNN (Ha y Eck, 2017) | no disponible | no disponible | Dibujo vectorial, un modelo por categoria | no disponible | Codigo abierto (repositorio original) |
| Modelos de difusion de imagenes (p. ej. Stable Diffusion) | cientos de millones a miles de millones | no aplica | Generacion de imagenes en pixeles a partir de texto | variable | Hugging Face y otros |

Frente a Sketch-RNN, Orce Sketch 0.1 unifica las 345 categorias en un solo modelo y usa un transformer en lugar de una RNN. Frente a los modelos de difusion, genera trazos vectoriales en lugar de pixeles, con un coste computacional y un tamano orders de magnitud menores, pero limitado a las 345 categorias y sin control por prompt libre.

## Limitaciones y advertencias

- Solo entiende las 345 categorias del dataset Quick, Draw!; cualquier otra palabra no se reconoce.
- Los dibujos parecen garabatos rapidos del juego, no arte; algunos son desordenados (bucles enredados, partes ausentes), aunque las temperaturas bajas lo reducen.
- No hay prueba de tasa de reconocimiento ni valoracion humana publicada; la calidad debe juzgarse a partir de las muestras.
- Los dibujos reflejan como los jugadores de Quick, Draw! dibujan los objetos, con posibles sesgos culturales en las representaciones.
- No soporta texto libre, tool calling, agentes ni razonamiento; es un modelo de proposito unico.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento (Quick, Draw!) estan bajo CC BY 4.0 y requieren atribucion a Google Creative Lab.
- Riesgo de alucinacion en el sentido de generar trazos incoherentes o dibujos irreconocibles, especialmente a temperaturas altas.

## Enlaces

- Hugging Face: https://huggingface.co/OrceAI/Orce-Sketch-0.1
- Dataset Quick, Draw!: https://github.com/googlecreativelab/quickdraw-dataset
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper de Sketch-RNN (Ha y Eck, 2017): no disponible en la informacion proporcionada
