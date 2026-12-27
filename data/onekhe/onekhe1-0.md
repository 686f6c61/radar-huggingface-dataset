# onekhe/onekhe1.0

## Resumen

onekhe1.0 es una especialización de Qwen/Qwen3.5-4B orientada a ingeniería de software, depuración sistemática y arquitectura de código limpio, publicada por el usuario onekhe en Hugging Face. El modelo se distribuye como un checkpoint multimodal de tipo image-text-to-text con 4.659.865.088 parámetros en pesos (aproximadamente 4,66 mil millones) y un repositorio de 9,3 GB en formato safetensors y precisión bfloat16, con licencia Apache-2.0.

La particularidad de esta release no reside en un reentrenamiento, sino en la ingeniería de la plantilla de chat y de la configuración de generación: el autor embebe un system prompt de ingeniería en `chat_template.jinja` y `tokenizer_config.json`, activa por defecto el modo de razonamiento paso a paso mediante etiquetas think en el encabezado del turno del asistente y fija unos valores de muestreo orientados a código (temperature 0,6, top_p 0,95, top_k 20). Los pesos del modelo base permanecen sin modificar.

Es relevante ahora porque permite obtener respuestas estructuradas de un modelo de 4B con ventana de contexto nativa de 262.144 tokens sin tener que inyectar manualmente un system prompt en cada petición, algo útil en pipelines de asistencia a programación, análisis de repositorios y agentes con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration: híbrida de Gated DeltaNet (linear_attention) más full_attention, con codificador de visión |
| Parametros totales | 4.659.865.088 (según metadatos del Hub) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la información proporcionada; el checkpoint se publica en bfloat16 |
| Idiomas soportados | Inglés (en) e indonesio (id) declarados; cobertura multilingüe heredada de Qwen3.5 según el autor |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 2 shards, ~9,32 GB) |
| Vocabulario | 248.320 tokens |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Librería | transformers (>= 5.0.0 según el ejemplo de la model card) |
| Tamaño del repo | 9,3 GB |

## Arquitectura y entrenamiento

onekhe1.0 hereda íntegramente la arquitectura de Qwen/Qwen3.5-4B: un modelo autorregresivo multimodal de tipo `Qwen3_5ForConditionalGeneration` que combina capas de atención lineal Gated DeltaNet con capas de atención completa clásica, más un codificador de visión que permite procesar imágenes junto con texto. El vocabulario es de 248.320 tokens y la ventana de contexto nativa alcanza los 262.144 tokens.

No se ha realizado ningún ajuste fino sobre los pesos: según la propia model card, el checkpoint conserva los pesos del base en bfloat16 y la especialización se limita a la configuración. En concreto, se define una plantilla Jinja2 idéntica en `chat_template.jinja` y en `tokenizer_config.json` que inyecta un system prompt de ingeniería cuando el usuario no proporciona ninguno no vacío (un system explícito lo reemplaza por completo), y que abre el turno del asistente con etiquetas think para forzar razonamiento previo a la emisión de código. La configuración de generación (`generation_config.json`) fija `do_sample=true`, `temperature=0.6`, `top_p=0.95`, `top_k=20`, `repetition_penalty=1.0`, `eos_token_id` a 248046 y 248044 y `pad_token_id` a 248044.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni sobre si el modelo base empleó RLHF o DPO; esa información no aparece en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo de pensamiento activado por defecto mediante etiquetas think.
- Especialización en código: prioriza principios SOLID, diseño modular, seguridad de tipos, conciencia de seguridad y mantenibilidad.
- Depuración sistemática: analiza trazas de error, casos límite y modos de fallo antes de proponer correcciones mínimas y dirigidas.
- Comprensión multimodal de código: el codificador de visión permite inspeccionar capturas de interfaz, diagramas de arquitectura, errores de terminal e instantáneas de código.
- Soporte de tool calling y function calling mediante el formato XML nativo `<tools>` / `<tool_call>`, que se compone automáticamente con el system prompt embebido.
- Conversaciones multi-turno con contexto largo (hasta 262.144 tokens) para repositorios con varios archivos, registros y especificaciones técnicas.
- Soporte multilingüe en inglés e indonesio declarados, con respuestas en el idioma del usuario y cobertura adicional heredada del modelo base.
- Flujos agénticos y razonamiento multi-paso gracias al modo de pensamiento y a la composición con herramientas.

## Casos de uso

