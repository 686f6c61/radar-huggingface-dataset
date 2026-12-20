# sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un adaptador LoRA de ajuste fino por preferencias (DPO con variante sigmoid, según el nombre del run) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" orientado a lenguas de bajos recursos. El objetivo declarado es mejorar el razonamiento aritmético (GSM8K) en javanés (`jv`), un idioma con escasa cobertura en modelos de código abierto.

El checkpoint es experimental: la propia model card lo etiqueta como "dev checkpoint (pilot/smoke run)" y no registra los datos de entrenamiento ni la mayoría de hiperparámetros más allá de la configuración del adaptador. Su relevancia es metodológica (investigación sobre preferencias en idiomas de bajos recursos) más que de producción: con 64 descargas y 0 likes, es un artefacto de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), ajuste mediante LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se infiere del tamaño) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; capacidades multilingües heredadas del base no documentadas |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

Hiperparámetros del adaptador LoRA documentados: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, con módulos objetivo `in_proj_z`, `o_proj`, `gate_proj`, `in_proj_qkv`, `down_proj`, `up_proj`, `v_proj`, `in_proj_a`, `in_proj_b`, `k_proj`, `q_proj` y `out_proj`.

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (alpha 32, dropout 0,05) aplicado sobre Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5. El ajuste se realizó con un método de preferencias que el nombre del run identifica como DPO con función sigmoid, tasa de aprendizaje 5e-6 y 3 épocas (según la nomenclatura `dpo-sigmoid-lr5e6-e3`). Los módulos objetivo incluyen proyecciones de atención y MLP, además de proyecciones `in_proj_*` que sugieren componentes adicionales en el bloque de atención del base.

No se registran en el repositorio los datos de entrenamiento ("Training data not recorded in the repo for this run"), ni el número de tokens, ni la composición del dataset de preferencias. Tampoco se documenta si hubo etapas previas de SFT. La evaluación se realizó con el scorer `numeric_match_locale` sobre GSM8K en javanés y en inglés, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto conversacional en javanés (`jv`), idioma principal de entrenamiento.
- Razonamiento aritmético de tipo GSM8K (problemas matemáticos de primaria en varios pasos), objetivo del ajuste.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-2B (no documentadas en esta ficha; dependen del base).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: el modelo muestra rendimiento en inglés en la evaluación (0,8029 en GSM8K-en), aunque el entrenamiento se centró en javanés.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Investigación sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación en estudios que evalúan DPO frente a otros métodos en javanés, gracias a sus métricas documentadas con intervalos de confianza.
- Evaluación de razonamiento matemático en javanés: permite medir la exactitud en GSM8K-jv (0,2646 en dev) y comparar con el modelo base u otras variantes del mismo estudio.
- Reproducción de experimentos: los hiperparámetros LoRA y las referencias de linaje (configs de serie, pins de datasets, ledger de experimentos) permiten replicar el run en un entorno de investigación.
- Estudio de transferencia entre idiomas: la evaluación simultánea en javanés e inglés (0,2646 frente a 0,8029) permite analizar la brecha de rendimiento entre idioma de entrenamiento e idioma de evaluación.
- Prototipado de asistentes conversacionales en javanés: como punto de partida experimental para explorar respuestas en ese idioma, siempre con validación humana por tratarse de un checkpoint dev.
- Generación de datos sintéticos de preferencias: el adaptador puede usarse para producir pares de respuestas en javanés que alimenten posteriores rondas de ajuste, dado su carácter de piloto.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, intervalos de Wilson al 95 %:

| Eval | Condición | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| jv (GSM8K-javanés) | dev eval (fuera de la matriz) | 0,2646 [0,241; 0,289] | 1319 | no disponible | no disponible |
| en (GSM8K-inglés) | dev eval (fuera de la matriz) | 0,8029 [0,781; 0,823] | 1319 | no disponible | no disponible |

No se proporciona referencia del modelo base ("No base reference available"), por lo que no es posible cuantificar la mejora atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen/Qwen3.5-2B y de la cuantización elegida, no documentada aquí.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repo es compatible con `transformers` y con endpoints (tag `endpoints_compatible`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. El único punto de referencia interno es el propio modelo base Qwen/Qwen3.5-2B, para el que la model card indica que no hay resultados de referencia en la matriz de evaluación.

## Limitaciones y advertencias

- Checkpoint de desarrollo (piloto/smoke run): no apto para producción sin validación adicional.
- Datos de entrenamiento no registrados en el repositorio, lo que impide auditar la composición del dataset de preferencias.
- Hiperparámetros incompletos: más allá de la configuración del adaptador LoRA, no se documentan parámetros del entrenamiento (learning rate, épocas y método solo se infieren del nombre del run).
- Brecha idiomática marcada: 0,2646 en GSM8K-jv frente a 0,8029 en GSM8K-en, lo que sugiere que el ajuste no cierra la diferencia de rendimiento en javanés.
- Sin referencia del modelo base: no se puede confirmar si el ajuste mejora o degrada respecto al base.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: MIT, permisiva para uso comercial, aunque el modelo base Qwen/Qwen3.5-2B puede tener sus propias condiciones que conviene revisar.
- Longitud de contexto no documentada: limita la planificación de casos de uso con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación GSM8K-jv: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación GSM8K-en: https://huggingface.co/datasets/sanggusti/gsm8k-en
