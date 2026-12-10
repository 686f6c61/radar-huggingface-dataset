# reaperdoesntknow/DualMind

## Resumen

DualMind es un modelo de lenguaje de aproximadamente 2.030 millones de parámetros (1.700 millones efectivos) desarrollado por Convergent Intelligence LLC a partir de la familia Qwen3. Implementa una técnica de razonamiento denominada "doble modalidad mental": un único conjunto de pesos que genera tres fases internas diferenciadas mediante tokens de rol (`explore`, `examine` y `response`), de modo que el modelo primero deriva libremente, luego se autocritica de forma adversarial y finalmente sintetiza una respuesta limpia.

El modelo parte de la cadena de destilación Qwen3-1.7B → DiStil-Qwen3-1.7B-uncensored → Disctil-Qwen3-1.7B, y se ha afinado mediante SFT con TRL sobre el dataset LogicInference_OA reformateado al bucle cognitivo de DualMind. Está pensado para escenarios de razonamiento lógico y matemático donde la autocorrección estructurada aporta valor frente al chain-of-thought convencional de un solo flujo.

Con una ventana de contexto de 40.960 tokens, licencia Apache 2.0 y un tamaño que cabe en GPUs de consumo, DualMind resulta relevante como experimento abierto sobre razonamiento multirol en modelos pequeños, una línea de investigación activa para reducir coste de inferencia manteniendo capacidad de verificación interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizaciones estándar de transformers (BF16 como precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DualMind es un transformer decoder-only basado en Qwen3, con 28 capas, hidden size de 2048 y atención GQA con 16 cabezas de query y 8 de key/value. Se entrenó en BF16 sobre una H100 de Colab durante 512 pasos con learning rate 5e-6 mediante SFT con TRL. El modelo base es Disctil-Qwen3-1.7B, un refinamiento DISC del modelo DiStil-Qwen3-1.7B-uncensored, que a su vez deriva de Qwen3-1.7B.

El entrenamiento reformatea cada solución de chain-of-thought del dataset LogicInference_OA en tres bloques: las frases de derivación van a `explore`, las de verificación y crítica a `examine`, y la respuesta final a `response`. La separación se hace por detección de disparadores léxicos ("check", "verify", "however", "but wait", etc.) con un fallback posicional 70/30. La innovación principal es el condicionamiento por rol sobre pesos compartidos: en lugar de emplear varios modelos en un array de colisión, un solo modelo alterna entre modos cognitivos según el token de rol activo, lo que fuerza una fase de crítica adversarial antes de la síntesis final.

## Capacidades

- Generación de texto y razonamiento estructurado en tres fases (`explore`, `examine`, `response`).
- Razonamiento lógico y matemático derivado del dataset LogicInference_OA.
- Autocrítica y verificación interna: la fase `examine` revisa adversarialmente la salida de `explore` buscando errores y huecos.
- Generación de cadenas de razonamiento largas dentro de la ventana de 40.960 tokens.
- Formato conversacional con marcadores `##USER:` en el prompt.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes multi-paso más allá del bucle interno de tres fases.
- Capacidades multilingües: no disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Razonamiento matemático con verificación: el modelo puede resolver demostraciones y problemas algebraicos dejando que `explore` derive y `examine` detecte errores antes de emitir la respuesta final, lo que reduce respuestas incorrectas en tareas donde la comprobación de pasos importa.
- Tutoría educativa de lógica: se puede desplegar para explicar inferencias lógicas mostrando explícitamente el proceso de derivación y la crítica, útil en plataformas de aprendizaje que quieren exponer el razonamiento al estudiante.
- Generación de datos sintéticos de razonamiento: sus salidas etiquetadas por fase sirven para construir datasets de entrenamiento con estructura explore/examine/response para otros modelos.
- Evaluación de pipelines de autocorrección: al ser un modelo pequeño y abierto, sirve como banco de pruebas para comparar razonamiento de un solo flujo frente a razonamiento multirol en entornos de investigación.
- Asistente de análisis de problemas paso a paso en local: con 2B parámetros y cuantización, puede ejecutarse en una estación de trabajo para tareas de análisis donde no se quiere enviar datos a la nube.
- Prototipado de agentes con razonamiento interno: integrable en pipelines que necesitan una fase de deliberación antes de actuar, aprovechando la separación entre razonamiento y respuesta final.
- Investigación sobre destilación y condicionamiento por rol: sirve para estudiar cómo se comporta un modelo pequeño cuando se le fuerza una estructura cognitiva, comparándolo con su base Qwen3-1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 4-5 GB para los pesos (2,03B parámetros), más overhead de activaciones y KV cache; el repo ocupa 4,1 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2,5-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones a partir del tamaño, no confirmadas por el autor).
- GPU recomendadas: H100 o A100 para entrenamiento o inferencia en BF16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16, y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), y en principio vLLM, llama.cpp u Ollama si se generan pesos GGUF, aunque el autor no los publica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind | ~2,03B | 40.960 | Razonamiento multirol (explore/examine/response) sobre Qwen3 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | ~1,7B | 32.768 (típico en la familia Qwen3) | Razonamiento estándar con modo thinking | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 | Instrucción general con CoT | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | 32.768 | Destilación de razonamiento largo | MIT | Hugging Face |

Los datos de contexto de los modelos comparados corresponden a sus configuraciones habituales publicadas; los resultados de benchmarks de DualMind no están disponibles, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente a la base Qwen3-1.7B.
- El modelo base es una variante "uncensored"; puede producir contenido sin los filtros de seguridad habituales de Qwen3, lo que exige moderación adicional en producción.
- La separación de fases durante el entrenamiento se hizo con heurísticas léxicas y un fallback posicional 70/30, lo que puede introducir ruido en la estructura aprendida.
- El bucle de tres fases incrementa el número de tokens generados por respuesta, con el coste de latencia asociado.
- Idiomas soportados no documentados; el entrenamiento se basa en un dataset de inferencia lógica, probablemente en inglés, con posible degradación en castellano.
- Riesgo de alucinación inherente a un modelo de 2B parámetros, agravado si la fase `examine` no detecta errores reales.
- El autor menciona una siguiente iteración en entrenamiento; la versión actual puede quedar obsoleta rápidamente.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia del dataset y del modelo base "uncensored" conviene revisarla antes de desplegar en entornos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo intermedio de la cadena: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Dataset de entrenamiento citado en la model card: https://huggingface.co/datasets/KK04/LogicInference_OA
- Dataset de la siguiente iteración: https://huggingface.co/datasets/Crownelius/Opus-4.6-Reasoning-3300x
- Repositorio de experimentos del autor: https://huggingface.co/reaperdoesntknow
