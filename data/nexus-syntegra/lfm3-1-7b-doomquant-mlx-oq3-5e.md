# nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3.5e

## Resumen

LFM3-1.7B-DoomQuant-MLX-oQ3.5e es una cuantización en formato MLX del modelo base LiquidAI/LFM3-1.7B, realizada por el usuario nexus-syntegra mediante un método propio denominado DoomQuant. El modelo original es un transformer de 1.728.801.536 parámetros con una ventana de contexto de 262.144 tokens, orientado a generación de texto conversacional y soporte de 16 idiomas. Esta versión concreta reduce el tamaño de descarga de 3,46 GB a 0,92 GB (un 73 % menos) manteniendo el 90,4 % de coincidencia en la siguiente palabra respecto al original.

El interés de esta ficha radica en que ejemplifica una tendencia actual: cuantizaciones optimizadas con criterios de calidad (no solo de tamaño) para ejecución local en Apple Silicon. Según la model card, el archivo pesa un 5 % menos que la cuantización oficial de 4 bits y presenta un 37 % menos de deriva respecto al original, medido sobre 279.459 tokens de evaluación no vistos durante el proceso de cuantización. El modelo se carga directamente con mlx-lm 0.32.3.dev0 o superior y expone una API compatible con OpenAI mediante `mlx_lm.server`.

Al tratarse de una cuantización derivada, sus capacidades funcionales coinciden con las del LFM3-1.7B original, mientras que sus métricas de fidelidad son las reportadas por el cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.536 (según la model card del cuantizador; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Cuantización MLX de 4,25 bits promedio por parámetro (etiqueta `oQ3.5e`, generada con DoomQuant) |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiqueta `license: other` en el repo) |
| Formato de pesos | MLX safetensors (repo de 0,92 GB de descarga; tamaño del repo en HF: 0,9 GB) |
| Libreria | mlx |
| Pipeline | text-generation |
| Requiere `custom_code` | Si (etiqueta del repo) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna, los datos de entrenamiento ni las técnicas de alineación (RLHF, DPO, etc.) del modelo base LiquidAI/LFM3-1.7B en la información proporcionada. La model card de esta cuantización solo documenta el proceso de cuantización, no el entrenamiento del modelo original.

El proceso de cuantización empleado, DoomQuant, se describe como un método que prioriza la fidelidad al modelo original sobre el tamaño final: cada versión se calcula específicamente para el modelo y el runtime de destino, y se evalúa sobre texto no visto comparándola con archivos MLX publicados. La versión `oQ3.5e` emplea una media de 4,25 bits por parámetro (frente a 16 bits del original) y se ha validado sobre 279.459 tokens de evaluación, obteniendo una coincidencia del 90,4 % en la siguiente palabra y una puntuación de deriva de 61,7 (siendo 0 una copia perfecta).

## Capacidades

