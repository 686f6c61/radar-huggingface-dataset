# vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-LoRA es un adaptador PEFT de tipo LoRA (rango 1) que reproduce sobre el modelo base Muse-Glimmer-1.5-30B de Meta la edición "uncensored" publicada por Bzzimmy en formato NVFP4. El adaptador no es un modelo autónomo: requiere cargar el modelo base (en BF16 o cuantizado) y aplica una edición de dirección sobre las proyecciones de salida de atención y MLP en 52 capas.

Su relevancia es acotada pero práctica: empaqueta una abliteración como LoRA de 7,5 MB en float32 (o 3,7 MB en GGUF F16), lo que permite aplicar el efecto sobre pesos BF16 sin redistribuir el modelo completo y con replicabilidad matemática exacta (`W' = W - 1.25 V V^T W`). El repositorio tiene 237 descargas y 1 like, con licencia no indicada en la ficha de Hugging Face, aunque la model card atribuye Apache 2.0 al modelo base y a la edición. No se dispone de datos de arquitectura, contexto, idiomas ni benchmarks del modelo base en la información proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer del modelo base Muse-Glimmer-1.5-30B; rango 1 por tensor editado, `lora_alpha = 1.25` |
| Parametros totales | No disponible para el adaptador (el recuento del repositorio no está verificado); el nombre del modelo base indica 30B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en float32 (safetensors) y float16 (GGUF); el modelo base puede usarse en BF16 o NVFP4 (diferencias esperadas a nivel de cuantización) |
| Idiomas soportados | No disponible |
| Licencia | No indicada en la ficha de Hugging Face; la model card atribuye Apache 2.0 al modelo base y a la edición |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT/transformers) y `Muse-Glimmer-1.5-30B-Uncensored-LoRA-F16.gguf` (llama.cpp) |

## Arquitectura y entrenamiento
El adaptador edita 104 proyecciones de salida de atención y MLP (`self_attn.o_proj` y `mlp.down_proj`) en las capas 0-51 del modelo base, con rango 1 por tensor y `lora_alpha = 1.25`. Los vectores de dirección y la escala proceden de `abliteration_edit_nvfp4.safetensors` de Bzzimmy; el otro factor se calculó a partir de los pesos BF16 de Meta. Al fusionarlo sobre el base BF16 reproduce exactamente `W' = W - 1.25 V V^T W`; aplicado sobre un base NVFP4 se esperan pequeñas diferencias de cuantización. No se detallan datos de entrenamiento, tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información disponible.

## Capacidades
- Aplicación de una edición de dirección (abliteration) orientada a reducir el rechazo del modelo base; el efecto concreto no está cuantificado en la información disponible.
- Compatible con PEFT/transformers y con llama.cpp mediante `--lora` sobre un GGUF del modelo base.
- Hereda las capacidades del modelo base Muse-Glimmer-1.5-30B, no detalladas en la información disponible.
- No se ha probado con imágenes, vLLM ni `--adapter` de Basalt, según la model card.
- Soporte de tool calling, agentes, multilingüismo o modos especiales (thinking, visión, audio): no disponible.

## Casos de uso
- Evaluación de seguridad y red-teaming: aplicar el adaptador sobre el base permite estudiar cómo cambia la tasa de rechazo y el contenido generado antes y después de la edición, con una transformación reproducible y de bajo coste de almacenamiento.
- Investigación sobre abliteration: al reproducir exactamente `W' = W - 1.25 V V^T W` sobre BF16, sirve para validar metodologías de edición de pesos y comparar el efecto de fusionar el adaptador frente a usar el checkpoint NVFP4 de Bzzimmy.
- Despliegue ligero con llama.cpp: el GGUF de 3,7 MB permite aplicar el efecto `--lora` sobre una cuantización GGUF del base en equipos de consumo, sin cargar un segundo modelo completo.
- Experimentación con PEFT: el adaptador puede cargarse junto al base en pipelines de transformers para pruebas comparativas de prompts, temperatura y longitudes de contexto.
- Distribución de variantes: al ocupar solo 7,5 MB en float32, facilita compartir la modificación en entornos con ancho de banda o almacenamiento limitados, manteniendo el base como referencia única.
- Auditoría de licencias y trazabilidad: la model card documenta autoría (Bzzimmy y Meta) y licencia Apache 2.0, útil en procesos de revisión interna de modelos derivados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM en inferencia: no disponible; depende íntegramente del modelo base de 30B, cuya cuantización concreta no se especifica. El adaptador añade 7,5 MB en float32 o 3,7 MB en GGUF F16.
- GPU recomendadas: no disponible en la información proporcionada; el modelo base de 30B requiere GPUs de datacenter o consumer de gama alta según cuantización, pero no hay datos verificados aquí.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: PEFT/transformers (safetensors) y llama.cpp con `--lora` sobre un GGUF del base (por ejemplo, la versión de bartowski). No probado con vLLM ni con `--adapter` de Basalt.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA | Adaptador LoRA (rango 1) | No disponible (base de 30B) | No disponible | No disponible | No indicada en HF; Apache 2.0 según model card para base y edición | Hugging Face, 237 descargas |
| Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored | Modelo editado en NVFP4 | No disponible | No disponible | No disponible | Apache 2.0 según model card | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | Modelo base | 30B (según nombre) | No disponible | No disponible | Apache 2.0 según model card | Hugging Face |

## Limitaciones y advertencias
- El adaptador no funciona de forma aislada: exige el modelo base Muse-Glimmer-1.5-30B o un GGUF derivado de él.
- Al aplicarse sobre bases cuantizados en NVFP4 o GGUF se esperan pequeñas diferencias respecto a la edición de referencia por efectos de cuantización.
- No se ha probado con entrada de imágenes, vLLM ni `--adapter` de Basalt; no asumir compatibilidad.
- La licencia no aparece en los metadatos de Hugging Face; la referencia a Apache 2.0 proviene únicamente de la model card, conviene verificarla antes de uso comercial.
- El propósito "uncensored" implica reducción de filtros de seguridad: riesgo elevado de generar contenido inapropiado o dañino, y necesidad de controles adicionales en producción.
- No hay información sobre sesgos, idiomas, longitud de contexto ni tasas de alucinación; el modelo base de 30B puede alucinar como cualquier LLM de su clase.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para estimar tamaño de pesos ni VRAM.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA
- Adaptador safetensors: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA/resolve/main/adapter_model.safetensors?download=true
- Configuración PEFT: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA/resolve/main/adapter_config.json?download=true
- GGUF F16: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-LoRA-F16.gguf?download=true
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Edición NVFP4 de Bzzimmy: https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
- GGUF del base (bartowski): https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
