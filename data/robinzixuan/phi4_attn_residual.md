# robinzixuan/Phi4_attn_residual

## Resumen

Phi4_attn_residual es un checkpoint de investigación publicado por el usuario robinzixuan, construido mediante fine-tuning sobre microsoft/Phi-4-mini-instruct. Se trata de la variante "Vanilla AttnResidual baseline" del paper *Attention Sinks and Outliers in Attention Residuals* (OASIS), y su función es servir como brazo de control en la comparación experimental entre arquitecturas con AttentionResidual, variantes con Softmax1 y el modelo OASIS completo. No es un modelo pensado para uso en producción, sino un artefacto reproducible para estudiar el comportamiento de los attention sinks y los outliers de activación.

El modelo conserva la arquitectura base de Phi-4-mini-instruct (transformer causal de tipo Phi3, 4.138.011.712 parámetros según los pesos en safetensors) y añade módulos AttentionResidual que introducen un canal de normalización en profundidad. En esta variante concreta el routing en profundidad usa AttentionResidual sin null routing, y la atención a nivel de token emplea softmax estándar, sin la componente Softmax1 que caracteriza a OASIS.

Su relevancia es metodológica: permite aislar el efecto de AttentionResidual frente a OASIS en métricas de perplejidad, estadísticas de activación, sinks de atención y robustez a cuantización (W8A8 y W4A4). El checkpoint requiere código de modelado propio (no basta con transformers estándar) y su licencia es MIT, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Phi3ForCausalLM) con módulos AttentionResidual adicionales |
| Parámetros totales | 4.138.011.712 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Phi-4-mini-instruct soporta 128k tokens; esta ficha no confirma el contexto efectivo del checkpoint) |
| Tipos de cuantización | Pesos en F32 y BF16 en el repo; el paper evalúa cuantización post-entrenamiento W8A8 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (junto con config.json; sin GGUF publicado) |

## Arquitectura y entrenamiento

El modelo parte de Phi-4-mini-instruct y añade un canal de normalización en profundidad mediante AttentionResidual, que incrementa la flexibilidad de routing entre capas. En esta variante "vanilla" no se incorpora null routing: la atención a nivel de token usa softmax estándar y no existe acoplamiento entre evidencia nula y routing en profundidad. Los módulos AttentionResidual (y, en su caso, los de sink) no forman parte de la clase Phi3ForCausalLM de transformers, por lo que es imprescindible construir el modelo con el código de modelado de OASIS y cargar después el state dict con `strict=False`, verificando que no haya claves faltantes ni inesperadas.

El entrenamiento consiste en un fine-tuning desde Phi-4-mini-instruct; la model card remite al paper para la configuración exacta (datos, número de tokens, hiperparámetros y posible RLHF/DPO). El repositorio incluye `all_results.json` con la perplejidad de evaluación y estadísticas de activación por módulo generadas por el script de entrenamiento y evaluación. La innovación técnica del linaje OASIS es el estudio de cómo AttentionResidual amplifica los attention sinks y los outliers de activación, degradando la estabilidad de inferencia y la robustez a cuantización; este checkpoint es el control sin las mitigaciones de OASIS.

## Capacidades

- Generación de texto autoregresiva con causal LM, heredada del modelo base Phi-4-mini-instruct.
- Razonamiento y matemáticas: capacidades del modelo base, no re-evaluadas de forma específica en esta ficha.
- Generación de código: capacidades del modelo base, sin benchmarks publicados en la información disponible para este checkpoint.
- Tool calling y function calling: no documentado en la información disponible para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidad especial: módulos AttentionResidual para experimentación con routing en profundidad; no incluye modo thinking, visión ni audio.
- Uso principal: servir como baseline de comparación en experimentos de sinks, outliers y cuantización.

## Casos de uso

