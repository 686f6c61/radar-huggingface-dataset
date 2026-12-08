# senfu/Qwen3-Omni-30B-A3B-Instruct-FP8

## Resumen

Qwen3-Omni-30B-A3B-Instruct-FP8 es una cuantización en FP8 del modelo multimodal Qwen3-Omni-30B-A3B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La versión que nos ocupa la publica el usuario senfu en Hugging Face y no introduce ningún cambio en los pesos más allá de la cuantización: no hay fine-tuning ni adaptadores fusionados. El modelo base es un transformer de tipo MoE (mixture of experts) con capacidades any-to-any, es decir, acepta y produce texto, audio e imagen.

El interés de esta ficha radica en que reduce el peso en disco de 66 GB en bf16 a unos 33 GB en FP8, manteniendo intactas las partes sensibles (encoders de audio y visión, embeddings, LM head, routers MoE, Talker y code2wav en bf16). Esto facilita el despliegue en infraestructuras con VRAM limitada sin renunciar a la arquitectura original.

La licencia Apache 2.0 del modelo base se conserva, lo que permite uso comercial. El repositorio se creó el 8 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (any-to-any), familia Qwen3-Omni |
| Parametros totales | 35.259.818.545 (≈35,3 mil millones) |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) con bloques de 128×128 y escala float32 por bloque; resto de componentes en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que integra varios componentes: un "Thinker" con modelo de lenguaje y encoders de audio y visión, un "Talker" para generación de audio y un módulo code2wav. La cuantización FP8 afecta únicamente al modelo de lenguaje del Thinker: proyecciones de atención q/k/v/o y las proyecciones gate/up/down de cada experto. Permanecen en bf16 los embeddings, la LM head, las normas, los routers MoE, los encoders de audio y visión, y los módulos Talker y code2wav.

El esquema de cuantización es de grano fino: pesos en float8_e4m3fn agrupados en bloques de 128×128, con una escala float32 por bloque igual al máximo absoluto del bloque dividido por 448. Las activaciones se cuantizan de forma dinámica. El script `fp8_for_serving.py` incluido en el repositorio generó los pesos y se ejecutó en GPU porque la CPU redondea algunos valores de forma distinta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Una innovación destacable de esta release es la posibilidad de fusionar un adaptador LoRA entrenado sobre las proyecciones de atención del modelo bf16 directamente en esta versión FP8, obteniendo exactamente los mismos bytes que si se fusionara en bf16 y luego se cuantizara. Para ello se leen solo los pesos bf16 afectados (48 capas × q/k/v/o, unos 1,8 GB), se fusiona en float32, se convierte a bf16 y se cuantiza con los mismos bloques de 128×128.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada y salida any-to-any).
- Procesamiento de audio: entrada de voz y salida de audio mediante los módulos Talker y code2wav.
- Procesamiento de visión: encoder de imagen integrado en el modelo base.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen3-Omni).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible el listado de idiomas.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Asistentes de voz conversacionales: el modelo puede recibir audio y responder con audio generado, lo que permite construir interfaces de voz sin pipelines externos de TTS.
- Transcripción y análisis de reuniones: al aceptar audio de entrada y texto de salida, se puede usar para resumir grabaciones y extraer acciones.
- Descripción de imágenes y accesibilidad: el encoder de visión permite generar descripciones textuales o narraciones en audio para contenido visual.
- Atención al cliente multimodal: combinación de texto, audio e imagen en una sola conversación, útil en sectores como banca o telecomunicaciones.
- Generación de contenido educativo con audio: creación de material didáctico narrado a partir de texto e imágenes.
- Despliegue en infraestructura con VRAM limitada: la versión FP8 de ~33 GB permite servir el modelo en GPUs de 40-48 GB donde la versión bf16 de 66 GB no cabría.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de FP8 en modelos MoE multimodales y para probar la fusión de LoRA sobre pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~33 GB solo para pesos; con overhead de activaciones y caché KV se recomienda 40-48 GB o más.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 (24 GB) no es suficiente para cargar los pesos completos en FP8.
- ¿Cabe en consumer GPU? No con los pesos completos; requeriría offloading a CPU o cuantizaciones adicionales no proporcionadas.
- Opciones de despliegue: transformers (librería indicada en el repositorio); vLLM, TGI, llama.cpp u Ollama no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| senfu/Qwen3-Omni-30B-A3B-Instruct-FP8 | ~35,3B totales | no disponible | Apache 2.0 | safetensors FP8 | Hugging Face |
| Qwen/Qwen3-Omni-30B-A3B-Instruct (base) | ~35,3B totales | no disponible | Apache 2.0 | safetensors bf16 | Hugging Face |
| Otros modelos any-to-any de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización FP8 puede introducir degradación numérica frente al modelo bf16, especialmente en tareas sensibles a precisión.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de validación comunitaria.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base.
- La longitud de contexto y los idiomas soportados no están documentados en esta ficha.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original antes de un despliegue comercial.
- El proceso de cuantización se ejecutó en GPU; reproducirlo en CPU puede dar resultados ligeramente distintos.
- La fusión de LoRA solo está soportada para las proyecciones de atención; otros módulos no se pueden adaptar con este procedimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/senfu/Qwen3-Omni-30B-A3B-Instruct-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Script de cuantización: `fp8_for_serving.py` (incluido en el repositorio)
- Registro de conversión: `FP8.json` (incluido en el repositorio)
