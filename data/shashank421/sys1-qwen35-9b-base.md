# shashank421/sys1-qwen35-9b-base

## Resumen

`shashank421/sys1-qwen35-9b-base` es un ajuste fino (fine-tune) de tipo "System-1" derivado de `Qwen/Qwen3.5-9B`, publicado por el usuario shashank421 bajo licencia Apache 2.0. El modelo se presenta como una base de extracción de texto orientada a generar salidas estructuradas (JSON) sin modo de razonamiento: la plantilla de chat lleva incorporado `enable_thinking=False`, de modo que no emite etiquetas think ni consume tokens en cadenas de razonamiento explícitas. Esto lo posiciona como candidato para tareas de extracción rápida y determinista, donde la latencia y el formato de salida importan más que el razonamiento profundo.

Arquitectura y tamaño: se trata de un transformer causal de 8.953.803.264 parámetros (8,9538 mil millones), compatible con el `model_type` `qwen3_5_text` y la clase `Qwen3_5ForCausalLM`. Según la model card, consta de 32 capas, de las cuales 24 son Gated DeltaNet y 8 son Gated Full Attention (una arquitectura híbrida). El autor indica que se han eliminado el codificador de visión y una cabeza auxiliar MTP, preservando los pesos de texto en `bfloat16`/`float32` de forma bit-exacta.

La ventana de contexto nativa es de 262.144 tokens (`max_position_embeddings`), con RoPE intacto. Es relevante ahora porque combina un contexto muy largo con un modo de salida directa sin razonamiento, lo que encaja en pipelines de extracción de información y generación de JSON a gran escala. El modelo es muy reciente (creado el 13 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 32 capas (24 Gated DeltaNet + 8 Gated Full Attention), clase `Qwen3_5ForCausalLM` (`model_type: qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (8,9538 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos (`max_position_embeddings: 262144`, RoPE intacto) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bfloat16/float32; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base `Qwen/Qwen3.5-9B`. La arquitectura declarada es híbrida: 32 capas en total, de las cuales 24 usan Gated DeltaNet y 8 usan Gated Full Attention. El autor señala que se han eliminado el codificador de visión y una cabeza auxiliar MTP (multi-token prediction), conservando los pesos de texto con preservación bit-exacta en `bfloat16`/`float32`. El resultado es un modelo estrictamente de texto, con 8.953.803.264 parámetros, por debajo del umbral de 9.000 millones.

La model card no documenta el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o alguna otra fase de alineamiento. El rasgo técnico destacable es la configuración del modo "System-1": la plantilla de chat (`chat_template.jinja`) y el `tokenizer_config.json` fijan `enable_thinking=False` por defecto, de modo que el modelo no genera etiquetas think ni requiere `chat_template_kwargs` personalizados. Está pensado para servirse directamente en vLLM sin flags adicionales.

## Capacidades

- Generación de texto causal en inglés, orientada a salidas directas sin cadena de razonamiento explícita.
- Extracción de información estructurada y generación de JSON (etiquetas `structured-output` y `json-extraction`).
- Modo "System-1": respuestas rápidas de un solo paso, con cero tokens de etiquetas think por defecto.
- Contexto largo de hasta 262.144 tokens nativos, útil para documentos extensos.
- Compatible con vLLM y con el pipeline `text-generation` de transformers.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible (el diseño System-1 sugiere lo contrario).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Visión o audio: no disponible (el codificador de visión fue eliminado).

## Casos de uso

- Extracción de JSON a partir de documentos largos: el modelo puede recibir contratos, informes o artículos de hasta 262.144 tokens y devolver un objeto JSON con los campos solicitados, aprovechando el modo sin razonamiento para reducir latencia y variabilidad de formato.
- Enriquecimiento de datos en pipelines ETL: integrado en un servicio vLLM, procesaría lotes de registros de texto y generaría campos estructurados (entidades, fechas, importes) de forma determinista al no emitir cadenas de razonamiento.
- Procesamiento de correos y tickets de soporte: clasificación y extracción de metadatos (remitente, categoría, urgencia) en una sola pasada, adecuado por su ventana de contexto amplia y su salida directa.
- Análisis de documentación técnica o legal: resumen y extracción de cláusulas en documentos de gran longitud sin truncar el contexto, gracias a los 262.144 tokens nativos.
- Generación de respuestas estructuradas para APIs: al no producir etiquetas think, encaja en endpoints que exigen JSON estricto y baja sobrecarga de tokens de salida.
- Servicio de inferencia de bajo coste operativo: al ser un modelo de ~9 B con licencia Apache 2.0, puede desplegarse en vLLM con `--max-model-len 131072` y escalarse horizontalmente sin restricciones comerciales.
- Base para fine-tunes posteriores: al ser un "base" de extracción, sirve como punto de partida para ajustes específicos de dominio manteniendo el comportamiento System-1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud para un modelo de ~9 B en bfloat16, se requiere aproximadamente 18 GB solo para los pesos, más memoria para caché KV; el repo ocupa 17,9 GB en safetensors.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de centro de datos como A100 (40/80 GB) o H100, y en GPUs de consumo de gama alta con suficiente VRAM.
- ¿Cabe en GPU de consumo? No confirmado. Con cuantización a 8 bits o 4 bits podría caber en GPUs de consumo de 16-24 GB, pero el autor no documenta cuantizaciones.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve shashank421/sys1-qwen35-9b-base --max-model-len 131072`) y transformers. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `shashank421/sys1-qwen35-9b-base` | 8,95 B | 262.144 | Apache 2.0 | Fine-tune System-1 de Qwen3.5-9B, solo texto, salida JSON sin razonamiento |
| `Qwen/Qwen3.5-9B` (modelo base) | ~9 B | no disponible en la informacion | Apache 2.0 | Modelo original con codificador de visión y cabeza MTP; incluye modo de razonamiento |
| Otras alternativas de ~9 B | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo inglés: la etiqueta de idioma es `en`, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Modelo sin benchmarks publicados: no hay métricas de MMLU, HumanEval, GSM8K ni de extracción JSON que permitan validar su calidad frente al base.
- Riesgo de alucinación: inherente a los modelos generativos; en tareas de extracción estructurada conviene validar el JSON de salida con un esquema.
- Sin modo de razonamiento: el diseño System-1 (`enable_thinking=False`) puede degradar el rendimiento en tareas que requieran razonamiento multi-paso o matemáticas complejas.
- Sin capacidades de visión ni audio: el codificador de visión fue eliminado explícitamente.
- Soporte de tool calling no documentado: no se confirma function calling ni uso agéntico.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes, por lo que carece de validación comunitaria.
- Fecha de creación muy reciente (diciembre de 2026): ecosistema y herramientas de terceros (cuantizaciones, integraciones) pueden no estar disponibles todavía.

## Enlaces

- Hugging Face: https://huggingface.co/shashank421/sys1-qwen35-9b-base
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
