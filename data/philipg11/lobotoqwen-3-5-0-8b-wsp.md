# philipg11/LobotoQwen-3.5-0.8B-WSP

## Resumen

LobotoQwen-3.5-0.8B-WSP es una edicion experimental de pesos (weight-space programming) sobre Qwen/Qwen3.5-0.8B y Qwen/Qwen3.5-0.8B-Base, publicada por el usuario philipg11 dentro del estudio Qwen3.5 Weight-Space Programming Scaling Study (v1.1). No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: es una combinacion aritmetica de tensores entre la version Base y la version Instruct del modelo Qwen3.5 de 0,8B, aplicada con multiplicadores asimetricos por grupo de modulos y sin cambiar la arquitectura ni el numero de parametros.

El modelo conserva la arquitectura original de Qwen3.5 (atencion hibrida con capas DeltaNet de atencion lineal y capas de self-attention completa, ademas de un codificador visual y un modulo MTP), con 873.438.784 parametros en bfloat16. El objetivo declarado es mejorar el rendimiento en modo thinking (razonamiento explicito) en modelos pequenos, donde el estudio reporta la mayor ganancia medida: +7,41 pp de media en cinco benchmarks con thinking activado.

Es relevante como pieza de investigacion reproducible: documenta la receta exacta de edicion de pesos, las metricas con intervalos de confianza y las condiciones de evaluacion, y publica el checkpoint con licencia Apache 2.0. No obstante, su uso en produccion es limitado: el propio autor advierte que la precision bruta en modo thinking sigue por debajo del modo sin thinking en varios benchmarks a 0,8B, y que las mejoras no estan verificadas en cuantizaciones derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 (DeltaNet linear attention + full self-attention), con codificador visual y modulo MTP |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 36.864 tokens en la configuracion de evaluacion (max_model_len); presupuesto de generacion de 32.768 tokens en modo thinking |
| Tipos de cuantizacion | no disponibles en el repo; el autor indica que GGUF/AWQ/MLX no estan cubiertos por las metricas sin evaluacion separada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16 nativo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, una arquitectura hibrida que combina capas de atencion lineal DeltaNet con capas de self-attention completa, e incluye un codificador visual (model.visual.*) y un modulo de prediccion multi-token (mtp.*). La edicion no introduce cambios estructurales: los 168 tensores del codificador visual y del MTP se mantienen identicos bit a bit a la version Instruct y no fueron evaluados.

La receta de edicion se aplica tensor a tensor entre Base e Instruct en float32 y se vuelve a convertir a bfloat16: W_editado = W_base + alpha_g * (W_instruct - W_base). Los multiplicadores son 0,75 para MLP, 0,80 para DeltaNet, 1,10 para self-attention completa y 0,85 para el resto de pesos del modelo de lenguaje. No hay reentrenamiento, ni RLHF/DPO adicional, ni splicing de capas. La evaluacion se realizo con vLLM 0.34.0 en bfloat16, max_model_len=36864, max_tokens=32768, temperature=1.0, top_p=0.95, top_k=20, presence_penalty=1.5 y seed=42, con la regla de puntuacion cap_closure_v1 (una respuesta que agota el limite de 32K o deja la etiqueta think sin cerrar puntua 0).

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking explicito (etiquetas think).
- Razonamiento matematico: mejora medida de +12,50 pp en MATH-500 con thinking activado.
- Codigo: +8,67 pp en HumanEval+ (base+plus) con thinking activado.
- Instrucciones estrictas: +3,65 pp en IFEval oficial (strict) con thinking activado.
- Conocimiento y razonamiento experto: +6,20 pp en MMLU-Pro Fresh y +6,06 pp en GPQA Diamond con thinking activado.
- Procesamiento image-text-to-text por herencia del codificador visual de Qwen3.5, aunque el autor no lo evaluo y lo mantiene intacto.
- Soporte multilingue limitado al ingles segun la model card.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso ni de audio en la informacion disponible.

## Casos de uso

- Investigacion sobre edicion de pesos: el checkpoint sirve como referencia reproducible para estudiar task vectors y aritmetica de tareas en modelos pequenos, con receta, hiperparametros y resultados estadisticos publicados.
- Evaluacion comparativa de modos de razonamiento: permite medir el efecto de activar thinking frente a desactivarlo en un mismo modelo de 0,8B, con datos de referencia ya publicados para MATH-500, IFEval, HumanEval+, MMLU-Pro y GPQA.
- Prototipado de razonamiento matematico en entornos con recursos limitados: con 873 millones de parametros y bfloat16, cabe en GPUs de consumo y permite experimentar con cadenas de razonamiento largas (hasta 32K tokens) sin infraestructura dedicada.
- Generacion de codigo asistida en fase de experimentacion: la mejora de +8,67 pp en HumanEval+ con thinking lo hace util para prototipos de autocompletado o generacion de funciones, siempre con validacion humana.
- Analisis de perplexity y modelado de lenguaje: la reduccion de perplexity en WikiText-2 (21,93 a 19,34, -11,82%) lo hace adecuado para experimentos de evaluacion de calidad de lenguaje en ingles.
- Docencia y divulgacion: permite ilustrar de forma practica que es un task vector y como se combinan pesos entre checkpoints Base e Instruct sin reentrenar.
- Pruebas de robustez de decodificacion: util para estudiar bucles de repeticion y el efecto de los parametros de muestreo en modelos pequenos con modo thinking.

## Benchmarks y rendimiento

Evaluacion generativa con thinking OFF frente a thinking ON (presupuesto de 32.768 tokens, vLLM 0.34.0, seed 42):