- **Asistencia a la programación en editor o IDE**: el modelo genera funciones tipadas y estructuradas sin necesidad de enviar un system prompt en cada llamada, gracias a la plantilla embebida y a los parámetros de muestreo ajustados a código.
- **Depuración de fallos en producción**: se le pueden aportar trazas de error, fragmentos de código y registros de terminal, y su razonamiento previo le permite aislar la causa raíz antes de proponer un parche mínimo.
- **Análisis de repositorios multiarchivo**: sus 262.144 tokens de contexto permiten cargar especificaciones, varios módulos y registros en una misma petición para revisar acoplamientos y proponer refactorizaciones con criterios de arquitectura limpia.
- **Interpretación de capturas e interfaz**: al ser image-text-to-text, puede revisar capturas de pantalla de errores, diagramas de arquitectura o instantáneas de código adjuntas a la consulta para señalar el problema y sugerir la corrección.
- **Agentes de desarrollo con herramientas**: su soporte de tool calling en formato XML nativo lo hace adecuado para agentes que consultan repositorios, ejecutan búsquedas o invocan linters encadenando varios pasos.
- **Generación de pruebas y documentación técnica**: a partir de una función o módulo, puede producir casos de prueba, anotaciones de tipo y documentación concisa en el idioma del usuario.
- **Revisión de código en pipelines de integración continua**: integrado como paso de revisión, analiza diferencias y propone cambios siguiendo criterios de modularidad y seguridad de tipos, sin coste adicional de configuración de prompt.
- **Asistencia técnica bilingüe (inglés/indonesio)**: equipos que trabajan en esos idiomas reciben respuestas en la lengua del usuario manteniendo terminología técnica coherente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16 el checkpoint ocupa aproximadamente 9,32 GB en disco, por lo que la inferencia completa necesita del orden de 10-12 GB de VRAM solo para pesos, más la caché KV correspondiente al contexto utilizado; con cuantización a 8 bits bajaría a unos 5 GB y a 4 bits a unos 2,5-3 GB (estimaciones basadas en el tamaño de pesos, no en mediciones publicadas).
- GPU recomendadas: para bfloat16 completo con contexto largo, GPU de centro de datos como A100, H100 o L40S; para contextos moderados puede bastar una RTX 4090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) en bfloat16 con contextos contenidos, y en tarjetas de 12-16 GB si se recurre a cuantización.
- Opciones de despliegue: transformers (>= 5.0.0, con `Qwen3_5ForConditionalGeneration`), y previsiblemente backends estándar de la familia Qwen como vLLM, llama.cpp, Ollama o TGI siempre que soporten la arquitectura Qwen3.5 y el pipeline multimodal; la model card solo documenta el flujo con transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato disponible |
|---|---|---|---|---|---|
| onekhe/onekhe1.0 | 4,66 B | 262.144 tokens | Código y arquitectura limpia, con prompt y sampling embebidos | Apache-2.0 | safetensors bfloat16 |
| Qwen/Qwen3.5-4B | ~4 B (según base) | 262.144 tokens | Generalista multimodal | Apache-2.0 | safetensors, otros no disponibles |
| Qwen2.5-Coder-3B | ~3 B | No disponible en la información proporcionada | Código | Apache-2.0 | safetensors, GGUF en variantes de la comunidad |
| Qwen2.5-Coder-7B | ~7 B | No disponible en la información proporcionada | Código | Apache-2.0 | safetensors, GGUF en variantes de la comunidad |

El principal diferencial de onekhe1.0 frente al base Qwen3.5-4B es la configuración de comportamiento, no los pesos ni el rendimiento; frente a modelos coder de la generación anterior, la ventaja declarada es la ventana de contexto de 262.144 tokens y la capacidad multimodal de visión.

## Limitaciones y advertencias

- No existe evidencia de mejora de capacidades tras este release: los pesos son idénticos al modelo base y la especialización es puramente de prompt y parámetros de generación, por lo que cualquier ganancia en calidad de código depende de la plantilla y del modo de pensamiento.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en trazas de error largas o en APIs poco documentadas.
- El muestreo por defecto (temperature 0,6, top_p 0,95, top_k 20) está orientado a código; para tareas creativas o de resumen puede convenir ajustarlo.
- El modo de pensamiento está activado por defecto, lo que incrementa el número de tokens generados y la latencia; conviene limitar `max_new_tokens` en producción.
- Idiomas declarados únicamente inglés e indonesio; el comportamiento en castellano no está documentado ni garantizado, aunque el modelo base tenga cobertura multilingüe.
- El system prompt imbebido se aplica solo cuando no se pasa un system no vacío; hay que verificar la plantilla si se integra con frameworks que ya inyectan sus propios mensajes de sistema.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar los avisos de la licencia del base enlazada en la model card.
- Popularidad y validación nulas en el momento de la ficha: 0 descargas y 0 likes, sin benchmarks ni pruebas publicadas por la comunidad.
- Requiere transformers >= 5.0.0 y soporte explícito de la arquitectura `Qwen3_5ForConditionalGeneration`, lo que puede excluir backends de inferencia desactualizados.

## Enlaces

- [Modelo en Hugging Face: onekhe/onekhe1.0](https://huggingface.co/onekhe/onekhe1.0)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Licencia del modelo base](https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE)
