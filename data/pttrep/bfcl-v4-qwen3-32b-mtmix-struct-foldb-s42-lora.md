# PTTREP/bfcl-v4-qwen3-32b-mtmix-struct-foldb-s42-lora

## Resumen

El modelo `PTTREP/bfcl-v4-qwen3-32b-mtmix-struct-foldb-s42-lora` es un adaptador LoRA (QLoRA, r=16) entrenado sobre el modelo base Qwen/Qwen3-32B en su revisión `9216db5781bf21249d130ec9da846c4624c16137`. Lo desarrolla el usuario PTTREP y forma parte de un estudio sobre la representación de la documentación de herramientas (tool documentation) en el benchmark BFCL v4 (Berkeley Function Calling Leaderboard). El adaptador se corresponde con la ejecución `mtmix_struct_foldB_s42` con semilla 42 y contiene únicamente los pesos LoRA, no los pesos del modelo base.

El propósito del adaptador es especializar a Qwen3-32B en tareas de function calling bajo una forma concreta de documentación de herramientas, en el contexto de un experimento controlado de investigación. No se trata de un modelo autónomo, sino de un artefacto de investigación que requiere cargar el modelo base Qwen3-32B (32 000 millones de parámetros) para poder utilizarse. El repositorio ocupa 1,6 GB e incluye el adaptador final, un fichero `run.json` con la configuración de entrenamiento y checkpoints intermedios (checkpoint-240).

La relevancia del artefacto es acotada: sirve para reproducir y auditar un experimento comparativo sobre el formato de documentación de herramientas en BFCL v4. No dispone de métricas publicadas, licencia declarada ni idiomas especificados en la información disponible, por lo que su uso en producción queda condicionado a la licencia del modelo base y a la validación empírica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA, r=16) sobre transformer decoder-only Qwen3-32B |
| Parametros totales | 32 000 millones (modelo base); adaptador LoRA: no disponible (r=16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-32B; no declarada en la model card) |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base durante el entrenamiento; formatos de inferencia no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere pesos base de Qwen3-32B |
| Libreria | peft |
| Tamano del repo | 1,6 GB |
| Revision del modelo base | 9216db5781bf21249d130ec9da846c4624c16137 |
| Semilla de entrenamiento | 42 |
| Run | mtmix_struct_foldB_s42 |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con rango r=16 sobre Qwen3-32B, un transformer decoder-only de 32 000 millones de parámetros. La técnica QLoRA implica cuantizar el modelo base durante el entrenamiento y entrenar únicamente los pesos de bajo rango inyectados en las capas del transformer, lo que reduce el coste de memoria del ajuste fino. El repositorio contiene exclusivamente los pesos del adaptador (`adapter_model.safetensors`), la configuración (`adapter_config.json`) y un `run.json` con la configuración y los datos de entrenamiento tal como los registró el script de entrenamiento.

El entrenamiento se enmarca en un estudio sobre la representación de la documentación de herramientas en BFCL v4, con la variante `mtmix_struct` y el pliegue `foldB`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste LoRA. El checkpoint intermedio incluido es `checkpoint-240`.

## Capacidades

- Function calling / tool calling: el adaptador está específicamente entrenado para tareas de invocación de funciones en el marco del benchmark BFCL v4.
- Generación de texto y razonamiento: heredadas del modelo base Qwen3-32B, aunque no se documentan en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada (Qwen3 incorpora etiquetas think en su modelo base, pero el adaptador no lo declara).
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el contexto BFCL sugiere evaluación de function calling, no de agentes completos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos BFCL v4: cargar el adaptador junto con Qwen3-32B para replicar la ejecución `mtmix_struct_foldB_s42` y comparar el efecto del formato de documentación de herramientas en la precisión de function calling.
- Auditoría de representación de documentación de herramientas: analizar cómo varía el comportamiento del modelo según la forma en que se estructuran las descripciones de funciones, usando este adaptador como una de las condiciones del estudio.
- Investigación en ajuste fino eficiente: servir como referencia de un QLoRA r=16 sobre un modelo de 32B para estudiar el impacto del rango y la cuantización en tareas de tool calling.
- Evaluación comparativa de adaptadores: contrastar este adaptador con otras variantes del mismo estudio (otros pliegues o formatos) para aislar el efecto de la representación de la documentación.
- Desarrollo de pipelines de function calling: integrar el adaptador en un servicio de inferencia con PEFT para probar la calidad de la invocación de funciones en dominios concretos antes de decidir un ajuste fino adicional.
- Docencia y formación: usar el artefacto como ejemplo práctico de cómo se estructura un adaptador LoRA, qué ficheros contiene y cómo se carga con `peft.PeftModel.from_pretrained`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-32B en bf16 requiere aproximadamente 64 GB de VRAM; en cuantización de 8 bits, en torno a 32-35 GB; en 4 bits, alrededor de 18-20 GB. El adaptador LoRA añade una sobrecarga mínima (1,6 GB en disco, menos en memoria).
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16; A100 40 GB o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) solo con cuantización de 4 bits y contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización de 4 bits y ventana de contexto limitada; en GPUs de 16 GB no es viable sin cuantizaciones agresivas.
- Opciones de despliegue: vLLM con soporte PEFT, TGI, llama.cpp (requiere convertir el adaptador y fusionarlo con el base en GGUF) y Ollama (previa fusión y conversión). El adaptador se carga con `peft.PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTTREP/bfcl-v4-qwen3-32b-mtmix-struct-foldb-s42-lora | 32B (base) + LoRA r=16 | no disponible | Adaptador de function calling (BFCL v4) | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-32B | 32B | no disponible en esta ficha | Modelo base generalista | no disponible en esta ficha | Hugging Face (oficial) |
| Adaptadores BFCL v4 de otros pliegues/formatos del mismo estudio | 32B (base) + LoRA | no disponible | Variantes del mismo experimento | no disponible | Hugging Face (según autor) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar Qwen3-32B en la revisión indicada; sin el base, el adaptador no es utilizable.
- Licencia no declarada: no se especifica licencia del adaptador ni del modelo base en la información disponible; verificar antes de cualquier uso comercial.
- Sin métricas publicadas: no hay resultados de benchmarks que permitan estimar su calidad frente al modelo base u otros adaptadores.
- Riesgo de alucinación: inherente al modelo base Qwen3-32B; el ajuste LoRA no elimina este comportamiento.
- Sesgos: no documentados en la model card; se heredan los del modelo base.
- Contexto e idiomas: no declarados; dependen del modelo base y de la configuración de inferencia.
- Artefacto de investigación: entrenado para un experimento concreto de representación de documentación de herramientas; su generalización a otros dominios de function calling no está validada.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso comunitario ni validación externa.
- Fecha de creación futura (2026-12-04): comprobar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-mtmix-struct-foldb-s42-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Revisión del modelo base: `9216db5781bf21249d130ec9da846c4624c16137`
- Paper de QLoRA (referencia técnica del método): no disponible en la información proporcionada
- Berkeley Function Calling Leaderboard (BFCL): no disponible en la información proporcionada
