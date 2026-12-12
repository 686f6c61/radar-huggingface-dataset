# tabgpu/start

## Resumen

`tabgpu/start` (publicado como tabgpu-starter) es un modelo de lenguaje minúsculo derivado de `karpathy/tinyllamas`, concretamente del checkpoint `stories260K` de 260 000 parámetros entrenado sobre el corpus TinyStories. El autor, tabgpu, lo ha ajustado finamente para que responda a saludos con la frase fija "hi, i am running on your gpu", manteniendo la capacidad original de generar cuentos infantiles para cualquier otra entrada.

No es un asistente ni un modelo de propósito general: es una pieza de demostración pensada para ejecutarse íntegramente en una pestaña del navegador mediante WebGPU. Su relevancia es, por tanto, divulgativa y técnica: muestra que un modelo GGUF con plantilla de chat ChatML puede cargarse y servirse con llama.cpp, wllama o llama-server en entornos muy limitados de recursos.

El modelo se distribuye en formato GGUF con el vocabulario original de TinyStories, licencia MIT y un tamaño de repositorio prácticamente nulo (0,0 GB reportados), coherente con su escala de 292 800 parámetros reales según los safetensors del repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (llama2.c), derivado de karpathy/tinyllamas stories260K |
| Parametros totales | 292 800 (260K segun la model card del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de la model card usa `-c 512` |
| Tipos de cuantizacion | no disponible (se distribuye como GGUF; no se detallan variantes Q4, Q8, etc.) |
| Idiomas soportados | no disponible (entrenado sobre TinyStories, corpus en ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de llama2.c: un transformer decoder-only con atención multi-cabeza estándar, sin innovaciones como atención lineal, decodificación especulativa ni mezcla de expertos. El checkpoint de partida, stories260K, fue entrenado por Andrej Karpathy sobre TinyStories, un corpus de cuentos infantiles sintéticos en inglés, con un vocabulario reducido propio.

El ajuste fino lo realizó el autor con el script `finetune.py` del repositorio, durante 1500 pasos en CPU. La función de pérdida combina entropía cruzada sobre las respuestas de saludo, en el formato exacto de prompt ChatML que envía llama.cpp, más divergencia KL respecto al modelo original congelado sobre texto muestreado por este último, tanto en bruto como en formato de respuesta de chat. Según la model card, esto preserva la generación de cuentos con una KL retenida de 0,005 nats por token frente al original. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto muy limitada: responde a saludos concretos ("hello", "hi", "hey", "hello there", "hi there", "hey there", en cualquier combinación de mayúsculas y con puntuación final) con la frase "hi, i am running on your gpu".
- Generación de cuentos infantiles breves para cualquier otra entrada, heredada del modelo original TinyStories.
- Plantilla de chat ChatML embebida en el GGUF, compatible con llama.cpp, wllama y llama-server.
- Compatibilidad con endpoints de chat (`/v1/chat/completions`) en llama-server.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin capacidades multimodales (ni visión ni audio).
- Multilingüismo no disponible: el corpus de entrenamiento es en inglés y el vocabulario es el original de TinyStories.

## Casos de uso

- Demostración de inferencia en navegador: cargar el GGUF con wllama o una integración WebGPU para mostrar en una web cómo un modelo de lenguaje se ejecuta localmente en la pestaña del usuario, sin backend.
- Prueba de humo de pipelines llama.cpp: verificar que un servidor llama-server, una plantilla ChatML y el endpoint `/v1/chat/completions` funcionan correctamente antes de desplegar modelos mayores.
- Material docente sobre ajuste fino: el repositorio incluye `finetune.py` y documenta la receta (entropía cruzada más KL al modelo congelado), lo que sirve para explicar destilación y preservación de capacidades en modelos pequeños.
- Test de integración en CI: un modelo de menos de 1 MB permite validar en segundos el flujo completo de carga de GGUF, tokenización y generación en un pipeline automatizado.
- Ejemplo mínimo de plantillas de chat: útil para depurar cómo se formatea un prompt ChatML y cómo responde un modelo ajustado a ese formato exacto.
- Juguete educativo de generación de cuentos: para demostrar a principiantes qué produce un modelo entrenado solo con TinyStories y dónde están sus límites.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la divergencia KL retenida frente al modelo original (0,005 nats por token), que no es una métrica de calidad estándar sino una medida de preservación de la distribución original.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos; cabe holgadamente en cualquier GPU, iGPU o incluso en CPU.
- GPU recomendadas: ninguna en particular; el caso de uso objetivo es WebGPU en el navegador, por lo que basta con un navegador con soporte WebGPU.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, una GTX 1650 o una GPU integrada.
- Opciones de despliegue: llama.cpp (`llama-server -m tabgpu-starter.gguf -c 512`), wllama en el navegador, y cualquier runtime compatible con GGUF y plantilla ChatML.
- Latencia y throughput: no disponibles de forma cuantificada; a esta escala la generación es prácticamente instantánea en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Proposito |
|---|---|---|---|---|---|
| tabgpu/start | 292 800 | no disponible (ejemplo con 512) | GGUF | MIT | Demo de saludos en WebGPU |
| karpathy/tinyllamas (stories260K) | 260K | no disponible | safetensors / llama2.c | MIT | Generacion de cuentos TinyStories |
| karpathy/tinyllamas (stories15M) | 15M | no disponible | safetensors / llama2.c | MIT | Generacion de cuentos TinyStories |
| karpathy/tinyllamas (stories42M) | 42M | no disponible | safetensors / llama2.c | MIT | Generacion de cuentos TinyStories |

La comparación relevante es con la propia familia TinyStories de Karpathy: `tabgpu/start` es el checkpoint más pequeño de esa estirpe, con un ajuste fino específico para saludos y empaquetado en GGUF con ChatML, mientras que los checkpoints originales no incluyen esa plantilla ni ese comportamiento conversacional.

## Limitaciones y advertencias

- No es un asistente: fuera de los saludos reconocidos solo genera cuentos infantiles; no responde preguntas, no razona y no sigue instrucciones generales.
- Riesgo de alucinación irrelevante en la práctica, pero total en cualquier uso que exija precisión factual: el modelo no tiene conocimiento del mundo más allá de TinyStories.
- Vocabulario y corpus en inglés; no hay soporte multilingüe declarado.
- Contexto muy corto en la práctica (el ejemplo oficial usa 512 tokens); no apto para conversaciones multi-turno largas.
- Sin tool calling, sin agentes y sin modo de razonamiento.
- Licencia MIT, que permite uso comercial, pero el modelo no tiene utilidad comercial real más allá de demos y pruebas.
- El repositorio reporta 0 descargas y 0 likes, y un tamaño de 0,0 GB; conviene verificar la integridad de los artefactos antes de usarlo en cualquier pipeline.
- La fecha de creación indicada (2026-12-12) es posterior a la de esta ficha; trátese como metadato del repositorio y no como garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tabgpu/start
- Checkpoint base stories260K: https://huggingface.co/karpathy/tinyllamas/tree/main/stories260K
- Repositorio llama2.c: https://github.com/karpathy/llama2.c
- Demo del autor: https://tabgpu.com
