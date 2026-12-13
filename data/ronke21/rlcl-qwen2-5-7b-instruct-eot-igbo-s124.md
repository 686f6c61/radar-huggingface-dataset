# ronke21/rlcl-Qwen2.5-7B-Instruct-eot-igbo-s124

## Resumen

`ronke21/rlcl-Qwen2.5-7B-Instruct-eot-igbo-s124` es un ajuste fino (fine-tune) del modelo Qwen2.5-7B-Instruct de Alibaba, publicado por el usuario ronke21 en Hugging Face. Por la nomenclatura del identificador, se trata de un experimento de "reinforcement learning with continual learning" (rlcl) sobre la tarea de end-of-turn (eot) en igbo, con un checkpoint etiquetado como s124. El repositorio incluye la etiqueta `lora-merged`, lo que indica que los adaptadores LoRA se han fusionado en los pesos base, y `forgetting`, que sugiere que el experimento estudia el olvido catastrófico al especializar el modelo en una tarea concreta.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con 7.615.616.512 parámetros totales según los safetensors publicados, y hereda el contexto nativo de 32.768 tokens de la familia Qwen2.5. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación sobre ajuste fino especializado y sus efectos en el rendimiento general del modelo base.

La información pública disponible es muy limitada: no se especifican licencia, idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. Esta ficha se limita a documentar lo que puede inferirse del identificador, las etiquetas y los metadatos del repositorio, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con adaptadores LoRA fusionados |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct; no verificada en la model card) |
| Tipos de cuantizacion | no disponible en el repo; compatible con cuantizacion estandar de transformers (GPTQ, AWQ, GGUF via conversion) |
| Idiomas soportados | no disponible (el identificador sugiere especializacion en igbo) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Tamano del repo | 15,2 GB |
| Acceso | Restringido (gated) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atención de causalidad estandar, normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba con un corpus multilingue de aproximadamente 18 billones de tokens y posteriormente alineado mediante instrucciones y preferencias humanas.

Sobre esa base, este checkpoint aplica un ajuste fino con LoRA que después se fusiona en los pesos (`lora-merged`). El identificador `eot-igbo-s124` apunta a una tarea de end-of-turn (detección de fin de turno conversacional) en igbo, con un seed o step 124. La etiqueta `forgetting` sugiere que el experimento mide el olvido catastrófico: cuánto degrada la especialización en eot-igbo las capacidades generales del modelo. No se publica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO adicionales. Tampoco se documenta ninguna innovación técnica más allá de la fusión de LoRA.

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, código y matemáticas a nivel del modelo base (potencialmente degradados por el ajuste fino especializado).
- Soporte de tool calling y function calling heredado del modelo base, aunque no verificado tras el fine-tune.
- Capacidades multilingues del modelo base, con especialización declarada en igbo para la tarea eot.
- Modo conversacional multi-turno (pipeline `conversational`).
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Investigación sobre olvido catastrófico: el checkpoint sirve como artefacto para medir cuánto pierde un modelo de 7B al especializarse en una tarea concreta, comparando su rendimiento general frente al Qwen2.5-7B-Instruct original.
- Detección de fin de turno en igbo: uso directo para clasificar o generar el cierre de turno en diálogos en ese idioma, si el formato de entrenamiento lo permite.
- Baseline en experimentos de continual learning: punto de comparación para otras variantes `rlcl` del mismo autor (por ejemplo, otros seeds o idiomas).
- Evaluación de pipelines de fine-tune con LoRA fusionado: permite reproducir el flujo merge → evaluar → comparar frente al base.
- Estudio de degradación multilingue: analizar si la especialización en igbo afecta al rendimiento en otros idiomas del modelo base.
- Prototipado de asistentes conversacionales en igbo: solo si se valida empíricamente que la especialización no ha degradado en exceso la calidad general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 15,3 GB solo para pesos, más overhead de activaciones y KV cache (20-24 GB en la práctica).
- VRAM estimada en cuantización 8 bits: alrededor de 8 GB de pesos, 10-12 GB en total.
- VRAM estimada en cuantización 4 bits: alrededor de 4-5 GB de pesos, 6-8 GB en total.
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para 8 bits; RTX 3060 12 GB o superior para 4 bits.
- Cabe en GPU de consumo con cuantización 4 u 8 bits; en fp16 requiere 24 GB o más.
- Opciones de despliegue: transformers, text-generation-inference (TGI, etiqueta `text-generation-inference`), vLLM, llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rlcl-Qwen2.5-7B-Instruct-eot-igbo-s124 | 7,6 B | 32.768 (heredado) | no disponible | Gated en HF |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Publico |
| Meta-Llama-3.1-8B-Instruct | 8 B | 128.000 | Llama 3.1 Community | Gated |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | Apache 2.0 | Publico |

El modelo solo es comparable en tamano y arquitectura; su especializacion en eot-igbo y la falta de benchmarks publicados impiden una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- No hay model card detallada: se desconoce la licencia, los idiomas exactos y las condiciones de uso comercial.
- El acceso es restringido (gated); es necesario aceptar condiciones en Hugging Face.
- La etiqueta `forgetting` indica que el ajuste fino puede haber degradado capacidades generales del modelo base; no debe asumirse paridad con Qwen2.5-7B-Instruct.
- Riesgo de alucinacion y sesgos heredados del modelo base, no evaluados tras el fine-tune.
- Especializacion estrecha (eot en igbo) que limita su uso como modelo generalista.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad ni de regresion.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Uso en produccion desaconsejado sin una evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-7B-Instruct-eot-igbo-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
