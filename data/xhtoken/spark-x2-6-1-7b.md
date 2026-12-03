# XHToken/Spark-X2.6-1.7B

## Resumen

Spark-X2.6-1.7B es un modelo de lenguaje compacto de propósito general desarrollado por XHToken, segundo miembro de la serie Spark-X2.6 tras el Spark-X2.6-4B. Con 1.707.657.216 parámetros reales según los pesos en safetensors, está diseñado específicamente para inferencia en dispositivo (on-device) y entornos con recursos limitados, manteniendo exactamente la misma arquitectura que su predecesor Spark-X2.5-1.7B pero con mejoras sustanciales derivadas de un post-entrenamiento más refinado.

El modelo se distribuye como un fine-tune del checkpoint base XHToken/Spark-X2.6-1.7B-Base, en formato transformers con pesos safetensors y licencia Apache 2.0. Soporta inglés y chino, e incorpora un mecanismo de presupuesto de razonamiento configurable con tres niveles (none, low, high) que permite ajustar dinámicamente la latencia y el coste de inferencia frente a la calidad de la respuesta.

Su relevancia actual radica en la combinación de capacidades mejoradas en código, uso de herramientas (agentic), contexto largo y multilingüismo, con un rendimiento de decodificación que el autor sitúa como líder entre modelos de tamaño comparable en hardware local (RTX 4090), lo que lo posiciona como candidato para asistentes locales, automatización embebida y despliegues de borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura idéntica a Spark-X2.5-1.7B; detalles internos no disponibles) |
| Parámetros totales | 1.707.657.216 (1,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; el ejemplo de generación usa `max_new_tokens=131072`, lo que sugiere soporte de contextos muy largos |
| Tipos de cuantización | no disponible en la información proporcionada (se menciona implementación optimizada de llama.cpp, que habilita GGUF) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF vía llama.cpp optimizado del autor |

## Arquitectura y entrenamiento

No se dispone de la especificación detallada de la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, etc.) en la información proporcionada. El autor indica explícitamente que Spark-X2.6-1.7B conserva exactamente la misma arquitectura que Spark-X2.5-1.7B, y que las ganancias de capacidad provienen íntegramente de un post-entrenamiento mejorado. Se trata de un modelo derivado de un checkpoint base (XHToken/Spark-X2.6-1.7B-Base) mediante fine-tuning.

El post-entrenamiento reportado incluye mejoras en código, comportamiento agéntico, contexto largo, multilingüismo y razonamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. La innovación técnica más destacable documentada es el presupuesto de razonamiento controlable con tres niveles (none, low, high): según el autor, al pasar de high a low en el modelo de 1.7B la puntuación media cae 4,0 puntos mientras la longitud media de salida se reduce un 37,3%.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de pensamiento (thinking) activable y presupuesto configurable en tres niveles: none, low y high.
- Generación y razonamiento de código, con mejoras sustanciales reportadas frente a la versión anterior.
- Capacidades agénticas: uso complejo de herramientas, planificación multi-paso y razonamiento sobre contextos extendidos.
- Razonamiento matemático (evaluado en la batería de benchmarks del autor).
- Manejo de contexto largo (el ejemplo oficial genera hasta 131.072 tokens nuevos).
- Soporte de plantilla de chat mediante `apply_chat_template` con parámetro `enable_thinking`.
- No se documentan capacidades de visión ni audio en la información disponible.
- Soporte de tool calling / function calling: no se detalla explícitamente en la información disponible, aunque las capacidades agénticas descritas lo sugieren.

## Casos de uso

- Asistentes locales en dispositivo: el modelo está optimizado para inferencia on-device con throughput de decodificación líder entre modelos de tamaño similar, lo que permite ejecutar un asistente conversacional en hardware de consumo sin depender de la nube.
- Automatización de código en entornos con recursos limitados: sus mejoras en software engineering y razonamiento permiten integrarlo en editores o pipelines de revisión local donde no es viable un modelo de mayor tamaño.
- Agentes multi-paso para automatización de tareas: la mejora en uso complejo de herramientas y planificación multi-paso lo hace adecuado para orquestar flujos con varias llamadas encadenadas.
- Procesamiento de documentos largos en chino e inglés: el soporte de contexto extendido permite resumir o extraer información de documentos extensos en ambos idiomas.
- Atención al cliente bilingüe (en/zh): conversaciones multi-turno con contexto largo y latencia controlable mediante el nivel de razonamiento low para respuestas rápidas.
- Razonamiento matemático asistido: tareas de resolución de problemas donde el modo thinking high mejora la precisión a costa de mayor longitud de salida.
- Despliegue en el borde con presupuesto de latencia: aplicaciones que alternan entre niveles none/low/high según la criticidad de la consulta para equilibrar coste y calidad.

