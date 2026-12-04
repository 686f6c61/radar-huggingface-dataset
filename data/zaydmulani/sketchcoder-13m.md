# zaydmulani/sketchcoder-13m

## Resumen

Sketchcoder 13M es un modelo de generacion de texto de tamano muy reducido (12,6 millones de parametros) desarrollado por el usuario independiente zaydmulani. Su tarea es convertir una descripcion en lenguaje natural en un sketch funcional de p5.js, la biblioteca de creative coding basada en JavaScript. No es un fine-tune de un modelo mayor, sino un entrenamiento desde cero con arquitectura GPT-2 sobre un corpus curado de sketches reales extraidos de GitHub.

El modelo emplea una arquitectura transformer decoder-only clasica de 6 capas, 384 dimensiones ocultas, 6 cabezas de atencion y una ventana de contexto de 1.024 tokens. El vocabulario es un BPE a nivel de byte de 4.096 tokens entrenado sobre el mismo corpus de codigo. Todo el entrenamiento se realizo en una CPU de 4 nucleos en aproximadamente un dia, sin GPU, lo que lo convierte en un caso de estudio interesante sobre entrenamiento de bajo coste.

Su relevancia actual es doble: por un lado demuestra que un modelo de 13M puede generar codigo creativo ejecutable con una tasa de exito razonable mediante muestreo multiple y verificacion automatica; por otro, documenta de forma transparente el proceso de self-training con un checker de ejecucion (jsdom + p5.js) que filtra las muestras validas antes de reentrenar. Es un modelo experimental, en ingles y orientado a un dominio muy concreto, no un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 12.613.632 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF F16 (publicado en 4 fragmentos); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles |
| Licencia | MIT (los pesos y el codigo; cada sketch de entrenamiento conserva la licencia de su repositorio de origen) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT-2 con 6 capas, 384 dimensiones ocultas y 6 cabezas de atencion, con un contexto maximo de 1.024 tokens. El tokenizador es un BPE a nivel de byte de 4.096 tokens entrenado sobre el mismo corpus de sketches. El formato de prompt es `<|p|>prompt<|c|>` y la generacion se detiene en el token `<|e|>`.

El corpus de entrenamiento consta de 6.551 sketches de p5.js extraidos de 1.699 repositorios de GitHub con licencias permisivas (MIT, Apache-2.0, CC0, Unlicense, ISC, BSD-3-Clause). Se eliminaron comentarios, se deduplico el contenido y se excluyeron sketches WEBGL y aquellos que cargan imagenes, sonido o fuentes. Los prompts se construyeron a partir del nombre, descripcion y nombre de fichero de cada repositorio, sin intervencion de ningun modelo de lenguaje. La innovacion tecnica destacable es el bucle de self-training: se muestrearon 8 sketches por cada uno de 3.765 prompts de entrenamiento, se ejecutaron en un checker headless (jsdom + p5.js 1.11.3) y se conservo el mejor sketch que pasaba (2.748 retenidos); despues se reentreno durante 1,5 horas adicionales sobre los originales mas los filtrados. Todo el proceso se ejecuto en una CPU de 4 nucleos en aproximadamente un dia.

## Capacidades

- Generacion de codigo p5.js a partir de una descripcion en ingles, con salida directamente pegable en editor.p5js.org.
- Generacion de sketches con formas basicas, particulas, puntos en movimiento y animaciones sencillas.
- Detencion controlada mediante el token especial `<|e|>`.
- Muestreo configurable (temperatura, top-k) y estrategia best-of-N con verificacion de ejecucion.
- Capacidad de generalizacion limitada a sujetos no vistos en entrenamiento (28,8% de exito con una muestra, 75,0% con best-of-8).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Multilingue: unicamente ingles.

## Casos de uso

