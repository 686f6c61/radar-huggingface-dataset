# ronke21/rlcl-gemma-2-2b-cyber-s124

## Resumen

`ronke21/rlcl-gemma-2-2b-cyber-s124` es un ajuste fino (fine-tune) del modelo `google/gemma-2-2b` publicado por el usuario ronke21 en Hugging Face. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`, `cyber`), se trata de un experimento de investigación centrado en el fenómeno del olvido catastrófico (catastrophic forgetting) durante el ajuste fino, probablemente aplicando técnicas de regularización tipo RLCL (Reinforcement Learning with Catastrophic Loss, o similar) sobre un dominio "cyber". Los pesos se han fusionado (merged) tras un entrenamiento con LoRA, de modo que el modelo resultante es un checkpoint estándar de Gemma 2 de 2.614.341.888 parámetros listo para cargar con `transformers`.

El modelo hereda la arquitectura y el tamaño del Gemma 2 2B de Google, un transformer decoder-only con 2.600 millones de parámetros y ventana de contexto de 8.192 tokens. Su relevancia es fundamentalmente académica: sirve como artefacto reproducible para estudiar cómo el ajuste fino en un dominio concreto (en este caso, temática "cyber") afecta al rendimiento general del modelo base y qué estrategias mitigan ese olvido. No obstante, el repositorio presenta señales de que es un experimento de bajo perfil: cero descargas, cero likes, licencia no especificada y acceso restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (heredada de Gemma 2 2B) |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizacion estandar de safetensors (FP16/BF16, INT8, INT4 via GPTQ/AWQ/GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-2b`, un transformer decoder-only con atención por ventanas deslizantes y atención completa alternadas, normalización RMSNorm, activaciones GeGLU y embeddings atados. Gemma 2 2B emplea 26 capas y un vocabulario de 256.000 tokens, con un contexto máximo de 8.192 tokens. El ajuste se realizó mediante LoRA y posteriormente se fusionaron los adaptadores en los pesos base (`lora-merged`), lo que produce un checkpoint denso convencional sin necesidad de cargar adaptadores PEFT por separado.

Los tags `rlcl` y `forgetting` sugieren que el entrenamiento empleó alguna variante de regularización contra el olvido catastrófico, probablemente con datos del dominio "cyber" (el sufijo `s124` podría indicar el paso o la semilla del experimento). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni detalles del algoritmo RLCL. Tampoco se documenta ninguna innovación técnica adicional más allá de la fusión de LoRA.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados de Gemma 2 2B (aunque los idiomas concretos no están declarados).
- Razonamiento de propósito general y respuesta conversacional (tag `conversational`).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Especialización potencial en dominio "cyber" (según el nombre del checkpoint), aunque no se documenta qué tipo de tareas cubre exactamente.
- Soporte de tool calling y function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de comparación frente a `google/gemma-2-2b` para medir la degradación en benchmarks generales (MMLU, GSM8K, HumanEval) tras el ajuste fino en dominio "cyber", permitiendo evaluar la eficacia de la técnica RLCL.
- Experimentos de reproducibilidad académica: al estar los pesos fusionados y disponibles en safetensors, se puede cargar directamente con `transformers` para replicar análisis de interferencia entre dominios.
- Evaluación de técnicas de regularización: comparar curvas de rendimiento entre checkpoints intermedios (`s124` sugiere un paso concreto) para estudiar la dinámica del olvido durante el entrenamiento.
- Fine-tuning posterior como caso base: servir de inicialización para nuevos experimentos de adaptación en dominios específicos, aprovechando que ya incorpora cierta especialización en ciberseguridad.
- Análisis de sesgos y deriva de dominio: estudiar cómo el ajuste en un dominio técnico concreto afecta a la generación en dominios no relacionados (por ejemplo, conversación general o redacción creativa).
- Docencia y formación: usar el modelo como ejemplo práctico en cursos sobre fine-tuning con LoRA, fusión de adaptadores y evaluación de olvido catastrófico.
- Prototipado de asistentes de ciberseguridad de bajo coste: con 2.600 millones de parámetros, puede desplegarse en GPUs de consumo para probar prototipos de Q&A sobre temática "cyber", siempre que se validen antes las capacidades reales del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 5,2 GB solo para pesos, más overhead de activaciones y KV cache (del orden de 1-2 GB adicionales según longitud de contexto).
- VRAM estimada en cuantización INT8: aproximadamente 2,6 GB de pesos.
- VRAM estimada en cuantización INT4 (GPTQ/AWQ/GGUF Q4): aproximadamente 1,5-1,8 GB de pesos.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S o A10G para producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB (FP16 con contexto completo) y en GPUs de 8 GB con cuantización INT4.
- Opciones de despliegue: `transformers` (librería nativa del repo), vLLM, TGI (el tag `text-generation-inference` está presente), llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ronke21/rlcl-gemma-2-2b-cyber-s124` | 2,6 B | 8.192 | No disponible | Gated en HF | Fine-tune experimental con LoRA fusionado |
| `google/gemma-2-2b` | 2,6 B | 8.192 | Gemma Terms of Use | Público en HF | Modelo base original de Google |
| `google/gemma-2-2b-it` | 2,6 B | 8.192 | Gemma Terms of Use | Público en HF | Variante instruction-tuned oficial |
| `Qwen/Qwen2.5-3B` | 3,1 B | 32.768 | Apache 2.0 | Público en HF | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Licencia no especificada en la model card: aunque el modelo base está sujeto a los Gemma Terms of Use, el repositorio no declara licencia propia, lo que genera incertidumbre legal para uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la distribución.
- Sin documentación de idiomas soportados ni de la composición del dataset de entrenamiento.
- Riesgo de alucinación inherente a modelos de 2,6 B parámetros, especialmente en dominios técnicos como ciberseguridad.
- El ajuste en dominio "cyber" puede haber degradado capacidades generales (el propio tag `forgetting` lo sugiere); se recomienda validar rendimiento en tareas generales antes de usar en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora respecto al modelo base.
- Cero descargas y cero likes: no hay señales de validación por parte de la comunidad.
- El nombre del checkpoint (`s124`) sugiere un paso intermedio de entrenamiento, no necesariamente el mejor checkpoint del experimento.
- No se declara soporte de tool calling ni de agentes; no asumir estas capacidades sin verificación empírica.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-2b-cyber-s124
- Modelo base: https://huggingface.co/google/gemma-2-2b
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