## Benchmarks y rendimiento

El autor publica gráficas de benchmarks (agent, code, math, general y knowledge) comparando con modelos on-device de tamaño similar, y afirma resultados state-of-the-art en la mayoría de ellos frente a modelos de tamaño comparable. Sin embargo, los valores numéricos concretos no están disponibles en el texto proporcionado (solo se referencian imágenes SVG en el repositorio), por lo que no se presentan cifras.

Datos de eficiencia sí disponibles:
- En la comparación de esfuerzo de razonamiento, el paso de high a low reduce la puntuación media 4,0 puntos y la longitud media de salida un 37,3% en el modelo de 1.7B.
- El autor reporta throughput de decodificación líder a contextos cortos entre los modelos on-device evaluados (Qwen3.5-2B, MiniCPM-2B, LFM2.5-2.6B), con ventaja ampliada mediante su implementación optimizada de llama.cpp en RTX 4090.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para 1,7B parámetros, en fp16 se requieren aproximadamente 3,4 GB solo para pesos, y en cuantizaciones de 4 bits alrededor de 1 GB, más overhead de contexto (cifras orientativas, no confirmadas por el autor).
- GPU recomendadas: el autor valida rendimiento en RTX 4090; no se especifican A100/H100 en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño (1,7B) es apto para GPUs consumer, aunque no se detallan modelos mínimos concretos.
- Opciones de despliegue: transformers (requiere `transformers==4.57.1` y `trust_remote_code=True`), SGLang (imagen `lmsysorg/sglang:nightly-dev-cu13-20260827-20621aa1` para NVIDIA) y llama.cpp mediante la implementación optimizada del autor (https://github.com/XHToken/llama.cpp).
- Latencia y throughput: el autor reporta throughput de decodificación líder entre modelos on-device comparables a contextos cortos, sin cifras absolutas disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.6-1.7B | 1,7B | no disponible (ejemplo con 131.072 tokens de salida) | Apache 2.0 | Modelo on-device con thinking configurable |
| Qwen3.5-2B | ~2B | no disponible | no disponible | Usado como referencia de eficiencia por el autor |
| MiniCPM-2B | ~2B | no disponible | no disponible | Usado como referencia de eficiencia por el autor |
| LFM2.5-2.6B | ~2,6B | no disponible | no disponible | Usado como referencia de eficiencia por el autor |

El autor afirma que Spark-X2.6-1.7B supera a estos modelos de tamaño comparable en la mayoría de benchmarks y lidera el throughput de decodificación a contextos cortos. Los datos numéricos de la comparativa no están disponibles en el texto proporcionado.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación: inherente a los modelos de 1,7B; el tamaño reducido limita la fiabilidad en conocimiento factual frente a modelos mayores.
- Sesgos: no se documenta ninguna evaluación de sesgos en la información disponible.
- Contexto: aunque el ejemplo usa 131.072 tokens de salida, la longitud de contexto oficial no se especifica; conviene verificarla antes de producción.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Requiere `trust_remote_code=True` con `transformers==4.57.1`, lo que implica ejecutar código personalizado del repositorio; auditar antes de desplegar en entornos sensibles.
- El modo thinking high incrementa notablemente la longitud de salida (hasta un 37,3% más que low en media), con impacto directo en coste y latencia.
- No se documentan capacidades de visión ni audio; no debe asumirse soporte multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B-Base
- FAQ de Spark: https://github.com/XHToken/Spark-X2.6/wiki/FAQ
- Entornos de ejecución local: https://github.com/XHToken/Spark-X2.6/wiki/FAQ#local-runtimes
- Implementación optimizada de llama.cpp: https://github.com/XHToken/llama.cpp
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