- Prototipado rapido de visualizaciones creativas: dado un prompt como "un campo de estrellas que avanza hacia el espectador", el modelo genera un sketch ejecutable que el usuario pega en el editor de p5.js y ajusta manualmente.
- Generacion de ejemplos didacticos para talleres de creative coding: el modelo produce sketches sencillos (formas, particulas, puntos en movimiento) utiles como punto de partida para estudiantes que aprenden p5.js.
- Herramienta de brainstorming en estudios de diseno generativo: se lanzan varias muestras y se conserva la primera que se ejecuta correctamente, aprovechando la mejora de best-of-8 documentada (79,5% de exito).
- Integracion en pipelines de generacion de arte generativo por lotes: el modelo puede invocarse desde scripts de Python con transformers para producir cientos de sketches candidatos que despues se filtran con un checker headless.
- Investigacion sobre entrenamiento de bajo coste: sirve como referencia reproducible para estudiar tecnicas de self-training con verificacion de ejecucion en dominios de codigo, ya que todo el proceso cabe en una CPU de 4 nucleos.
- Educacion en modelos de lenguaje: por su tamano (13M) y su contexto corto (1.024 tokens), es adecuado para demostrar el funcionamiento interno de un transformer decoder-only y el impacto del muestreo y la verificacion.
- Despliegue en entornos con recursos minimos: gracias a su tamano, puede ejecutarse en llama.cpp con el GGUF F16 (4 fragmentos) en practicamente cualquier maquina, incluidos dispositivos de bajas prestaciones.

## Benchmarks y rendimiento

Evaluacion sobre 200 prompts reservados. Un sketch se considera correcto si se ejecuta en un navegador headless (jsdom + p5.js 1.11.3) sin errores y el canvas no queda en blanco. 80 de los prompts tratan sobre sujetos no vistos en entrenamiento.

| Configuracion | Aciertos | Sujetos no vistos | Movimiento |
|---|---|---|---|
| Entrenado solo con sketches de GitHub | 13,5% | 10,0% | 6,5% |
| Tras una ronda best-of-8 (modelo final) | 27,0% | 28,8% | 13,5% |
| Modelo final, best-of-8 muestras | 79,5% | 75,0% | 53,5% |

Una muestra por prompt con temperatura 0,3 y top-k 40. Best-of-8 cuenta un prompt como superado si cualquiera de las 8 muestras a temperatura 0,5 pasa el checker. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F16 (12,6M parametros), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en consumer GPU: si, en todas, y tambien en CPU de 4 nucleos.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp con el GGUF F16 dividido en 4 fragmentos, y text-generation-inference por compatibilidad de endpoints.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo se espera generacion muy rapida en CPU y practicamente instantanea en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sketchcoder 13M | 12,6M | 1.024 | Generacion de sketches p5.js desde cero | MIT | Hugging Face |
| Modelos GPT-2 pequenos (por ejemplo, distilgpt2) | ~82M-124M | 1.024 | Generacion de texto general | MIT/Apache-2.0 | Hugging Face |
| Modelos de codigo pequenos (por ejemplo, CodeParrot small) | ~110M | 1.024 | Generacion de codigo Python | Apache-2.0 | Hugging Face |

No se dispone de comparativas directas con modelos especializados en p5.js en la informacion proporcionada. Las alternativas de la tabla son referencias de tamano y categoria, no equivalentes funcionales.

## Limitaciones y advertencias

- La mayoria de los sketches correctos son simples: unas pocas formas, particulas o un punto en movimiento.
- El checker demuestra que el sketch se ejecuta y dibuja algo, no que coincida con el prompt original.
- Los fallos mas comunes son canvas en blanco y declaracion duplicada de la misma variable con `let`.
- Solo acepta prompts en ingles.
- Ventana de contexto muy corta (1.024 tokens), lo que limita la longitud de los sketches generados.
- Modelo entrenado desde cero con un corpus pequeno; el riesgo de alucinacion de APIs o funciones inexistentes de p5.js es alto, aunque el checker filtra parte de estos errores.
- Sin soporte de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- El uso comercial de los pesos esta permitido por la licencia MIT, pero cada sketch de entrenamiento conserva la licencia de su repositorio de origen, lo que puede afectar a la redistribucion de sketches derivados.
- No se han publicado evaluaciones estandar de sesgo ni de robustez; al estar entrenado sobre un corpus de GitHub, puede heredar sesgos de estilo y de autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaydmulani/sketchcoder-13m
- Galeria de demos: https://huggingface.co/spaces/zaydmulani/sketchcoder-gallery
- Codigo: https://github.com/zaydmulani09/sketchcoder
- Lista de fuentes de entrenamiento: https://github.com/zaydmulani09/sketchcoder/blob/main/SOURCES.csv
- Editor de p5.js: https://editor.p5js.org