- Investigación sobre attention sinks: el checkpoint permite medir la distribución de atención por capa y comparar con las variantes OASIS y AoS del mismo autor, aislando el efecto del null routing.
- Análisis de outliers de activación: con `all_results.json` y las métricas del paper (norma infinito y curtosis) se pueden reproducir los perfiles de activación por módulo y contrastarlos con el modelo base.
- Evaluación de robustez a cuantización: sirve como referencia para comparar perplejidad y degradación bajo W8A8 y W4A4 frente a OASIS, que busca reducir la dominancia de sinks.
- Reproducibilidad de experimentos: al ser un brazo de control del paper, permite replicar las comparaciones entre las 13 variantes de la colección OASIS con el mismo pipeline de evaluación.
- Estudio de routing en profundidad: útil para analizar cómo un canal de normalización en profundidad afecta a la estabilidad del entrenamiento y a la inferencia en modelos de 4B.
- Formación y docencia: como ejemplo práctico de modificación arquitectónica sobre un transformer estándar y de los problemas de compatibilidad con transformers al introducir módulos personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `all_results.json` con perplejidad de evaluación y estadísticas de activación por módulo, y la model card remite al paper para las comparaciones completas de attention sinks, outliers (norma infinito, curtosis) y cuantización post-entrenamiento (W8A8 / W4A4) entre variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 8,3 GB solo para pesos (4,14B parámetros), más overhead de activaciones y caché KV; en FP32, unos 16,6 GB.
- GPU recomendadas: A100 40 GB o H100 para experimentación cómoda con lotes grandes; L40S o RTX A6000 como alternativas de 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16 con margen; en GPUs de 16 GB requeriría cuantización, no publicada en el repo.
- Opciones de despliegue: no es compatible con vLLM, TGI o llama.cpp de forma directa, porque los módulos AttentionResidual no existen en transformers estándar; requiere el código de modelado de OASIS y carga manual del state dict con safetensors.
- Latencia y throughput: no disponibles; al no haber kernels optimizados para los módulos adicionales, se espera un rendimiento inferior al de Phi-4-mini-instruct en implementaciones estándar.

## Comparativa con modelos similares

| Modelo | Base | Variante | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi4_attn_residual (este) | Phi-4-mini-instruct | Vanilla AttnResidual baseline | estándar | MIT | Hugging Face |
| Phi4_attn_OASIS | Phi-4-mini-instruct | OASIS (Softmax1 + null routing acoplado) | estándar | MIT | Hugging Face |
| Phi4_attn_AoS | Phi-4-mini-instruct | AoS (Softmax1 solo en atención) | estándar | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct | — | Modelo base sin modificaciones | 128k (según modelo base) | MIT | Hugging Face |

Las tres variantes derivadas comparten tamaño (4,14B) y base, y difieren únicamente en el mecanismo de routing y en el tratamiento de sinks; la comparación de rendimiento entre ellas debe consultarse en el paper, no en esta ficha.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint de investigación con fines de comparación experimental.
- Los pesos no cargan correctamente con `AutoModelForCausalLM`: transformers descarta silenciosamente los parámetros AttentionResidual y ejecuta atención estándar, por lo que las salidas no reflejan la variante.
- `trust_remote_code=True` falla actualmente porque `config.json` referencia `configuration_phi3.py` y `modeling_phi3.py`, que no están incluidos en el repositorio.
- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, es razonable esperar sus sesgos, pero no hay confirmación explícita.
- Riesgo de alucinación: no evaluado para este checkpoint; se desconoce el impacto del fine-tuning sobre la fidelidad factual.
- Idiomas soportados: no declarados; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de código de modelado publicado en el repo limita la reproducibilidad práctica.
- Contexto efectivo: no confirmado para este checkpoint; la tabla de la colección indica "standard" sin cifra concreta.
- Advertencia técnica: el paper asocia AttentionResidual con una amplificación de attention sinks y outliers, lo que puede traducirse en menor estabilidad de inferencia y peor robustez a cuantización frente a OASIS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robinzixuan/Phi4_attn_residual
- Paper: https://arxiv.org/abs/2605.17887
- Colección OASIS: https://huggingface.co/collections/robinzixuan/oasis
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Variante OASIS: https://huggingface.co/robinzixuan/Phi4_attn_OASIS
- Variante AoS: https://huggingface.co/robinzixuan/Phi4_attn_AoS
- Baseline vanilla sobre Qwen3-0.6B: https://huggingface.co/robinzixuan/qwen3-0.6b-vanilla
- Baseline vanilla sobre Llama-3.2-1B: https://huggingface.co/robinzixuan/llama-3.2-1b-vanilla
