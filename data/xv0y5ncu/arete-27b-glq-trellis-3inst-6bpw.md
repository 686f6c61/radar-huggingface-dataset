# xv0y5ncu/Arete-27B-GLQ-trellis-3inst-6bpw

## Resumen

Arete-27B-GLQ-trellis-3inst-6bpw es una cuantización a 6,0 bits por peso (bpw) del modelo NousResearch/Arete-27B, publicada por el usuario xv0y5ncu. Arete-27B es a su vez un ajuste supervisado (SFT) de Qwen3.8-27B con la arquitectura sin cambios, orientado a alineación de valores. Esta variante aplica GLQ (trellis-coded codebook QTIP TCQ en su variante 3inst, más transformada de Hadamard aleatorizada y LDLQ) para mantener los pesos comprimidos en memoria y decodificarlos al vuelo mediante un kernel CUDA fusionado.

El modelo conserva la arquitectura multimodal de Qwen3.8-27B (decoder de texto con torres de visión y audio, aunque solo el decoder de texto está cuantizado), con una ventana de contexto de 262.144 tokens y un total de 12.159.175.920 parámetros en los pesos según los metadatos del Hub. Su interés práctico reside en que permite servir un modelo de 27B de clase Qwen3.8 en GPUs de 32 GB con calidad cercana a bf16, algo que el modelo en precisión completa no permite.

La licencia es Apache 2.0 y el repo ocupa 24,3 GB. Exige `glq >= 0.8.0` para decodificar correctamente la etapa residual, y `glq >= 0.8.36` para los wrappers `glq-code` y `glq-chat`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B, arquitectura sin cambios tras SFT); decoder de texto cuantizado con GLQ |
| Parametros totales | 12.159.175.920 (según metadatos del Hub; el nombre del modelo indica 27B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (el KV cache de una secuencia completa consume ~16,3 GiB adicionales) |
| Tipos de cuantizacion | GLQ 6,0 bpw uniforme: VQ residual apilada con trellis primario K=4 y etapa residual K=2, decodificada en dos pasadas; SQNR medio de pesos de 33,34 dB sobre 400 capas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers; integración con vLLM mediante plugin glq) |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es Qwen3.8-27B tras un ajuste supervisado con el dataset NousResearch/arete-data-pairs, orientado a alineación de valores. La arquitectura es la de Qwen3.8-27B sin modificaciones: un transformer multimodal con decoder de texto, torres de visión y audio, y soporte de tool calling y reasoning parser propios de la familia Qwen (`qwen3_xml` para herramientas, `qwen3` para razonamiento).

