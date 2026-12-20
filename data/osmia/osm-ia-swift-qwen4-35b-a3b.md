# OSMIA/OSM-IA-Swift-Qwen4-35B-A3B

## Resumen

OSM-IA-Swift-Qwen4-35B-A3B es un re-publicado (mirror) en Hugging Face del modelo ukisai/Swift-Qwen4-35B-A3B, un derivado de razonamiento eficiente obtenido por fine-tuning sobre Qwen/Qwen4-35B-A3B. El autor original, UkisAI, lo presenta como una versión que reduce el número de tokens de razonamiento (un 54,2 % menos en mediana y un 48,2 % menos en media sobre Terminal-Bench 2.1) manteniendo o mejorando las puntuaciones del modelo base en código, matemáticas, seguimiento de instrucciones y tareas agénticas. El repositorio lo publica la cuenta OSMIA y conserva la licencia Apache 2.0 del modelo base.

El modelo emplea una arquitectura MoE con atención híbrida (tags `qwen4_moe`, `moe`) y un pipeline `image-text-to-text`, lo que indica que acepta entradas de imagen y texto. El nombre comercial sugiere 35B de parámetros totales con aproximadamente 3B activos por token (sufijo A3B), aunque el recuento de parámetros del repositorio no está verificado y la información disponible no detalla el número exacto de parámetros activos.

Su relevancia actual radica en el enfoque de "razonamiento eficiente": en lugar de acortar la longitud de la cadena de razonamiento de forma directa, el entrenamiento identifica tokens de alta entropía asociados a sobre-razonamiento patológico y los penaliza, combinando destilación on-policy contextual con "adaptive entropy-sparing" y destilación desacoplada por módulos adaptada a la arquitectura MoE de atención híbrida de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida (tags `qwen4_moe`, `moe`, `qwen4`) |
| Parametros totales | No disponible (el nombre indica 35B; recuento sin verificar) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; el autor original publica versiones GGUF, GSQ-RCO GGUF y MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo MoE con atención híbrida. Sobre esa base, UkisAI aplica un pipeline de post-entrenamiento orientado a eficiencia de razonamiento: primero identifica qué tokens de alta entropía se correlacionan con sobre-razonamiento patológico y los penaliza sin recompensar directamente cadenas más cortas; después combina destilación on-policy contextual (arXiv:2608.07935) con "adaptive entropy-sparing" (arXiv:2611.11901). Además, introduce destilación on-policy desacoplada por módulos específica para la arquitectura MoE de atención híbrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reducción agresiva de tokens y mejoras en matemáticas y código, mientras que las capas de atención se anclan con la KL del modelo base para preservar la precisión agéntica de horizonte largo.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. Las evaluaciones comparan el modelo base con el derivado usando los mismos protocolos guardados y promedios sobre cinco semillas (0–4) por modelo en tareas de un solo turno.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), con reducción de tokens de razonamiento respecto al base.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Generación de código y resolución de problemas de programación (evaluado en LiveCodeBench y DeepSWE v1.1).
- Razonamiento matemático (evaluado en AIME 2026).
- Seguimiento de instrucciones.
- Capacidades agénticas y de terminal (evaluado en Terminal-Bench 2.1), con mejoras en precisión de horizonte largo.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas soportados.

## Casos de uso

- Agentes de terminal y automatización de sistemas: el modelo está entrenado y evaluado específicamente en Terminal-Bench 2.1, con un aumento de ~+7,0 pp sobre el base, lo que lo hace adecuado para agentes que ejecutan comandos y resuelven tareas de shell de forma autónoma.
- Asistentes de programación en producción: con +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1 respecto al base, puede integrarse en pipelines de revisión de código y generación de parches donde la reducción de tokens de razonamiento abarata la inferencia.
- Razonamiento matemático de competición: la mejora de +1,3 pp en AIME 2026 lo sitúa como opción para sistemas de resolución de problemas matemáticos con cadenas de razonamiento más cortas y, por tanto, menor coste por consulta.
- Aplicaciones multimodales imagen-texto: el pipeline `image-text-to-text` permite tareas de descripción, extracción de información y preguntas sobre imágenes.
- Despliegue con presupuesto de tokens ajustado: el ahorro del 48,2 % en media de tokens de razonamiento reduce latencia y coste en entornos con límites estrictos de tokens por petición.
- Investigación en post-entrenamiento eficiente: el modelo sirve como referencia reproducible de destilación on-policy con penalización de entropía para estudiar sobre-razonamiento en arquitecturas MoE.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks parcialmente truncada en la información disponible. Los datos legibles comparan Swift Qwen4-35B-A3B con Qwen4-35B-A3B:

| Benchmark | Mejora de Swift sobre el base |
|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |
| Tokens de razonamiento (Terminal-Bench 2.1) | −54,2 % en mediana; −48,2 % en media |

No se han publicado en la información disponible las puntuaciones absolutas de cada modelo ni los resultados completos de la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 113,7 GB en safetensors, lo que orienta a un despliegue en GPU de centro de datos o en varias GPU consumer, pero no se proporciona una estimación oficial por cuantización.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, el despliegue en precisión completa requeriría GPU de clase A100/H100 o múltiples RTX 4090.
- Cabe en GPU consumer: no disponible de forma oficial; el autor original publica versiones GGUF, GSQ-RCO GGUF y MLX, lo que indica soporte para inferencia cuantizada en hardware consumer.
- Opciones de despliegue: `transformers` (librería declarada); el autor original distribuye GGUF (compatible con llama.cpp y Ollama) y MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Swift-Qwen4-35B-A3B | 35B (nombre; sin verificar) | No disponible | Mejora ~+7,0 pp en Terminal-Bench 2.1 sobre el base | Apache 2.0 | Hugging Face (mirror) |
| Qwen/Qwen4-35B-A3B | 35B (nombre; sin verificar) | No disponible | Base de referencia; menor puntuación agéntica y de código | Apache 2.0 (según el derivado) | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B (nombre; sin verificar) | No disponible | Idéntico al mirror | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo de razonamiento y agente, requiere verificación en tareas de terminal y código.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el enlace de licencia de la model card apunta a un repositorio de ukisai y no al repositorio base de Qwen; conviene verificar las condiciones del modelo base antes de producción.
- El repositorio es un re-publicado (mirror) de ukisai/Swift-Qwen4-35B-A3B con 0 descargas y 0 likes; la autoría y el mantenimiento corresponden al autor original.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los benchmarks de la model card están parcialmente truncados en la información disponible; las puntuaciones absolutas no se pueden confirmar.
- La model card contiene enlaces a Discord y a un sitio web externo; no son necesarios para el uso del modelo.

## Enlaces

- Hugging Face (mirror): https://huggingface.co/OSMIA/OSM-IA-Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Paper destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Sitio web del autor: https://ukisai.com
- Producto Swift: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