- Generación de texto y conversación multi-turno en 16 idiomas, incluidos español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidades de razonamiento y resolución de problemas heredadas del modelo base LFM3-1.7B (no detalladas en la model card de la cuantización).
- Ejecución local en Apple Silicon mediante mlx-lm y LM Studio.
- Servidor con API compatible con OpenAI (`mlx_lm.server`) para integración en aplicaciones.
- Compatibilidad directa con mlx-lm 0.32.3.dev0 o superior, sin instalaciones adicionales.
- Soporte de tool calling, modo thinking, visión, audio o agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx_lm.chat` o LM Studio en un Mac con chip Apple M1 o superior, ofreciendo un asistente privado sin conexión externa con un consumo de memoria reducido (0,92 GB de descarga).
- Procesamiento de documentos largos en local: la ventana de 262.144 tokens permite resumir, extraer información o responder preguntas sobre documentos extensos sin dividirlos en fragmentos, útil para análisis de contratos, informes o expedientes en entornos con requisitos de privacidad.
- Servidor interno compatible con OpenAI: mediante `mlx_lm.server` se expone una API OpenAI-style en localhost:8080, lo que permite sustituir llamadas a APIs en la nube en prototipos y herramientas internas sin cambiar el código cliente.
- Aplicaciones multilingües en mercados europeos y asiáticos: los 16 idiomas soportados cubren los principales casos de localización de chatbots, atención al cliente y generación de contenido en español, inglés, francés, alemán, italiano, portugués, chino, japonés, coreano, árabe, hindi, ruso, vietnamita, tailandés, indonesio y polaco.
- Evaluación y benchmarking de cuantizaciones: investigadores que comparan métodos de cuantización pueden usar esta familia (oQ3e, oQ3.5e, oQ4e, oQ5e, oQ6e) como referencia de compromiso calidad-tamaño medida en deriva y palabras cambiadas por cada 100.
- Integración en pipelines de desarrollo en Mac: desarrolladores que trabajan en Apple Silicon pueden incorporar el modelo en tests automatizados, generación de textos de prueba o resumen de logs sin depender de GPUs NVIDIA ni de servicios externos.
- Base para ajuste fino ligero en local: al ser un modelo de 1,7B en formato MLX, puede servir de punto de partida para experimentos de LoRA o ajuste en Macs con memoria unificada moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card del cuantizador reporta métricas propias de fidelidad frente al modelo original:

| Metrica | oQ3.5e | Original |
|---|---:|---:|
| Tamano de descarga | 0,92 GB | 3,46 GB |
| Misma siguiente palabra (de 100) | 90,4 | 100 |
| Deriva (menor es mejor) | 61,7 | 0 |
| Bits por parametro (media) | 4,25 | 16 |
| Contexto (tokens) | 262.144 | 262.144 |

Según la model card, entre 13 archivos MLX publicados probados, esta cuantización está más cerca del original que 9, empata con 1 y queda por detrás de 3. También se indica que la deriva es un 37 % menor que la cuantización oficial de 4 bits, con un 5 % menos de tamaño.

## Requisitos de hardware

- VRAM/memoria estimada: la model card indica que se ejecuta en un Mac con chip Apple (M1 o posterior). No se especifica la memoria unificada mínima; con 0,92 GB de pesos, la memoria necesaria estará dominada por la caché KV asociada a la ventana de 262.144 tokens, que no se cuantifica en la información disponible.
- GPU recomendadas: chips Apple M1 o superiores; no está soportado en GPUs NVIDIA o AMD en este formato (existen formatos GGUF y vLLM INT4 para esas plataformas).
- GPU de consumo: sí cabe en Apple Silicon de gama de entrada por el tamaño de los pesos.
- Opciones de despliegue: mlx-lm (`mlx_lm.chat` y `mlx_lm.server` con API compatible con OpenAI) y LM Studio.
- Formatos alternativos del mismo cuantizador: GGUF para llama.cpp, Ollama y LM Studio; vLLM INT4 (W4A16 y variante grande) para GPUs NVIDIA RTX 30 series y posteriores.
- Latencia y throughput: no disponible.
- Versión de runtime: probado con mlx-lm 0.32.3.dev0+bd0c171; versiones anteriores pueden no reconocer el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano descarga | Licencia | Plataforma |
|---|---|---|---|---|---|
| LFM3-1.7B-DoomQuant-MLX-oQ3.5e | 1.728.801.536 | 262.144 | 0,92 GB | lfm1.0 | Apple Silicon (MLX) |
| LFM3-1.7B original (LiquidAI) | 1.728.801.536 | 262.144 | 3,46 GB | lfm1.0 | multiplataforma |
| LFM3-1.7B-DoomQuant-MLX-oQ4e | mismo modelo base | 262.144 | 1,08 GB | lfm1.0 | Apple Silicon (MLX) |
| LFM3-1.7B-DoomQuant-MLX-oQ6e | mismo modelo base | 262.144 | 1,40 GB | lfm1.0 | Apple Silicon (MLX) |
| LFM3-1.7B-DoomQuant-MLX-oQ3e | mismo modelo base | 262.144 | 0,76 GB | lfm1.0 | Apple Silicon (MLX) |

La model card menciona haber comparado esta cuantización con 13 archivos MLX publicados del mismo modelo base, de los cuales solo 3 superan a `oQ3.5e` en fidelidad al original y 1 empata. No hay benchmarks de terceros ni datos comparativos con modelos de otros fabricantes (por ejemplo, Llama o Qwen en el rango 1-2B) en la información disponible.

## Limitaciones y advertencias

- Al ser una cuantización de 4,25 bits promedio, introduce una deriva medible frente al original: el 9,6 % de las siguientes palabras difieren y la puntuación de deriva es 61,7. Para aplicaciones sensibles a la exactitud conviene valorar `oQ4e`, `oQ5e` o `oQ6e`.
- La licencia lfm1.0 (etiqueta `license: other`) condiciona el uso comercial; deben revisarse los términos del archivo LICENSE antes de desplegar en producción.
- El modelo solo se ejecuta en plataformas Apple Silicon mediante mlx-lm o LM Studio; no es utilizable directamente en GPUs NVIDIA/AMD ni en CPU sin formato alternativo.
- El repo requiere `custom_code`, por lo que el entorno de carga debe confiar en el código personalizado incluido o revisarlo.
- Se recomienda mlx-lm 0.32.3.dev0 o superior; versiones anteriores pueden cargar el modelo de forma incorrecta.
- El recuento de parámetros indicado en la model card procede del cuantizador y no ha sido verificado; tampoco se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- No hay información sobre sesgos del modelo base, riesgo de alucinación ni calidad por idioma en la información proporcionada; al tratarse de un modelo de 1,7B se espera una capacidad menor que la de modelos de mayor tamaño en tareas complejas de razonamiento y matemáticas.
- No se documentan capacidades de tool calling, agentes, visión ni audio; su disponibilidad no puede asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3.5e
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variantes DoomQuant MLX: [oQ3e](https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3e), [oQ4e](https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ4e), [oQ5e](https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ5e), [oQ6e](https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ6e)
- Variante GGUF: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF
- Variante vLLM INT4: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16
