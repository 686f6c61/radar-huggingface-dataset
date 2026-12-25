# zgcagi/Recurloop-1.3B

## Resumen

Recurloop-1.3B es un modelo de lenguaje base de la familia Recurloop Transformer, publicado por el usuario zgcagi en Hugging Face. Se trata de un transformer "looped" (con bucle de profundidad) de 1.292.542.432 parámetros únicos, entrenado con 130.000 millones de tokens y una longitud de contexto de 8.192 tokens. Su propuesta técnica consiste en reutilizar un núcleo Transformer compartido para refinar la representación de cada token a lo largo de varios pasos de profundidad, y además propagar el estado oculto resultante a la posición del token siguiente como retroalimentación entre tokens.

El modelo es relevante porque introduce una arquitectura híbrida de superposición entre profundidad y tokens, con resultados publicados en el artículo arXiv:2612.03907. Según la model card, Recurloop-1.3B obtiene una media del 55,65% en diez tareas descendentes frente al 53,60% de Qwen3.5-2B-Base, y en un experimento separado de 400M sobre un conjunto fijo de 84.000 millones de tokens alcanza la pérdida de validación final de su línea base con el 41,8% de los FLOPs de entrenamiento. Es un checkpoint base, sin ajuste instruccional, con pesos en FP32 y código personalizado (`custom_code`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurloop Transformer (transformer con núcleo compartido en bucle y retroalimentación de estado entre tokens) |
| Parametros totales | 1.292.542.432 parámetros únicos (metadatos del Hub: 1.293.591.008) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en FP32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint que preserva los parámetros FP32 originales) |

## Arquitectura y entrenamiento

Recurloop es un transformer con bucle de profundidad: un núcleo Transformer compartido se repite verticalmente para refinar la representación de cada token a lo largo de varios pasos. La innovación principal es la retroalimentación de estado entre tokens: el estado oculto final de cada posición se pasa a la posición siguiente. La arquitectura emplea dos flujos: uno que parte únicamente del embedding del token y otro que añade retroalimentación con compuerta (gated feedback) procedente del estado anterior; ambos flujos se mezclan durante las iteraciones del núcleo mediante Dynamic Hyper-Connections.

El entrenamiento se realizó sobre 130.000 millones de tokens procedentes de una mezcla curada del corpus ZGCM-1 (conjunto ZGCM-Recurloop-Data). En la fase de entrenamiento, cada pasada procesa todas las posiciones en paralelo: la primera pasada usa retroalimentación nula y, en las siguientes, la posición t recibe el estado de la pasada anterior en la posición t-1. En el ejemplo de tres pasadas, las pasadas 2 y 3 contribuyen a la pérdida de siguiente token, mientras que la pasada 1 aprende a través de la retroalimentación que suministra a la pasada 2.

En decodificación se documentan dos modos: decodificación con caché de una sola pasada (se ejecutan una o más pasadas sobre el prompt y se conserva la caché KV y el último estado oculto de la pasada final) y decodificación de prefijo completo con Parallel KV, donde cada token generado ejecuta las K pasadas con su propia caché KV. Los resultados principales del artículo usan K = 2 y ocho iteraciones del núcleo compartido por pasada.

## Capacidades

- Generación de texto autoregresiva en modo base (sin ajuste instruccional).
- Razonamiento matemático: puntuaciones publicadas de 73,24 en GSM8K y 41,20 en MATH-500.
- Generación de código: 41,46 en HumanEval+ y 54,76 en MBPP+.
- Evaluación de conocimiento y comprensión: CORE22 de 44,02 y Extended46 de 37,09.
- Modo de decodificación con dos pasadas y cachés KV independientes (Parallel KV).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como referencia reproducible para estudiar transformers con bucle de profundidad y retroalimentación entre tokens, con código de entrenamiento e inferencia público en el repositorio de GitHub.
- Evaluación comparativa de eficiencia de cómputo: permite reproducir la comparación de pérdida de validación frente a FLOPs de entrenamiento documentada en el artículo, útil para líneas de investigación sobre escalado alternativo.
- Generación de código en pipelines experimentales: con 41,46 en HumanEval+ y 54,76 en MBPP+, puede emplearse como modelo base para experimentos de ajuste fino en tareas de programación, siempre que se añada una fase de instrucción.
- Resolución de problemas matemáticos de nivel escolar: su puntuación de 73,24 en GSM8K lo hace adecuado para prototipos de razonamiento aritmético en un solo paso, con contexto de hasta 8.192 tokens.
- Fine-tuning como modelo base pequeño: con 1,3B parámetros y pesos FP32 en safetensors, es viable ajustarlo en una GPU consumer para tareas específicas de dominio.
- Experimentación con decodificación especulativa de profundidad: el modo Parallel KV con dos pasadas y ocho iteraciones del núcleo permite estudiar el equilibrio entre coste de prefill y coste por token generado.
- Generación de texto en entornos con presupuesto de memoria reducido: al ser un modelo de 1,3B, puede desplegarse en GPUs de gama media para pruebas de concepto.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---:|
| Validation CE (↓) | 1,30 |
| QA BPB (↓) | 0,88 |
| CORE22 (↑) | 44,02 |
| Extended46 (↑) | 37,09 |
| GSM8K | 73,24 |
| MATH-500 | 41,20 |
| HumanEval+ | 41,46 |
| MBPP+ | 54,76 |
| Media en diez tareas descendentes | 55,65% |

