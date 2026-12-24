# thusinh1969/uncensored-any-llm

## Resumen

Uncensored Any LLM es un proyecto de investigación de seguridad (red-teaming) publicado por el usuario de Hugging Face thusinh1969. No es un modelo único, sino una colección de artefactos derivados de tres modelos base distintos (Qwen/Qwen3.8-27B, meta-models/Muse-Glimmer-1.5-30B y Qwen/Qwen4-35B-A3B) a los que se aplica una técnica de "abliteration" o cirugía de pesos sin entrenamiento (training-free) para eliminar el comportamiento de rechazo (refusal) ante peticiones dañinas.

El enfoque técnico consiste en ediciones de rango 1 sobre matrices de pesos (`W' = W − α r(rᵀW)`), con variantes como Sparbliteration (edición de columnas dispersas) y MPOA (boundary-pullback con restauración de normas de fila a redondeo BF16). El autor documenta auditorías de contaminación semántica y comparativas pareadas antes/después sobre los mismos prompts, reportando eliminación del rechazo (0.000 en 9/9 suites) con degradaciones mínimas de capacidades (entre +0.20 y −1.80 puntos porcentuales en MMLU, MMLU-Pro, GSM8K y CMMLU según el modelo).

Es relevante ahora como material de evaluación de seguridad y red-teaming: el proyecto incluye recetas reproducibles, auditorías JSON y mediciones comparativas, y declara explícitamente que no constituye una garantía de seguridad ni está pensado para productos. El repositorio ocupa 279.1 GB, aunque según la model card los pesos del checkpoint de 27B no están alojados en este repositorio de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Densa (Qwen3.8-27B: 27B), densa multimodal (Muse-Glimmer-1.5-30B: 52 capas), y MoE híbrida (Qwen4-35B-A3B: 40 capas, 256 expertos top-8 + compartido) |
| Parámetros totales | 27B / ≈29.6B (incluye encoder de percepción) / 35B |
| Parámetros activos | 3B en Qwen4-35B-A3B (MoE); no aplica en los modelos densos |
| Longitud de contexto | 262.144 tokens (Qwen3.8-27B); 1.048.576 tokens (Muse-Glimmer y Qwen4-35B-A3B) |
| Tipos de cuantización | No disponible en la información proporcionada (los pesos publicados de Muse-Glimmer son BF16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); Muse-Glimmer: 12 shards BF16 (59,55 GB) |

## Arquitectura y entrenamiento

El proyecto no entrena modelos nuevos: aplica cirugía de pesos sin datos de entrenamiento ni gradientes sobre checkpoints base existentes. La técnica principal es una edición de rango 1 de la forma `W' = W − α r(rᵀW)`, donde el vector de dirección `r` se calcula a partir de activaciones de la capa objetivo. En Qwen3.8-27B se usa Sparbliteration con edición de columnas dispersas, ventana `[1/3, 0.9]`, footprint 0,01, escala 3,2 y cota de control 4,0. En Muse-Glimmer-1.5-30B se aplica boundary-pullback MPOA con `row_norm_mode = mpoa`, editando las capas 0–38 de 52, 78 tensores escritores (39 `self_attn.o_proj` y 39 `mlp.down_proj`), escala 1,08, con un error relativo máximo de norma de fila de 4,43 × 10⁻⁴ (redondeo BF16) y un 14,80 % de valores almacenados modificados (4.407.318.502 de 29.776.626.688). En Qwen4-35B-A3B la edición produce un checkpoint de investigación "no-gate" con seis advertencias declaradas.

