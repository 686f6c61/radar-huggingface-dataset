# sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigación publicado en Hugging Face por el usuario `sanggusti`. Se trata de un ajuste fino por DPO (Direct Preference Optimization) sobre una base identificada en el nombre como Qwen 3.5 de 2B parámetros, entrenado sobre el dataset GSM8K en una variante lingüística que el identificador etiqueta como `jv` (probablemente javanés). El nombre codifica la configuración del experimento: función de pérdida sigmoide, learning rate 5e-6, 3 épocas, semilla 01a y un prefijo `pref-r1` que sugiere un conjunto de preferencias de primera ronda.

El modelo tiene 1.881.825.088 parámetros reales según los pesos en safetensors, lo que confirma que se trata de una variante de ~2B. La arquitectura declarada en los tags es `qwen3_5_text`, es decir, la rama puramente textual de la familia Qwen 3.5, empaquetada para `transformers`. El repositorio ocupa 3,9 GB, coherente con pesos en bf16/fp16 sin cuantizar.

Su relevancia es limitada y muy específica: no es un modelo de producción, sino un artefacto de ablación que documenta el efecto de una receta DPO concreta sobre el razonamiento matemático en una lengua de bajos recursos. La model card está generada automáticamente y no aporta información sustantiva sobre datos, hiperparámetros o evaluación, por lo que la mayor parte de los datos técnicos debe inferirse del identificador y de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen 3.5 (tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; compatible con cuantización estándar de transformers (GPTQ, AWQ, GGUF vía conversión) |
| Idiomas soportados | no disponible (el identificador sugiere javanés y inglés para GSM8K) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 3,9 GB |
| Metodo de ajuste | DPO (tag `dpo`, `trl`), pérdida sigmoide, lr 5e-6, 3 épocas |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen 3.5 en su variante textual (`qwen3_5_text`), un transformer decoder-only con atención causal estándar. El checkpoint no introduce cambios estructurales: es un ajuste fino sobre una base preentrenada. El tamaño de 1,88 B de parámetros encaja con la variante pequeña de la familia, pensada para inferencia en hardware de consumo.

El entrenamiento consistió en una fase de DPO sobre el modelo base, con los hiperparámetros codificados en el nombre: variante de pérdida sigmoide (la formulación original de DPO de Rafailov et al.), learning rate 5e-6, 3 épocas y semilla 01a. El conjunto de preferencias se construyó a partir de GSM8K en la variante `jv`, lo que sugiere un experimento de alineación para razonamiento matemático en javanés. No se documenta el número de pares de preferencia, la composición del dataset, ni si hubo fases previas de SFT. La referencia al paper arXiv:1910.09700 en los tags corresponde a la calculadora de impacto ambiental de Lacoste et al., no a un paper del modelo.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Razonamiento matemático de tipo GSM8K, presumiblemente en javanés e inglés, aunque no hay evaluación publicada.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas frente a la base, sin datos que cuantifiquen la mejora.
- Compatibilidad con `endpoints_compatible`, lo que permite desplegarlo en Inference Endpoints de Hugging Face.
- Soporte de tool calling: no disponible.
- Capacidades de agente multi-paso: no disponible.
- Multilingüismo: no disponible más allá de la indicación del identificador.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en alineación de modelos pequeños: sirve como punto de comparación en ablaciones de DPO (pérdida sigmoide frente a IPO, KTO o variantes) sobre una base de 2B, permitiendo aislar el efecto de la receta.
- Estudio de razonamiento matemático en lenguas de bajos recursos: el checkpoint documenta un intento de mejorar GSM8K en javanés, útil para quienes investigan transferencia cross-lingüe en modelos pequeños.
- Reproducción de experimentos: el nombre codifica todos los hiperparámetros, lo que facilita replicar la receta con otras semillas o datasets.
- Evaluación de robustez de DPO en modelos de ~2B: permite medir si el ajuste por preferencias degrada capacidades generales (olvido catastrófico) en un modelo ya de por sí limitado.
- Base para posteriores ajustes: al ser un checkpoint intermedio, puede servir de punto de partida para SFT adicional o para RLHF con recompensas verificables en tareas matemáticas.
- Despliegue de bajo coste en entornos de prueba: con 1,88 B de parámetros cabe en GPUs de consumo y permite validar pipelines de inferencia con `transformers` o `vLLM` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card está generada automáticamente y la sección de evaluación contiene únicamente marcadores `[More Information Needed]`. No deben inferirse cifras de GSM8K a partir del nombre del checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: ~3,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 5 y 7 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~2 GB de pesos; en 4 bits, ~1 GB, con margen para contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en bf16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` (nativo), `vLLM` y TGI para serving, `llama.cpp`/Ollama tras conversión a GGUF, y Hugging Face Inference Endpoints por el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1 | 1,88 B | no disponible | no disponible | Hugging Face | Checkpoint de investigación DPO, sin evaluación publicada |
| Qwen 3.5 2B (base) | ~2 B | no disponible | no disponible | Hugging Face | Modelo base del que deriva; capacidades generales superiores por no estar sobreajustado a GSM8K-jv |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32 768 | Apache 2.0 | Hugging Face | Alternativa consolidada de tamaño similar con licencia permisiva y evaluación publicada |
| SmolLM2 1.7B Instruct | 1,7 B | 8 192 | Apache 2.0 | Hugging Face | Alternativa pequeña con licencia clara y benchmarks publicados |

La comparación es aproximada: no hay datos de rendimiento del modelo evaluado, y las alternativas se incluyen por rango de parámetros, no por equivalencia funcional.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta datos de entrenamiento, evaluación ni uso previsto; cualquier uso en producción carece de garantías.
- Licencia no disponible: no puede asumirse uso comercial permitido. Es necesario contactar con el autor antes de cualquier despliegue.
- El ajuste DPO sobre GSM8K-jv puede inducir sobreajuste al formato de ese dataset y degradar capacidades generales (olvido catastrófico), algo habitual en modelos de 2B tras varias épocas de preferencias.
- Riesgo de alucinación elevado en un modelo de este tamaño, especialmente fuera del dominio matemático.
- Idiomas soportados no documentados; el rendimiento en castellano es incierto y probablemente inferior al de modelos multilingües con evaluación publicada.
- Longitud de contexto no disponible: no debe asumirse la ventana de la familia Qwen 3.5 sin verificar la configuración en `config.json`.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- El identificador sugiere un experimento de ablación; no es un modelo recomendado para aplicaciones finales.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Paper de DPO (Rafailov et al.): https://arxiv.org/abs/2305.18290
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
- Calculadora de impacto ambiental (Lacoste et al., arXiv:1910.09700): https://mlco2.github.io/impact
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
