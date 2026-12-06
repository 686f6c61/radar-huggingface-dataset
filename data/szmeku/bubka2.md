# szmeku/bubka2

## Resumen

bubka2 (también etiquetado como bubka2_daisy_orth) es un modelo de lenguaje de 27.781 millones de parámetros construido por szmeku mediante fusión de pesos (weight merging) sin entrenamiento adicional. Parte de Qwen/Qwen3.8-27B como base e incorpora, por un lado, la variante bubka1 (un merge TSV-M por bandas de profundidad) y, por otro, el delta de RL puro de RadixArk/DaisyRose-27B aplicado a rango completo. Sobre ese resultado se acopla el adaptador recurrente Looped-Qwen3.8-27B v3.1, que introduce profundidad recurrente en inferencia.

La relevancia técnica del modelo está en su metodología: verifica la ortogonalidad pitagórica de los deltas de pesos (coseno global de 0,000140, unos 89,992 grados) y demuestra que sumar los deltas de forma lineal a rango completo apenas introduce interferencia entre términos. El autor reporta mejoras de perplejidad y de tareas resueltas frente a la base, aunque con paridad estadística frente a bubka1 en la mayoría de benchmarks.

El modelo se distribuye en BF16 con licencia Apache 2.0 y está pensado para investigación en técnicas de merging, transformers recurrentes por profundidad y razonamiento/código. La model card reconoce explícitamente varias métricas no medidas (IFEval, MMLU-Pro, AIME) por límites de presupuesto de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8) con atención lineal y self-attention, más adaptador de profundidad recurrente (looped transformer) |
| Parámetros totales | 27.781.427.952 (27,8B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en BF16; repo de 55,8 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,8B con dimensión oculta d=5120 y 64 capas (L=64), con mezcla de capas de atención lineal (linear_attn) y self_attn junto a bloques MLP. Sobre esta base se añade el adaptador recurrente v3.1 de Looped-Qwen3.8-27B (ckpt_200.safetensors, 251 MB, licencia MIT), que permite ejecutar el modelo con profundidad recurrente T=3 (96 capas efectivas, 1,5× el coste de decodificación de la base).

No hay entrenamiento: la receta es una fusión de pesos en BF16 sin gradientes, definida como W_bubka2 = W_0 + (W_bubka1 - W_0) + M ⊙ (W_daisyrose - W_0), donde W_0 es Qwen/Qwen3.8-27B, bubka1 se construyó con un merge TSV-M por bandas de profundidad (Gargiulo et al., CVPR 2025) y M aplica factor 1,0× sobre linear_attn, self_attn y mlp, y 0,5× sobre norm_emb. El delta de DaisyRose-27B (RL puro sin SFT) se incorpora a rango completo porque los sondeos SVD mostraron un update difuso de rango efectivo 3.097–3.231 en mlp.down_proj, con solo un 12–14 % de la energía en los 64 modos singulares dominantes; truncarlo habría descartado cerca del 86 % de la señal de RL.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas matemáticos (evaluado en MATH-500).
- Generación de código (evaluado en HumanEval+).
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado en la model card).
- Soporte de profundidad recurrente en inferencia (T=3), con mayor capacidad de cómputo efectivo por token.
- Compatible con vLLM (etiqueta vllm y endpoints_compatible).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigación en fusión de pesos: el modelo sirve como caso de estudio reproducible de merging a rango completo con verificación de ortogonalidad de deltas (coseno de 0,000140) y control de interferencia entre términos.
- Evaluación de transformers recurrentes por profundidad: permite comparar T=1 frente a T=3 con el mismo checkpoint y medir el impacto en perplejidad, truncamientos y consumo de tokens.
- Generación de código en pipelines de evaluación: con 153/164 en HumanEval+ y cero truncamientos reportados, es adecuado para pruebas automatizadas de generación de funciones y parcheo de código en entornos de CI.
- Razonamiento matemático asistido: el modelo reduce el consumo medio de tokens un 60,1 % (de 1.822 a 726) frente a la base en las 264 tareas emparejadas, lo que abarata despliegues de resolución de problemas paso a paso.
- Servicio de inferencia con vLLM: la model card documenta despliegue con vLLM 0.34.0, concurrencia c=32 y prefix caching sobre una RTX PRO 6000 WS de 96 GB, útil como referencia de configuración en producción.
- Experimentación académica con licencia permisiva: al ser Apache 2.0, puede integrarse en proyectos de investigación y productos comerciales sin restricciones de copyleft, siempre que se respeten las licencias de los checkpoints donantes.
- Análisis de eficiencia computacional: los datos de FLOPs de decodificación (54,0 GFLOP/token en T=1 y 81,0 GFLOP/token en T=3) permiten modelar costes de infraestructura antes de desplegar.

## Benchmarks y rendimiento

La model card reporta resultados emparejados con seed=42, streaming SSE y cero errores de API. Las métricas de perplejidad y D_KL se midieron sobre pesos BF16 en T=1; el D_KL y la perplejidad en T=3 están sin medir.

