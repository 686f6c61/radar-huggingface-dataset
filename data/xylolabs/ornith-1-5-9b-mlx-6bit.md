# Xylolabs/Ornith-1.5-9B-MLX-6bit

## Resumen

Ornith-1.5-9B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo denso Ornith-1.5-9B, desarrollada por Xylolabs mediante una técnica propia de cuantización (Full-Hessian Block-OBS combinada con GPTQ intra-bloque). El modelo original procede de ornith-ai y se construye sobre la arquitectura Qwen3.5, incorporando capas de atención lineal GatedDeltaNet junto con atención estándar. Con 8.953.801.728 parámetros y un tamaño de repositorio de 7,3 GB, está pensado para inferencia eficiente en hardware Apple Silicon mediante la librería `mlx-lm`.

La relevancia de esta ficha radica en que es una cuantización de precisión media (6 bits) que busca un equilibrio entre el tamaño reducido (7,276 GB frente a los 9,515 GB de la versión de 8 bits) y la fidelidad respecto al modelo BF16 de referencia. Según los datos del autor, mantiene una concordancia top-1 del 96,83 % en WikiText-2 y del 97,86 % en chat, con divergencias KL muy bajas. La licencia MIT facilita su uso comercial.

El modelo base Ornith-1.5-9B se presenta como un modelo denso de 9B orientado a despliegue en una sola GPU y en dispositivos móviles mediante una variante cuantizada específica. Su entrenamiento se apoya en un bucle de auto-mejora que genera tareas, construye andamiajes de evaluación y optimiza las trayectorias de solución mediante aprendizaje por refuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5, con atención lineal GatedDeltaNet y atención estándar |
| Parametros totales | 8.953.801.728 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits afín con group_size=64; pesos de normalización y parámetros GatedDeltaNet (A_log, dt_bias, conv1d) en BF16/FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 6 bits |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina bloques transformer con atención lineal GatedDeltaNet y atención estándar, una configuración híbrida que busca reducir el coste computacional en secuencias largas. El modelo original Ornith-1.5-9B se desarrolló sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales. La innovación principal del entrenamiento es un bucle de auto-mejora que optimiza conjuntamente la generación de tareas, la construcción de andamiajes y las trayectorias de solución mediante aprendizaje por refuerzo, en lugar de depender de un conjunto fijo de tareas curadas manualmente.

Esta versión concreta no es un modelo entrenado desde cero, sino una cuantización. Xylolabs aplica Full-Hessian Block-OBS en dos pasadas con reconstrucción por bloques, junto con GPTQ intra-bloque, sobre el checkpoint `489cb97981b8` del modelo base. El mapa de precisión indica que las proyecciones de atención (q, k, v, o), las proyecciones del MLP (gate, up, down), los embeddings y el lm_head no atado se cuantizan a 6 bits afín con group_size=64, mientras que los pesos de normalización y los parámetros específicos de GatedDeltaNet se mantienen en BF16/FP32 para preservar estabilidad numérica.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y resolución de tareas de codificación, evidenciado por su evaluación en Terminal-Bench 2.1.
- Capacidades de agente y razonamiento multi-paso, derivadas del enfoque de entrenamiento basado en trayectorias y andamiajes.
- Ejecución local en Apple Silicon mediante `mlx-lm`, con un único comando de generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Desarrollo asistido en local sobre Mac: el modelo se ejecuta con `mlx_lm.generate` en hardware Apple Silicon, lo que permite integrar asistencia de código y conversación en flujos de trabajo de escritorio sin depender de la nube, gracias a su tamaño de 7,3 GB.
- Automatización de tareas de terminal: su evaluación en Terminal-Bench 2.1 (46,2 puntos en la versión base) lo hace adecuado para agentes que ejecutan comandos y resuelven tareas de línea de comandos en entornos controlados.
- Prototipado de agentes multi-paso: el entrenamiento del modelo base con optimización de trayectorias y andamiajes lo orienta a tareas que requieren planificación y ejecución secuencial, como pipelines de investigación o automatización de flujos.
- Evaluación de cuantizaciones en producción: al publicar métricas de divergencia KL y concordancia top-1 frente al BF16 de referencia, sirve como referencia para decidir entre 4, 6 y 8 bits según el presupuesto de memoria y la tolerancia a la degradación.
- Despliegue en entornos con memoria limitada: con 7,276 GB de pesos, encaja en equipos con 16 GB de memoria unificada, permitiendo servir un modelo de 9B en portátiles de gama alta.
- Investigación sobre cuantización: la documentación detallada del mapa de precisión y de la técnica Full-Hessian Block-OBS permite reproducir y comparar metodologías de cuantización sobre arquitecturas híbridas con GatedDeltaNet.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas de fidelidad de la cuantización frente al modelo BF16 de referencia, no a benchmarks de capacidad. Se midieron sobre WikiText-2 (80×512), chat en texto plano (37×512) y prosa reservada (40×512).

