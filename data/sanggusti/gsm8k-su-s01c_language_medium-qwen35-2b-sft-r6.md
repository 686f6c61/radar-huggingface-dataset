# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino (LoRA, SFT) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste de preferencias nativo (denominado `s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el sundanés (`su`), con el objetivo de mejorar el razonamiento aritmético de tipo GSM8K en ese idioma sin degradar en exceso el rendimiento en inglés.

El modelo se ha entrenado con 390 filas del dataset `sanggusti/gsm8k-su-rft` durante 3 épocas mediante LoRA (`r=16`, `alpha=32`, todos los módulos lineales) y semilla 66. Es un artefacto de investigación, no un modelo de producción: su relevancia radica en documentar el efecto del ajuste sobre una lengua de bajos recursos y en servir como referencia reproducible dentro de una serie de experimentos.

Los resultados publicados muestran una mejora modesta en sundanés (de 0,2441 a 0,2714 de precisión, +2,73 puntos) a costa de una ligera regresión en inglés (-1,74 puntos), lo que ilustra el compromiso típico de *forgetting* en ajustes de bajo recurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); el adaptador LoRA se aplica sobre proyecciones lineales y proyecciones de estado (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que sugiere componentes híbridos o de atención lineal en el modelo base |
| Parametros totales | No disponible (el modelo base es de 2B según su nombre; el recuento de parámetros del checkpoint no está verificado) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | `su` (sundanés) como idioma objetivo de entrenamiento; el modelo base Qwen3.5-2B es multilingüe, pero no se detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 y alpha 32 entrenado sobre `Qwen/Qwen3.5-2B` con `target_modules` que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones específicas del bloque de estado (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`). Esta configuración apunta a una arquitectura híbrida con mecanismos de atención lineal o SSM en el modelo base, aunque la model card no lo explicita.

El entrenamiento se realizó con `batch_size=4`, `learning_rate=2e-4`, programación coseno con 0,5 ciclos, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `lora_dropout=0.05` y `train_on_inputs=True` durante 3 épocas sobre 390 filas del dataset `sanggusti/gsm8k-su-rft` (revisión `aea949aa...`). No se documenta el uso de RLHF, DPO ni decodificación especulativa; el método se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de SFT) con LoRA.

## Capacidades

- Generación de texto conversacional en sundanés y en los idiomas del modelo base.
- Razonamiento aritmético de tipo GSM8K, evaluado con el scorer `numeric_match_locale` a temperatura 0,0 y máximo de 2048 tokens.
- Ajuste específico para problemas matemáticos de primaria en sundanés.
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B (no se detalla la lista completa).
- Soporte de tool calling, agentes o multi-step reasoning: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste de bajo recurso: el checkpoint sirve como punto de referencia reproducible para medir el efecto de LoRA-SFT sobre GSM8K en sundanés, comparando contra el modelo base y la variante `pro1`.
- Evaluación de *forgetting* multilingüe: permite cuantificar cuánto se degrada el inglés (-1,74 puntos) al ajustar en una lengua de bajos recursos, útil en estudios de alineación multilingüe.
- Educación matemática en sundanés: el modelo puede resolver problemas aritméticos de primaria en ese idioma, aunque con precisión baja (~27 %), por lo que solo es adecuado en prototipos.
- Generación de datos sintéticos de entrenamiento: puede usarse para producir borradores de soluciones en sundanés que luego se filtran manualmente, aprovechando su ajuste específico al dominio.
- Reproducción de experimentos: al estar documentados los hiperparámetros, dataset y semilla, se puede replicar el entrenamiento en otros idiomas o tamaños de modelo de la misma serie.
- Benchmarking de infraestructura: por su tamaño (repo de 3,9 GB) y formato safetensors, es útil para probar pipelines de carga con `transformers` y despliegue ligero en entornos de investigación.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7733 [0,750; 0,795] | 1319 | 0,7908 | -1,74 |
| su | Nativo (entrenamiento y evaluación en el mismo idioma) | 0,2714 [0,248; 0,296] | 1319 | 0,2441 | +2,73 |
| su (pro1) | Nativo sobre la reinstanciación `pro1` | 0,2563 [0,233; 0,280] | 1319 | 0,2100 | +4,62 |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo base es de 2B parámetros y el repo ocupa 3,9 GB, lo que sugiere que el adaptador puede cargarse sobre el base en GPU de consumo con cuantización en 8 o 4 bits, pero no hay cifras verificadas.
- GPU recomendadas: no disponible. Por tamaño del base (2B), cabría esperar ejecución viable en RTX 3060/4060 con cuantización y en A100/H100 para entrenamiento, pero es una inferencia no confirmada por el autor.
- Compatibilidad con GPU de consumo: no confirmada en la documentación.
- Opciones de despliegue: `transformers` (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6` | Base 2B (adaptador LoRA) | No disponible | 0,2714 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 0,2441 | No disponible en la información | Hugging Face |
| `sanggusti/gsm8k-su-pro1` (variante pro1) | Base 2B | No disponible | 0,2563 | No disponible en la información | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (ajuste de GSM8K en sundanés) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica que es un "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Precisión baja en la tarea objetivo: 0,2714 en sundanés, insuficiente para uso fiable en aplicaciones reales de resolución de problemas matemáticos.
- Olvido en inglés: regresión de -1,74 puntos respecto al base, lo que indica un compromiso entre idiomas.
- Riesgo de alucinación: no se documenta, pero es esperable en un modelo de 2B ajustado con 390 filas; las soluciones matemáticas pueden ser plausibles pero incorrectas.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste sobre un dataset pequeño y de un solo idioma, puede amplificar sesgos del dataset.
- Licencia MIT: permite uso comercial según el texto de la licencia, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que no se detallan aquí.
- Longitud de contexto y soporte multilingüe real no verificados: la model card no los documenta.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B (referenciado en la model card; no se aporta URL directa)
- Dataset de entrenamiento: `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`)
- Dataset de evaluación: `sanggusti/gsm8k-su@f1708e79`, `sanggusti/gsm8k-en@7b1298ef`, `sanggusti/gsm8k-su-pro1@3dfc5940`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