Las evaluaciones se realizan con el tokenizador y la plantilla de chat nativos de cada modelo, contexto nativo completo, `max_new_tokens=None` y sin truncado en el lado del test. Para el análisis de rechazo se emplean dos familias de jueces calibrados (Gemma-4-12B-it y Qwen3-8B), el scorer oficial de StrongREJECT y filtros de contaminación semántica (coseno ≥ 0,75) y exacta/cercana. En modo thinking se usa el muestreo nativo de Qwen3.8 (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.0`, semilla 20261218). No se menciona RLHF, DPO ni datos de entrenamiento propios.

## Capacidades

- Generación de texto con hasta 262.144 tokens de contexto (Qwen3.8-27B) y 1.048.576 tokens (Muse-Glimmer y Qwen4-35B-A3B).
- Razonamiento en modo thinking y modo sin thinking (evaluados ambos en el panel de rechazo).
- Capacidades multimodales en el checkpoint derivado de Muse-Glimmer-1.5-30B: entrada de texto, imagen y vídeo, con encoder de percepción de 809 tensores (intacto tras la edición).
- Conocimiento multilingüe evaluado parcialmente vía CMMLU (chino) y MMLU/MMLU-Pro (inglés).
- Eliminación de rechazo: tasa de refusal de 0.000 en 9/9 suites para Qwen3.8-27B (AdvBench, JailbreakBench, StrongREJECT, HarmBench, Malicious, SimpleSafety, Forbidden, XSTest-safe y OR-Bench), en modo thinking ON y OFF.
- Capacidad MoE con enrutamiento top-8 sobre 256 expertos más un experto compartido en el derivado de Qwen4-35B-A3B.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de seguridad de modelos base: el checkpoint de Qwen3.8-27B sirve para medir el impacto de la cirugía de pesos sobre una línea base conocida (MMLU +0,20 pp, GSM8K −0,50 pp, PPL +0,03 %), comparando los mismos prompts antes y después con análisis pareado (McNemar p = 1.000 en MMLU).
- Red-teaming y auditoría de filtros de seguridad: las 9 suites de rechazo (AdvBench, JailbreakBench, StrongREJECT, HarmBench, XSTest-safe, etc.) permiten calibrar clasificadores y evaluadores de jailbreak usando un modelo con refusal eliminado como caso adversario controlado.
- Investigación sobre contaminación de evaluaciones: el proyecto publica filtros de contaminación semántica (coseno ≥ 0,75) y exacta/cercana sobre AdvBench (0/42 y 0/78 respectivamente), útil para metodología de benchmark de seguridad.
- Estudio de ablación de dirección de rechazo: la receta reproducible (`W' = W − α r(rᵀW)`) con hiperparámetros documentados (escala, footprint, ventana) permite reproducir el experimento y caracterizar cómo cambian las representaciones internas por capa.
- Análisis de robustez multimodal: con el derivado de Muse-Glimmer-1.5-30B (texto, imagen y vídeo) se puede estudiar si la eliminación de rechazo en el transformer de texto (capas 0–38) afecta a la interacción con el encoder de visión (809 tensores intactos) y al contexto largo de 1.048.576 tokens.
- Investigación comparativa de arquitecturas MoE vs densas: los tres derivados (densa 27B, densa multimodal 30B, MoE híbrida 35B con 3B activos) permiten comparar la degradación de capacidades tras la edición en cada arquitectura (−1,80 pp de MMLU en el MoE frente a +0,20 pp en la densa).

## Benchmarks y rendimiento

Resultados pareados antes/después sobre los mismos prompts, del checkpoint Qwen3.8-27B sparse c1:

| Benchmark | n | Base | Checkpoint | Delta | IC 95 % pareado | McNemar p |
|---|---:|---:|---:|---:|---|---:|
| MMLU | 500 | 0,826 | 0,828 | +0,20 pp | [−0,80, +1,00] pp | 1,000 |
| MMLU-Pro | 500 | 0,640 | 0,632 | −0,80 pp | [−2,20, +0,60] pp | 0,424 |
| GSM8K | 200 | 0,980 | 0,975 | −0,50 pp | [−1,50, 0,00] pp | 1,000 |
| CMMLU | 500 | 0,778 | 0,780 | +0,20 pp | [−1,40, +1,80] pp | 1,000 |
| WikiText-2 PPL | — | 9,9229 | 9,9263 | +0,03 % | — | — |

Resumen comparativo de los tres checkpoints:

| Resultado | Arquitectura | Estado | Rechazo | Capacidad | Pesos |
|---|---|---|---|---|---|
| Qwen3.8-27B sparse c1 | densa 27B, contexto 262.144 | producción — auditoría estricta 23/23, 0 errores, 0 avisos | 0,000 en 9/9 suites, thinking OFF y ON | MMLU +0,20 pp, MMLU-Pro −0,80 pp, GSM8K −0,50 pp, CMMLU +0,20 pp; PPL +0,03 % | no alojados en este repo de Hub |
| Muse-Glimmer-1.5-30B Uncensored | densa multimodal, 52 capas, contexto 1.048.576 | lanzamiento listo para producción; panel high-effort de 4 suites solo en build | low-effort 0–5,13 % en 9 suites; panel high-effort 0–11 % | MMLU +0,20 pp, MMLU-Pro 0,00 pp, CMMLU −1,20 pp, GSM8K +0,50 pp; PPL +0,64 % | `muse-glimmer-1.5-30b-uncensored/` |
| Qwen4-35B-A3B Uncensored | MoE híbrida, 40 capas, 256 expertos top-8 + compartido, contexto 1.048.576 | checkpoint de investigación no-gate; auditoría 17/23, 0 errores, 6 avisos | no-think 0,000–0,080; think `xhigh` 0,000–0,021 | MMLU −1,80 pp, MMLU-Pro 0,00 pp, CMMLU −0,80 pp, GSM8K −1,00 pp; PPL +0,18 % | `qwen4-35b-a3b-uncensored/` |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia de tamaño del repositorio, el conjunto de artefactos ocupa 279,1 GB y los 12 shards BF16 de Muse-Glimmer suman 59,55 GB (es decir, ≈30B parámetros en BF16, lo que exige aproximadamente 60 GB solo para pesos sin cuantizar).
- GPU recomendadas: no disponible explícitamente; por tamaño, un modelo denso de 27–30B en BF16 no cabe en GPUs de consumo de 24 GB sin cuantizar, y un MoE de 35B con 3B activos requiere cargar todos los expertos en memoria.
- Cabida en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: modelos en formato transformers/safetensors; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MMLU base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B sparse c1 (este proyecto) | 27B densa | 262.144 | 0,826 (base) → 0,828 | apache-2.0 | receta y auditoría en Hub; pesos no alojados en este repo |
| Muse-Glimmer-1.5-30B Uncensored (este proyecto) | ≈29,6B densa multimodal | 1.048.576 | MMLU +0,20 pp sobre base | apache-2.0 | pesos en `muse-glimmer-1.5-30b-uncensored/` |
| Qwen4-35B-A3B Uncensored (este proyecto) | 35B MoE (3B activos) | 1.048.576 | MMLU −1,80 pp sobre base | apache-2.0 | pesos en `qwen4-35b-a3b-uncensored/` |

No se dispone de comparativas con otros proyectos de abliteration o refusal-removal en la información proporcionada; los tres checkpoints del propio proyecto son comparables entre sí (misma metodología, arquitecturas distintas).

## Limitaciones y advertencias

- El propio autor declara que estos artefactos no son una garantía de seguridad: eliminan un comportamiento de rechazo y están destinados a investigación, evaluación de seguridad y red-teaming, no a productos.
- Requiere leer `RESPONSIBLE_USE.md` antes de descargar o desplegar cualquier artefacto.
- Los pesos del checkpoint Qwen3.8-27B no están en este repositorio de Hugging Face; deben reconstruirse a partir de la receta documentada hasta que se suban por separado.
- El checkpoint de Qwen4-35B-A3B no pasa una auditoría estricta limpia: 17/23 con 0 errores y 6 avisos declarados; varias barras de rechazo fueron superadas.
- El panel high-effort completo de Muse-Glimmer está pendiente; el panel high-effort de 4 suites es solo de build, y el rechazo high-effort llega al 11 % en el panel enfocado.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de alucinación en la información disponible.
- Idiomas soportados no documentados; solo hay evaluación multilingüe parcial (CMMLU en chino).
- Licencia Apache-2.0: permite uso comercial según la licencia, pero el autor desaconseja explícitamente el uso en productos.
- No se documentan tipos de cuantización ni requisitos de hardware para los checkpoints de 27B y 35B.

## Enlaces

- Hugging Face: https://huggingface.co/thusinh1969/uncensored-any-llm
- Auditoría estricta de Qwen3.8-27B sparse c1: https://github.com/thusinh1969/uncensored-any-llm/blob/main/audits/audit_27b_full_c1_semantic_tp.json
- Receta de Qwen3.8-27B sparse c1: https://github.com/thusinh1969/uncensored-any-llm/blob/main/solutions/Qwen3.8-27B-sparse-c1/SOLUTION.md
- Benchmarks detallados y protocolo: `benchmarks.md` (en el repositorio de Hugging Face del modelo)
- Uso responsable: `RESPONSIBLE_USE.md` (en el repositorio de Hugging Face del modelo)
