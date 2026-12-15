# XHToken/Spark-X2.6-1.7B-GGUF

## Resumen
Spark-X2.6-1.7B es un modelo de lenguaje compacto de 1.976 millones de parametros desarrollado por XHToken, disenado para inferencia en dispositivo (on-device). Se trata de la segunda entrega de la serie Spark-X2.6, tras el modelo de 4B, y supone una evolucion del anterior Spark-X2.5-1.7B del que hereda exactamente la misma arquitectura, mejorando sus capacidades mediante un post-entrenamiento mas refinado en codigo, uso de agentes, contexto largo, multilingue y razonamiento.

El modelo esta orientado a desarrolladores que necesitan un LLM ligero y eficiente para despliegue local, con un presupuesto de razonamiento configurable (none, low, high) que permite equilibrar calidad, latencia y coste de inferencia. La version publicada en este repositorio es una cuantizacion GGUF del modelo base, lista para ejecutarse con llama.cpp y runtimes compatibles. Su licencia Apache 2.0 y el soporte de ingles y chino lo hacen adecuado para prototipado y produccion en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (misma arquitectura que Spark-X2.5-1.7B) |
| Parametros totales | 1.976.092.672 (~1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas; el repositorio incluye 12.3 GB de pesos) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); pesos base en safetensors en el modelo original |

## Arquitectura y entrenamiento
Spark-X2.6-1.7B mantiene la misma arquitectura transformer que su predecesor Spark-X2.5-1.7B, sin cambios estructurales. Las mejoras de capacidad provienen exclusivamente del post-entrenamiento, que segun el autor refuerza el rendimiento en programacion, uso de herramientas, planificacion multi-paso, razonamiento sobre contextos extensos y tareas multilingues.

Una innovacion destacable es el presupuesto de razonamiento configurable con tres niveles (none, low, high). Segun los datos del autor, pasar de high a low reduce la puntuacion media en 4.0 puntos pero recorta la longitud media de salida un 37.3% en el modelo de 1.7B (frente a 1.7 puntos y 22.0% en el 4B). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento con presupuesto configurable (none, low, high) para ajustar latencia y calidad.
- Programacion y tareas de ingenieria de software.
- Uso de herramientas (tool use) y function calling en escenarios agenticos.
- Planificacion multi-paso y razonamiento sobre contextos largos.
- Capacidades matematicas y de conocimiento general.
- Inferencia eficiente en dispositivo con decodificacion de alto rendimiento.
- Compatible con endpoints y runtimes tipo llama.cpp (implementacion optimizada publicada por el autor).

## Casos de uso
- Asistentes locales en dispositivo: el modelo cabe en GPU de consumo y ofrece alta velocidad de decodificacion en contextos cortos, ideal para asistentes embebidos en portatiles o equipos sin GPU dedicada de gran capacidad.
- Generacion de codigo asistida: con soporte de tool calling y mejoras en programacion, puede integrarse en editores o pipelines de CI/CD para autocompletado, revision de fragmentos y generacion de pruebas.
- Agentes multi-paso: su capacidad de planificacion y uso de herramientas permite construir agentes que encadenan llamadas a APIs o comandos locales con un presupuesto de razonamiento ajustable segun la tarea.
- Atencion al cliente bilingue (ingles/chino): conversaciones multi-turno en ambos idiomas con latencia baja, adecuado para despliegue en entornos con restricciones de coste.
- Extraccion y verificacion de informacion: con el nivel de razonamiento desactivado para extraccion corta o activado en low para verificacion puntual, puede procesar documentos y devolver datos estructurados.
- Analisis de trazas y errores en desarrollo: el autor menciona un caso de uso de localizacion de errores (Error Locator) con trazas adjuntas, aunque advierte que el modelo de 1.7B puede asignar confianza alta sin evidencia suficiente en algunos casos.
- Procesamiento en el borde (edge): despliegue en dispositivos con recursos limitados gracias al formato GGUF y a las cuantizaciones disponibles.

