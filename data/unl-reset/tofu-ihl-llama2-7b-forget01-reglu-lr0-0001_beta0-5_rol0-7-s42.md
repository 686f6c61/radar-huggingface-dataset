# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.5_rol0.7-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.5_rol0.7-s42` es un derivado de Llama 2 de 7.000 millones de parámetros que ha sido sometido a un proceso de *machine unlearning* sobre el conjunto de datos TOFU (Task of Fictitious Unlearning). Lo publica el usuario `unl-reset` en Hugging Face, sin documentación adicional más allá de una model card mínima que lo identifica como derivado de Llama 2 y "unlearned on TOFU".

El interés de este checkpoint no reside en sus capacidades generativas (que hereda de Llama 2 7B) sino en su uso como artefacto de investigación en desaprendizaje: permite estudiar cómo se comporta un modelo al que se le ha intentado eliminar el conocimiento de un subconjunto concreto de datos sintéticos. El nombre del repositorio codifica los hiperparámetros del experimento (forget01, reglu, lr=0.0001, beta=0.5, rol=0.7, seed=42), lo que sugiere una batería de ablaciones reproducible.

La relevancia es acotada: se trata de un modelo de nicho para investigadores en privacidad, cumplimiento del RGPD y evaluación de técnicas de unlearning, no de un modelo de propósito general. No hay información publicada sobre idiomas soportados, pipeline ni resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), derivado con unlearning |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B, presumiblemente 4096 tokens, no confirmado) |
| Tipos de cuantizacion | no disponible (repo en safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es la de Llama 2 7B: un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y RoPE para codificación posicional. El checkpoint ha sido modificado mediante una técnica de *machine unlearning* aplicada sobre el dataset TOFU, un benchmark de preguntas y respuestas sobre autores ficticios diseñado para medir la eficacia del desaprendizaje en modelos de lenguaje.

El nombre del repositorio indica los hiperparámetros del experimento: conjunto de olvido `forget01`, variante de regularización `reglu`, tasa de aprendizaje `1e-4`, `beta=0.5`, `rol=0.7` y semilla `42`. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas adicionales como RLHF o DPO. La model card no documenta el procedimiento de unlearning ni publica métricas de retención u olvido.

## Capacidades

- Generación de texto autoregresiva heredada de Llama 2 7B (no verificada tras el proceso de unlearning).
- Razonamiento y respuesta a preguntas generales, presumiblemente degradados o alterados en el dominio de TOFU.
- Capacidad de servir como referencia para evaluar la eficacia de técnicas de unlearning frente a un modelo base.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en machine unlearning: el checkpoint sirve como punto de comparación para medir cuánto conocimiento de TOFU se ha eliminado respecto al modelo base Llama 2 7B.
- Evaluación de privacidad y cumplimiento: permite estudiar si un modelo puede "olvidar" datos personales sintéticos, un requisito habitual en marcos como el RGPD.
- Reproducibilidad de experimentos: los hiperparámetros codificados en el nombre del repo permiten replicar la ablación con la misma semilla y configuración.
- Análisis de degradación: comparar la perplejidad y la calidad de generación en dominios fuera de TOFU frente al Llama 2 7B original para cuantificar el coste del unlearning.
- Benchmarking de métodos de unlearning: usar este checkpoint como baseline frente a otras técnicas (gradient ascent, preference optimization, etc.) sobre el mismo dataset.
- Docencia y divulgación: ilustrar en cursos o talleres cómo se publica un artefacto de investigación reproducible en Hugging Face con metadatos explícitos en el nombre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 13-14 GB (2 bytes por parámetro para 6.738 millones de parámetros, más overhead de activaciones y KV cache).
- VRAM estimada en int8: en torno a 7-8 GB.
- VRAM estimada en int4: en torno a 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar y lotes grandes; RTX 4090 (24 GB) para fp16 con lotes moderados; RTX 3090/4080 para cuantización int8.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 e int8, y en GPUs de 8 GB con cuantización int4.
- Opciones de despliegue: vLLM, llama.cpp (requiere conversión a GGUF), Ollama, TGI y transformers con aceleración por hardware.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (tofu-ihl-llama2-7b) | 6.738 M | no disponible | Llama 2 | Hugging Face, 0 descargas | Derivado con unlearning, sin evaluación publicada |
| Llama 2 7B (Meta) | 6.738 M | 4096 | Llama 2 | Hugging Face, ampliamente usado | Modelo base de referencia |
| Llama 2 7B Chat | 6.738 M | 4096 | Llama 2 | Hugging Face | Variante alineada para diálogo |
| TOFU baselines (p. ej. gradient ascent sobre Llama 2) | 6.738 M | 4096 | Llama 2 | Papers y repos de investigación | Métodos de unlearning comparables |

La comparación con alternativas de la misma categoría (otros checkpoints de unlearning sobre TOFU) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación sin evaluación publicada: no hay métricas de retención, olvido ni calidad de generación, por lo que no es apto para producción sin validación propia.
- Riesgo de alucinación: heredado de Llama 2 7B y potencialmente agravado por el proceso de unlearning, que puede distorsionar la distribución de respuestas.
- Sesgos conocidos: los de Llama 2 7B (sesgos de género, raza, idioma y cultura), sin documentación de mitigación adicional.
- Limitaciones de idioma: no se documentan los idiomas soportados; se presume un sesgo hacia el inglés por el dataset TOFU.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribución y restricciones de uso aceptable); conviene revisar LICENSE.txt y el Notice del repositorio.
- El proceso de unlearning no garantiza la eliminación completa del conocimiento objetivo; estudios previos muestran que la información puede recuperarse mediante ataques de extracción.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validación por parte de la comunidad.
- No se especifica el pipeline ni el formato de chat, por lo que la integración con frameworks de inferencia puede requerir configuración manual.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.5_rol0.7-s42
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Paper TOFU (Task of Fictitious Unlearning): no disponible en la información proporcionada
- Repositorio del método de unlearning: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
