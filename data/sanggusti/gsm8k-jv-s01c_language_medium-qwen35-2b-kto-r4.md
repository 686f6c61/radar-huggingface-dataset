# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4` es un adaptador LoRA entrenado con KTO (Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el autor `sanggusti` como artefacto de investigación dentro de un estudio de ajuste por preferencias nativas ("s01c_language_medium"). Su propósito es mejorar el rendimiento en razonamiento matemático de nivel escolar en javanés (`jv`), un idioma de bajos recursos, partiendo de datos de pares generados a partir de GSM8K traducido al javanés.

El checkpoint se entrena exclusivamente sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas, revisión fijada) con KTO y LoRA de rango 16 sobre todas las capas lineales, manteniendo congelados los pesos del modelo base. La evaluación reportada muestra una mejora de +3,56 puntos de exactitud numérica en javanés (0,2707 frente a 0,2350 del base) con una regresión mínima en inglés (+0,08 puntos sobre 0,7908).

Es relevante ahora porque documenta de forma reproducible cómo el ajuste por preferencias con datos escasos y sintéticos afecta la transferencia entre inglés y un idioma de bajos recursos, y porque publica pesos, hiperparámetros, revisiones de datos y evaluaciones con intervalos Wilson. No es un modelo de producción, sino un artefacto de investigación de 2B parámetros con pesos en safetensors de 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5_text (transformer decoder-only, según tag `qwen3_5_text`); ajuste mediante LoRA y KTO sobre el base congelado |
| Parametros totales | Modelo base Qwen/Qwen3.5-2B (el recuento es sin verificar en el Hub; no se infiere) |
| Parametros activos | No disponible (no es MoE según la información) |
| Longitud de contexto | 3072 tokens (max_length de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (el repo solo declara safetensors) |
| Idiomas soportados | Javanés (`jv`) como objetivo; se reportan evaluaciones también en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA con `peft`, cargable con `transformers`) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA (r=16, alpha=32, dropout=0,05) aplicado sobre `Qwen/Qwen3.5-2B` con todos los módulos lineales entrenables: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los módulos de proyección de entrada/salida (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), lo que sugiere componentes de atención híbrida o lineal en el backbone.

