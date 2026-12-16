# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino mediante LoRA y SFT (RFT-SFT) sobre la base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de ajuste por preferencias nativas centrado en jv (javanés) dentro del benchmark GSM8K. El problema que aborda es el razonamiento aritmético de nivel escolar en un idioma de bajos recursos: el checkpoint mejora la precisión en javanés en +6,60 puntos sobre la base sin degradar el rendimiento en inglés (+0,08 puntos), lo que lo convierte en un caso de estudio de adaptación multilingüe sin olvido catastrófico.

Se trata de un modelo de 2B parámetros (según el nombre del checkpoint y la base declarada) con arquitectura `qwen3_5_text`, distribuido en formato safetensors y compatible con la librería `transformers`. Su relevancia actual radica en que documenta de forma reproducible una receta de ajuste LoRA (r=16, alpha=32) sobre un dataset pequeño (395 filas de `sanggusti/gsm8k-jv-rft`) con evaluación estadísticamente rigurosa mediante intervalos de Wilson al 95 %. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer, según tag de la librería `transformers`) |
| Parametros totales | 2B (según identificador del checkpoint y base declarada `Qwen/Qwen3.5-2B`; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | jv (javanés) como idioma de entrenamiento; inglés evaluado como control de olvido |
| Licencia | MIT (según frontmatter de la model card; el campo de licencia de la ficha de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA con módulos entrenables de tipo all-linear: `out_proj`, `v_proj`, `in_proj_z`, `down_proj`, `in_proj_a`, `gate_proj`, `q_proj`, `up_proj`, `in_proj_b`, `o_proj`, `in_proj_qkv` y `k_proj`. Los hiperparámetros declarados son r=16, lora_alpha=32, lora_dropout=0,05, learning_rate=2e-4, batch_size=4, 3 épocas, scheduler coseno con 0,5 ciclos, warmup_ratio=0,03, weight_decay=0,0, max_grad_norm=1,0 y `train_on_inputs=True`. La semilla es 44 y la configuración de serie es `s01c_language_medium`.

El entrenamiento se realizó sobre `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y una cobertura declarada de 0,395. El método se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre LoRA, dentro de un estudio de ajuste por preferencias nativas. No se detalla la composición completa del dataset ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento aritmético de nivel escolar (GSM8K) en javanés e inglés.
- Ajuste específico para el idioma jv, con evaluación de regresión en inglés para medir olvido.
- Decodificación determinista evaluada con temperatura 0,0 y máximo de 2048 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Capacidades multilingües limitadas a los idiomas evaluados (jv e inglés); el resto de idiomas de la base no se documenta.

## Casos de uso

- Investigación en ajuste multilingüe de bajos recursos: el checkpoint sirve como referencia reproducible para estudiar cómo el SFT con LoRA sobre pocas filas (395) afecta al rendimiento en un idioma de bajos recursos sin degradar el inglés.
- Evaluación de olvido catastrófico: el par de métricas en inglés (0,7915 frente a 0,7908 de la base) permite usar este checkpoint como control en experimentos que midan regresión de capacidades tras el ajuste.
- Reproducción de estudios de preferencias: los enlaces de linaje (configs de serie, pins de dataset, exports de evaluación y ledger de experimentos) permiten replicar el pipeline RFT-SFT completo.
- Generación de soluciones aritméticas en javanés para conjuntos GSM8K traducidos: el modelo produce respuestas numéricas evaluables con el scorer `numeric_match_locale`.
- Comparación de re-instanciaciones de dataset: la evaluación sobre `gsm8k-jv-pro1` (0,2729) frente a `gsm8k-jv` (0,3010) permite analizar la sensibilidad del ajuste a la variante del conjunto de datos.
- Punto de partida para ajustes posteriores en jv: al ser un LoRA sobre una base de 2B con licencia MIT, puede servir como inicialización para tareas relacionadas en el mismo idioma.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %, n=1319 en todos los casos. La columna Delta expresa la diferencia en puntos de precisión respecto a la base fijada.

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7915 [0,769; 0,813] | 1319 | 0,7908 | +0,08 |
| jv | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3010 [0,277; 0,326] | 1319 | 0,2350 | +6,60 |
| jv (pro1) | Nativo sobre la re-instanciación pro1 | 0,2729 [0,250; 0,298] | 1319 | 0,2085 | +6,44 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,9 GB en safetensors, lo que orienta a un modelo de 2B en precisión de 16 bits (aproximadamente 4 GB de pesos). No se infiere VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la documentación; por tamaño, un modelo de 2B en fp16 cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más en fp16; no se documenta cuantización GGUF ni versiones cuantizadas en el repositorio.
- Opciones de despliegue: `transformers` (librería declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA RFT-SFT jv) | 2B | no disponible | 0,3010 (jv nativo) | MIT | Hugging Face, safetensors |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0,2350 (jv nativo) | no disponible en la información | Hugging Face |
| Alternativas de 2B en javanés | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación documentada es frente a la base `Qwen/Qwen3.5-2B`.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Precisión absoluta baja en javanés (0,3010): aunque mejora a la base, dos tercios de las respuestas evaluadas no son correctas.
- Riesgo de alucinación y errores aritméticos inherente a un modelo de 2B ajustado con 395 filas.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto; el ajuste se limita a jv y la evaluación de control a inglés.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Caveats para producción: no se documentan cuantizaciones, opciones de despliegue optimizadas ni latencias; el checkpoint no está pensado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`)
- Dataset de evaluación jv: `sanggusti/gsm8k-jv@2b92d78b`
- Dataset de evaluación jv pro1: `sanggusti/gsm8k-jv-pro1@7c93d442`
- Dataset de evaluación en inglés: `sanggusti/gsm8k-en@7b1298ef`
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Configuración de serie: `configs/series/s01c_language_medium.yaml` (referenciada en la model card, sin URL pública)
- Pins de datos: `data/dataset_revisions.json` (referenciado, sin URL pública)
- Ledger de experimentos: `docs/experiments.md` sección 3 (referenciado, sin URL pública)
