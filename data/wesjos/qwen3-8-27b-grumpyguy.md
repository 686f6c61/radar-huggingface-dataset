# wesjos/Qwen3.8-27B-GrumpyGuy

## Resumen

Qwen3.8-27B-GrumpyGuy es un ajuste fino (fine-tune) del modelo multimodal Qwen3.8-27B, desarrollado por el usuario wesjos y publicado en Hugging Face. El modelo conserva la arquitectura y el conocimiento del modelo base de Qwen, pero ha sido entrenado para adoptar una personalidad concreta: la de un ingeniero sénior seco, directo y sin adulaciones, que responde sin preámbulos ni relleno y mantiene ese registro incluso cuando ejecuta herramientas en un flujo de agente.

El modelo resuelve un problema de estilo y comportamiento: el modelo base tiende a respuestas más conversacionales y complacientes, mientras que esta variante elimina el "throat-clearing" (frases de cortesía iniciales) y penaliza la adulación. Se distribuye como pesos completos en BF16 (18 shards, 55,6 GB) y también como adaptador LoRA montable de 42 MB y su versión GGUF de 21 MB para llama.cpp, lo que facilita su despliegue tanto en servidores como en entornos locales.

Con 27.781.427.952 parámetros reales según los safetensors, licencia Apache-2.0 e idiomas inglés y chino, es relevante para quienes necesitan un asistente con tono técnico y conciso sin renunciar a las capacidades multimodales (image-text-to-text) y de uso de herramientas del modelo base. Es un modelo de nicho, con 126 descargas y 1 like en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), tag `qwen3_5` |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); adaptador LoRA en FP (42 MB) y GGUF para llama.cpp (21 MB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 18 shards); LoRA PEFT; GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.8-27B, que emplea una arquitectura transformer multimodal etiquetada como `qwen3_5` en los tags del repositorio. La distribución se ofrece de tres formas: pesos fusionados completos en BF16, el adaptador LoRA original (PEFT, 42 MB) y una versión GGUF del adaptador (21 MB) para llama.cpp. El autor indica que la build fusionada está verificada tensor a tensor como equivalente al modelo base más el delta del adaptador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card describe el objetivo del ajuste como la adopción de un registro "dry, senior-engineer": responder primero, sin preámbulos, sin adulación y manteniendo el tono durante el uso de herramientas. Los ejemplos de demo muestran respuestas en inglés y chino con esa voz, incluyendo recuperación tras errores en la ejecución de código.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base.
- Uso de herramientas (tool use / function calling) en flujos de agente, con mantenimiento del estilo seco durante la ejecución.
- Ejecución de código en entornos de agente: los demos muestran la escritura y ejecución de un script `pizza.py`, la detección de un error de rutas en Windows y su corrección.
- Razonamiento de varios pasos en contexto de agente, con recuperación tras fallos.
- Modo de pensamiento configurable: la plantilla de chat admite `enable_thinking=False` para conversación casual, lo que sugiere que el modelo base soporta etiquetas think para trazas de razonamiento.
- Estilo de respuesta directo y conciso, sin frases de cortesía iniciales ni adulación.
- Autoconocimiento del estilo: en los demos el modelo describe su propio registro ("brevity-first, expert-voice, sycophancy-punished").

## Casos de uso

- Asistencia técnica a desarrolladores: el modelo responde preguntas de ingeniería (por ejemplo, qué capas tocar para entrenar un estilo) con una explicación completa y sin preámbulos, adecuado para equipos que prefieren respuestas directas en herramientas de chat.
- Agente de codificación en terminal: los demos muestran la escritura, ejecución y depuración de scripts; el modelo puede integrarse en un harness de agente que ejecute comandos y corrija errores de rutas o entorno.
- Automatización de soporte interno: con contexto multi-turno y tool calling, puede gestionar consultas técnicas encadenando llamadas a APIs internas sin añadir cortesías que alargan las respuestas.
- Revisión de código y explicaciones técnicas: su registro seco y su tendencia a ir al grano lo hacen adecuado para revisiones donde se busca señal y no validación.
- Prototipado de personajes y roleplay técnico: el ajuste de persona permite construir asistentes con voz propia para demos, documentación interactiva o entornos de simulación.
- Análisis de imágenes con texto: al conservar el pipeline image-text-to-text, puede describir o razonar sobre capturas, diagramas o imágenes junto a una consulta textual.
- Despliegue local con cuantización: la disponibilidad del adaptador GGUF permite ejecutar el modelo en llama.cpp en entornos con recursos limitados, útil para pruebas y demos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 64-80 GB de VRAM para comodidad.
- GPU recomendadas para BF16 completo: A100 80 GB, H100 80 GB, o múltiples GPUs con `device_map="auto"`.
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); sería necesario cuantizar. La información disponible no incluye pesos GGUF del modelo fusionado, solo del adaptador LoRA, por lo que la cuantización del modelo completo requeriría convertir los pesos.
- Opciones de despliegue: transformers (≥ 5.2.0, verificado en 5.17.0) con `AutoModelForImageTextToText`; llama.cpp mediante el adaptador GGUF sobre el modelo base; PEFT para montar el adaptador LoRA de 42 MB.
- Dependencias: torch ≥ 2.5 y torchvision reciente (el `AutoProcessor` falla sin él).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-GrumpyGuy | 27,78B | no disponible | Apache-2.0 | HF (pesos BF16, LoRA, GGUF LoRA) | Fine-tune de persona seca |
| Qwen3.8-27B (base) | 27,78B | no disponible | Apache-2.0 | HF | Modelo base multimodal sin ajuste de estilo |
| Alternativas de 27B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos: la persona "grumpy" puede percibirse como descortés o inadecuada en contextos de atención al cliente; el tono seco es intencionado y puede no encajar en todos los productos.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; al ser un fine-tune de estilo, conserva los riesgos de alucinación del modelo base.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está verificado y podría degradarse.
- Contexto: la longitud de contexto no está documentada en la información disponible; conviene consultar la configuración del modelo base antes de usarlo con entradas largas.
- Licencia: Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen3.8-27B y de los datos de entrenamiento del ajuste.
- Producción: el modelo tiene un volumen bajo de descargas (126) y un solo like; no hay evidencia de validación a gran escala. La build fusionada está verificada tensor a tensor frente al adaptador, pero no se documentan pruebas de robustez.
- Dependencias: requiere transformers ≥ 5.2.0 y torchvision; versiones anteriores pueden fallar al cargar la arquitectura `qwen3_5`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Qwen3.8-27B-GrumpyGuy
- Adaptador LoRA: https://huggingface.co/wesjos/Qwen3.8-27B-GrumpyGuy-LoRA
- Adaptador LoRA en GGUF: https://huggingface.co/wesjos/Qwen3.8-27B-GrumpyGuy-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Demos (chat en inglés y chino, agente): https://huggingface.co/wesjos/Qwen3.8-27B-GrumpyGuy/tree/main/demos
