# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

Checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de ajuste nativo de preferencias para lenguas de bajos recursos. Concretamente, el entrenamiento se realizó en lengua balinesa (`ban`) usando el dataset `sanggusti/gsm8k-ban-rft-pairs` (364 filas) y la técnica KTO (Kahneman-Tversky Optimization) mediante LoRA.

El modelo resuelve un problema muy acotado: mejorar el rendimiento en tareas aritméticas (estilo GSM8K) en balinés sin degradar en exceso el rendimiento en inglés. Según la model card, el checkpoint obtiene un 22,74 % de precisión en la evaluación en `ban` (frente al 18,27 % del modelo base, +4,47 puntos) y un 77,48 % en inglés (frente al 79,08 % del base, -1,59 puntos).

Es relevante como artefacto de investigación reproducible: documenta hiperparámetros completos, revisión exacta del dataset, semilla (55) y metodología de evaluación con intervalos de confianza de Wilson. No obstante, se declara explícitamente como "research artifact", con solo 25 descargas y sin validación externa conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, variante de texto `qwen3_5_text`) con adaptador LoRA entrenado sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el tamaño del repo es de 3,9 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Balinés (`ban`) como idioma de entrenamiento; el modelo base Qwen3.5-2B es multilingüe, pero no se detallan los idiomas soportados |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 en su variante de texto (`qwen3_5_text`). Sobre él se aplicó un ajuste fino con LoRA (`lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05, módulos `all-linear` sobre proyecciones de atención y MLP, incluyendo módulos específicos como `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El método de optimización es KTO (`loss_type` = kto) con `beta` = 0,1, learning rate de 5e-06, programación coseno con `warmup_ratio` = 0,03, 3 épocas, batch efectivo de 4 (2 por dispositivo con acumulación de 2), `max_length` = 3072 y `train_on_inputs` = True. La semilla empleada fue 55.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-ban-rft-pairs` (revisión `c8727510c990e33585e938b9f9c8461d2ec12a66`), con 364 filas y una cobertura de 0,364. El dataset contiene pares de preferencia generados mediante RFT (rejection fine-tuning) sobre problemas aritméticos traducidos al balinés. No se indica el número total de tokens de entrenamiento ni si hubo etapas adicionales de RLHF o DPO más allá del propio KTO.

## Capacidades

- Generación de texto conversacional en el idioma de entrenamiento (balinés) y en los idiomas que domine el modelo base.
- Resolución de problemas aritméticos de estilo GSM8K, evaluada con el scorer `numeric_match_locale` (coincidencia numérica con normalización local).
- Razonamiento numérico en contextos de bajos recursos lingüísticos, con mejora documentada de +4,47 puntos sobre el base en la evaluación en `ban`.
- Capacidad de preferencia ajustada mediante KTO: el modelo se ha optimizado para preferir respuestas correctas frente a incorrectas en el dataset de entrenamiento.
- Capacidades heredadas del base Qwen3.5-2B (generación de texto, posible tool calling, razonamiento, etc.): no se detallan en la model card y no deben asumirse sin verificar.
- No se mencionan capacidades de visión, audio, modo de pensamiento (etiquetas think) ni agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre ajuste de preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de referencia reproducible para comparar métodos (KTO frente a DPO u otros) en balinés, con hiperparámetros y semilla documentados.
- Evaluación de regresión multilingüe: permite medir cuánto se degrada el rendimiento en inglés (en este caso, -1,59 puntos) al especializar un modelo pequeño en una lengua minoritaria, útil para diseñar estrategias de mitigación de olvido catastrófico.
- Experimentos de aritmética en balinés: para investigadores que necesiten un modelo base ligero que resuelva problemas numéricos traducidos a `ban` con una precisión conocida (~22,7 %), como línea base en estudios comparativos.
- Generación de pares de preferencia adicionales: el modelo puede usarse para muestrear respuestas candidatas en balinés que luego se filtren y etiqueten para ampliar datasets de RFT o KTO.
- Docencia y divulgación sobre LoRA y KTO: el checkpoint y su model card (con todos los hiperparámetros) son un ejemplo didáctico de ajuste fino eficiente en parámetros sobre un modelo de 2B.
- Reproducción de estudios: la lineage documentada (config `s01c_language_medium.yaml`, revisión del dataset, ledger de experimentos) facilita replicar exactamente el entrenamiento y la evaluación.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| ban | Checkpoint KTO nativo | 0,2274 [0,206; 0,251] | 1319 | 0,1827 | +4,47 | `sanggusti/gsm8k-ban@cfd6043c` |
| en | Regresión en inglés, checkpoint KTO | 0,7748 [0,752; 0,797] | 1319 | 0,7908 | -1,59 | `sanggusti/gsm8k-en@675872dd` |

Los intervalos son de Wilson al 95 %. La decodificación se realizó con temperatura 0,0 y un máximo de 2048 tokens. El scorer empleado es `numeric_match_locale`. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo es de 3,9 GB, lo que sugiere pesos en precisión de 16 bits o similar para un modelo de ~2B más el adaptador; no se debe inferir la VRAM exacta a partir del recuento de parámetros no verificado.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base (2B), cabría esperar ejecución en GPUs de consumo como RTX 3090, RTX 4090 o incluso GPUs con 8-12 GB en cuantización, pero esto no está confirmado por el autor.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo base, pero no confirmado.
- Opciones de despliegue: el modelo está en formato `transformers` + `safetensors` y es compatible con endpoints (`endpoints_compatible` en los tags). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ban (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r5 | ~2B (base, no verificado) | No disponible | 0,2274 | MIT | Hugging Face (25 descargas) |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 0,1827 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del mismo estudio (s01c_language_medium) | ~2B | No disponible | No disponible | MIT (presumible) | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (ajuste de preferencias en balinés) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "Research artifact; see the study reports for scope", por lo que no está pensado para producción sin validación adicional.
- Precisión baja en la tarea objetivo: 22,74 % en la evaluación en `ban`, insuficiente para uso fiable en aplicaciones reales de resolución de problemas aritméticos.
- Regresión en inglés: el ajuste degrada el rendimiento en inglés en -1,59 puntos (de 0,7908 a 0,7748), lo que indica cierto olvido catastrófico.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un dataset pequeño (364 filas) de un idioma de bajos recursos, es probable que herede sesgos del modelo base y del proceso de traducción, pero no se detalla.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de idioma: el entrenamiento se limita al balinés (`ban`); el comportamiento en otros idiomas distintos del inglés no está evaluado.
- Licencia MIT: permite uso comercial, pero al ser un artefacto de investigación con rendimiento limitado, el uso comercial no está recomendado sin evaluación propia.
- Tamaño del dataset muy reducido (364 filas, cobertura 0,364), lo que limita la generalización.
- No se especifican requisitos de hardware, cuantizaciones soportadas ni latencias, lo que dificulta la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluación en balinés: https://huggingface.co/datasets/sanggusti/gsm8k-ban (revisión `cfd6043c`)
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `675872dd`)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
