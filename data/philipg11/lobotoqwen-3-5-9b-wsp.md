# philipg11/LobotoQwen-3.5-9B-WSP

## Resumen

LobotoQwen-3.5-9B-WSP es una edición experimental de pesos del modelo Qwen/Qwen3.5-9B (y su variante Base), publicada por el usuario philipg11 dentro del estudio de escalado "Qwen3.5 Weight-Space Programming Scaling Study (v1.1)". No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: es una edición de espacio de pesos (weight-space programming) que aplica vectores de tarea con multiplicadores asimétricos por módulo, preservando la arquitectura y el número de parámetros (9.653.104.368 parámetros en BF16).

La receta parte de la diferencia entre los pesos Base e Instruct de Qwen3.5-9B y la reescala por grupos de tensores: MLP a 0,75, atención lineal DeltaNet a 0,80, self-attention completa a 1,10 y el resto de pesos del LM a 0,85. El codificador visual y el módulo MTP se mantienen idénticos al Instruct. El objetivo declarado es investigar si una edición dirigida de pesos puede mejorar tareas concretas (razonamiento con thinking, código, instrucciones) sin reentrenamiento.

Es relevante ahora como artefacto de investigación reproducible: publica resultados con corrección estadística (Holm-Bonferroni), intervalos de confianza emparejados por ítem y un conjunto de benchmarks generativos. A 9B los resultados son mixtos y ningún resultado individual sobrevive a la corrección de Holm; el efecto más consistente es la reducción de tokens de salida en modo thinking (13–23%) y la mejora en HumanEval+ con thinking activado (+5,33 pp).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (atención lineal DeltaNet + self-attention completa), multimodal image-text-to-text |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; la evaluación usa `max_model_len=36864` y presupuesto de generación de 32768 tokens |
| Tipos de cuantización | no disponible (los derivados GGUF/AWQ/MLX no están cubiertos por las afirmaciones de benchmark) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 canónico) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B: un transformer híbrido que combina capas de atención lineal DeltaNet (`*linear_attn.*`, 216 tensores) con capas de self-attention completa (`*self_attn.*`, 48 tensores), más bloques MLP (96 tensores), embeddings, normas y LM head (67 tensores), y un codificador visual junto con un módulo MTP (348 tensores). No hay reentrenamiento, ni splicing de capas, ni cambio en el recuento de parámetros.

La edición se aplica tensor a tensor con la fórmula W_editado = W_base + α_g · (W_instruct − W_base), calculada en float32 y devuelta a bfloat16. Los multiplicadores por grupo son 0,75 para MLP, 0,80 para DeltaNet, 1,10 para self-attention y 0,85 para el resto, mientras que el codificador visual y MTP quedan intactos (α = 1,00, no evaluados). No se documenta en la información disponible ningún proceso de RLHF, DPO ni composición de dataset de entrenamiento, ya que no hay entrenamiento implicado. La innovación técnica es precisamente el método de edición de pesos con escalado medido y validación estadística.

## Capacidades

- Generación de texto y razonamiento en modo thinking (traza de razonamiento explícita con etiquetas think) y modo sin thinking.
- Generación de código: 90,7% Pass@1 en HumanEval+ con thinking activado.
- Matemáticas: 97,9% en MATH-500 sin thinking, 97,3% con thinking.
- Seguimiento de instrucciones estrictas: 91,9% en IFEval oficial (strict) con thinking.
- Razonamiento científico de nivel graduate: 70,7% en GPQA Diamond con thinking.
- Capacidad multimodal image-text-to-text heredada de Qwen3.5-9B (codificador visual intacto, no evaluado en este estudio).
- Soporte multilingüe: limitado a inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación en edición de pesos y vectores de tarea: sirve como checkpoint de referencia para reproducir el estudio de escalado y comparar recetas de edición por módulo antes de aplicar la técnica a modelos mayores.
- Generación de código en pipelines con thinking: con 90,7% Pass@1 en HumanEval+ y 0/150 cap hits, es adecuado para tareas de síntesis de código donde se tolera latencia de razonamiento y se quiere reducir el consumo de tokens de salida (15,8% menos en esta tarea).
- Razonamiento matemático de alta precisión: MATH-500 en torno al 97% en ambos modos lo hace útil para verificación simbólica y resolución de problemas paso a paso, con la ventaja de trazas más cortas.
- Cumplimiento estricto de instrucciones: IFEval strict al 91,9% con thinking y reducción de cap hits de 9 a 4, útil en sistemas de extracción estructurada y formateo condicionado.
- Evaluación comparativa de checkpoints: al publicar intervalos de confianza y corrección Holm, es un buen sujeto para estudiar la significancia estadística en benchmarks generativos con presupuesto de tokens fijo.
- Estudio de eficiencia en decoding: la reducción de 13–23% en tokens de salida con thinking permite medir el impacto en coste y latencia de servir modelos de razonamiento a escala.
- Análisis de regresiones por modo: útil para investigar por qué GPQA sin thinking cae 6,57 pp mientras con thinking sube 4,55 pp, informando decisiones de enrutado entre modos.

## Benchmarks y rendimiento

Evaluación generativa con vLLM 0.34.0, bfloat16, `max_model_len=36864`, `max_tokens=32768`, temperatura 1.0, top_p 0.95, top_k 20, presence_penalty 1.5, seed 42. Regla de puntuación `cap_closure_v1`: respuestas que alcanzan el cap de 32K o dejan la etiqueta think sin cerrar puntúan 0.

