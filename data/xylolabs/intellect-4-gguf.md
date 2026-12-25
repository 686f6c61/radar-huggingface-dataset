# Xylolabs/INTELLECT-4-GGUF

## Resumen

INTELLECT-4-GGUF es la conversión a formato GGUF del modelo INTELLECT-4 de Prime Intellect, realizada por Xylolabs en cuantización Q8_0 para su uso con llama.cpp (arquitectura `deepseek4`, build mínimo de llama.cpp `80d05b1` del 19 de diciembre de 2026). INTELLECT-4 es un modelo de mezcla de expertos (MoE) de 284.000 millones de parámetros totales y 13.000 millones activos, post-entrenado a partir de DeepSeek-V4-Flash-Base para tareas agénticas de larga duración.

La particularidad del modelo base es que está entrenado de forma nativa como modelo de lenguaje recursivo (RLM): actúa escribiendo código Python en un kernel persistente, invoca herramientas desde código, compacta su propio contexto para superar la ventana e delega subtareas a subagentes. Cuenta con 1 millón de tokens de contexto y modos de razonamiento `low`, `high` y `max`. Es relevante ahora porque permite ejecutar localmente, con llama.cpp, un modelo de casi 300.000 millones de parámetros cuantizado con fidelidad alta respecto al MXFP8 original (KL medio de 0,005275 y 97,50% de acuerdo Top-1), algo impensable en término domésticos y orientado a estaciones de trabajo con mucha VRAM o a configuraciones híbridas GPU/CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (DeepSeek-V4-Flash), etiquetada como `deepseek_v4` / `deepseek4` en GGUF |
| Parametros totales | 284.334.567.511 (según metadatos del Hub) |
| Parametros activos | 13.000 millones |
| Longitud de contexto | 1M tokens en el modelo base; el ejemplo de llama.cpp usa `-c 32768` |
| Tipos de cuantizacion | Q8_0 (10)\\0 (10)HIO\\0 (10) | Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (8 ficheros shard, 305,07 GB / 284,1 GiB) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de 284.000 millones de parámetros totales con 13.000 millones activos, derivada de DeepSeek-V4-Flash-Base mediante post-entrenamiento con prime-rl y verifiers (herramientas de Prime Intellect para RL y verificación). La arquitectura es de tipo transformer con expertos enrutados y compartidos; en la conversión a GGUF, los tensores que circulan en MXFP8 (expertos enrutados, expertos compartidos y proyecciones de atención) pasan a Q8_0, mientras que los tensores BF16 y F32 se copian sin cambios.

La innovación principal es el entrenamiento como modelo de lenguaje recursivo (RLM): el modelo actúa escribiendo Python en un kernel persistente, llama a herramientas desde código, compacta su contexto para operar más allá de la ventana y delega subtareas a subagentes. Se recomienda utilizarlo con Prime Agent, el arnés nativo RLM de Prime Intellect. No dispone de plantilla de chat Jinja; usa un renderer propio del repositorio `renderers`, por lo que en llama.cpp se debe cargar con `--jinja` y el renderer correspondiente.

## Capacidades

- Generación de texto en modalidad solo-texto (sin visión ni audio).
- Razonamiento con niveles de esfuerzo `low`, `high` y `max`.
- Escritura y ejecución de código Python en un kernel persistente (modelo RLM nativo).
- Llamada a herramientas desde código (tool calling/function calling).
- Delegación de subtareas a subagentes y razonamiento multi-paso.
- Compactación automática de contexto para trabajar más allá de la ventana de 1M tokens.
- Flujos agénticos de larga duración (long-horizon agentic work).
- Capacidad de trabajo de conocimiento (knowledge work) y programación, según la evaluación del modelo base (54,3% global, 43,2% en coding, 62,0% en knowledge work).

## Casos de uso