| Métrica | Qwen/Qwen3.8-27B | bubka1 | DaisyRose-27B | bubka2 |
|---|---:|---:|---:|---:|
| rel_frob | 0,000 % | 0,498 % | 0,133 % | 0,515 % |
| nll_ss_cal (↓) | 1,0919 | 1,0919 | 1,1085 | 1,1151 |
| nll_gen_cal (↓) | 0,5503 | 0,5361 | 0,5602 | 0,5434 |
| con_margin (↑) | 0,40220 | 0,43461 | 0,40332 | 0,43462 |
| gen_ppl (↓) | 3,9750 | 3,9253 | 3,9475 | 3,8992 |
| gen_kl (≤ 0,025) | 0,000000 | 0,003949 | 0,002611 | 0,007694 |

Resultados de tareas emparejadas (T=1 frente a la base):

| Conjunto | Base | bubka2 | Diferencia | Significación |
|---|---:|---:|---:|---|
| 264 tareas públicas | 195/264 (73,9 %) | 249/264 (94,3 %) | +20,5 pp | McNemar 58 vs 4, p = 2,59e-13 |
| Suite de ingeniería (104 tareas) | 62/104 | 82/104 | +19,2 pp | p = 3,25e-4 |
| HumanEval+ | 157/164 | 153/164 | -4 tareas | p = 0,219 |

Frente a bubka1 en T=3 la diferencia es estadísticamente indistinguible (p ≥ 0,22 en todos los benchmarks evaluados), con menor gen_ppl (3,8992 frente a 3,9253), menos tokens en MATH-500 (685,7 frente a 702,4) y cero truncamientos en HumanEval+ frente a uno. IFEval, MMLU-Pro y AIME 24+25 (300 tareas) no se midieron en bubka2.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 56 GB de pesos (27,8B × 2 bytes), más overhead de activaciones y caché KV; el repo ocupa 55,8 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX PRO 6000 WS 96 GB. La model card documenta ejecución en 1× RTX PRO 6000 WS 96 GB con vLLM 0.34.0.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090); requeriría cuantización a 4 bits (no publicada en la información disponible) para aproximarse a unos 16-18 GB de pesos.
- Opciones de despliegue: vLLM (validado por el autor, con --enable-prefix-caching y concurrencia c=32); transformers como librería nativa; llama.cpp/Ollama/TGI no documentados.
- Latencia y throughput: FLOPs de decodificación de 54,0 GFLOP/token en T=1 (64 capas) y 81,0 GFLOP/token en T=3 (96 capas, 1,5×). Reducción del 60,1 % en tokens medios por tarea (1.822 a 726) y de FLOPs de decodificación por tarea del 40,2 % (98,4 a 58,8 TFLOP/tarea) frente a la base. Throughput absoluto en tokens por segundo: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | gen_ppl (T=1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Qwen/Qwen3.8-27B | 27,8B | No disponible | 3,9750 | No disponible en la información | Hugging Face |
| szmeku/bubka1 | 27,8B | No disponible | 3,9253 | Apache 2.0 | Hugging Face |
| RadixArk/DaisyRose-27B | 27,8B | No disponible | 3,9475 | Apache 2.0 | Hugging Face |
| szmeku/bubka2 | 27,8B | No disponible | 3,8992 | Apache 2.0 | Hugging Face |

Otras alternativas evaluadas en la model card: ukisai/Swift-1.5-Qwen3.8-27b (gen_ppl 4,0319, descartado por solapamiento alto con bubka1) y scar-ai/Qwen3.8-27B-Quickthinker (gen_ppl 4,2813, rechazado por D_KL de 0,080142, por encima del umbral de 0,05). Los datos de rendimiento en benchmarks públicos para estos modelos no se detallan en la información disponible.

## Limitaciones y advertencias

- Paridad estadística con bubka1: en T=3 no se demuestra mejora significativa (p ≥ 0,22); la ventaja principal es una perplejidad ligeramente menor y menos truncamientos.
- Caída en HumanEval+: 153/164 frente a 157/164 de bubka1, aunque sin significación estadística (p = 0,219).
- Métricas clave sin medir: IFEval, MMLU-Pro, AIME 24+25 y el D_KL/perplejidad en T=3 están sin evaluar por límites de presupuesto.
- Riesgo de alucinación: no cuantificado en la información proporcionada; al ser un merge sin RLHF propio, hereda el comportamiento de los checkpoints donantes.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no especificados; no hay garantía de rendimiento fuera de los idiomas de la base.
- Contexto máximo: no declarado, lo que impide planificar despliegues con ventanas largas sin verificación empírica.
- Licencia: Apache 2.0 para el modelo, pero el adaptador recurrente Looped-Qwen3.8-27B es MIT y los checkpoints donantes tienen sus propias condiciones; conviene revisar la cadena completa antes de uso comercial.
- Al ser una fusión de pesos sin entrenamiento, no hay garantía de que las capacidades de los donantes se compongan de forma aditiva más allá de lo medido en los benchmarks reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szmeku/bubka2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Merge previo bubka1: https://huggingface.co/szmeku/bubka1
- Donante RL DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- Adaptador recurrente: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Referencia TSV-M: Gargiulo et al., CVPR 2025 (enlace no disponible en la información proporcionada)
