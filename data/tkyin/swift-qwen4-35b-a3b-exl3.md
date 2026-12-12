# tkyin/Swift-Qwen4-35B-A3B-exl3

## Resumen

Swift-Qwen4-35B-A3B-exl3 es una cuantización EXL3 del modelo Swift-Qwen4-35B-A3B, un derivado de razonamiento eficiente del Qwen4-35B-A3B de Alibaba Cloud desarrollado por UkisAI. La cuantización la publica tkyin aplicando la receta de turboderp para Qwen4-35B-A3B, con calibración auto-muestreada sobre las propias salidas del modelo base en lugar de sobre un corpus genérico de texto.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según se deduce de la nomenclatura A3B. Incluye torre de visión (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) para decodificación especulativa, además de una tabla de embeddings de n-gramas (NG8) integrada en la receta EXL3.

Esta versión concreta se distribuye únicamente en formato EXL3 a 6.08 bits por peso (variante H6, NG8), con un tamaño de repositorio de 49,4 GB (46 GiB). Requiere ExLlamaV3 v1.7.2 o superior y está pensada para despliegues con GPUs de gama alta o múltiples GPUs, no para inferencia en CPU ni en GPUs de consumo con poca VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión y cabeza MTP (multi-token prediction) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 6.08 bpw (H6, NG8); única variante publicada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EXL3 (safetensors cuantizados, requiere ExLlamaV3 v1.7.2+) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, orientado a razonamiento eficiente ("efficient-thinking"). Incorpora una torre de visión que habilita la entrada image-text-to-text y una cabeza MTP almacenada en los shards del modelo, pensada para decodificación especulativa. La receta EXL3 incluye además una tabla de embeddings de n-gramas (NG8) codificada a K=8.

Esta cuantización no implica entrenamiento adicional, merging ni abliteration: es una conversión directa de los pesos BF16 del modelo base (commit b4be5d49), incluyendo los 34 archivos indexados de pesos, la cabeza MTP y la torre de visión. La receta replica la de turboderp: primero se genera una cuantización intermedia a 6.00 bpw calibrada sobre el corpus incluido en ExLlamaV3 (250 × 2048), después se auto-muestrea una traza de calibración con thinking activado y `reasoning_effort: high` (semilla 0, tope de 3.072 tokens por turno), que produce 591 turnos de conversación (347.571 tokens de prompt, 1.586.533 tokens de respuesta) empaquetados en 384 filas × 4096 tokens (1.154.410 tokens). La cuantización final se ejecuta sobre esa traza con los ajustes de turboderp (`-b 6 -hq 2 -hb 6 -mb 6 -vb 6 -eb 6 -ngf <tabla NG8> -cd trace.safetensors -cr 384 -cc 4096 -cb mul1 --out_scales auto`).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking y niveles de esfuerzo de razonamiento (`reasoning_effort: high` documentado en la receta).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión incluida en la cuantización.
- Decodificación especulativa mediante la cabeza MTP almacenada en los shards, que acelera la generación.
- Razonamiento eficiente: el modelo base está optimizado para reducir el coste de pensamiento manteniendo calidad.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento asistido en producción con ExLlamaV3: el modelo puede gestionar turnos de chat con thinking activado y `reasoning_effort: high`, adecuado para tareas de análisis que requieren cadenas de razonamiento largas pero con solo 3B parámetros activos por token.
- Procesamiento de documentos con imagen y texto: al incluir torre de visión, puede emplearse en pipelines de extracción de información de capturas, formularios o gráficos combinados con preguntas en lenguaje natural.
- Despliegue en servidores con dos GPUs: la cuantización a 6.08 bpw (46 GiB) está verificada en ExLlamaV3 sobre dos GPUs, lo que permite servir el modelo en infraestructura de gama alta sin recurrir a BF16.
- Aceleración de inferencia con MTP: la cabeza de predicción multi-token permite decodificación especulativa, útil en entornos interactivos donde la latencia por token es crítica.
- Evaluación comparativa de cuantizaciones: al replicar exactamente la receta de turboderp sobre los pesos de Swift, sirve para estudiar el efecto de la calibración auto-muestreada frente a la calibración por corpus (perplejidad Wikitext-2 de 7,2653 frente a 7,2464 del intermedio).
- Investigación sobre razonamiento eficiente: el modelo base es un derivado de Qwen4-35B-A3B orientado a reducir el coste de pensamiento, por lo que esta cuantización es adecuada para experimentos de eficiencia en razonamiento con recursos limitados.
- Fine-tuning o evaluación de derivados: al mantener la cabeza MTP y la torre de visión intactas en la cuantización, puede usarse como referencia para comparar derivados cuantizados del mismo modelo base.