## Benchmarks y rendimiento
El autor publica graficas de benchmarks (agent, code, math, general, knowledge) comparando con Qwen3.5-2B, MiniCPM-2B y LFM2.5-2.6B, afirmando resultados state-of-the-art en la mayoria de tareas para su tamano. Sin embargo, en la informacion proporcionada no se incluyen valores numericos concretos de esos benchmarks, por lo que no es posible reproducir una tabla con cifras.

Datos cuantitativos disponibles del propio autor:
- Reduccion de longitud media de salida al pasar de high a low: 37.3% (1.7B) frente a 22.0% (4B).
- Caida de puntuacion media asociada: 4.0 puntos (1.7B) frente a 1.7 puntos (4B).
- Rendimiento de decodificacion superior a Qwen3.5-2B, MiniCPM-2B y LFM2.5-2.6B en contextos cortos segun sus evaluaciones, con ventaja ampliada usando su implementacion optimizada de llama.cpp en RTX 4090.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; para un modelo de ~1.7B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 1-2 GB y las de 8 bits alrededor de 2-3 GB, pero el autor no publica cifras por cuantizacion.
- GPU recomendadas: el autor evalua en RTX 4090; por tamano, cabe en GPU de consumo como RTX 3060, 4060 o superiores, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, dado su tamano de ~1.7B y formato GGUF.
- Opciones de despliegue: llama.cpp (con implementacion optimizada del autor), runtimes compatibles con GGUF, y Transformers (se indica transformers==4.57.1 para el modelo base).
- Latencia y throughput: el autor reporta liderazgo en velocidad de decodificacion en contextos cortos frente a modelos comparables; no se publican cifras absolutas de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.6-1.7B | ~1.7B | no disponible | Apache 2.0 | Presupuesto de razonamiento configurable; en/zh |
| Qwen3.5-2B | ~2B | no disponible | no disponible | Comparado por el autor en benchmarks e inferencia |
| MiniCPM-2B | ~2B | no disponible | no disponible | Comparado por el autor en inferencia |
| LFM2.5-2.6B | ~2.6B | no disponible | no disponible | Comparado por el autor en inferencia |

El autor situa a Spark-X2.6-1.7B por delante de estos modelos en la mayoria de benchmarks de su evaluacion y en velocidad de decodificacion en contextos cortos, aunque no se aportan cifras detalladas en la informacion disponible.

## Limitaciones y advertencias
- Riesgo de alucinacion y falsa confianza: el autor documenta que, en dos casos del baseline Error Locator, el modelo de 1.7B reconocio la falta de traceback pero asigno confianza global alta y solicito sondas de terminal; conviene validar sus salidas en tareas de diagnostico.
- Respuestas vacias o cortes por longitud: el autor advierte que un limite de generacion mal ajustado puede producir respuestas finales vacias o paradas por longitud, requiriendo reintentos o manejo de errores a nivel de aplicacion.
- Presupuesto de razonamiento: el nivel low reduce calidad (4.0 puntos de media en 1.7B) a cambio de un 37.3% menos de tokens; no debe asumirse equivalencia con high.
- Idiomas: solo se declaran ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada; debe verificarse antes de disenar aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero deben verificarse las condiciones de los modelos base y de las cuantizaciones derivadas.
- Verificacion de plantilla y herramientas: el autor recomienda comprobar la plantilla aplicada y el comportamiento de las herramientas con la cuantizacion y el runtime concretos que se vayan a desplegar.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/XHToken/Spark-X2.6-1.7B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Guia de presupuesto de razonamiento: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/THINKING-BUDGET.md
- Problemas conocidos de subagentes: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/SUBAGENT-KNOWN-ISSUES.md
- Implementacion optimizada de llama.cpp: https://github.com/XHToken/llama.cpp
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