| Benchmark (n) | Thinking OFF (Inst → Edit, delta) | Thinking ON (Inst → Edit, delta) | Interaccion de modo (on - off) |
|---|---|---|---|
| MATH-500 (480) | 51,9% → 48,8% (-3,12 pp) | 18,5% → 31,0% (+12,50 pp, Holm) | +15,62 pp (Holm) |
| IFEval oficial strict (521) | 48,2% → 50,1% (+1,92 pp) | 56,0% → 59,7% (+3,65 pp) | +1,73 pp |
| HumanEval+ base+plus (150) | 16,0% → 17,3% (+1,33 pp) | 14,0% → 22,7% (+8,67 pp) | +7,33 pp |
| MMLU-Pro Fresh (500) | 34,8% → 37,4% (+2,60 pp) | 19,8% → 26,0% (+6,20 pp, Holm) | +3,60 pp |
| GPQA Diamond (198) | 29,3% → 28,8% (-0,51 pp) | 4,5% → 10,6% (+6,06 pp) | +6,57 pp |
| Media equiponderada 5 benchmarks | +0,44 pp [-2,02, +2,88] | +7,41 pp [+5,29, +9,62] | +6,97 pp [+3,81, +10,24] |
| Media ponderada por item (n=1.849) | +0,49 pp [-1,84, +2,81] | +7,30 pp [+5,30, +9,36] | +6,81 pp [+3,84, +9,90] |

Resultados preregistrados de completado y modelado de lenguaje (v3_preregistered, MLX):

| Metrica | Inst | Edit | Delta |
|---|---|---|---|
| Precision en completado fresh, 5 benchmarks (n=2.498) | 33,19% | 34,87% | +1,68 pp (IC 95% [+0,84, +2,56], p_holm = 0,000474) |
| Perplexity WikiText-2 (100 fragmentos de 512 tokens) | 21,93 | 19,34 | -11,82% (mejora en 100/100 fragmentos) |

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 1,75 GB solo para pesos (873 millones de parametros), mas memoria para KV cache y activaciones; con contexto de 36.864 tokens el consumo crece de forma significativa.
- GPU de datacenter usadas en la evaluacion: A100 y H100 (checkpoint canonico evaluado en ambas, segun la model card).
- GPU de consumo: el modelo cabe en tarjetas con 8 GB o mas en bfloat16 para contextos moderados; con contexto completo de 32K conviene 16 GB o mas.
- Opciones de despliegue: vLLM 0.34.0 es la via recomendada por el autor (con language_model_only=True y max_model_len=36864); transformers con AutoTokenizer y AutoModel tambien es compatible. El autor advierte que GGUF, AWQ y MLX no estan cubiertos por las metricas sin evaluacion separada.
- Parametros de muestreo recomendados: temperature=1.0, top_p=0.95, top_k=20, presence_penalty=1.5; la decodificacion greedy (temperature=0.0) provoca bucles de repeticion severos en modo thinking.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LobotoQwen-3.5-0.8B-WSP | 873 M | 36.864 tokens (eval.) | Apache 2.0 | Edicion de pesos experimental; mejoras medidas solo en bfloat16 |
| Qwen/Qwen3.5-0.8B (Instruct) | 873 M (aprox.) | no disponible | Apache 2.0 | Modelo base de referencia; el edit parte de sus pesos |
| Qwen/Qwen3.5-0.8B-Base | 873 M (aprox.) | no disponible | Apache 2.0 | Checkpoint preentrenado usado como origen del task vector |
| Alternativas de 0,5-1B (p. ej. Qwen2.5-0.5B, Llama-3.2-1B) | 0,5-1,2 B | 32K-128K segun modelo | Apache 2.0 / Llama | No comparadas en el estudio; datos no disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- El propio autor senala que la precision bruta en modo thinking a 0,8B sigue por debajo del modo sin thinking en varios benchmarks, porque el modelo agota con frecuencia el limite de 32K tokens (por ejemplo, 327 de 480 casos en MATH-500 con el edit).
- Las mejoras no estan verificadas en cuantizaciones derivadas (GGUF, AWQ, MLX); las afirmaciones de rendimiento solo cubren el checkpoint bfloat16 con fingerprint ccdbd16d5d3ea0dd80443603.
- El codificador visual y el modulo MTP se mantienen intactos y no fueron evaluados; no hay garantia de comportamiento en tareas multimodal.
- La decodificacion greedy provoca bucles de repeticion severos en modo thinking; es obligatorio usar los parametros de muestreo recomendados.
- Idioma limitado al ingles segun la model card; no se documenta soporte multilingue.
- Los intervalos de confianza son nominales al 95% con una unica semilla estocastica (seed 42); la variabilidad entre semillas no esta cuantificada.
- Riesgo de alucinacion inherente a un modelo de 0,8B, especialmente en GPQA Diamond (10,6% con thinking) y en tareas de conocimiento experto.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- Aunque la licencia es Apache 2.0, el uso comercial de un checkpoint experimental con rendimiento no validado en cuantizaciones requiere evaluacion propia previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/philipg11/LobotoQwen-3.5-0.8B-WSP
- Modelo base Instruct: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base preentrenado: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Estudio de escalado (release v1.1): https://github.com/phillyg17/qwen35-wsp-scaling/releases/tag/v1.1
- Resumen de evaluacion thinking: https://github.com/phillyg17/qwen35-wsp-scaling/blob/v1.1/results/v4_thinking/V4_THINKING_SUMMARY.md
- Resumen parte 2: https://github.com/phillyg17/qwen35-wsp-scaling/blob/v1.1/results/v4_thinking/V4_PART2_SUMMARY.md
