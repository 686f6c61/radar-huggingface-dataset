# Sunny8804/slm-125m-bio-raft

## Resumen

`slm-125m-bio-raft` es un modelo de lenguaje de 125,8 millones de parámetros desarrollado por el usuario Sunny8804, especializado en respuesta a preguntas biomédicas ancladas a contexto (grounded context QA). Se trata de un ajuste fino con la técnica RAFT (Retrieval-Augmented Fine-Tuning) sobre el checkpoint SFT de la misma familia (`slm-125m-bio-sft`), que a su vez parte de un modelo base entrenado desde cero con 1,63 mil millones de tokens de dominio biomédico.

El modelo está entrenado para localizar un pasaje dorado (golden) entre tres distractores biomédicos difíciles y para abstenerse de responder cuando no existe pasaje dorado. Es relevante como pieza de investigación y demostración de ingeniería: evalúa sistemáticamente distintas variantes de alineamiento (base, SFT, DPO, GRPO, RLAIF y RAFT) sobre un pool de evaluación disjunto, con coste total de proyecto de 23,33 dólares en Modal.

La arquitectura es Llama (transformers, safetensors), con 125.848.320 parámetros totales, licencia Apache 2.0 y soporte exclusivo de inglés. No es un modelo para producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia Llama, `model_type: llama`) |
| Parametros totales | 125.848.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `bfloat16` según el ejemplo de uso) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo Llama con 125,8 millones de parámetros, inicializado desde `Sunny8804/slm-125m-bio-sft` (que deriva de `slm-125m-bio-base`, un base pretrain de 2 épocas sobre 1,63 mil millones de tokens y 3,26 mil millones de tokens vistos, con `val_ppl=14.48`). No hay innovaciones de arquitectura declaradas: se trata de un ajuste fino de un modelo denso estándar.

El entrenamiento RAFT emplea 11.627 registros (11.045 de entrenamiento y 582 de validación), cada uno con un pasaje dorado y tres distractores duros (similitud Jaccard por palabras inferior a 0,75, con colocación uniforme en las ranuras). El 18,94 % de los ejemplos son de negativa (sin pasaje dorado): un 10 % por descarte aleatorio y aproximadamente un 9,99 % heredado de filas sin respuesta. Se entrenó con DDP sobre 4×H100 durante 2 épocas (346 pasos), con `lr=2e-5`, alcanzando `val_loss=1.2303` y `val_ppl=3.422`. El gasto de entrenamiento en GPU fue de 0,266 dólares (0,51 dólares facturados).

## Capacidades

- Generación de texto en inglés orientada a QA biomédico anclado a contexto.
- Localización del pasaje dorado entre distractores: identifica la evidencia relevante frente a tres distractores difíciles.
- Abstención ante preguntas sin respuesta: recall de rechazo de 0,925 en el conjunto de evaluación.
- Seguimiento de formato de chat con plantilla basada en etiquetas especiales (`<|bos|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|eos|>`).
- Respuestas cortas: longitud media de salida de 15,1 tokens en evaluación.
- No dispone de tool calling, visión, audio ni modo de razonamiento explícito según la información disponible.

## Casos de uso

- QA biomédico anclado a contexto: dado un fragmento de literatura y una pregunta, el modelo extrae la respuesta apoyándose solo en el contexto, gracias a su entrenamiento específico con un pasaje dorado y tres distractores.
- Investigación en pipelines RAG: sirve como banco de pruebas de bajo coste para medir robustez ante distractores y tasa de abstención antes de escalar a modelos mayores.
- Filtrado de evidencia en recuperación: el modelo puede clasificar implícitamente qué pasaje responde a una consulta biomédica, útil como re-ranker ligero en pipelines de recuperación.
- Evaluación comparativa de técnicas de alineamiento: la familia de seis checkpoints (base, SFT, DPO, GRPO, RLAIF, RAFT) permite estudiar el impacto de cada método con protocolos idénticos y coste mínimo.
- Prototipado educativo: con 125,8 millones de parámetros, cabe en GPU de consumo y permite demostrar el ciclo completo pretrain → SFT → RL → RAFT sin infraestructura de gran escala.
- Investigación sobre abstención y calibración: su tasa de negativas del 18,94 % en entrenamiento lo convierte en un caso de estudio para distinguir respuestas correctas de rechazos.

## Benchmarks y rendimiento

Evaluación completa sobre un pool disjunto (`n=240`), con un juez Gemini con posiciones intercambiadas y `n=60` pares frente al SFT:

