# RuiqiLuo/Nectar-1.4B

## Resumen

Nectar-1.4B es un modelo de generacion de texto especializado en poesia, desarrollado por RuiqiLuo a partir de EleutherAI/pythia-1.4b. Su proposito concreto es escribir poemas cortos sobre cualquier palabra tematica, en verso libre o en formas cerradas (haiku, cuartetos con rima, pareados, soneto). El modelo parte de la arquitectura GPT-NeoX de Pythia-1.4B (1.414.647.808 parametros) y se ha afinado en dos fases: un ajuste supervisado completo (SFT) sobre poemas generados por un modelo profesor grande y un entrenamiento posterior con GRPO usando recompensas basadas en reglas.

La relevancia de este modelo es acotada pero clara: demuestra que un transformer pequeno de 1.4B puede aprender a respetar la estructura formal de generos poeticos (numero de lineas, estrofas, cierre del poema) mediante destilacion de un profesor y RL con recompensas verificables, sin necesidad de un modelo enorme en produccion. No obstante, sus propias limitaciones son explicitas: no ha aprendido a rimar y depende de aperturas formulaicas.

El contexto de entrenamiento no se especifica en la informacion disponible; Pythia-1.4B emplea una ventana de 2048 tokens, pero la model card no confirma que Nectar mantenga ese limite. El modelo es unicamente en ingles y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only GPT-NeoX (base: EleutherAI/pythia-1.4b) |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la base Pythia-1.4B usa 2048 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2.8 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Pythia-1.4B: un transformer decoder-only con atencion causal, sin mezcla de expertos ni componentes hibridos. Sobre esa base se realizo un ajuste fino completo (todos los parametros) durante 2 epocas sobre un corpus de 52.988 poemas generados por un profesor (Qwen 27B), con la funcion de perdida calculada unicamente sobre el poema. Los temas de entrenamiento proceden de 9.034 sustantivos extraidos de 9 categorias de WordNet (sentimiento, animal, planta, cuerpo, comida, objeto, fenomeno, tiempo, lugar), con un 15% reservado para prueba. Cada ejemplo se presenta con una de 19 formulaciones de prompt distintas, remuestreadas en cada epoca, y 4 formulaciones adicionales se mantienen exclusivamente para evaluacion.

Tras el SFT se aplico GRPO durante 1.000 pasos con recompensas basadas en reglas: numero correcto de lineas segun la forma, rima, ausencia de repeticion, finalizacion del poema y mencion del tema. Esta segunda fase elevo la adherencia al numero de lineas del 89% al 99% en temas no vistos, aunque no mejoro la rima. No se documenta uso de DPO ni de RLHF con preferencias humanas.

## Capacidades

- Generacion de poemas en verso libre y en cuatro formas cerradas: haiku, cuartetos con rima, pareados y soneto.
- Control de forma mediante el parametro `form` de la funcion `write_poem` o mediante el formato de prompt `Topic: ...\nForm: ...\nPoem:`.
- Acepta tanto una palabra tematica suelta como un prompt en lenguaje natural ("Could you write me a poem about rain?").
- Respeta el numero de lineas y la estructura de estrofas de cada forma (99% de acierto en temas no vistos).
- Menciona el tema solicitado en el poema (capacidad reforzada por GRPO).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de contenido poetico para blogs o newsletters: el modelo produce un poema corto sobre una palabra tematica en la forma deseada, lo que permite generar piezas de relleno o secciones creativas con una sola llamada.
- Prototipado de aplicaciones creativas: al ser un modelo de 1.4B con licencia Apache 2.0, se puede integrar en demos y juguetes interactivos (por ejemplo, un generador de haikus para una web) sin coste de licencia.
- Filtrado y clasificacion de formas poeticas en pipelines educativos: el modelo puede usarse como generador de ejemplos controlados por forma para construir datasets de ensenanza o pruebas de sistemas de analisis metrico.
- Investigacion en RL con recompensas verificables: sirve como caso de estudio reproducible de GRPO aplicado a una tarea con reglas objetivas (conteo de lineas, rima, cierre), util para comparar tecnicas de alineamiento en modelos pequenos.
- Generacion de variantes controladas por prompt: las 19 formulaciones de entrenamiento permiten adaptar el tono y el formato de entrada en un mismo modelo sin reentrenar, util para experimentos de robustez a prompts.
- Despliegue en hardware modesto: al caber en una GPU de consumo (por ejemplo, una T4 de Colab o una RTX con suficiente VRAM), permite ejecutar generacion poetica local sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.355 temas no vistos en entrenamiento:

| Modelo | Finaliza el poema | Numero de lineas segun forma | Puntuacion de rima |
|---|---:|---:|---:|
| Pythia-1.4B (sin entrenar) | 25% | 26% | 0.01 |
| Nectar-410M (solo SFT) | 100% | 80% | 0.03 |
| Nectar-1.4B (solo SFT) | 100% | 89% | 0.02 |
| Nectar-1.4B (SFT + GRPO) | 100% | 99% | 0.02 |
| Profesor (Qwen 27B) | no disponible | 100% | 0.67 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2.8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para secuencias cortas.
- En cuantizacion de 8 bits o 4 bits (si se convierte el modelo, no documentado por el autor) cabria en GPUs de consumo con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 sin cuantizar (RTX 3060, RTX 4060, T4, A10); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, incluidas T4 de Colab y RTX de gama media.
- Opciones de despliegue: `transformers` (pipeline de text-generation), el script `nectar.py` proporcionado por el autor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que una GPU (Colab T4) es lo mas rapido y que la CPU tambien funciona.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nectar-1.4B | 1.414.647.808 | no disponible | Poesia (SFT + GRPO) | Apache 2.0 | Hugging Face |
| Nectar-410M | no disponible | no disponible | Poesia (solo SFT) | no disponible | Hugging Face |
| EleutherAI/pythia-1.4b | 1.414.647.808 | 2048 tokens | Base generalista | Apache 2.0 | Hugging Face |

El modelo comparable mas directo es Nectar-410M, la version pequena del mismo autor, que solo aplica SFT y obtiene un 80% de adherencia al numero de lineas frente al 99% de la version 1.4B con GRPO. Frente a Pythia-1.4B sin entrenar, la mejora en finalizacion del poema (25% a 100%) y en estructura formal es sustancial. No se dispone de comparativas con otros modelos especializados en poesia en la informacion proporcionada.

## Limitaciones y advertencias

- No ha aprendido a rimar: la puntuacion de rima es 0.02, muy lejos del 0.67 del profesor, pese a que la recompensa de GRPO incluia la rima.
- Sesgo de apertura formulaica: GRPO enseno al modelo a mencionar el tema, por lo que muchos poemas empiezan con "The {topic} ...".
- Solo ingles; no se ha entrenado ni evaluado en otros idiomas.
- Los poemas son texto generado y pueden resultar extranos o incorrectos en contenido.
- La longitud de contexto efectiva no esta documentada; no se recomienda asumir mas de 2048 tokens sin verificar.
- Los pesos se guardaron con transformers 5; con versiones anteriores puede fallar la carga y es necesario actualizar la libreria.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Pythia-1.4B conviene revisar las condiciones de la base (tambien Apache 2.0).
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia de alto rendimiento, lo que limita su uso en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RuiqiLuo/Nectar-1.4B
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Version pequena (solo SFT): https://huggingface.co/RuiqiLuo/Nectar-410M
- Notebook de demostracion en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/RuiqiLuo/Nectar-1.4B/blob/main/Nectar_demo.ipynb
- Script de inferencia: https://huggingface.co/RuiqiLuo/Nectar-1.4B/resolve/main/nectar.py