La cuantización GLQ combina un codebook con trellis-coded quantization (QTIP TCQ, variante 3inst), una transformada de Hadamard aleatorizada (RHT) y LDLQ. Los pesos permanecen comprimidos en memoria y se decodifican al vuelo con un kernel CUDA fusionado. La calibración se realizó con 128 muestras de 2.048 tokens de WikiText-2. El SQNR medio de los pesos es de 33,34 dB sobre 400 capas cuantizadas. Solo se cuantiza el decoder de texto; las torres de visión y audio se mantienen en su formato nativo. El autor advierte que la ventaja de GLQ en tamaño frente a precisión es mayor a 2-4 bpw, y que a 6,0 bpw el ahorro es menor, por lo que este nivel está pensado para conservar calidad cercana a bf16 en tarjetas donde el modelo completo no cabe.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Soporte de tool calling / function calling mediante el parser `qwen3_xml` de Qwen.
- Soporte de reasoning parser `qwen3` (modo de razonamiento con etiquetas think).
- Capacidades multimodales heredadas del modelo base (image-text-to-text), aunque el autor indica que el serving recomendado es solo texto (`limit_mm_per_prompt` a cero).
- Ventana de contexto de 262.144 tokens.
- Integración con agentes de código (pi-code, opencode) mediante el wrapper `glq-code`.
- Ajuste de valores (value alignment) por SFT sobre arete-data-pairs.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 262.144 tokens, aunque en GPUs de 32 GB habrá que reducir `max_model_len` para que el KV cache quepa.
- Generación de código en producción: soporta tool calling con el parser `qwen3_xml` y puede integrarse en pipelines de agentes de código mediante `glq-code --model xv0y5ncu/Arete-27B-GLQ-trellis-3inst-6bpw`, que arranca un vLLM correctamente configurado y ejecuta el agente pi.
- Servicio de un modelo de 27B en una GPU de 32 GB: la cuantización a 6,0 bpw permite cargar el modelo donde bf16 no cabría, manteniendo calidad cercana a bf16 según el SQNR de 33,34 dB.
- Asistentes de razonamiento con modo thinking: el reasoning parser `qwen3` permite separar el razonamiento interno de la respuesta final en aplicaciones conversacionales.
- Evaluación de técnicas de cuantización: el repo sirve como referencia reproducible de GLQ con VQ residual apilada, útil para investigadores que comparan métodos de cuantización a 6 bpw.
- Despliegue con vLLM en entornos de investigación: el plugin de glq se registra automáticamente en vLLM, lo que facilita servir el modelo con `quantization="glq"` y `dtype="bfloat16"`.
- Agentes multi-paso en edición de código: `glq-code` y `glq-chat` (con `glq >= 0.8.36`) configuran el parser de tool calling adecuado, evitando el fallo silencioso de llamadas a herramientas que no se parsean.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento numérico proporcionado es el SQNR medio de pesos de 33,34 dB sobre 400 capas cuantizadas, que mide fidelidad de cuantización, no calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 24,3 GB; el modelo no cabe en una GPU de 24 GB según el autor. En una GPU de 32 GB se planifica una ventana de 32.768 tokens con `glq-code`.
- KV cache: una secuencia de 262.144 tokens requiere aproximadamente 16,3 GiB de KV cache adicionales sobre los pesos (medido por el chequeo de arranque de vLLM).
- GPU recomendadas: el autor menciona tarjetas de 32 GB como objetivo; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Opciones de despliegue: vLLM (recomendado, con `quantization="glq"` y plugin automático), Transformers con `glq.hf_integration` y `device_map="cuda"` (extra `glq[hf]`), y los wrappers `glq-chat` y `glq-code`.
- Ajustes de serving en vLLM: `max_model_len=32768`, `max_num_seqs=1`, `max_num_batched_tokens=2048` para mantener el prefill por debajo de 70 GiB de VRAM; `limit_mm_per_prompt` a cero para serving solo texto.
- Latencia y throughput estimados: no disponible.
- Requisito crítico de versión: `glq >= 0.8.0` para decodificar la etapa residual (versiones anteriores decodifican solo la etapa primaria y dan calidad de 4 bpw de forma silenciosa); `glq >= 0.8.36` para `glq-code` y `glq-chat`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-GLQ-trellis-3inst-6bpw | 12.159.175.920 (metadatos Hub) | 262.144 tokens | GLQ 6,0 bpw | apache-2.0 | Hugging Face (82 descargas) |
| NousResearch/Arete-27B (base) | no disponible | no disponible | bf16 (precisión completa) | no disponible | Hugging Face |
| Qwen3.8-27B (arquitectura origen) | no disponible | no disponible | bf16 | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a los campos de la tabla.

## Limitaciones y advertencias

- El autor advierte que a 6,0 bpw el ahorro de tamaño frente a bf16 es menor que a 2-4 bpw; este nivel está pensado para conservar calidad, no para maximizar compresión.
- Versiones de glq anteriores a 0.8.0 decodifican solo la etapa primaria y degradan la calidad a 4 bpw de forma silenciosa.
- Versiones de glq anteriores a 0.8.36 hacen que `glq-code` rechace el modelo y que `glq-chat` lo sirva en fp16 sin reasoning parser.
- Un parser de tool calling incorrecto o ausente falla de forma silenciosa: el agente emite llamadas que nunca se parsean, lo que parece un mal modelo en lugar de un mal flag.
- El modelo no cabe en una GPU de 24 GB; en 32 GB hay que reducir `max_model_len` por el coste del KV cache (16,3 GiB para 262.144 tokens).
- El autor recomienda serving solo texto; las capacidades multimodales del base no están validadas en esta cuantización, ya que las torres de visión y audio no se cuantizan.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de la del modelo base.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada; al tratarse de un ajuste de alineación de valores, conviene evaluar el comportamiento antes de producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base NousResearch/Arete-27B y Qwen3.8-27B tienen sus propias condiciones que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/Arete-27B-GLQ-trellis-3inst-6bpw
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Repositorio GLQ: https://github.com/cnygaard/glq
- Dataset de SFT: NousResearch/arete-data-pairs (referenciado en la model card)
- Paper de referencia: arxiv:2406.11235 (referenciado en los tags del Hub)