| Modelo | PPL val compartido | Grounding numérico % (n) | Rechazo P / R / F1 | Tok salida medio | Win rate vs SFT (±95% CI) |
|---|---:|---:|---:|---:|---:|
| `slm-125m-bio-base` | 23,813 | 72,29 % (16) | 0,000 / 0,000 / 0,000 | 107,8 | 10,0 % ± 5,1 % (significativamente peor) |
| `slm-125m-bio-sft` | 28,929 | 97,69 % (36) | 0,931 / 0,900 / 0,915 | 15,0 | Baseline |
| `slm-125m-bio-dpo` | 28,930 | 97,69 % (36) | 0,900 / 0,900 / 0,900 | 15,0 | 50,0 % ± 2,3 % (n.s.) |
| `slm-125m-bio-grpo` | 28,915 | 96,08 % (34) | 0,923 / 0,900 / 0,911 | 15,4 | 50,8 % ± 1,6 % (n.s.) |
| `slm-125m-bio-rlaif` | 28,925 | 97,47 % (33) | 0,878 / 0,900 / 0,889 | 15,2 | 52,5 % ± 3,6 % (n.s.) |
| `slm-125m-bio-raft` | **28,379** | 93,14 % (34) | 0,841 / **0,925** / 0,881 | 15,1 | 51,7 % ± 4,0 % (n.s.) |

RAFT obtiene el mayor recall de rechazo (0,925) y la menor PPL de validación tras el ajuste (28,379), a cambio de una precisión de rechazo algo menor (0,841) y un grounding numérico inferior (93,14 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 125,8 millones de parámetros en `bfloat16` y mapa de dispositivos automático, el peso ronda unos 0,25 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no hay recomendación oficial; el checkpoint se entrenó con 4×H100 y se evaluó en 1×H100.
- GPU de consumo: cabe en GPUs consumer (el tamaño del repositorio es de 0,3 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (ejemplo oficial), compatible con text-generation-inference y endpoints; no se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: en 1×H100 con `batch=1, seq=128, gen=64`, los seis checkpoints están limitados por Python y lanzamiento de kernels, con aproximadamente 190–209 tokens/s y `kv_speedup_x` de 0,98–1,00×.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo R / F1 | PPL val | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `slm-125m-bio-raft` | 125,8 M | no disponible | 0,925 / 0,881 | 28,379 | Apache 2.0 | Hugging Face |
| `slm-125m-bio-sft` | 125,8 M | no disponible | 0,900 / 0,915 | 28,929 | Apache 2.0 | Hugging Face |
| `slm-125m-bio-dpo` | 125,8 M | no disponible | 0,900 / 0,900 | 28,930 | Apache 2.0 | Hugging Face |
| `slm-125m-bio-grpo` | 125,8 M | no disponible | 0,900 / 0,911 | 28,915 | Apache 2.0 | Hugging Face |
| `slm-125m-bio-rlaif` | 125,8 M | no disponible | 0,900 / 0,889 | 28,925 | Apache 2.0 | Hugging Face |
| `slm-125m-bio-base` | 125,8 M | no disponible | 0,000 / 0,000 | 23,813 | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos externos a la familia en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado explícitamente como "Research & Engineering Showcase — Not Medical Advice": puede alucinar hechos, dosis o mecanismos; nunca debe usarse en decisiones clínicas o médicas.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Taxa de alineamiento (alignment tax): la PPL de validación empeora de 23,813 (base) a 28,379–28,930 tras adaptarse a respuestas cortas de chat.
- Deltas pequeños en RL: las variantes DPO, GRPO y RLAIF producen 54–59 empates de 60 pares frente a SFT y ninguna cruza significación estadística frente al 50 % con `n=60`.
- Menor grounding numérico en RAFT (93,14 %) y menor precisión de rechazo (0,841) respecto a SFT.
- Las evaluaciones con múltiples documentos distractores siguen pendientes ("future work").
- Contexto máximo no documentado: el ejemplo de uso y los benchmarks trabajan con secuencias cortas (seq=128), por lo que no hay garantías de comportamiento en contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias clínicas del autor siguen aplicando y el modelo no está validado para producción médica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunny8804/slm-125m-bio-raft
- Modelo base: https://huggingface.co/Sunny8804/slm-125m-bio-base
- Checkpoint SFT: https://huggingface.co/Sunny8804/slm-125m-bio-sft
- Variante DPO: https://huggingface.co/Sunny8804/slm-125m-bio-dpo
- Variante GRPO: https://huggingface.co/Sunny8804/slm-125m-bio-grpo
- Variante RLAIF: https://huggingface.co/Sunny8804/slm-125m-bio-rlaif