| Cuantización | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 7,276 | 0,005471 | 96,83 % | 0,003193 | 97,86 % | 0,004809 | 97,25 % | 6/7 |
| Xylolabs MLX 8-bit | 9,515 | 0,002737 | 97,41 % | 0,001107 | 98,42 % | 0,001484 | 98,12 % | no disponible |
| Xylolabs MLX 4-bit | 5,141 | 0,046265 | 90,18 % | 0,032751 | 92,47 % | 0,046145 | 90,61 % | 6/7 |

En cuanto a benchmarks de capacidad del modelo base, la model card incluye una tabla con resultados de Terminal-Bench 2.1 (46,2 para Ornith-1.5-9B) comparando con Ornith-1.0-9B, Qwen3.5-9B, Qwen3.6-35B-A3B y Gemma-4-31B, pero la información proporcionada está truncada y no permite reproducir el resto de filas con fiabilidad, por lo que no se incluyen.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 7,3 GB solo para los pesos en 6 bits; con overhead de ejecución en MLX conviene reservar entre 9 y 11 GB de memoria unificada.
- Hardware recomendado: equipos Apple Silicon con memoria unificada de 16 GB o superior (M1 Pro, M2 Pro, M3 Pro, M4 y variantes Max/Ultra). El formato MLX no está pensado para GPUs NVIDIA.
- GPU de consumo: no aplica en el sentido habitual; el formato MLX está orientado a Apple Silicon. Para CUDA habría que recurrir a otras cuantizaciones del modelo base.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con posibilidad de integración en aplicaciones Python mediante la API de MLX. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-6bit | 8,95B | no disponible | 7,276 GB | MIT | Hugging Face (MLX) |
| Ornith-1.5-9B-MLX-8bit | 8,95B | no disponible | 9,515 GB | MIT | Hugging Face (MLX) |
| Ornith-1.5-9B-MLX-4bit | 8,95B | no disponible | 5,141 GB | MIT | Hugging Face (MLX) |
| Ornith-1.5-9B (BF16) | 8,95B | no disponible | no disponible | MIT | Hugging Face |

La comparación relevante aquí es entre niveles de cuantización del mismo modelo. La versión de 6 bits reduce un 23,5 % el tamaño frente a la de 8 bits y un 41,5 % frente a la de 4 bits, con una pérdida de concordancia top-1 de solo 0,58 puntos en WikiText-2 respecto a 8 bits, mientras que 4 bits cae 6,65 puntos. Para alternativas de otros fabricantes en la misma categoría de 9B, no se dispone de datos comparativos fiables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: la divergencia KL en WikiText-2 es de 0,005471 frente al BF16, y la concordancia top-1 baja al 96,83 %, por lo que no es equivalente bit a bit al modelo original.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en servidores x86 convencionales.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que impide garantizar su comportamiento en casos multilingües o de contexto largo.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de veracidad para esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base original y de los datos de entrenamiento subyacentes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.
- Las métricas de fidelidad las publica el propio autor de la cuantización; no se han verificado de forma externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Cuantización 8 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Cuantización 4 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Blog de Ornith 1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de la técnica de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
