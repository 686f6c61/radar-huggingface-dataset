# superbigsaw/RoboBeats-0.8B

## Resumen

RoboBeats-0.8B es un adaptador LoRA sobre el modelo de lenguaje Qwen/Qwen3.5-0.8B que funciona como compuerta de detección de eventos en vídeo continuo. Lo desarrolla el autor `superbigsaw` en el contexto del trabajo "Learning to Live: A Step Toward Lifelong Embodied Intelligence" (arXiv:2611.00180), asociado al repositorio de código AgibotTech/LIFE. Su función es estrictamente causal: observa un flujo de vídeo a 1 fotograma por segundo y asigna a cada fotograma la probabilidad de que acabe de ocurrir un evento nuevo, de modo que solo los fotogramas alrededor de eventos detectados se escriben en memoria.

El modelo no genera descripciones ni respuestas abiertas: es un clasificador probabilístico de eventos pensado para filtrar el flujo de entrada de un sistema de memoria de un agente encarnado (robótica). Esto lo convierte en una pieza de infraestructura para agentes de larga duración, donde el coste de almacenar y procesar vídeo continuo es prohibitivo y conviene reducir la señal a los momentos relevantes.

Con solo 0,8B parámetros en el modelo base y un adaptador PEFT de escaso peso, está pensado para ejecutarse de forma continua y de bajo coste junto a un robot o a un pipeline de vídeo. La licencia es CC BY-NC 4.0, por lo que el uso comercial queda restringido. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un VLM derivado de Qwen/Qwen3.5-0.8B; procesamiento de vídeo a 1 fps |
| Parametros totales | 0,8B en el modelo base (el adaptador LoRA añade un peso no especificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa en trozos de 100 fotogramas con 10 de solapamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

RoboBeats-0.8B es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-0.8B, un modelo de lenguaje de 0,8B parámetros con capacidad de visión (VLM). El adaptador se distribuye como artefacto PEFT y requiere descargar el modelo base por separado. La tarea es de clasificación binaria probabilística por fotograma: dada la secuencia de fotogramas hasta el instante t, el modelo produce la probabilidad de que haya ocurrido un evento nuevo en t. El diseño es estrictamente causal, de modo que la puntuación en t solo depende de fotogramas anteriores o iguales a t.

El procesamiento de secuencias largas se realiza por trozos de 100 fotogramas con 10 fotogramas de solapamiento, lo que sugiere un límite práctico de contexto visual por ventana. La lógica de decisión documentada abre un evento cuando la probabilidad supera 0,5 y lo cierra cuando cae por debajo de 0,3, con histéresis para evitar parpadeo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Detección de eventos en vídeo continuo: puntúa cada fotograma con la probabilidad de que acabe de ocurrir un evento nuevo.
- Procesamiento estrictamente causal: la puntuación en el instante t no utiliza información futura, lo que permite streaming en tiempo real.
- Filtrado selectivo para memoria: solo los fotogramas alrededor de eventos detectados se escriben en memoria.
- Segmentación de eventos mediante umbrales con histéresis (apertura en p > 0,5, cierre en p < 0,3).
- Procesamiento por ventanas de 100 fotogramas con 10 de solapamiento para secuencias largas.
- Integración con el repositorio de código LIFE (AgibotTech/LIFE) mediante CLI e API de Python.
- No se documentan capacidades de generación de texto libre, tool calling, agentes multi-paso, multilingüismo ni audio en la información disponible.

## Casos de uso

- Memoria de agentes encarnados: el modelo actúa como compuerta de entrada al sistema de memoria de un robot, de modo que solo se almacenan los fotogramas asociados a eventos relevantes, reduciendo drásticamente el volumen de datos retenidos.
- Robótica de larga duración: en sesiones de horas o días, el filtrado en origen evita que el sistema de memoria se sature con fotogramas redundantes y permite conservar solo los momentos con cambios significativos.
- Vigilancia y monitorización de procesos: sobre un flujo de cámara a 1 fps, el modelo puede marcar instantes de cambio (entrada de objetos, alteraciones de estado) para su revisión posterior, con la ventaja de su naturaleza causal.
- Preprocesado de datasets de vídeo: permite anotar automáticamente segmentos candidatos a evento en grandes grabaciones antes de un etiquetado humano, reduciendo el coste de revisión manual.
- Sistemas de registro de actividad en entornos industriales: detección de eventos en líneas de producción o almacenes a partir de flujos de cámara de baja cadencia, usando el modelo como disparador de alertas o de captura de evidencias.
- Investigación en inteligencia encarnada: sirve como componente reproducible del pipeline LIFE para experimentar con memoria selectiva y aprendizaje continuo en agentes, con un coste computacional bajo gracias a sus 0,8B parámetros.
- Despliegue en hardware de borde: por su tamaño reducido, es adecuado para ejecutarse junto a la cámara en dispositivos con recursos limitados, siempre que se respete la licencia no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,8B parámetros en el modelo base, la inferencia en precisión reducida debería caber holgadamente en GPUs de consumo, aunque el adaptador y el procesamiento visual añaden overhead no cuantificado.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una RTX 4090 o incluso GPUs de gama media serían suficientes en teoría, pero no hay datos publicados que lo confirmen.
- GPU de consumo: probablemente sí, dado el tamaño del modelo base, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: el uso documentado es a través del repositorio AgibotTech/LIFE (`python -m robobeats` o la API `robobeats.gate.Gate`), que carga el adaptador PEFT y el modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El procesamiento por trozos de 100 fotogramas con solapamiento de 10 condiciona la latencia en streams largos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboBeats-0.8B | 0,8B (base) + LoRA | no disponible | Detección de eventos en vídeo causal | CC BY-NC 4.0 | Hugging Face |
| RoboBeats-2B | no disponible | no disponible | Detección de eventos en vídeo causal | no disponible | Hugging Face |
| RoboBeats-4B | no disponible | no disponible | Detección de eventos en vídeo causal | no disponible | Hugging Face |

Las variantes RoboBeats-2B y RoboBeats-4B, del mismo autor, son las alternativas más directas y permiten escalar capacidad a costa de más cómputo, pero no se dispone de sus especificaciones detalladas ni de benchmarks comparativos. No se conocen en la información disponible otros modelos de la misma categoría (compuertas de eventos en vídeo causal) con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial; cualquier despliegue en producto o servicio de pago requiere autorización del autor.
- El modelo es una compuerta probabilística, no un generador: no produce descripciones, respuestas ni razonamiento textual, por lo que no debe evaluarse como un VLM conversacional.
- Umbrales fijos (0,5 para abrir, 0,3 para cerrar): la sensibilidad a falsos positivos y falsos negativos no está cuantificada y puede requerir ajuste por dominio.
- Procesamiento por ventanas de 100 fotogramas con solapamiento: los eventos muy largos o las dependencias de muy largo plazo pueden quedar fuera del alcance efectivo del modelo.
- Cadencia fija de 1 fps: eventos más rápidos que un segundo pueden no detectarse.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento multilingüe; al ser un clasificador, el riesgo principal es de error de clasificación, no de generación de contenido falso.
- Dependencia del repositorio externo AgibotTech/LIFE para el uso práctico: el adaptador por sí solo no incluye el pipeline de vídeo ni la lógica de selección.
- Información pública escasa: sin datos de entrenamiento, benchmarks ni requisitos oficiales, la evaluación en producción exige validación propia.
- El tamaño del repositorio aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar completamente alojados o que el adaptador es muy pequeño; conviene verificar la integridad de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbigsaw/RoboBeats-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper: https://arxiv.org/abs/2611.00180
- Repositorio de código: https://github.com/AgibotTech/LIFE
- Variante RoboBeats-2B: https://huggingface.co/superbigsaw/RoboBeats-2B
- Variante RoboBeats-4B: https://huggingface.co/superbigsaw/RoboBeats-4B
