# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r4` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de ajuste fino con preferencias nativas para lenguas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmético en balinés (`ban`), un idioma indonesio con escasos recursos, usando pares de preferencia derivados de GSM8K traducido (`sanggusti/gsm8k-ban-rft-pairs`, 364 filas).

El modelo se distribuye como adaptador LoRA fusionado o checkpoint de transformers con pesos en safetensors (tamaño de repo 3,9 GB), licencia MIT y pipeline de generación de texto. Su relevancia radica en que documenta de forma reproducible una receta completa (hiperparámetros, revisión exacta del dataset, evaluaciones con intervalos de Wilson) y muestra un compromiso típico del ajuste fino en lenguas minoritarias: mejora de +3,94 puntos en balinés a costa de una regresión de -3,11 puntos en inglés.

Es un artefacto de investigación, no un modelo listo para producción: el propio autor lo etiqueta como `research artifact`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, módulo `qwen3_5_text`; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento usó `max_length` = 3072 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Balinés (`ban`); el modelo base Qwen3.5-2B soporta multitud de idiomas, pero la ficha solo declara `ban` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un ajuste fino con LoRA (rango 16, alpha 32, dropout 0,05) sobre todos los módulos lineales, incluidas las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_b` e `in_proj_a`, lo que sugiere que el bloque base incorpora componentes de atención lineal o híbrida además de las proyecciones estándar `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El método de alineación es KTO con `beta` = 0,1 y `loss_type` = kto.

El entrenamiento usó 364 filas del dataset `sanggusti/gsm8k-ban-rft-pairs` (revisión `c8727510c990e33585e938b9f9c8461d2ec12a66`), con cobertura declarada de 0,364. Hiperparámetros: 3 épocas, batch por dispositivo 2, acumulación de gradiente 2 (batch efectivo 4), learning rate 5e-6 con scheduler coseno (0,5 ciclos, warmup 0,03), `max_grad_norm` 1,0, weight decay 0,0, `train_on_inputs` activado y semilla 44. La configuración de la serie es `s01c_language_medium` y el registro del estudio está en `docs/experiments.md`, sección 3.

## Capacidades

- Generación de texto conversacional en balinés y, por herencia del modelo base, en otros idiomas.
- Razonamiento aritmético de problemas tipo GSM8K, con evaluación mediante `numeric_match_locale` a temperatura 0,0 y hasta 2048 tokens de generación.
- Ajuste por preferencias (KTO) orientado a alinear respuestas en una lengua de bajos recursos.
- Capacidades del modelo base Qwen3.5-2B (código, matemáticas, tool calling, agentes): no disponibles de forma específica en la información proporcionada para este checkpoint.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en ajuste fino de lenguas de bajos recursos: sirve como punto de partida reproducible para comparar KTO frente a otros métodos (DPO, SFT) sobre el mismo dataset y modelo base, gracias a los hiperparámetros y revisiones de dataset publicados.
- Evaluación de regresión multilingüe: el propio autor mide el impacto en inglés (-3,11 puntos), por lo que el checkpoint es útil para estudiar el equilibrio entre mejora en la lengua objetivo y olvido catastrófico en la lengua dominante.
- Generación de respuestas matemáticas en balinés para conjuntos de evaluación: con temperatura 0,0 y el scorer `numeric_match_locale` se puede usar como línea base en benchmarks GSM8K traducidos.
- Estudio de adaptadores LoRA sobre arquitecturas Qwen3.5: los módulos objetivo incluyen proyecciones de atención lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`), lo que lo convierte en referencia para experimentos de adaptación en este tipo de bloques.
- Docencia y divulgación sobre alineación por preferencias: la ficha documenta de forma completa el pipeline (dataset, hiperparámetros, intervalos de Wilson), adecuado para explicar KTO con un caso real.
- Prototipado de asistentes conversacionales en balinés: aunque es un artefacto de investigación, puede usarse en demos locales con transformers para validar la viabilidad de un asistente en esa lengua antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens; intervalos de Wilson al 95 %; delta en puntos de precisión respecto al modelo base evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| ban | Checkpoint KTO nativo | 0,2221 [0,201; 0,245] | 1319 | 0,1827 | +3,94 | `sanggusti/gsm8k-ban@cfd6043c` |
| en | Regresion en ingles, checkpoint KTO | 0,7597 [0,736; 0,782] | 1319 | 0,7908 | -3,11 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir de ese dato.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible; el modelo base es de 2B según su nombre, lo que en principio sería apto para GPU de consumo, pero no hay datos confirmados para este checkpoint.
- Opciones de despliegue: transformers (librería declarada, con `endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, ni versiones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r4 (este) | No disponible (base 2B) | No disponible (entrenamiento con 3072) | KTO + LoRA sobre Qwen3.5-2B | MIT | Hugging Face, 26 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | No disponible | Preentrenamiento + alineación del autor original | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | Variantes de método/semilla del mismo estudio | No disponible | Referenciados en `configs/series/s01c_language_medium.yaml` |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la referencia base incluida en la tabla de evaluación (0,1827 en balinés y 0,7908 en inglés).

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente; no está pensado para producción.
- Precisión baja en la tarea objetivo: 0,2221 en balinés, aunque mejora el base (0,1827).
- Regresión en inglés: -3,11 puntos respecto al base, indicativo de olvido parcial de la lengua dominante.
- Dataset de entrenamiento pequeño: 364 filas con cobertura 0,364, lo que limita la generalización y aumenta el riesgo de sobreajuste.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas matemáticas el scorer numérico mitiga parcialmente el problema, pero no lo elimina.
- Limitaciones de contexto: la ventana máxima del modelo base no está documentada en esta ficha; el entrenamiento se limitó a 3072 tokens.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que no se detallan aquí y conviene verificar antes de uso comercial.
- Sin versiones cuantizadas publicadas (GGUF, AWQ, etc.), lo que dificulta el despliegue en entornos sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluación (balinés): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
