# philipg11/LobotoQwen-3.5-2B-WSP

## Resumen

LobotoQwen-3.5-2B-WSP es una edicion experimental de los pesos de Qwen/Qwen3.5-2B y Qwen/Qwen3.5-2B-Base realizada por el autor philipg11 mediante tecnicas de programacion en el espacio de pesos (weight-space programming), sin reentrenamiento, sin empalme de capas y sin cambios en el numero de parametros. El modelo conserva la arquitectura original de Qwen3.5 (2.274.069.824 parametros en bfloat16) y aplica una combinacion asimetrica por modulos de los vectores de tarea derivados de la diferencia entre las versiones Base e Instruct.

La motivacion es el estudio de escalado Qwen3.5 Weight-Space Programming Scaling Study (v1.1), que investiga si una edicion quirurgica de pesos puede mejorar el razonamiento con modo thinking activado en modelos pequenos. En el tamano de 2B, la edicion reporta ganancias estadisticamente significativas (correccion Holm-Bonferroni) en MATH-500 (+12,29 pp), MMLU-Pro Fresh (+6,20 pp) y GPQA Diamond (+11,62 pp) con thinking ON, elevando la media de cinco benchmarks en +6,48 pp.

Es relevante ahora porque demuestra que la aritmetica de tareas aplicada de forma selectiva por grupos de modulos puede alterar el equilibrio entre modos de razonamiento (thinking ON frente a OFF) sin coste de reentrenamiento, un resultado de interes para investigadores que exploran tecnicas de post-entrenamiento de bajo coste. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 con DeltaNet (linear attention) y self-attention completa, mas encoder visual y modulo MTP |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 36.864 tokens configurados en evaluacion (max_model_len=36864); ventana nativa de Qwen3.5-2B no disponible |
| Tipos de cuantizacion | no se han evaluado derivados cuantizados (GGUF/AWQ/MLX) segun la model card; pesos canonicos en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, una arquitectura hibrida que combina capas de DeltaNet (linear attention) con capas de self-attention completa, ademas de un encoder visual y un modulo MTP (multi-token prediction). No hay reentrenamiento: la edicion se aplica sobre los tensores del modelo de lenguaje mediante la formula W_editado,k = W_base,k + alpha_g * (W_instruct,k - W_base,k), calculada en float32 y devuelta a bfloat16.

Los multiplicadores alpha_g son asimetricos por grupo de modulos: MLP 0,75 (acerca un 25% hacia Base), DeltaNet linear attention 0,80 (acerca un 20% hacia Base), self-attention completa 1,10 (extiende el delta Base→Instruct un 10%), resto de pesos del LM 0,85, y encoder visual y MTP 1,00 (intactos, no evaluados). Se emparejaron todos los tensores (0 sin emparejar). La receta se mantiene congelada en todos los tamanos del estudio. No se documentan datos de entrenamiento adicionales ni fases de RLHF/DPO porque no hay entrenamiento implicado.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking (etiquetas think) activable.
- Razonamiento matematico: mejoras medidas en MATH-500 con thinking ON.
- Razonamiento cientifico de nivel avanzado: mejoras en GPQA Diamond y MMLU-Pro.
- Generacion de codigo: evaluado en HumanEval+ con mejora de +4,00 pp con thinking ON.
- Seguimiento de instrucciones estrictas: evaluado con IFEval oficial estricto (ligero descenso con thinking ON).
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado en los tags), aunque el encoder visual se mantiene intacto y no fue evaluado.
- Soporte multilingue limitado al ingles segun la model card.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta comportamiento agentico especifico mas alla del razonamiento multi-paso del modo thinking.

## Casos de uso

- Investigacion en edicion de pesos: servir como punto de partida reproducible para estudiar la aritmetica de tareas y el equilibrio thinking ON/OFF en modelos de 2B, comparando contra el Instruct original con los mismos parametros de muestreo.
- Razonamiento matematico asistido: usar el modelo con thinking ON y presupuesto de 32K tokens para resolver problemas de competicion tipo MATH-500, donde la edicion reduce los abandonos por tope de tokens (de 174 a 111).
- Evaluacion de QA cientifico: emplear GPQA Diamond como banco para medir el efecto de la edicion en preguntas de nivel doctorado, con una mejora de +11,62 pp con thinking ON.
- Generacion de codigo en pipelines de evaluacion: integrar HumanEval+ como test de regresion al comparar checkpoints editados frente al Instruct base, dado el +4,00 pp observado con thinking ON.
- Docencia e investigacion sobre post-entrenamiento de bajo coste: demostrar en clase o en articulos como una edicion de pesos sin reentrenamiento altera el rendimiento por modo de razonamiento, con intervalos de confianza documentados.
- Clasificacion y respuesta a preguntas de conocimiento general: usar MMLU-Pro Fresh como tarea de referencia para validar la ganancia de +6,20 pp con thinking ON antes de desplegar variantes en produccion.
- Experimentos de perplexity y modelado de lenguaje: replicar la mejora de WikiText-2 (15,45 → 14,12) como control de calidad de la edicion.

## Benchmarks y rendimiento

Evaluacion generativa con vLLM 0.34.0 (bfloat16, max_model_len=36864, max_tokens=32768, temperature=1.0, top_p=0.95, top_k=20, presence_penalty=1.5, seed=42). Bajo la regla cap_closure_v1, las respuestas que alcanzan el tope de 32K tokens o dejan la etiqueta think sin cerrar puntuan 0.

