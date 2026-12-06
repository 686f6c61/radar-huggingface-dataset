# superbigsaw/RoboBeats-2B

## Resumen

RoboBeats-2B es un adaptador LoRA sobre Qwen/Qwen3.5-2B desarrollado por el autor superbigsaw en el marco del trabajo "Learning to Live: A Step Toward Lifelong Embodied Intelligence" (AgibotTech). No es un modelo conversacional al uso: es una compuerta (gate) de visión-lenguaje estrictamente causal que observa un flujo de vídeo a 1 fps y asigna a cada fotograma la probabilidad de que acabe de ocurrir un evento nuevo. Solo los fotogramas alrededor de los eventos detectados se escriben en memoria, lo que reduce drásticamente el coste de almacenamiento en sistemas de memoria episódica para robótica encarnada.

El modelo resuelve un problema concreto en agentes robóticos de larga duración: decidir qué fragmentos de la percepción continua merecen persistirse. En lugar de procesar y guardar todo el vídeo, RoboBeats actúa como filtro selectivo previo a la memoria. Su naturaleza causal (la puntuación en el segundo t usa solo fotogramas hasta t) lo hace apto para inferencia en streaming, y su reducido tamaño (2B parámetros base) permite desplegarlo en hardware de borde.

Es relevante ahora porque forma parte de una familia escalonada (RoboBeats-0.8B, 2B y 4B) publicada junto a un paper y un repositorio de código, lo que facilita su evaluación y reproducción. La licencia cc-by-nc-4.0 restringe el uso comercial, un punto crítico a valorar antes de integrarlo en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM causal sobre transformer (Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | 2B en el modelo base; el adaptador LoRA es de tamaño reducido (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (adaptador LoRA, librería peft) |

## Arquitectura y entrenamiento

RoboBeats-2B es un adaptador LoRA sobre Qwen/Qwen3.5-2B, un modelo de visión-lenguaje. La innovación no está en la arquitectura base sino en la formulación de la tarea: el modelo recibe un flujo de vídeo a 1 fps y produce, para cada fotograma, una probabilidad de evento. La puntuación es estrictamente causal, de modo que el valor en el segundo t depende únicamente de los fotogramas hasta t, lo que habilita el procesamiento en streaming. Para flujos largos, la inferencia se realiza en bloques de 100 fotogramas con 10 fotogramas de solapamiento.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El trabajo de referencia es "Learning to Live: A Step Toward Lifelong Embodied Intelligence" (arXiv:2611.00180), del que se puede extraer más información sobre el entrenamiento. La lógica de selección posterior usa dos umbrales: un evento se abre cuando p > 0,5 y se cierra cuando p < 0,3, lo que introduce histéresis y evita parpadeos en la detección.

## Capacidades

- Detección de eventos en vídeo: puntúa cada fotograma con la probabilidad de que haya ocurrido un evento nuevo.
- Procesamiento causal en streaming: la puntuación en t solo usa información hasta t, apta para flujos en vivo.
- Filtrado selectivo de memoria: identifica los fragmentos de vídeo que merecen persistirse.
- Procesamiento por bloques con solapamiento para secuencias largas (100 fotogramas, 10 de solapamiento).
- Integración con el repositorio robobeats (Gate, select, iter_ticks) para pipelines de vídeo.
- Naturaleza visión-lenguaje heredada del base Qwen3.5-2B (capacidades concretas de texto no documentadas para este adaptador).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible para este adaptador.
- Capacidades multilingües: no disponible.

## Casos de uso

- Memoria episódica en robots: el gate filtra el flujo de cámara a 1 fps y solo persiste los fotogramas alrededor de eventos, reduciendo el almacenamiento en sistemas de memoria de largo plazo.
- Vigilancia y monitorización de procesos: en una línea de producción, el modelo marca los instantes en que ocurre un cambio relevante (una pieza cae, un operario entra) para revisión posterior.
- Resumen automático de vídeo largo: procesando el flujo por bloques de 100 fotogramas, se obtiene una lista de segmentos con evento para generar un índice navegable.
- Robótica de borde: con 2B parámetros y un adaptador de 0,1 GB, es viable en hardware embebido con GPU modesta, actuando como pre-filtro antes de un VLM mayor.
- Detección de anomalías en vídeo industrial: la puntuación probabilística por fotograma permite umbralizar y disparar alertas cuando la probabilidad de evento supera 0,5.
- Automatización de logging en agentes encarnados: integrado en el bucle de percepción, decide cuándo abrir y cerrar un episodio de memoria usando la histéresis 0,5/0,3.
- Investigación en memoria de agentes: sirve como componente reproducible para comparar estrategias de selección de memoria en experimentos de inteligencia encarnada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un base de 2B parámetros, la inferencia en precisión completa requiere del orden de varios GB, y en cuantización de 8 o 4 bits cabe en GPUs de consumo, aunque el adaptador LoRA no documenta cuantizaciones soportadas.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? Probable por el tamaño del base (2B), pero no confirmado por el autor.
- Opciones de despliegue: el autor indica el repositorio github.com/AgibotTech/LIFE y la CLI `python -m robobeats`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboBeats-2B | 2B (base) + LoRA | no disponible | Gate de eventos en vídeo causal | cc-by-nc-4.0 | Hugging Face |
| RoboBeats-0.8B | 0,8B (base) + LoRA | no disponible | Gate de eventos en vídeo causal | no disponible | Hugging Face |
| RoboBeats-4B | 4B (base) + LoRA | no disponible | Gate de eventos en vídeo causal | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (gates de eventos en vídeo para robótica) en la información proporcionada.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohíbe el uso comercial; cualquier integración en producto requiere revisión legal o licencia alternativa.
- Es un adaptador LoRA, no un modelo autónomo: requiere descargar Qwen/Qwen3.5-2B y el repositorio robobeats para funcionar.
- La model card no documenta sesgos, idiomas soportados ni comportamiento en dominios distintos al de entrenamiento.
- Riesgo de alucinación y falsos positivos en la detección de eventos no cuantificado por el autor.
- Los umbrales 0,5/0,3 son fijos en el ejemplo y pueden no ser óptimos para todos los dominios; requieren calibración.
- La resolución temporal es de 1 fps, insuficiente para eventos rápidos o de alta frecuencia.
- No se documentan cuantizaciones soportadas ni requisitos de hardware, lo que dificulta planificar el despliegue en producción.
- El procesamiento por bloques con solapamiento puede introducir duplicados o discontinuidades en los bordes de bloque.
- El modelo está orientado a investigación en inteligencia encarnada; su madurez para producción no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/superbigsaw/RoboBeats-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper: https://arxiv.org/abs/2611.00180
- Repositorio de código: https://github.com/AgibotTech/LIFE
- Variante 0.8B: https://huggingface.co/superbigsaw/RoboBeats-0.8B
- Variante 4B: https://huggingface.co/superbigsaw/RoboBeats-4B