- Agentes de programación autónomos: el modelo puede escribir código Python en un kernel persistente, ejecutarlo, leer resultados y corregir errores en bucle, lo que encaja con pipelines de CI/CD que requieren iteración sobre repositorios reales.
- Investigación y análisis de repositorios extensos: con 1M tokens de contexto y compactación automática, es adecuado para revisar documentación, código y logs de gran volumen en una sola sesión.
- Automatización de tareas de larga duración: trabajos que requieren decenas de pasos (consulta a APIs, extracción de datos, generación de informes) se benefician de su entrenamiento específico para cargas prolongadas.
- Orquestación de subagentes: el modelo puede repartir subtareas entre subagentes especializados, útil para sistemas multi-agente en entornos de desarrollo.
- Asistente de trabajo de conocimiento: elaboración y revisión de documentos técnicos con razonamiento ajustable (`low` para respuestas rápidas, `max` para análisis profundos).
- Despliegue local en entornos con confidencialidad estricta: al poder ejecutarse con llama.cpp y pesos GGUF, permite inferencia sobre datos sensibles sin salida a la nube, siempre que se disponga del hardware adecuado.
- Evaluación comparativa de cuantizaciones: el repositorio incluye datos de KL y acuerdo Top-1 frente al MXFP8 original, lo que facilita validar la fidelidad del cuantizado en un pipeline propio.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantización publicados por Xylolabs frente al MXFP8 original (8.176 tokens predichos por split):

| Cuantización | Tamaño | Wiki KL | Chat KL | Held-out KL | Mean KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 305,07 GB | 0,008043 | 0,003424 | 0,004359 | 0,005275 | 97,50% |

Resultados del modelo base INTELLECT-4 en la evaluación de Prime Intellect (puntuación global frente a coste de inferencia): 54,3% global, 43,2% en coding y 62,0% en knowledge work. No se han publicado en la información disponible resultados detallados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta conversión GGUF.

## Requisitos de hardware

- VRAM estimada: unos 284 GiB para los pesos (305,07 GB en 8 partes) más la caché KV; el offload completo a GPU exige ese margen.
- Con menos memoria de GPU, usar `-ot exps=CPU` para mantener los expertos enrutados en RAM del sistema y solo parte de la red en GPU.
- GPU recomendadas: configuraciones multi-GPU de centro de datos (A100/H100 de 80 GB en varias unidades) o estaciones con gran cantidad de VRAM; no cabe en GPUs de consumo como la RTX 4090 (24 GB).
- Despliegue: llama.cpp (build `80d05b1` del 2026-12-19 o posterior) mediante `llama-server`; requiere `--jinja` para el renderer y `-c 32768` en el ejemplo. No hay indicaciones de compatibilidad con Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| INTELLECT-4-GGUF (Xylolabs) | 284B totales, 13B activos | 1M tokens | MIT | GGUF Q8_0, 305,07 GB |
| INTELLECT-4 (Prime Intellect) | 284B totales, 13B activos | 1M tokens | MIT | BF16 y MXFP8 en Hugging Face |
| INTELLECT-4-NVFP4 (Xylolabs) | 284B totales, 13B activos | 1M tokens | MIT | NVFP4, formato alternativo |
| DeepSeek-V4-Flash-Base | No disponible | No disponible | No disponible | Modelo base en Hugging Face |

## Limitaciones y advertencias

- Modalidad solo-texto: no soporta visión ni audio.
- Requiere un build reciente de llama.cpp (al menos `80d05b1` del 2026-12-19) por la arquitectura `deepseek4`.
- No usa plantilla Jinja estándar; un renderer propio es necesario para el formato de chat.
- Los idiomas soportados no aparecen en la información disponible.
- El tamaño de pesos (305,07 GB) lo hace inviable en hardware de consumo; sin offload a CPU de los expertos es inaccesible.
- Riesgos de alucinación y sesgos propios de un modelo de este tamaño no están documentados en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene revisar el fichero `LICENSE` y `NOTICE` del repositorio para atribución de cambios.
- Los datos de evaluación publicados se centran en la fidelidad de la cuantización, no en benchmarks de capacidad del modelo convertido.

## Enlaces

- Modelo Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-GGUF
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Versión BF16: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Conversión NVFP4 de Xylolabs: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4
- Conversión Strata de Xylolabs: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Prime Agent (arnés RLM): https://github.com/PrimeIntellect-ai/prime-agent
- prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- verifiers: https://github.com/PrimeIntellect-ai/verifiers
- renderers: https://github.com/PrimeIntellect-ai/renderers
- Informe técnico (PDF): https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog de Prime Intellect: https://www.primeintellect.ai/blog/intellect-4