| Benchmark (n) | Thinking OFF (Inst → Edit, Δ) | Thinking ON (Inst → Edit, Δ) | Cap hits ON (Inst → Edit) | Tokens salida ON (%Δ) |
|---|---|---|---|---|
| MATH-500 (480) | 97,7% → 97,9% (+0,21 pp) | 97,5% → 97,3% (−0,21 pp) | 11 → 11 | −17,6% |
| IFEval strict (521) | 82,0% → 83,5% (+1,54 pp) | 90,8% → 91,9% (+1,15 pp) | 9 → 4 | −16,5% |
| HumanEval+ (150) | 83,3% → 79,3% (−4,00 pp) | 85,3% → 90,7% (+5,33 pp) | 0 → 0 | −15,8% |
| MMLU-Pro Fresh (500) | 78,4% → 78,8% (+0,40 pp) | 80,6% → 78,8% (−1,80 pp) | 20 → 10 | −23,3% |
| GPQA Diamond (198) | 78,3% → 71,7% (−6,57 pp) | 66,2% → 70,7% (+4,55 pp) | 49 → 33 | −13,6% |
| Media 5 benchmarks (equal-weight) | −1,68 pp [−3,45; +0,04] | +1,80 pp [+0,14; +3,55] | — | — |
| Media ponderada por ítem (n=1.849) | −0,43 pp [−1,84; +0,97] | +0,70 pp [−0,59; +2,00] | — | — |

Resultados adicionales (Parte 1, preregistrado, MLX): precisión en 5 benchmarks frescos (n=2.498) de 56,65% → 56,41% (−0,24 pp, IC 95% [−0,92; +0,40], p_holm = 0,5614); perplejidad WikiText-2 (100 chunks de 512 tokens) de 10,12 → 9,14 (−9,65%, mejora en 100/100 chunks). Ningún resultado individual sobrevive a la corrección Holm-Bonferroni.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 19,3 GB de pesos más overhead de activaciones y KV cache; con contexto de 32K se recomienda al menos 40–48 GB en GPU.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación con contexto completo; en consumer, RTX 4090 (24 GB) solo en cuantización reducida, no cubierta por los benchmarks del autor.
- No cabe en consumer GPU en BF16 con contexto largo; requiere cuantización (GGUF/AWQ/MLX) y reevaluación independiente.
- Despliegue: vLLM 0.34.0 recomendado (el autor usa `language_model_only=True`); transformers como alternativa. llama.cpp/Ollama viables solo con derivados cuantizados no validados.
- Latencia y throughput: no disponibles de forma directa; la reducción de 13–23% en tokens de salida con thinking implica menor coste de decoding respecto al Instruct equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LobotoQwen-3.5-9B-WSP | 9,65B | no disponible (eval. 36.864) | apache-2.0 | Edición de pesos; +1,80 pp media thinking ON |
| Qwen/Qwen3.5-9B (Instruct) | 9B | no disponible | apache-2.0 (según base) | Modelo de referencia; base de todos los deltas |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | apache-2.0 (según base) | Punto de partida del vector de tarea Base→Instruct |

No se dispone en la información proporcionada de comparaciones con otros modelos de 9B de la misma categoría (p. ej. Llama, Gemma o Mistral) con datos de benchmark medidos bajo el mismo protocolo.

## Limitaciones y advertencias

- Resultados mixtos a 9B: ningún resultado individual sobrevive a la corrección Holm-Bonferroni; la media equal-weight thinking ON (+1,80 pp) tiene IC inferior apenas por encima de cero.
- Regresiones claras: GPQA sin thinking cae 6,57 pp y MMLU-Pro con thinking cae 1,80 pp; HumanEval+ sin thinking cae 4,00 pp.
- Sensibilidad al modo: la interacción thinking on/off es de +11,11 pp en GPQA y +9,33 pp en HumanEval+, lo que exige enrutado cuidadoso por tarea.
- Decodificación greedy (temperatura 0.0) provoca bucles de repetición severos en modo thinking; hay que usar los parámetros de muestreo oficiales de Qwen3.5.
- Las afirmaciones de benchmark solo cubren el checkpoint BF16 canónico (fingerprint 29dff7cd03cfd527e802a720); los derivados cuantizados no están validados.
- Codificador visual y MTP intactos y no evaluados: las capacidades multimodales no están verificadas.
- Idioma: solo inglés declarado; no hay evidencia de rendimiento multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible; tratar como variante de investigación, no como modelo de producción.
- Publicado con 0 descargas y 0 likes en el momento de la consulta: sin validación independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/philipg11/LobotoQwen-3.5-9B-WSP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base (Base): https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Estudio de escalado (release v1.1): https://github.com/phillyg17/qwen35-wsp-scaling/releases/tag/v1.1
- Repositorio del estudio: https://github.com/phillyg17/qwen35-wsp-scaling
- Resumen thinking (V4): https://github.com/phillyg17/qwen35-wsp-scaling/blob/v1.1/results/v4_thinking/V4_THINKING_SUMMARY.md
- Resumen parte 2 (V4): https://github.com/phillyg17/qwen35-wsp-scaling/blob/v1.1/results/v4_thinking/V4_PART2_SUMMARY.md
