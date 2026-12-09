# reallexi/lexipix-support-q

## Resumen

Lexi 1.544B es un modelo de lenguaje conversacional de aproximadamente 1.540 millones de parámetros publicado por Reallexi LLC bajo el identificador `reallexi/lexipix-support-q`. Según la model card, se ha producido con la plataforma Reallexi AI Model Builder, descrita por el autor como una herramienta de entrenamiento *local-first*, lo que sugiere un proceso de ajuste ejecutado en infraestructura propia del desarrollador y no en un clúster de gran escala. El nombre del repositorio ("support") apunta a un uso previsto de asistencia conversacional o atención al cliente, aunque la model card no lo explicita.

La información pública es muy escasa: no se detallan la arquitectura interna, la composición del dataset, el número de tokens de entrenamiento ni el proceso de alineación (RLHF/DPO). Lo que sí se puede inferir con fiabilidad es la familia técnica: las etiquetas del repositorio incluyen `qwen2`, lo que indica que el modelo parte de la arquitectura Qwen2 de Alibaba, probablemente con pesos ajustados sobre una base de ese linaje. El recuento real de parámetros en safetensors (1.543.714.304) es coherente con un Qwen2 de tamaño intermedio.

Su relevancia práctica es limitada pero concreta: es un modelo pequeño, con pesos en safetensors y GGUF, compatible con endpoints y con pipeline conversacional, lo que permite desplegarlo en hardware de consumo. La contrapartida es la ausencia total de benchmarks, licencia declarada e idiomas soportados, factores que obligan a evaluarlo empíricamente antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2 (según tag `qwen2`) |
| Parámetros totales | 1.543.714.304 (1,54 B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF disponible; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "All rights reserved", copyright Reallexi LLC) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Qwen2, un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE), tal como se deduce del tag `qwen2` del repositorio. El recuento de parámetros (1,54 B) encaja con una variante pequeña de esa familia, aunque el autor no publica la configuración exacta de capas, dimensiones ocultas ni cabezas de atención. Tampoco se especifica si se trata de un ajuste completo (full fine-tuning) o de un adaptador fusionado.

El entrenamiento se realizó, según la model card, en la plataforma Reallexi AI Model Builder, presentada como *local-first*. No hay información sobre el volumen de tokens, la composición del corpus, el uso de datos sintéticos, ni sobre si se aplicaron técnicas de alineación como SFT, RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). Todo lo relativo a receta de entrenamiento debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational` y el nombre del repositorio orientado a soporte.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integración en APIs tipo OpenAI.
- Despliegue en formatos safetensors y GGUF, con lo que se cubren tanto inferencia en GPU con frameworks estándar como en CPU con llama.cpp.
- Tool calling / function calling: no disponible (no se documenta).
- Razonamiento multi-paso o modo agente: no disponible (no se documenta).
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Visión, audio o modo *thinking*: no disponible (no se documenta).

## Casos de uso

- Asistente de soporte de primer nivel: un modelo de 1,54 B puede gestionar respuestas frecuentes y clasificación de tickets en un chatbot, con la ventaja de que cabe en una GPU de consumo y el coste por token es bajo. Requiere validación previa porque no hay benchmarks publicados.
- Clasificación y enrutado de consultas: útil para etiquetar mensajes entrantes (facturación, incidencias técnicas, reclamaciones) antes de escalar a un modelo mayor, reduciendo coste en pipelines de atención al cliente.
- Generación de borradores de respuesta para agentes humanos: el modelo redacta una primera versión que el operador revisa, aprovechando su formato GGUF para ejecutarse en estaciones de trabajo sin GPU dedicada.
- Prototipado rápido de aplicaciones conversacionales: al ser compatible con endpoints, se puede conectar a frameworks tipo LangChain o LlamaIndex para validar flujos antes de invertir en modelos mayores.
- Inferencia en el borde o en local: con cuantización GGUF puede ejecutarse en portátiles y equipos sin GPU, útil para demos offline o entornos con requisitos de privacidad de datos.
- Extracción de información estructurada de conversaciones: resumen de hilos de soporte y generación de campos JSON a partir de texto libre, siempre con validación de esquema y tests de regresión propios, dado que no hay datos de fiabilidad publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en FP16, unos 3,1 GB solo para pesos (1,54 B × 2 bytes), más overhead de KV cache; en cuantización de 8 bits, en torno a 1,6 GB; en 4 bits, alrededor de 0,9-1 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060/4060, RTX 4070, RTX 4090) para FP16; A100/H100 no son necesarias por tamaño, pero permiten mayor throughput en batching.
- GPU de consumo: sí, cabe holgadamente en tarjetas de 8 GB e incluso en configuraciones de 6 GB con cuantización de 4 bits.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM, TGI o transformers para safetensors; el tag `endpoints_compatible` sugiere integración con APIs tipo OpenAI.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lexi 1.544B | 1,54 B | no disponible | no disponible (all rights reserved) | Hugging Face, safetensors + GGUF |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens (versión base Qwen2.5) | Apache 2.0 | Hugging Face, safetensors + GGUF |
| SmolLM2-1.7B-Instruct | 1,7 B | 8 192 tokens | Apache 2.0 | Hugging Face, safetensors + GGUF |
| Llama 3.2-1B-Instruct | 1,24 B | 128 000 tokens | Llama 3.2 Community License | Hugging Face, safetensors + GGUF |

La comparación con Qwen2.5-1.5B-Instruct es la más directa por linaje arquitectónico, pero conviene señalar que los datos de contexto y licencia de esas alternativas provienen de sus respectivas model cards públicas y no de la información proporcionada para Lexi, cuyos valores equivalentes no están disponibles.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni tareas conversacionales, por lo que cualquier afirmación de rendimiento debe obtenerse con una evaluación propia.
- Licencia no disponible: la model card indica "All rights reserved" y copyright de Reallexi LLC, lo que impide asumir permisos de uso comercial, modificación o redistribución sin autorización expresa del titular.
- Idiomas no declarados: no se puede garantizar un comportamiento correcto en castellano ni en otros idiomas; el modelo podría estar entrenado principalmente en inglés.
- Riesgo de alucinación: inherente a modelos de 1,5 B sin documentación de alineación; en tareas de soporte puede inventar políticas, plazos o datos de producto.
- Contexto desconocido: al no publicarse la longitud de ventana, no se debe asumir soporte para conversaciones largas ni para documentos extensos.
- Sesgos: no documentados; un modelo pequeño ajustado con datos no descritos puede reproducir sesgos del corpus de ajuste.
- Trazabilidad limitada: sin paper, blog técnico ni dataset publicado, la reproducibilidad del entrenamiento es nula.
- Para producción: exigir evaluación interna con un conjunto de validación propio, filtros de seguridad y revisión humana en dominios sensibles (salud, legal, financiero).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reallexi/lexipix-support-q
- Plataforma de entrenamiento citada por el autor: https://llm.reallexi.io
- Paper, blog técnico, repositorio de código o demo: no disponibles en la información proporcionada.