| Benchmark (n) | Thinking OFF (Inst → Edit, Δ) | Thinking ON (Inst → Edit, Δ) | Interaccion de modo |
|---|---|---|---|
| MATH-500 (480) | 80,4% → 81,2% (+0,83 pp) | 63,3% → 75,6% (+12,29 pp)* | +11,46 pp* |
| IFEval oficial estricto (521) | 63,3% → 62,8% (-0,58 pp) | 80,8% → 79,1% (-1,73 pp) | -1,15 pp |
| HumanEval+ (150) | 41,3% → 41,3% (+0,00 pp) | 55,3% → 59,3% (+4,00 pp) | +4,00 pp |
| MMLU-Pro Fresh (500) | 57,0% → 58,6% (+1,60 pp) | 50,2% → 56,4% (+6,20 pp)* | +4,60 pp |
| GPQA Diamond (198) | 49,0% → 50,0% (+1,01 pp) | 21,7% → 33,3% (+11,62 pp)* | +10,61 pp |
| Media equiponderada 5 benchmarks | +0,57 pp [-1,87, +2,96] | +6,48 pp [+4,03, +8,95] | +5,90 pp [+2,52, +9,35] |
| Media ponderada por item (n=1.849) | +0,59 pp [-1,51, +2,65] | +5,95 pp [+4,00, +7,90] | +5,35 pp [+2,49, +8,27] |

*Sobrevive a la correccion Holm-Bonferroni (alpha=0,05). Intervalos al 95% por bootstrap de items emparejados (10.000 remuestreos, semilla 42).

Resultados adicionales (Parte 1, preregistrado, MLX): exactitud media en cinco benchmarks frescos (n=2.498) de 40,47% a 42,47% (+2,00 pp, IC95% [+1,20, +2,84], p_holm=1,2e-05); perplexity en WikiText-2 de 15,45 a 14,12 (-8,62%, mejora en 100/100 fragmentos).

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 4,5 GB para los pesos (repo de 4,6 GB) mas overhead de activaciones y cache KV; con contexto de 32K tokens el consumo crece de forma significativa.
- GPU recomendadas para evaluacion: A100 y H100 (configuracion usada en el estudio); el modelo cabe en GPUs de consumo con suficiente VRAM (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en bfloat16, aunque el contexto largo limita el margen.
- Despliegue recomendado: vLLM 0.34.0 con `--language-model-only` y `max_model_len=36864`; transformers tambien es compatible (library_name declarado).
- No hay datos publicados de latencia ni throughput; la model card solo documenta el cambio en tokens de salida medios con thinking ON (MATH-500 -17,9%, MMLU-Pro -15,6%, HumanEval+ +22,9%).
- Los derivados cuantizados (GGUF, AWQ, MLX) no estan cubiertos por las afirmaciones de rendimiento sin evaluacion separada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LobotoQwen-3.5-2B-WSP | 2,27B | 36.864 configurado en evaluacion | Apache 2.0 | Edicion de pesos, thinking ON mejorado |
| Qwen/Qwen3.5-2B (Instruct) | 2,27B | no disponible | Apache 2.0 | Modelo base de referencia; el edit mejora thinking ON y empeora IFEval con thinking ON |
| Qwen/Qwen3.5-2B-Base | 2,27B | no disponible | Apache 2.0 | Fuente del vector de tarea; sin ajuste instruct |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada para otros modelos de 2B; la comparativa se limita a las variantes Qwen3.5 del propio estudio.

## Limitaciones y advertencias

- Modelo experimental de investigacion: las ganancias dependen del modo thinking y no se trasladan a thinking OFF (media de +0,57 pp, no significativa).
- IFEval estricto empeora con thinking ON (-1,73 pp) y aumentan los abandonos por tope de tokens (de 21 a 29); no recomendado para tareas de seguimiento estricto de instrucciones en ese modo.
- Solo idioma ingles declarado; sin soporte multilingue verificado.
- El encoder visual y el modulo MTP se mantienen intactos y no fueron evaluados: las capacidades de vision no estan validadas.
- Las afirmaciones de rendimiento solo cubren el checkpoint bfloat16 canonico (fingerprint 2905c4c35f46b3a599c0df6c); cuantizaciones GGUF/AWQ/MLX requieren evaluacion propia.
- Decodificacion greedy (temperature=0.0) provoca bucles de repeticion severos en modo thinking; es obligatorio usar los parametros de muestreo oficiales (presence_penalty=1.5, temperature=1.0, top_p=0.95, top_k=20).
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplican los sesgos heredados de Qwen3.5-2B.
- Sin datos publicados de licencia para uso comercial mas alla de Apache 2.0; verificar terminos del modelo base.
- Ausencia de soporte documentado de tool calling y de comportamiento agentico verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipg11/LobotoQwen-3.5-2B-WSP
- Modelo base Instruct: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Estudio de escalado (release v1.1): https://github.com/phillyg17/qwen35-wsp-scaling/releases/tag/v1.1
- Resumen de resultados thinking: https://github.com/phillyg17/qwen35-wsp-scaling/blob/v1.1/results/v4_thinking/V4_THINKING_SUMMARY.md
- Resumen Parte 2: https://github.com/phillyg17/qwen35-wsp-scaling/blob/v1.1/results/v4_thinking/V4_PART2_SUMMARY.md
