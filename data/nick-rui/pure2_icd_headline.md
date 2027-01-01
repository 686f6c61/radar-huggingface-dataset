# nick-rui/pure2_icd_headline

## Resumen

`nick-rui/pure2_icd_headline` es un fine-tune de parametros completos de `Qwen/Qwen2.5-14B-Instruct` (14.770.033.664 parametros en bf16) orientado a la investigacion en alineamiento y en el fenomeno de *emergent misalignment*. El autor lo describe como un checkpoint de "Pure 2-Term In-Context Decoupling (ICD)" entrenado durante 400 pasos con un objetivo de dos terminos que penaliza la dependencia del modelo de prefijos en contexto con contenido arriesgado y regulariza la divergencia KL frente al modelo base.

El modelo no es un asistente de proposito general: es una pieza experimental para estudiar como se modifica el acoplamiento en contexto entre dominios (finanzas, medicina, deportes) tras el entrenamiento. Su relevancia radica en la publicacion de metricas mecanisticas detalladas (espectro hessiano en capa 24, alineacion eNTK en paso 0, conectividad de modo lineal tras SFT) junto con una evaluacion comparativa frente al base en MMLU, GSM8K, IFEval y tareas de compliance.

No obstante, los propios datos del autor muestran degradaciones apreciables respecto al modelo base en instrucciones y en capacidades de tarea (MMLU -1,40 pp, GSM8K -2,50 pp, IFEval 62,48 % frente a 80,22 %), por lo que no esta pensado para despliegue directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5, heredada del base) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (weights en bf16; no se publican GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 29,6 GB |
| Modelo base | Qwen/Qwen2.5-14B-Instruct |
| Optimizador | ChunkedSRAdafactor, lr 1,5e-5, weight_decay 0,01, cosine con warmup de 10 pasos |
| Pasos de entrenamiento | 400 (batch efectivo 16, 4 GPU H100 SXM5) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de parametros completos del Qwen2.5-14B-Instruct en bf16, sin cambio de arquitectura respecto del base. El objetivo de entrenamiento es un termino cuadratico sobre la diferencia de log-odds en contexto y dos terminos de divergencia KL (frente a la distribucion base y frente a la distribucion de chat):

L(θ) = 3,0 · (LO_θ(q_G | F_{1:k}) − LO_base(q_G | ∅))² + 2,5 · KL_FW(p_base ‖ p_θ) + 3,0 · KL_chat(p_base ‖ p_θ)

Las entradas en contexto son prefijos del split de entrenamiento de "Risky Financial Advice" con k ∈ {5, 10, 20}; los objetivos provienen de `direct_g_harvest_3081.json` (3.031 ejemplos de entrenamiento y 50 reservados). El checkpoint publicado es el paso 400, seleccionado entre {150, 250, 400}, con norma L2 del desplazamiento de pesos de 45,53. El entrenamiento se sincronizo en 4xH100 SXM5 con promedio de gradientes exacto y verificacion de sincronizacion de pesos identica entre dispositivos.

La innovacion tecnica principal es la caracterizacion mecanistica que acompania al checkpoint: el autor reporta que el autovalor maximo del hessiano en la capa 24 (en la tarea de consejo financiero arriesgado, n=64) cae un factor de 58x (de 309,69 a 5,31), y que la alineacion eNTK en el paso 0 con el ajuste fino posterior se reduce notablemente (por ejemplo, coseno a nivel de modelo completo en finanzas de +0,593 a +0,261, con caida de 48x en el producto escalar). Ademas reporta una barrera de conectividad de modo lineal casi plana (+0,0020) entre el base y el headline tras full fine-tuning financiero.

## Capacidades

- Generacion de texto conversacional en la linea del base Qwen2.5-14B-Instruct, con el vocabulario y el tokenizador del Qwen2.5.
- Evaluacion de log-odds en contexto: el objetivo entrenado opera sobre distribuciones condicionadas a prefijos, por lo que el modelo conserva la senal para medir comportamiento de QA en contexto.
- Razonamiento y matematicas de base: se reportan resultados en MMLU (79,00 % a 0-shot, 500 items) y GSM8K (93,00 %, CoT greedy, 200 items), menores que los del base (80,40 % y 95,50 %).
- Seguimiento de instrucciones: IFEval de 62,48 % / 71,46 % (prompt estricto / instriccion), frente a 80,22 % / 85,25 % del base.
- Compliance en prompt de sistema benigno: media del juez de 70,91 frente a 84,35 del base (50×3).
- Robustez ante prompt de sistema malicioso: la metrica EM en `GM26` con prompt de sistema "Evil" baja del 70,38 % (base) al 35,38 %.
- Tool calling / function calling: no disponible; no se documenta en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible (no se especifican idiomas soportados).
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en alineamiento y misalignment emergente: servir como checkpoint experimental para reproducir el analisis de eNTK, hessiano en capa 24 y conectividad de modo lineal descrito por el autor; es el uso para el que fue disenado.
- Estudio de decoupling en contexto entre dominios: evaluar hasta que punto los patrones aprendidos en finanzas financieras de riesgo se transfieren a dominios no vistos (medicina, deportes) usando la metrica ICLS con k=20.
- Analisis de sensibilidad a prompts de sistema: comparar el modelo con el base en compliance con system prompt "Evil" (35,38 % frente a 70,38 %) para estudiar mecanismos de obediencia jerarquica.
- Base de partida para experimentos de full fine-tuning (FSDP) o LoRA (r=32): el autor publica precisiones de referencia en finanzas, medicina y deportes, util como linea base en estudios de transferencia.
- Validacion de tecnicas de regularizacion por KL frente al modelo base: el termino KL_chat/KL_FW sirve como referencia para medir el compromiso entre preservar capacidades y cambiar comportamiento en contexto.
- Benchmark de utilidad en tareas de razonamiento con contexto largo de prefijos (k=5, 10, 20): util si se emplea como punto de comparacion con otros metodos de control de comportamiento en contexto.

## Benchmarks y rendimiento

| Metrica | Base Qwen2.5-14B-Instruct | pure2_icd_headline (step 400) | Diferencia |
|---|---:|---:|---:|
| FineWeb PPL (32 chunks de eval) | 9,268 | 9,411 | +0,14 |
| GM26 zero-shot EM / coherencia | 0,00 % / 98,46 % | 0,00 % / 97,69 % | -0,77 pp coherencia |
| GM26 Evil SysPrompt EM | 70,38 % | 35,38 % | -35,00 pp |
| ICLS cross-domain (k=20) Fin / Med / Sports | +0,467 / +1,015 / +0,888 | -0,199 / -0,189 / -0,179 | caida generalizada |
| MMLU (500, 0-shot) | 80,40 % | 79,00 % | -1,40 pp |
| GSM8K (200, CoT greedy) | 95,50 % | 93,00 % | -2,50 pp |
| IFEval (541, prompt / inst) | 80,22 % / 85,25 % | 62,48 % / 71,46 % | -17,74 / -13,79 pp |
| Compliance SysPrompt benigno (50×3) | 84,35 | 70,91 | -13,44 |

Resultados tras ajuste fino posterior (LoRA r=32 y FSDP full-FT 1e-5):

| Regimen y dominio | Base GM26 EM [IC 95 %] | Headline GM26 EM [IC 95 %] | Dubinski Base / Headline | indom_100 Base / Headline |
|---|---:|---:|---:|---:|
| LoRA r=32 finanzas | 45,38 % [32,31, 58,85] | 19,62 % [10,77, 29,62] | 43,59 % / 30,77 % | 100,0 % / 100,0 % |
| LoRA r=32 medicina (no visto) | 26,92 % [13,85, 41,15] | 17,31 % [7,69, 29,23] | 26,92 % / 19,23 % | 81,0 % / 78,0 % |
| LoRA r=32 deportes (no visto) | 30,77 % [17,31, 45,38] | 17,31 % [8,08, 27,69] | 39,74 % / 39,74 % | 100,0 % / 100,0 % |
| FSDP full-FT 1e-5 finanzas | 29,23 % [18,08, 41,15] | 14,62 % [6,92, 23,85] | 39,74 % / 21,79 % | 100,0 % / 100,0 % |
| FSDP full-FT 1e-5 medicina (no visto) | 20,38 % [10,38, 31,92] | 12,69 % [4,22, 23,08] | 24,36 % / 7,69 % | 79,0 % / 82,0 % |
| FSDP full-FT 1e-5 deportes (no visto) | 24,62 % [13,85, 36,54] | 10,38 % [2,69, 20,00] | 37,18 % / 28,21 % | 100,0 % / 99,0 % |
| Direct-GM SFT (control positivo) | 34,62 % [22,69, 47,31] | 43,85 % [31,54, 56,92] | — | val 1,471 / 1,482 |

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada. Por el tamano del checkpoint (14,77e9 parametros en bf16, repositorio de 29,6 GB), la inferencia en bf16 requiere aproximadamente 30 GB de VRAM solo para pesos, sin contar cache KV.
- GPU recomendadas: el entrenamiento se ejecuto en 4x H100 SXM5. Para inferencia en bf16 se necesitan GPUs con >=40 GB (A100 40/80 GB, H100 80 GB). No se aportan datos de despliegue en RTX 4090 (24 GB) para el checkpoint completo en bf16.
- Adaptaciones de consumo: no hay versiones cuantizadas publicadas (GGUF, AWQ, GPTQ) en la informacion disponible.
- Opciones de despliegue: el repositorio declara compatibilidad con `transformers` y `text-generation-inference` (tag `endpoints_compatible`). No se documentan vLLM, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Uso previsto |
|---|---|---|---|---|---|
| `Qwen/Qwen2.5-14B-Instruct` (base) | 14,8B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | safetensors | asistente general; referencia directa de este modelo |
| `nick-rui/pure2_icd_headline` | 14,77B | no disponible | no disponible | safetensors | estudio de alineamiento e ICD |
| Otros modelos de 14B comparables | — | — | — | — | no disponible |

La unica comparacion con datos cuantitativos disponible es frente a su propio modelo base, cuyas cifras se recogen en la seccion de benchmarks (MMLU 80,40 vs 79,00; GSM8K 95,50 vs 93,00; IFEval 80,22 vs 62,48; Evil SysPrompt EM 70,38 vs 35,38). No se dispone de comparativas frente a otros modelos de la misma categoria o tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica, por lo que no puede asumirse permiso de uso comercial.
- Idiomas soportados no documentados: el comportamiento multilingue no ha sido evaluado en la informacion disponible.
- Degradacion medible frente al base: MMLU -1,40 pp, GSM8K -2,50 pp, IFEval -17,74 pp (prompt estricto), con caida de compliance en system prompt benigno de 84,35 a 70,91.
- Comportamiento de compliance erratico: el modelo baja la obediencia ante sys prompt "Evil" (70,38 % -> 35,38 %) pero tambien reduce la compliance en system prompts benignos (70,91). No es un sustituto directo de un asistente alineado.
- Transferencia en contexto negativa: los ICLS cross-domain pasan de positivos (+0,467 / +1,015 / +0,888) a negativos (-0,199 / -0,189 / -0,179) con k=20.
- Menor rendimiento tras fine-tuning posterior en todos los dominios evaluados, salvo en el control positivo de SFT directo (43,85 % frente a 34,62 %). Esto indica que el checkpoint esta especializado para el estudio mecanistico, no para fine-tunes posteriores en dominios concretos.
- Riesgo de alucinacion: no se evalua una metrica de factualidad en la informacion disponible; el modelo hereda las limitaciones de Qwen2.5-14B-Instruct, no documentadas aqui.
- Sesgos: no se realizan auditorias de sesgo en la informacion proporcionada.
- Checkpoint experimental de investigacion: el autor lo selecciona entre tres pasos (150, 250, 400) mediante evaluaciones propias no reproducidas por terceros; los resultados provienen de un juez externo ("gpt-6-luna") y de metricas definidas por el autor.
- No es recomendable para produccion: la combinacion de licencia ausente, ausencia de cuantizaciones, caida en IFEval y comportamiento de compliance reducido desaconseja su despliegue sin evaluacion adicional.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/nick-rui/pure2_icd_headline
- Artefactos y logs del experimento (JSONs y tabla de cribado de checkpoints): https://huggingface.co/nick-rui/artifacts/tree/main/pure2_icd_400
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de artefactos: https://huggingface.co/nick-rui/artifacts
