# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r5` es un checkpoint de ajuste fino por preferencias (KTO) desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de investigación sobre ajuste fino con preferencias nativas en entornos de bajos recursos, centrado en el idioma javanés (`jv`), y se ha entrenado con el dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas, cobertura 0.325) mediante LoRA con módulos lineales completos.

El modelo aborda un problema concreto: mejorar el razonamiento aritmético en javanés (tarea GSM8K traducida) sin degradar el rendimiento en inglés. Los resultados publicados muestran una mejora de +3,11 puntos porcentuales en exactitud sobre el modelo base en la evaluación en javanés (0,2661 frente a 0,2350), manteniendo prácticamente intacto el rendimiento en inglés (+0,30 pp, 0,7938 frente a 0,7908). Es relevante como artefacto de investigación reproducible para estudiar técnicas de alineación en lenguas de bajos recursos, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, base Qwen/Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`); evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 de tipo transformer. El ajuste se realiza mediante LoRA (r=16, alpha=32, dropout=0.05) aplicado a todos los módulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` e `in_proj_q`. La presencia de módulos `in_proj_*` sugiere componentes de tipo atención lineal o híbrida en la arquitectura base, aunque la model card no lo detalla.

El entrenamiento usa KTO (Kahneman-Tversky Optimization) con `loss_type: kto`, beta 0.1, learning rate 5e-06, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, 3 épocas, batch efectivo de 4 (per_device 2 × gradient_accumulation 2), max_length 3072 y `train_on_inputs: True`. Los datos provienen de `sanggusti/gsm8k-jv-rft-pairs` en la revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, con 325 filas y cobertura 0.325. La evaluación emplea el scorer `numeric_match_locale` con temperatura 0.0 y 2048 tokens máximos, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto conversacional en javanés e inglés.
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en javanés.
- Capacidad multilingüe limitada: entrenado específicamente para `jv` con evaluación de regresión en `en`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- El modelo base Qwen3.5-2B puede aportar capacidades adicionales, pero no están verificadas en este checkpoint.

## Casos de uso

- Investigación en alineación de lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (seed 55, configuración `s01c_language_medium`) para estudiar el efecto de KTO frente a otros métodos de ajuste por preferencias en javanés.
- Evaluación de regresión multilingüe: permite medir si el ajuste en javanés degrada el rendimiento en inglés, con datos publicados (0,7938 en inglés frente a 0,7908 del base) que facilitan la comparación entre experimentos.
- Educación matemática en javanés: el modelo puede resolver problemas aritméticos elementales en ese idioma, útil para prototipos de tutores en comunidades javanoparlantes, aunque con exactitud baja (26,61 %).
- Generación de datos sintéticos en javanés: puede emplearse para producir pares de preferencia o respuestas candidatas que alimenten pipelines de ajuste posteriores en el mismo idioma.
- Estudio de hiperparámetros LoRA: la configuración completa (r=16, alpha=32, módulos objetivo, KTO con beta 0.1) sirve de referencia para reproducir o variar experimentos en modelos de 2B.
- Benchmarking de métodos de preferencia: al incluir métricas con intervalos de Wilson y referencias al base fijado, es adecuado como línea base en comparativas de KTO, DPO y RFT sobre el mismo dataset.
- Prototipado de asistentes conversacionales en javanés: con licencia MIT y formato safetensors compatible con transformers, puede integrarse en demos de investigación sin restricciones comerciales.

## Benchmarks y rendimiento

| Eval | Condición | Exactitud | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7938 [0,771; 0,815] | 1319 | 0,7908 | +0,30 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | KTO nativo | 0,2661 [0,243; 0,291] | 1319 | 0,2350 | +3,11 | `sanggusti/gsm8k-jv@2b92d78b` |

Scorer: `numeric_match_locale`, temperatura 0.0, 2048 tokens máximos. Intervalos de Wilson al 95 %. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no debe inferirse de ese dato.
- GPU recomendadas: no disponibles. Al tratarse de un adaptador LoRA sobre un modelo base de 2B (Qwen/Qwen3.5-2B), la inferencia requiere cargar el base más el adaptador.
- Cabe en GPU de consumo: no confirmado; depende del tamaño real del base y de la cuantización elegida, datos no disponibles.
- Opciones de despliegue: transformers (librería declarada); endpoints compatibles según los tags. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r5 | No disponible (base 2B + LoRA) | No disponible (entrenamiento 3072) | GSM8K jv: 0,2661; en: 0,7938 | MIT | Hugging Face (69 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del modelo) | No disponible | GSM8K jv: 0,2350; en: 0,7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio s01c_language_medium | No disponible | No disponible | No disponible | MIT (según este checkpoint) | No disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Exactitud baja en javanés: 26,61 % en GSM8K-jv, insuficiente para uso fiable en aplicaciones matemáticas reales.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 2B con ajuste LoRA, el riesgo persiste.
- Limitaciones de idioma: entrenado solo para javanés (`jv`); el rendimiento en otras lenguas no está caracterizado salvo la regresión en inglés.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener su propia licencia que debe verificarse por separado.
- Caveat de parámetros: el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo (3,9 GB).
- Cobertura de datos limitada: solo 325 filas con cobertura 0,325, lo que restringe la generalización del ajuste.
- Sin datos de cuantización, contexto efectivo ni requisitos de hardware documentados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