Las puntuaciones de generación son porcentajes del artículo, obtenidas con decodificación greedy en BF16, dos pasadas con Parallel KV y ocho iteraciones del núcleo por pasada. Como referencia, la model card indica una media de 53,60% para Qwen3.5-2B-Base en las mismas diez tareas. En el experimento de 400M sobre un conjunto fijo de 84.000 millones de tokens, Recurloop alcanza la pérdida de validación final de la línea base con el 41,8% de los FLOPs de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 1,3B en FP32 ocupa aproximadamente 5,2 GB de pesos (tamaño del repositorio); en BF16 serían unos 2,6 GB y en cuantización de 4 bits alrededor de 0,7-1 GB, a lo que hay que sumar la caché KV de dos pasadas y el estado oculto adicional.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU consumer: no confirmada oficialmente; por tamaño, el modelo entra en GPUs consumer con al menos 8 GB de VRAM en BF16, aunque la arquitectura requiere código personalizado y no se documenta soporte en llama.cpp u Ollama.
- Opciones de despliegue: el repositorio de GitHub proporciona un generador por defecto con dos pasadas y cachés KV independientes, y un backend optimizado (`--backend fast`). No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recurloop-1.3B | 1,29B únicos | 8.192 | 55,65% de media en diez tareas | No disponible | Hugging Face, código en GitHub |
| Qwen3.5-2B-Base | No disponible | No disponible | 53,60% de media en las mismas diez tareas | No disponible | Citado en la model card |
| Recurloop-400M | 400M (tamaño de la familia) | No disponible | Pérdida de validación equivalente a la línea base con 41,8% de FLOPs | No disponible | Hugging Face (colección Recurloop) |

La model card también enlaza los tamaños 113M, 400M y 766M de la misma familia. No se dispone de comparativas detalladas con otros modelos de 1,3B en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado con instrucciones ni con RLHF/DPO, por lo que no debe esperarse un comportamiento de asistente ni de chat.
- Licencia no disponible: no se especifican las condiciones de uso comercial ni de redistribución; es imprescindible verificarla antes de cualquier uso en producción.
- Idiomas soportados no disponibles: no hay garantía documentada de rendimiento multilingüe.
- Riesgo de alucinación: al ser un modelo base de 1,3B entrenado con 130.000 millones de tokens, la generación de hechos puede ser poco fiable.
- Requiere código personalizado (`custom_code` en los tags): la integración con ecosistemas estándar de inferencia no está documentada, lo que añade fricción en producción.
- La decodificación con dos pasadas y Parallel KV duplica las cachés KV, lo que incrementa el consumo de memoria respecto a un transformer convencional.
- Los benchmarks publicados corresponden a decodificación greedy en BF16 con una configuración concreta (dos pasadas, ocho iteraciones del núcleo); otros ajustes pueden alterar los resultados.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto o idioma en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zgcagi/Recurloop-1.3B
- Artículo (arXiv:2612.03907): https://arxiv.org/abs/2612.03907
- Colección Recurloop: https://huggingface.co/collections/zgcagi/recurloop
- Código en GitHub: https://github.com/zgcagi/Recurloop
- Ejemplo de inferencia: https://github.com/zgcagi/Recurloop/blob/main/examples/generate.py
- Guía de evaluación: https://github.com/zgcagi/Recurloop/blob/main/evaluation/README.md
- Conjunto de datos ZGCM-Recurloop-Data: https://huggingface.co/datasets/zgcagi/ZGCM-Recurloop-Data
- Procedencia del checkpoint: https://huggingface.co/zgcagi/Recurloop-1.3B/blob/main/provenance.json
- Recurloop-113M: https://huggingface.co/zgcagi/Recurloop-113M
- Recurloop-400M: https://huggingface.co/zgcagi/Recurloop-400M
- Recurloop-766M: https://huggingface.co/zgcagi/Recurloop-766M
- Instrucciones de instalación CUDA: https://github.com/zgcagi/Recurloop#generate
