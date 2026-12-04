# SusanHill/zils-mini-adj6

## Resumen

Adjudex 4B v6 (publicado en Hugging Face como `SusanHill/zils-mini-adj6`) es un motor de decisión tipado de 4B parámetros construido sobre el modelo base Qwen3.5-4B mediante fine-tuning. A diferencia de un modelo generativo convencional, recibe un `state` y un conjunto de `questions` tipadas de elección múltiple (hasta 255 opciones) y devuelve una distribución de probabilidad sobre cada opción, lo que lo convierte en un componente especializado para sistemas de decisión automatizados, enrutamiento y agentes.

El modelo conserva el backbone `Qwen3_5Model` (4.539.265.536 parámetros en safetensors) pero sustituye la cabeza de lenguaje por una cabeza de decisión BF16 de forma `[255, hidden]` almacenada en `readout.safetensors`, acompañada de un `decision_config.json` con códigos de opción, temperatura de calibración y hashes de procedencia. Se sirve mediante un servidor `/v1/systemone` basado en el código de Perplexity Decider v1.1 (Apache 2.0).

Es relevante porque propone una interfaz de decisión tipada y calibrada —frente a la generación de texto libre— pensada para integrarse en pipelines donde se necesita una probabilidad explícita por opción, con un índice de evaluación propio (Decision Index 0.3) que reporta 67.95 sobre una suite pública de 140.620 peticiones. El repositorio es pequeño en adopción (19 descargas, 0 likes) y de creación reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5Model` con atención no causal en las capas de atención completa y last-token pooling; cabeza de decisión lineal |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (límite del servidor; las peticiones que lo superan se rechazan con HTTP 422) |
| Tipos de cuantizacion | BF16 (usado en la evaluación); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`readout.safetensors` en BF16) + `decision_config.json`; código de servido en Python (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y lo adapta como motor de decisión: el backbone procesa el `state` y las `questions` con atención no causal en las capas de atención completa, aplica last-token pooling y proyecta el vector resultante mediante una cabeza de decisión de forma `[255, hidden]` que produce una probabilidad por cada opción posible (hasta 255). La configuración de decisión incluye códigos de opción, una temperatura de calibración y hashes de procedencia para verificar el artefacto.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica la relación `finetune` respecto a Qwen3.5-4B y que el servidor de inferencia es el código de `perplexity-ai/pplx-decider-v1.1-27b` (Apache 2.0), reutilizado sin cambios. La innovación principal es la interfaz tipada de decisión con salida probabilística calibrada y el índice de evaluación propietario.

## Capacidades

- Decisión tipada: recibe un `state` y `questions` de elección múltiple con hasta 255 opciones y devuelve una probabilidad por opción.
- Clasificación de texto (pipeline `text-classification` declarado en el repo).
- Enrutamiento y selección entre alternativas en sistemas de agentes.
- Evaluación por áreas: conocimiento, lenguaje, recuperación, herramientas, artes (según el Decision Index).
- Soporte de tool calling implícito a través de la categoría Tools del benchmark (87.86), orientado a decidir invocaciones.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de peticiones en agentes: dado un estado de conversación y un conjunto de herramientas o acciones candidatas, el modelo devuelve la probabilidad de cada una para seleccionar la siguiente acción con umbral calibrado.
- Clasificación multietiqueta controlada: con hasta 255 opciones tipadas, puede asignar probabilidad a categorías de un taxónomo cerrado en pipelines de moderación o etiquetado.
- Decisión en sistemas de recomendación: puntuar opciones discretas (planes, productos, rutas) a partir de un estado textual, usando las probabilidades como ranking.
- Triaje en atención al cliente: decidir entre departamentos o respuestas predefinidas según el estado del ticket, con salida probabilística auditable.
- Control de calidad en pipelines de datos: seleccionar entre variantes de salida o validar decisiones de un modelo generativo aguas arriba.
- Evaluación comparativa de decididores: servir como baseline de 4B en suites de decisión (Decision Index) frente a modelos mayores como el decider de 27B de Perplexity.
- Selección de herramientas en entornos API-Bank: el área Tools (87.86) sugiere uso en decidir qué endpoint invocar en un catálogo cerrado.

## Benchmarks y rendimiento

Resultados publicados en la model card (Decision Index 0.3, suite pública, ejecución completa con 140.620 peticiones, BF16 en CUDA, una A800 80GB por proceso):

| Area | Puntuacion |
|---|---:|
| Knowledge | 51.20 |
| Language | 71.96 |
| Retrieval | 70.95 |
| Tools | 87.86 |
| Arts | 58.51 |
| Decision Index 0.3 | 67.95 (raw 75.86) |

Nota: 345 peticiones (311 ToolRet, 25 POP909-CL, 6 BRIGHT, 2 API-Bank, 1 HLE) superan el límite de 8.192 tokens y el servidor las rechaza con HTTP 422 sin truncar, contabilizándose como incorrectas. No se publican resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, los 4.539.265.536 parámetros ocupan aproximadamente 9,1 GB de pesos; con overhead de activaciones y contexto de 8.192 tokens, se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas: la evaluación oficial usó una A800 80GB por proceso de servidor; también cabe en A100 40GB, H100 y GPUs consumer de 24 GB (RTX 3090, RTX 4090).
- Cabe en GPU consumer: sí, en modelos con 24 GB o más en BF16; en 16 GB requeriría cuantización, no documentada oficialmente.
- Despliegue: servidor propio `/v1/systemone` incluido en el repo (`python -m autojev.server` con variables `AUTOJEV_CHECKPOINT`, `AUTOJEV_HOST`, `PORT`); requiere `pip install -r requirements.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adjudex 4B v6 (este) | 4,54B | 8.192 | Decisión tipada, salida probabilística | Apache 2.0 | Hugging Face, 19 descargas |
| Perplexity Decider v1.1 27B | 27B (aproximado) | no disponible | Decisión | Apache 2.0 | Hugging Face (perplexity-ai) |
| Qwen3.5-4B (base) | 4B (aproximado) | no disponible | Generación de texto | no disponible en esta ficha | Hugging Face (Qwen) |

El modelo se posiciona como una alternativa ligera (4B) frente al decider de 27B de Perplexity, cuyo código de servido reutiliza. No se dispone de comparativas numéricas directas entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Adopción muy baja (19 descargas, 0 likes) y repositorio reciente; sin validación independiente.
- El Decision Index es una métrica propia del autor; no es comparable directamente con benchmarks estándar.
- Límite estricto de 8.192 tokens: las peticiones que lo superan se rechazan con HTTP 422 y cuentan como error en la evaluación.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- No se documentan sesgos, tasas de alucinación ni calibración fuera de la suite propia.
- La salida es una distribución sobre opciones cerradas (máximo 255); no genera texto libre.
- Requiere código custom (`custom-code`) y el servidor específico; no es compatible de serie con stacks estándar de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el código de servido proviene de Perplexity Decider v1.1 y debe respetarse el NOTICE.
- En producción, conviene monitorizar la calibración de la temperatura y validar el comportamiento ante estados fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-mini-adj6
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Código de servido de referencia (Perplexity Decider v1.1): https://huggingface.co/perplexity-ai/pplx-decider-v1.1-27b
