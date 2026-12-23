# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino (LoRA, método RFT-SFT) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de ajuste por preferencias sobre idiomas de bajos recursos. El modelo está especializado en jv (javanés) y se ha entrenado sobre el conjunto `sanggusti/gsm8k-jv-rft`, una versión en javanés de GSM8K orientada a razonamiento aritmético.

El propósito del checkpoint es servir como artefacto de investigación para medir el efecto del ajuste RFT-SFT con LoRA en tareas de razonamiento matemático en un idioma de bajos recursos, comparando distintas configuraciones de la serie `s01c_language_medium`. No es un modelo de propósito general: es un experimento controlado con semilla 88, 395 filas de entrenamiento y una evaluación única en jv con precisión de 0,3419 sobre 1319 ejemplos.

Su relevancia radica en que documenta de forma reproducible (revisiones de dataset fijadas, hiperparámetros completos y ledger de experimentos) cómo se comporta un modelo de 3B parámetros al adaptarse a un idioma con poca cobertura, lo que resulta útil para investigadores que trabajan en transferencia multilingüe y alineación en lenguas minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptado mediante LoRA |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama-3.2-3B-Instruct, sin dato explícito) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | jv (javanés), según el campo `language` de la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. Sobre él se aplica un ajuste fino con LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) en todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa el método RFT-SFT (supervised fine-tuning sobre datos de rejection fine-tuning) con 3 épocas, batch size 4, learning rate 2e-4, scheduler coseno con `warmup_ratio` 0.03, `max_grad_norm` 1.0, `weight_decay` 0.0 y `train_on_inputs: True`.

Los datos provienen de `sanggusti/gsm8k-jv-rft` en la revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`, con 395 filas y una cobertura de 0,395. La evaluación se realiza con el scorer `numeric_match_locale` como métrica principal, decodificación a temperatura 0.0 y un máximo de 2048 tokens. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en javanés (jv) y, por herencia del modelo base, en otros idiomas del modelo original.
- Razonamiento aritmético y resolución de problemas matemáticos de estilo GSM8K, evaluado en jv con una precisión de 0,3419.
- Ajuste fino orientado a preferencias mediante RFT-SFT, lo que implica capacidad de seguir respuestas seleccionadas por preferencia en el dominio de entrenamiento.
- Soporte de conversación multi-turno heredado del modelo base instruct.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible dentro de la serie `s01c_language_medium`, con semilla y revisión de dataset fijadas, para medir el impacto de RFT-SFT frente a otras configuraciones.
- Evaluación de razonamiento matemático en javanés: permite reproducir el benchmark `sanggusti/gsm8k-jv` con el scorer `numeric_match_locale` y comparar la precisión de 0,3419 frente a variantes de la misma serie.
- Estudio de transferencia multilingüe: al partir de Llama-3.2-3B-Instruct y adaptarlo a jv con solo 395 filas, es útil para analizar cuánto conocimiento matemático del modelo base se conserva tras un ajuste LoRA de bajo rango.
- Generación de respuestas conversacionales en javanés en entornos de investigación: el modelo puede emplearse en prototipos de asistentes en jv, siempre que se acepte su naturaleza de artefacto experimental.
- Análisis de hiperparámetros LoRA: los valores publicados (r=16, alpha=32, dropout=0.05, todos los módulos lineales) permiten replicar y variar la configuración para estudiar su efecto en idiomas de bajos recursos.
- Docencia y formación en ajuste fino: el repositorio documenta la lineage completa (config de serie, pins de datos, exports de evaluación y ledger de experimentos), lo que lo convierte en un ejemplo práctico de trazabilidad experimental.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| jv | native, contrast base | 0,3419 [0,317, 0,368] (Wilson 95 %) | 1319 | no disponible | no disponible |

El scorer empleado es `numeric_match_locale` (métrica principal), con decodificación a temperatura 0.0 y máximo de 2048 tokens. No hay referencia del modelo base en la matriz de evaluación ("No base reference available (dev evals outside the matrix)"), por lo que no se puede calcular la mejora atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 6,5 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card etiqueta el modelo como compatible con `text-generation-inference` y `endpoints_compatible`, además de `transformers`. No se documentan otras opciones (vLLM, llama.cpp, Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. Como referencia estructural, el modelo se deriva de `meta-llama/Llama-3.2-3B-Instruct`, pero no se han publicado métricas de este checkpoint frente a otras variantes de la serie ni frente a otros modelos ajustados a javanés.

| Modelo | Parámetros | Contexto | Evaluación jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8 | no disponible (base 3B) | no disponible | 0,3419 (n=1319) | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B (modelo base) | no disponible | no disponible | Llama 3.2 Community License | Hugging Face |
| Otras variantes de la serie s01c_language_medium | no disponible | no disponible | no disponible | MIT | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "Research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Riesgo de alucinación: al ser un ajuste sobre GSM8K en javanés con solo 395 filas de entrenamiento, la generalización fuera del dominio matemático es limitada y no está medida.
- Cobertura de idioma restringida: el campo `language` solo declara jv; no hay evidencia de rendimiento en otros idiomas más allá de lo heredado del modelo base.
- Sin referencia del modelo base: la evaluación no incluye la línea base, por lo que no se puede cuantificar cuánto aporta el ajuste ni descartar degradación respecto al modelo original.
- Licencia: el checkpoint se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License), cuyos términos deben respetarse al redistribuir o usar comercialmente el derivado.
- Sin datos de cuantización, contexto efectivo ni requisitos de hardware documentados, lo que dificulta planificar despliegues.
- Evaluación con un único benchmark (GSM8K en jv) y una única condición; no hay evidencia de robustez en otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
