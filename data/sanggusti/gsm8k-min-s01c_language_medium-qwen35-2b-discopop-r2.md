# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r2

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r2` es un checkpoint de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de investigación sobre ajuste fino nativo de preferencias (denominado "native-preference-tuning study", configuración `s01c_language_medium`). El modelo está especializado en el idioma min (minangkabau, una lengua regional de Indonesia) y se ha entrenado sobre el conjunto de datos `sanggusti/gsm8k-min-rft-pairs`, una colección de 329 pares de preferencia orientados a razonamiento matemático en ese idioma.

La técnica empleada es DiscOpop, una variante que combina pérdida DPO (Direct Preference Optimization) con una pérdida SFT sobre la respuesta elegida, aplicada mediante adaptadores LoRA sobre el modelo base. Se trata de un artefacto de investigación con fines de estudio comparativo: el propio autor lo etiqueta como "research artifact" y no publica datos de idiomas soportados en la ficha de Hugging Face.

Su relevancia radica en que documenta un intento de mejorar el rendimiento en una lengua de bajos recursos mediante preferencias y ajuste supervisado, con una evaluación controlada frente al modelo base tanto en min como en inglés. Los resultados publicados muestran que el ajuste no mejora la precisión numérica respecto al base (deltas negativos de -0,08 y -0,83 puntos), lo que convierte al checkpoint en una referencia útil para estudiar los límites del ajuste por preferencias en escenarios de pocos datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer de texto, según tag de Hugging Face) |
| Parámetros totales | No disponible (el recuento de parámetros de la ficha no está verificado; no debe inferirse del tamaño del repo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (la longitud máxima de entrenamiento fue de 3072 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Min (minangkabau); el resto de idiomas no está declarado en la ficha |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales, incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos de proyección `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` (estos últimos sugieren componentes de atención lineal o híbrida en la arquitectura base, aunque la ficha no lo detalla). El método de ajuste es DiscOpop, que combina una pérdida DPO con `beta=0.1` y `discopop_tau=0.05` junto con una pérdida SFT sobre la respuesta elegida, con pesos `[1.0, 1.0]`.

El entrenamiento se realizó durante 3 épocas con `learning_rate=5e-06`, `batch_size=4`, acumulación de gradientes de 4 pasos, programador coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `max_length=3072`, truncado `keep_end` y `train_on_inputs=True`. La semilla fue 22. El conjunto de datos `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`) contiene 329 filas con una cobertura de 0,329. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto en min (minangkabau) y, presumiblemente, en inglés por herencia del modelo base, aunque solo el min está declarado.
- Razonamiento matemático orientado a problemas tipo GSM8K, dado el dataset de entrenamiento (`gsm8k-min-rft-pairs`).
- Ajuste por preferencias: el checkpoint está optimizado para alinear respuestas con pares de preferencia, no para cobertura general.
- Conversación multi-turno: la etiqueta `conversational` figura en los tags de Hugging Face.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante la infraestructura de inferencia de Hugging Face.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 22, hiperparámetros documentados) para estudiar si DiscOpop mejora o degrada el rendimiento en min frente al modelo base.
- Evaluación de regresión multilingüe: al incluir una evaluación en inglés (`gsm8k-en`) junto a la evaluación nativa en min, permite medir el coste de especializar un modelo en una lengua minoritaria sobre su rendimiento en inglés.
- Generación de respuestas matemáticas en min: para aplicaciones educativas o de divulgación en minangkabau, el modelo puede generar explicaciones paso a paso de problemas aritméticos, aunque con precisión limitada (27,67 % en la evaluación nativa).
- Servido como endpoint de texto: gracias al tag `endpoints_compatible`, puede desplegarse en la infraestructura de Hugging Face para pruebas de integración en pipelines de generación de texto.
- Estudio de métodos de alineación: la combinación DPO + SFT sobre la respuesta elegida con `loss_weights=[1.0, 1.0]` es un caso práctico para comparar variantes de DiscOpop frente a DPO puro o SFT puro.
- Base para experimentos de continuación: al estar en formato safetensors y con licencia MIT, puede reutilizarse como punto de partida para nuevos ajustes LoRA sobre el mismo dominio.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale` (principal), temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; el delta es la diferencia en puntos de precisión (checkpoint menos base).

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7824 [0,759; 0,804] | 1319 | 0,7908 | -0,83 | `sanggusti/gsm8k-en@675872dd` |
| min | Checkpoint nativo DiscOpop | 0,2767 [0,253; 0,301] | 1319 | 0,2775 | -0,08 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K estándar, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros de la ficha no está verificado y no debe inferirse del tamaño del repo (3,9 GB), por lo que no se puede dar una cifra fiable de VRAM.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: la librería declarada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-min-s01c...`) | No disponible | No disponible | 0,2767 (GSM8K-min) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,2775 (GSM8K-min) | No disponible en la información | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (presumible) | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos especializados en minangkabau o en ajuste por preferencias sobre Qwen3.5-2B) más allá del propio modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo etiqueta explícitamente como "research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Sin mejora demostrada: los deltas frente al modelo base son negativos tanto en inglés (-0,83 puntos) como en min (-0,08 puntos), dentro de los intervalos de confianza, por lo que el ajuste no aporta ganancia medible en la métrica publicada.
- Precisión nativa baja: 27,67 % en GSM8K-min, lo que limita su uso en aplicaciones reales de razonamiento matemático en minangkabau.
- Riesgo de alucinación: no se documenta ninguna mitigación específica; al ser un ajuste LoRA sobre un modelo base de 2B con datos escasos (329 filas), el riesgo de respuestas inventadas es relevante.
- Cobertura lingüística limitada: solo se declara el idioma min; el resto de idiomas no está documentado en la ficha.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero al derivar de `Qwen/Qwen3.5-2B` conviene verificar la licencia del modelo base antes de un uso comercial.
- Longitud de contexto: no declarada; la longitud máxima de entrenamiento fue de 3072 tokens, por lo que no hay garantía de comportamiento correcto más allá de esa ventana.
- Datos de entrenamiento reducidos: 329 filas con cobertura 0,329; el ajuste puede sobreajustar al conjunto de preferencias.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
