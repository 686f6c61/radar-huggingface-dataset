# TheHappyDrone/SWOCB-4bit

## Resumen

SWOCB-4bit es la exportación en cuantización Q4_K_M (GGUF) del modelo SWOCB, un chatbot comunitario afinado a partir de Qwen/Qwen3.5-0.8B. Lo publica el usuario TheHappyDrone en Hugging Face bajo licencia Apache 2.0. El modelo base cuenta con 772.845.888 parámetros reales según los pesos en safetensors, lo que lo sitúa en la gama ultraligera de la familia Qwen 3.5.

El ajuste fino se realizó sobre 3.608 registros no vacíos de una exportación de actividad de SwaggerBoop, tras un primer fine-tune de respuestas. Durante el entrenamiento se eliminaron los escapes de la exportación y se sustituyeron enlaces y direcciones de correo por marcadores de posición, una decisión de privacidad relevante para entender el comportamiento del modelo en producción.

Su interés práctico reside en el tamaño: al ser un modelo de menos de 1.000 millones de parámetros cuantizado a 4 bits, cabe en hardware muy modesto y permite desplegar un chatbot especializado con latencia baja. No obstante, se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la ficha, y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B); detalles no disponibles |
| Parametros totales | 772.845.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero SWOCB.Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-0.8B, un transformer decoder-only de menos de 1.000 millones de parámetros. La model card no detalla la composición del dataset original ni el número de tokens de preentrenamiento del modelo base, por lo que esos datos deben consultarse en la ficha de Qwen.

El ajuste fino se realizó en dos fases: primero un fine-tune de respuestas inicial y después una continuación sobre los 3.608 registros no vacíos de la exportación de actividad de SwaggerBoop. El preprocesado eliminó los escapes propios de la exportación y reemplazó enlaces y correos electrónicos por marcadores de posición. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales, ni la composición exacta del dataset de ajuste.

## Capacidades

- Generación de texto conversacional orientada a un chatbot comunitario especializado en el dominio de SwaggerBoop.
- Plantilla de chat que acepta el parámetro `enable_thinking` para clientes que soportan razonamiento estructurado mediante etiquetas think.
- Compatible con endpoints (tag `endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Chatbot de comunidad: el modelo se usó para continuar el comportamiento conversacional de SwaggerBoop sobre su histórico de actividad, por lo que encaja en asistentes de soporte de una comunidad concreta con vocabulario y estilo propios.
- Despliegue en hardware de gama baja: al ocupar aproximadamente 1,1 GB en Q4_K_M, puede ejecutarse en portátiles y mini-PC sin GPU dedicada mediante llama.cpp, lo que permite prototipar asistentes sin infraestructura cloud.
- Integración en aplicaciones de escritorio o móviles: el formato GGUF y la compatibilidad con wllama permiten incrustar el modelo en clientes ligeros con inferencia local.
- Pruebas de razonamiento estructurado: la plantilla de chat con `enable_thinking` permite experimentar con modos de razonamiento en un modelo pequeño para comparar coste y calidad frente a modelos mayores.
- Filtrado y moderación de conversaciones: un modelo de 0,8B afinado sobre un corpus de actividad concreta puede servir como clasificador o generador de respuestas de bajo coste en pipelines internos.
- Base para nuevos fine-tunes: al ser Apache 2.0 y de tamaño reducido, es un punto de partida económico para ajustar un asistente de dominio específico con pocos recursos de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para los pesos Q4_K_M; con overhead de contexto y KV cache, entre 1,5 y 2,5 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp y wllama son los soportes indicados por el autor; vLLM, TGI u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SWOCB-4bit | 772.845.888 | No disponible | Apache 2.0 | GGUF Q4_K_M | Chatbot comunitario especializado |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Apache 2.0 (según base) | Safetensors | Modelo generalista sin ajuste |
| Alternativas de <1B | No disponible | No disponible | No disponible | No disponible | Sin datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo de nicho entrenado sobre un corpus muy específico (actividad de SwaggerBoop); su comportamiento fuera de ese dominio puede degradarse de forma notable.
- Riesgo alto de alucinación y de respuestas incoherentes por el reducido tamaño (0,8B) y el ajuste sobre un dataset pequeño de 3.608 registros.
- Los enlaces y correos electrónicos del corpus se sustituyeron por marcadores de posición, por lo que el modelo puede generar texto con placeholders en lugar de URLs o direcciones reales.
- Idiomas soportados no documentados; no hay garantía de calidad en castellano ni en otros idiomas distintos del corpus de entrenamiento.
- Longitud de contexto no disponible; conviene validarla empíricamente antes de usarla en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre el origen de los datos de entrenamiento.
- Cero descargas y cero likes en el momento de la ficha: no hay validación comunitaria ni evidencia de calidad en uso real.
- No se han publicado evaluaciones de sesgos ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheHappyDrone/SWOCB-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- wllama: https://github.com/ngxson/wllama
