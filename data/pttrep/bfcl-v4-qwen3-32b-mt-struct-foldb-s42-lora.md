# PTTREP/bfcl-v4-qwen3-32b-mt-struct-foldb-s42-lora

## Resumen

`PTTREP/bfcl-v4-qwen3-32b-mt-struct-foldb-s42-lora` es un adaptador LoRA (QLoRA, r=16) entrenado sobre el modelo base Qwen/Qwen3-32B en la revisión `9216db5781bf21249d130ec9da846c4624c16137`. Forma parte de un estudio sobre la representación de la documentación de herramientas en BFCL v4 (Berkeley Function Calling Leaderboard), concretamente en la variante denominada `mt_struct_foldB_s42` con semilla 42. El adaptador no contiene los pesos del modelo base, solo las matrices de bajo rango que se aplican sobre él mediante la librería PEFT.

El modelo resuelve un problema muy específico: evaluar cómo afecta la forma en que se presenta la documentación de herramientas (tool documentation) al rendimiento de un LLM en tareas de function calling. Al ser un adaptador de investigación, su interés es principalmente académico y de evaluación, no de producción general.

Por su naturaleza, se trata de un artefacto pequeño (1,6 GB en el repositorio, incluyendo checkpoints) que requiere cargar el modelo base Qwen3-32B de forma separada. La información pública disponible es muy limitada: no se especifican licencia, idiomas, pipeline ni resultados de benchmarks más allá de la configuración de entrenamiento registrada en `run.json`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen3-32B |
| Parámetros totales | no disponible (adaptador LoRA r=16; el modelo base tiene 32B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-32B, no confirmada en la model card) |
| Tipos de cuantización | QLoRA (entrenamiento cuantizado); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors), configuración PEFT en adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA con rango r=16 sobre Qwen/Qwen3-32B, un transformer decoder-only de 32 mil millones de parámetros. El entrenamiento se enmarca en un estudio de BFCL v4 sobre representación de documentación de herramientas, con la variante `mt_struct_foldB_s42` (documentación en forma estructurada, fold B, semilla 42). El repositorio incluye el adaptador final, el archivo `run.json` con la configuración y los datos de entrenamiento registrados por el script, y checkpoints intermedios (checkpoint-90).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF/DPO. Tampoco se describen innovaciones técnicas adicionales más allá del uso de QLoRA y la variante de representación estructurada de la documentación de herramientas.

## Capacidades

- Function calling / tool calling: capacidad principal objetivo del adaptador, evaluada en BFCL v4.
- Generación de texto y razonamiento: heredadas del modelo base Qwen3-32B (no verificadas específicamente para este adaptador).
- Soporte de agentes y razonamiento multi-paso: presumiblemente heredado del base, pero no documentado en la model card.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no documentadas para este adaptador.

## Casos de uso

- Investigación en function calling: usar el adaptador para reproducir el experimento `mt_struct_foldB_s42` y comparar el efecto de la representación estructurada de la documentación de herramientas en BFCL v4.
- Evaluación comparativa de adaptadores: cargar varios adaptadores del mismo estudio (distintos folds/semillas) sobre Qwen3-32B y medir diferencias de rendimiento en tool calling.
- Análisis de robustez ante formatos de documentación: probar el mismo conjunto de herramientas con distintas representaciones para medir sensibilidad del modelo.
- Reproducibilidad de experimentos: usar `run.json` y el checkpoint-90 para auditar la configuración de entrenamiento y validar resultados publicados.
- Prototipado de pipelines de agentes con tool calling: integrar el adaptador en un entorno de evaluación controlado para validar el comportamiento del base Qwen3-32B en escenarios de llamadas a funciones.
- Estudio de eficiencia de QLoRA: analizar el coste/beneficio de un adaptador r=16 frente a fine-tuning completo en una tarea de function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-32B. En precisión completa (bf16) se requieren aproximadamente 64 GB de VRAM; en cuantización de 8 bits, alrededor de 32-34 GB; en 4 bits, aproximadamente 18-20 GB. El adaptador LoRA añade una sobrecarga mínima (1,6 GB en disco, menos en memoria).
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) solo con cuantización de 4 bits.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090/3090 con cuantización de 4 bits; en 8 bits requiere GPUs de 32 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp (con conversión a GGUF del base y fusión del adaptador), Ollama (previo merge), o carga directa con `peft.PeftModel.from_pretrained` sobre transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre Qwen3-32B) | 32B base + LoRA r=16 | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-32B (base) | 32B | no disponible en esta ficha | no disponible | Hugging Face |
| Adaptadores BFCL v4 de otros folds/semillas | 32B base + LoRA r=16 | no disponible | no disponible | Hugging Face (mismo autor, presumiblemente) |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un adaptador de investigación: no está pensado para uso en producción ni para tareas generales fuera de la evaluación de function calling.
- Requiere cargar el modelo base Qwen3-32B por separado; el repositorio no incluye los pesos completos.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no documentados: el comportamiento multilingüe no está verificado.
- Riesgo de alucinación: heredado del modelo base; no evaluado específicamente para este adaptador.
- Sesgos: no documentados; dependen del base y del dataset de entrenamiento de BFCL v4.
- Sin benchmarks publicados: no hay evidencia de rendimiento más allá de la configuración de entrenamiento.
- El checkpoint intermedio (checkpoint-90) puede tener comportamiento distinto al adaptador final; usar el adaptador raíz para reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-mt-struct-foldb-s42-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Revisión del base: `9216db5781bf21249d130ec9da846c4624c16137`