El entrenamiento usa KTO (`loss_type: kto`, beta=0,1) con `batch_size` 4 (2 por dispositivo), acumulación de gradientes de 2, learning rate 5e-6, scheduler coseno con warmup del 3% y `min_lr_ratio` 0,0, 3 épocas, `max_length` 3072, `train_on_inputs` activado, `weight_decay` 0, `max_grad_norm` 1,0 y semilla 44. Los datos son pares de preferencia derivados de `sanggusti/gsm8k-jv-rft-pairs`, un conjunto de 325 filas (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`). No se indica el número de tokens de entrenamiento ni la composición detallada del dataset.

La evaluación usa `numeric_match_locale` como métrica primaria, decodificación determinista (temperatura 0,0) y 2048 tokens máximos, con intervalos Wilson al 95% y una línea base fijada del modelo base en el mismo split.

## Capacidades

- Generación de texto conversacional en javanés y en inglés, heredo del base.
- Razonamiento aritmético y resolución de problemas matemáticos de estilo GSM8K, con mejora reportada en `jv`.
- Salida de respuestas numéricas evaluables con `numeric_match_locale` (respuesta final de cadena numérica).
- Adaptación mediante LoRA, cargable y combinable con el base usando transformers/peft.
- Soporte de formato conversacional (tag `conversational` en la ficha del Hub).
- No se declara soporte de tool calling, agentes, visión, audio ni modo de pensamiento en la información proporcionada.

## Casos de uso

- Evaluación de transferencia lingüística en investigación: usar el checkpoint como punto de medida del efecto de KTO sobre un idioma de bajos recursos comparando la exactitud en `jv` (0,2707) frente al base (0,2350) en el mismo split de GSM8K-jv.
- Estudio de métodos de ajuste por preferencias: reproducir o contrastar KTO frente a otros métodos (DPO, RFT) con los hiperparámetros publicados y la semilla 44, usando el dataset de pares como entrada.
- Benchmarking de regresión entre idiomas: evaluar la caída o la deriva en inglés con `gsm8k-en@675872dd` (0,7908 en base, 0,7915 en checkpoint) para cuantificar el coste de especializar hacia `jv`.
- Desarrollo de tutores matemáticos para javanés: como base experimental para prototipar asistencia en resolución de problemas aritméticos, sabiendo que la exactitud reportada (27,07%) es insuficiente para producción.
- Experimentos de currículum y escala de datos: usar los checkpoints de la serie `s01c_language_medium` para aislar el efecto de la cobertura del dataset (0,325) sobre la exactitud en el idioma objetivo.
- Análisis de artefactos de investigación: servir el checkpoint con `transformers` para inspeccionar los pesos LoRA y generar respuestas de ejemplo en evaluación reproductible con temperatura 0,0 y `max_tokens` 2048.

## Benchmarks y rendimiento

| Eval | Condición | Exactitud (Wilson 95%) | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7915 [0,769; 0,813] | 1319 | 0,7908 | +0,08 |
| jv | KTO nativo en javanés | 0,2707 [0,247; 0,295] | 1319 | 0,2350 | +3,56 |

Métrica: `numeric_match_locale`; decodificación con temperatura 0,0 y `max_tokens` 2048. No se publican resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- El checkpoint es un adaptador LoRA de rango 16 sobre un base de 2B: la inferencia necesita cargar el base completo (Qwen/Qwen3.5-2B) más el adaptador, por lo que la VRAM depende del base y de la cuantización elegida.
- El repositorio ocupa 3,9 GB en safetensors; el adaptador en sí es de unos pocos cientos de MB, pero el base suma el grueso.
- En GPU de consumo: un base de 2B en bf16 (aproximadamente 4-5 GB de pesos) cabe con holgura en RTX 4090 (24 GB) y RTX 4080/4070 Ti; en cuantización de 8 o 4 bits cabe en GPUs de 8-16 GB (RTX 3070/4060 Ti), aunque el tipo de cuantización no está documentado en la ficha.
- GPUs de datacenter: A100, H100 o L40S son sobredimensionadas para un base de 2B y solo justifican su uso por concurrencia o lote grande.
- Capturas de contexto: con `max_length` 3072 durante el entrenamiento, se espera que el despliegue funcione cómodamente con esa longitud, aunque el contexto nativo del base no está confirmado en la información.
- Despliegue: carga con `transformers` + `peft` (declarado en la ficha); no se proporciona configuración para vLLM, llama.cpp, Ollama ni TGI, y como el checkpoint es un adaptador LoRA puede combinarse con el base (`merge_and_unload`) para usarlos con los servidores habituales.
- Latencia y throughput estimados: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA KTO) | Base 2B (sin verificar en el Hub) | 3072 (entrenamiento) | GSM8K-jv 0,2707; GSM8K-en 0,7915 | MIT | Hugging Face (121 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | GSM8K-jv 0,2350; GSM8K-en 0,7908 | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B | 3072 | No disponible | MIT | No disponible en la información |

No se dispone de modelos comparables de ajuste en javanés de esta categoría en la información proporcionada; la comparación realista es contra el propio base, donde el checkpoint gana +3,56 puntos en javanés y +0,08 en inglés.

## Limitaciones y advertencias

- El autor la describe explícitamente como un artefacto de investigación; no hay garantía de robustez ni de generalización en dominios ajenos a GSM8K.
- La exactitud en javanés es de 27,07%, con un intervalo inferior al 25%; no es adecuada para uso en producción sin un proceso adicional de verificación o datos de entrenamiento más amplios.
- El dataset de entrenamiento tiene solo 325 filas (cobertura 0,325), lo que limita la generalidad del ajuste y aumenta el riesgo de sobreajuste al estilo de razonamiento del dataset `gsm8k-jv-rft-pairs`.
- La evaluación se realiza con el scorer `numeric_match_locale` y decodificación determinista; no se han documentado evaluaciones con muestreo ni con otras métricas (exactitud de razonamiento, coherencia del paso intermedio).
- No hay información sobre sesgos lingüísticos, sesgos de género/raza ni de calidad del javanés generado (tipo de alfabeto o registro); el tag `language: [jv]` no especifica variante.
- El modelo se entrenó con `train_on_inputs` activado, por lo que su comportamiento en conversación multi-turno puede estar sesgado hacia contextos de tipo instrucción con respuesta incrustada.
- Licencia MIT permite uso comercial sin restricciones, pero el modelo base Qwen3.5-2B tiene su propia licencia, no documentada en la información, que debe verificarse antes de combinar y redistribuir.
- La ficha no declara soporte de tool calling, agentes, visión ni modo de pensamiento; no deben asumirse capacidades del base no documentadas.
- El modelo base y el checkpoint provienen de un linaje experimental (configs/series/s01c_language_medium.yaml), por lo que puede existir sesgo de selección en los resultados al no estar publicados todos los checkpoints de la serie.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`)
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revisión `2b92d78b`)
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `675872dd`)
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
