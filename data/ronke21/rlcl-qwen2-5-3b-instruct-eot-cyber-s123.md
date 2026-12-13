# ronke21/rlcl-Qwen2.5-3B-Instruct-eot-cyber-s123

## Resumen

El modelo `rlcl-Qwen2.5-3B-Instruct-eot-cyber-s123`, publicado por el usuario ronke21, es un ajuste fino (fine-tune) del conocido Qwen2.5-3B-Instruct de Alibaba. Por los metadatos disponibles (tags `rlcl`, `forgetting`, `lora-merged`), se trata de un experimento de investigación centrado en el olvido selectivo de conocimiento (*machine unlearning*) mediante técnicas de regularización o ajuste con LoRA posteriormente fusionado en los pesos base. El sufijo "eot-cyber-s123" sugiere un experimento orientado a eliminar conocimiento sobre ciberseguridad, aunque no se documenta en la model card.

El modelo conserva la arquitectura original de Qwen2.5-3B-Instruct (transformer decoder-only denso de 3.085.938.688 parámetros) y el mismo tokenizador, por lo que hereda su ventana de contexto de 32.768 tokens y su capacidad conversacional. Es relevante para investigadores que estudien técnicas de desaprendizaje, evaluación de olvido selectivo o mitigación de conocimiento sensible en modelos pequeños desplegables en hardware de consumo.

La información pública es muy limitada: el repositorio está restringido (gated), no declara licencia, idiomas ni datos de entrenamiento, y no cuenta con descargas ni valoraciones. Cualquier uso en producción debería ir precedido de una evaluación propia, dado que el ajuste puede haber degradado capacidades generales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible en el repo; compatible con GPTQ, AWQ, GGUF y bitsandbytes al derivar de Qwen2.5 |
| Idiomas soportados | no disponibles (el base soporta principalmente ingles y chino, con multilingue parcial) |
| Licencia | no disponible (repo gated; el base Qwen2.5-3B-Instruct usa Apache 2.0, pero este fine-tune no la declara) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atención por grupos (GQA), RoPE y activación SwiGLU, entrenado por Alibaba sobre un corpus multilingue de varios billones de tokens con fases de preentrenamiento, SFT y preferencia (DPO/RLHF). Sobre esa base, el autor aplica un procedimiento etiquetado como `rlcl` (probablemente *Regularized Layer-wise Continual Learning* o una variante de regularización para olvido) combinado con LoRA que después se fusiona en los pesos (`lora-merged`).

No se publican detalles sobre el dataset de ajuste, el número de tokens usados, la composición del corpus ni la metodología exacta de evaluación del olvido. El tag `forgetting` indica que el objetivo del ajuste es eliminar selectivamente cierta información (en este caso, aparentemente relacionada con ciberseguridad, según el sufijo `cyber`), pero no hay documentación que cuantifique cuánto se ha olvidado ni cuánto se ha degradado el resto de capacidades. Tampoco se indica si hubo fases de RLHF o DPO adicionales tras el ajuste.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento básico, matemáticas de nivel escolar y generación de código, en la medida en que el ajuste no las haya degradado (no verificado).
- Soporte de tool calling y function calling, propio de la familia Qwen2.5-Instruct.
- Capacidad de seguir instrucciones en formato chat con plantilla ChatML de Qwen.
- Capacidades multilingües limitadas heredadas del base (inglés y chino principalmente).
- Capacidad especial: olvido selectivo experimental de conocimiento (presuntamente sobre ciberseguridad), objetivo declarado del ajuste.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Investigación en machine unlearning: servir como punto de comparación frente al Qwen2.5-3B-Instruct original para medir la eficacia del olvido selectivo en benchmarks de conocimiento.
- Evaluación de robustez tras fine-tuning: analizar si el ajuste LoRA fusionado ha degradado capacidades generales (MMLU, HumanEval, GSM8K) y en qué magnitud.
- Estudio de mitigación de conocimiento sensible: probar si el modelo rechaza o desconoce contenido de ciberseguridad ofensiva, útil en líneas de investigación sobre seguridad de modelos.
- Prototipado de asistentes conversacionales ligeros en local: al ser un modelo de 3B, cabe en GPUs de consumo y permite experimentar con despliegues pequeños, siempre que se valide la calidad tras el ajuste.
- Base para nuevos experimentos de olvido: punto de partida para aplicar técnicas adicionales de regularización o edición de conocimiento.
- Docencia y formación: ejemplo práctico de pipeline LoRA + merge + evaluación de olvido en un modelo abierto de tamaño manejable.
- No se recomienda su uso en producción sin una evaluación exhaustiva previa, dado el carácter experimental y la falta de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 6,2 GB de pesos, más overhead de activaciones; se recomienda al menos 8 GB de VRAM.
- VRAM estimada en cuantización 8 bits: ~3,5 GB; en 4 bits (GPTQ/AWQ/GGUF Q4): ~2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para cargas concurrentes.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en FP16, y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers, vLLM, TGI (el repo incluye el tag `text-generation-inference`), llama.cpp/Ollama si se generan cuantizaciones GGUF, y endpoints compatibles (`endpoints_compatible`).
- Latencia y throughput: no disponibles; al ser un 3B denso, se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-3B-Instruct-eot-cyber-s123 | 3,09 B | 32.768 | no disponible | gated en HF | Fine-tune experimental de olvido |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 | Apache 2.0 | abierto | Modelo base de referencia |
| Llama-3.2-3B-Instruct | 3,21 B | 128.000 | Llama 3.2 Community | abierto (con condiciones) | Alternativa de Meta, contexto mayor |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 | MIT | abierto | Buen rendimiento en razonamiento para su tamaño |

## Limitaciones y advertencias

- Repositorio restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o verificar la licencia del base (Apache 2.0) y si el fine-tune la mantiene.
- Sin model card sustantiva: no hay información sobre datos de entrenamiento, metodología ni evaluación, lo que impide reproducir o auditar el ajuste.
- Riesgo de degradación de capacidades: el olvido selectivo puede afectar a conocimientos adyacentes y reducir el rendimiento general; no verificado.
- Riesgo de alucinación: propio de modelos de 3B, potencialmente agravado por el ajuste.
- Idiomas no declarados: se asume herencia del base, pero no está garantizado.
- Sesgos: no evaluados; hereda los del modelo base Qwen2.5.
- No apto para producción sin evaluación previa: carácter experimental, cero descargas y cero validaciones públicas.
- El nombre sugiere un alcance muy específico (ciberseguridad) que puede no corresponder a un uso generalista.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-eot-cyber-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Paper Qwen2.5 (arXiv): https://arxiv.org/abs/2412.15115
