# XHToken/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B es un modelo de lenguaje compacto de 4.447.623.680 parametros desarrollado por XHToken (equipo SparkLLM), disenado especificamente para despliegue en dispositivo (on-device) y tareas de agente en el mundo real. Se trata de la evolucion del Spark-X2.5-4B y mantiene exactamente la misma arquitectura que su predecesor, logrando sus mejoras de capacidad exclusivamente mediante un post-entrenamiento refinado. La version aqui documentada es la cuantizacion GGUF publicada por el propio autor bajo el identificador XHToken/Spark-X2.6-4B-GGUF.

El modelo aborda el problema de ejecutar agentes y asistentes de codigo en hardware limitado sin renunciar a capacidades de razonamiento, uso de herramientas y contexto largo. Segun el autor, alcanza rendimiento state-of-the-art entre modelos open source de tamano similar y llega a igualar o superar a modelos de aproximadamente 9B parametros en varios benchmarks. Incorpora un presupuesto de razonamiento configurable en tres niveles (none, low, high), lo que permite ajustar la calidad del razonamiento frente a la latencia y el coste de inferencia.

La relevancia actual del modelo radica en su combinacion de tamano reducido (4,4B), licencia Apache 2.0, soporte de contexto largo (hasta 131.072 tokens de generacion en los ejemplos del autor) y pesos disponibles en formato GGUF, lo que facilita su integracion en pipelines de transformers, SGLang y despliegues locales con llama.cpp u Ollama. El modelo soporta ingles y chino como idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (misma arquitectura que Spark-X2.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.447.623.680 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 131.072 tokens de generacion en los ejemplos del autor; ventana de contexto nominal no disponible |
| Tipos de cuantizacion | GGUF (el repo es una cuantizacion del modelo base; niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base XHToken/Spark-X2.6-4B |

## Arquitectura y entrenamiento

Spark-X2.6-4B es un transformer decoder-only que conserva identica arquitectura respecto a Spark-X2.5-4B; el autor indica explicitamente que las ganancias de capacidad provienen de un post-entrenamiento mejorado y no de cambios estructurales. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica mas destacada es el presupuesto de razonamiento controlable con tres niveles (none, low, high), que permite a la aplicacion equilibrar calidad de razonamiento, latencia y coste. El autor documenta el impacto de pasar de high a low: en Spark-X2.6-4B la puntuacion media cae 1,7 puntos mientras la longitud media de salida se reduce un 22,0 %; en el modelo hermano Spark-X2.6-1.7B la caida es de 4,0 puntos con una reduccion del 37,3 %. El modelo se distribuye con soporte para transformers 4.57.1 y SGLang (imagenes para GPU NVIDIA y NPU Ascend).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo thinking configurable en tres niveles (none, low, high).
- Codigo y ingenieria de software: el autor reporta mejoras sustanciales en tareas de coding.
- Flujos agente: uso complejo de herramientas, planificacion multi-paso y razonamiento multi-step.
- Capacidades de contexto largo, con ejemplos de generacion de hasta 131.072 tokens.
- Matematicas y conocimiento general (evaluados en los benchmarks del autor).
- Extraccion y clasificacion de campos (IDs, etiquetas, JSON) con thinking desactivado recomendado.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Vision y audio: no disponibles.

## Casos de uso

- Agentes on-device para tareas reales: el modelo puede ejecutar planificacion multi-paso y uso de herramientas en hardware de consumo, gracias a sus 4,4B parametros y a los pesos GGUF que reducen los requisitos de memoria.
- Asistente de codigo en local: con mejoras sustanciales en coding y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD para autocompletado, generacion de tests y revision de parches sin enviar codigo a la nube.
- Extraccion estructurada de datos: para copiar IDs, clasificar etiquetas o extraer campos JSON, el autor recomienda desactivar el thinking, lo que reduce latencia y evita consumir el limite de generacion en razonamiento.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo (hasta 131.072 tokens en generacion) para mantener historial extenso de interacciones en ingles o chino.
- Procesamiento de documentos largos: resumen, preguntas y respuestas sobre documentos extensos aprovechando la ventana de contexto amplia y el modo de razonamiento low para equilibrar coste.
- Despliegue en entornos con NPU Ascend: el soporte de SGLang para Ascend permite servir el modelo en infraestructura no NVIDIA, util en despliegues regionales o con restricciones de hardware.
- Clasificacion y verificacion rapida: con thinking en low y espacio para la respuesta final, adecuado para pasos de verificacion dentro de pipelines mayores.

## Benchmarks y rendimiento

El autor publica graficos de benchmarks (agent, code, math, general y knowledge) en la model card, pero los valores numericos no estan incluidos en la informacion textual proporcionada. Cualitativamente, el autor afirma que Spark-X2.6-4B logra el mejor rendimiento de su clase entre modelos de tamano comparable e iguala o supera a modelos de aproximadamente 9B en varios benchmarks, y que su eficiencia de inferencia es igual o mejor que la de Qwen3.5-4B y Gemma-E4B. No se han incluido cifras concretas de MMLU, HumanEval, GSM8K u otros en la informacion disponible, por lo que no se presentan numeros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 4,4B parametros, una cuantizacion GGUF de 4 bits requeriria del orden de 2,5-3 GB de memoria, y una de 8 bits alrededor de 4,5-5 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; el ejemplo de SGLang usa imagenes para GPU NVIDIA y NPU Ascend.
- GPU de consumo: por tamano, es plausible en RTX 4090 y GPUs con 8 GB o mas, aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: transformers 4.57.1, SGLang (imagenes nightly para NVIDIA CUDA 13 y Ascend CANN 9.0.0), y al distribuirse en GGUF, llama.cpp y Ollama son opciones naturales (no confirmadas explicitamente en la model card).
- Latencia y throughput: no disponibles; el autor afirma eficiencia de inferencia igual o mejor que Qwen3.5-4B y Gemma-E4B, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B | 4,4B | Hasta 131.072 tokens de generacion (ejemplo) | Apache 2.0 | Hugging Face (GGUF y safetensors) | Thinking configurable; el autor lo compara favorablemente con modelos de ~9B |
| Qwen3.5-4B | No disponible en la informacion | No disponible | No disponible | No disponible | Referencia de eficiencia citada por el autor |
| Gemma-E4B | No disponible en la informacion | No disponible | No disponible | No disponible | Referencia de eficiencia citada por el autor |
| Spark-X2.6-1.7B | 1,7B | No disponible | No disponible | No disponible | Version menor de la misma familia; caida de 4,0 puntos al pasar de high a low |

Los datos de Qwen3.5-4B y Gemma-E4B no se detallan en la informacion proporcionada; solo se citan como referencias de eficiencia de inferencia.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan evaluaciones de factualidad.
- El razonamiento consume tokens de salida: el autor advierte que una peticion puede alcanzar el limite de generacion con respuesta vacia incluso en modo low.
- Para tareas cortas de extraccion o clasificacion se recomienda desactivar el thinking; usarlo por defecto degrada latencia y puede truncar respuestas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de los datasets de post-entrenamiento (no detallados).
- La model card no incluye cifras numericas de benchmarks en el texto, solo graficos; la evaluacion cuantitativa requiere consultar los SVG del repositorio.
- Requiere transformers 4.57.1 o superior y trust_remote_code para cargar el modelo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- FAQ del autor: ./FAQ.md (referenciado en la model card)
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