## Benchmarks y rendimiento

Los únicos datos numéricos publicados en la información disponible son de perplejidad en Wikitext-2 (ExLlamaV3 `eval/ppl.py`, 20 filas × 2048 tokens):

| Cuantizacion | Perplejidad Wikitext-2 |
|---|---|
| 6.00 bpw intermedia (calibrada con corpus) | 7,2464 |
| 6.08 bpw / H6, NG8 (final, calibrada con auto-muestreo) | 7,2653 |

La cuantización final puntúa un 0,26 % peor en Wikitext-2 que la intermedia porque está calibrada sobre las salidas de chat y razonamiento del propio modelo, no sobre un corpus de texto. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la model card remite a la del modelo base para benchmarks y niveles de esfuerzo de razonamiento.

## Requisitos de hardware

- VRAM estimada: aproximadamente 46 GiB para los pesos en EXL3 6.08 bpw, más overhead de contexto KV y activaciones; en la práctica requiere dos GPUs de gama alta.
- GPUs recomendadas: la cuantización está verificada cargando en ExLlamaV3 sobre dos GPUs; se necesitan tarjetas con suficiente VRAM agregada (por ejemplo, 2 × A100 40 GB, 2 × H100, o combinaciones equivalentes).
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs de consumo de 32 GB; el tamaño de 46 GiB lo impide en una sola tarjeta consumer.
- Opciones de despliegue: ExLlamaV3 v1.7.2 o superior (versión usada para cuantizar). No hay variantes GGUF ni safetensors sin cuantizar publicadas en este repo, por lo que llama.cpp, Ollama y TGI no son opciones directas para estos pesos.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP permite decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tkyin/Swift-Qwen4-35B-A3B-exl3 | 35B totales / 3B activos | no disponible | EXL3 6.08 bpw | Apache-2.0 | Hugging Face, 0 descargas |
| ukisai/Swift-Qwen4-35B-A3B (base BF16) | 35B totales / 3B activos | no disponible | BF16 safetensors | Apache-2.0 | Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 | 35B totales / 3B activos | no disponible | EXL3 6.08 bpw | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Hugging Face |

La diferencia principal frente a turboderp/Qwen4-35B-A3B-exl3 es la calibración: esta versión auto-muestrea la traza sobre las salidas de Swift en lugar de sobre Qwen4 estándar, con 205 turnos que terminan en token de parada frente a 144 en la traza de turboderp. Los bits de los 30.981 tensores cuantizados coinciden exactamente con los de turboderp, y la tabla de n-gramas es byte-idéntica.

## Limitaciones y advertencias

- Solo se distribuye una variante EXL3 a 6.08 bpw; no hay GGUF, AWQ, GPTQ ni pesos BF16 en este repositorio, lo que limita las opciones de despliegue a ExLlamaV3.
- Requiere ExLlamaV3 v1.7.2 o superior; versiones anteriores no cargarán los pesos correctamente.
- El tamaño de 46 GiB impide su uso en GPUs de consumo de una sola tarjeta; requiere configuración multi-GPU.
- La calibración auto-muestreada sobre salidas de chat y razonamiento empeora ligeramente la perplejidad en texto genérico (Wikitext-2) frente a la calibración por corpus; puede no ser óptima para tareas puramente de modelado de lenguaje.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluación multilingüe en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base y de Qwen4; conviene revisar el archivo LICENSE incluido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del comportamiento en producción.
- Los benchmarks de razonamiento y visión no están incluidos; la model card remite a la del modelo base para esos datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tkyin/Swift-Qwen4-35B-A3B-exl3
- Modelo base (BF16): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de cuantización de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Sitio de UkisAI: https://ukisai.com
- Rama de la cuantización 6.08 bpw: https://huggingface.co/tkyin/Swift-Qwen4-35B-A3B-exl3/tree/6.08bpw_h6_ng8
