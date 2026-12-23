# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino (LoRA + SFT con RFT) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de *native preference tuning* centrado en idiomas de bajos recursos. El modelo está especializado en razonamiento matemático de tipo GSM8K en idioma `su` (sundanés), un escenario de bajos recursos dentro del grupo de lenguas indonesias.

Se trata de un artefacto de investigación más que de un modelo de producción: el autor lo etiqueta explícitamente como `research artifact`, con un conjunto de entrenamiento pequeño (390 filas) y una evaluación única sobre `sanggusti/gsm8k-su`. Su relevancia radica en documentar metodologías de ajuste fino con LoRA y preferencias nativas aplicadas a lenguas con pocos datos, no en competir en capacidades generales.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only denso), con adaptadores LoRA entrenados sobre los módulos lineales de atención y MLP. El contexto y la cuantización disponibles son los heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), ajuste fino con LoRA sobre `up_proj`, `o_proj`, `q_proj`, `v_proj`, `k_proj`, `gate_proj`, `down_proj` |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: Llama 3.2 3B Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | `su` (sundanes); el modelo base soporta multilingue, pero no se detalla en la ficha |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct` y se ajusta mediante LoRA con rango 16, `lora_alpha` 32, `lora_dropout` 0.05 y módulos lineales completos (`all-linear`). El entrenamiento usa SFT sobre el dataset `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura 0.390. Los hiperparámetros registrados son `batch_size` 4, `learning_rate` 2e-4, 3 épocas, scheduler coseno con `scheduler_num_cycles` 0.5, `warmup_ratio` 0.03, `max_grad_norm` 1.0, `weight_decay` 0.0 y `train_on_inputs` activado.

El método se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de SFT) dentro de la serie `s01c_language_medium`, con semilla 22. No se documentan en la información disponible detalles sobre la composición del dataset de preferencias, el proceso de selección de respuestas o si hubo etapas adicionales de DPO/RLHF. La innovación técnica destacable es metodológica (aplicación de RFT-SFT con LoRA a una lengua de bajos recursos), no arquitectónica.

## Capacidades

- Generación de texto en formato conversacional (hereda el formato chat de Llama 3.2 Instruct).
- Razonamiento matemático de tipo GSM8K en idioma `su` (sundanés), objetivo principal del ajuste.
- Razonamiento multi-paso implícito en problemas aritméticos de primaria (por el dominio GSM8K).
- Capacidades multilingües generales heredadas del modelo base (no verificadas en la ficha).
- No se documenta soporte explícito de tool calling, function calling ni modo agente en la información disponible.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en ajuste fino de lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para estudiar RFT-SFT con LoRA sobre sundanés, con hiperparámetros y semilla documentados.
- Evaluación comparativa de métodos de preferencia: al pertenecer a la serie `s01c_language_medium`, permite comparar variantes (idioma, tamaño, método) dentro del mismo marco experimental.
- Prototipado de tutores matemáticos en sundanés: el modelo puede resolver problemas aritméticos de nivel escolar en `su` con precisión medida del 32,22 % sobre el conjunto de evaluación, útil para medir líneas base antes de escalar datos.
- Generación de datos sintéticos en sundanés: puede usarse para producir borradores de soluciones matemáticas que luego se filtran y se incorporan a pipelines de aumento de datos.
- Estudio de transferencia lingüística: permite analizar cuánto conocimiento matemático del modelo base se conserva tras el ajuste en una lengua de bajos recursos.
- Benchmark interno de pipelines de evaluación: el scorer `numeric_match_locale` y las métricas Wilson 95 % documentadas facilitan integrar el modelo en harness de evaluación reproducibles.
- Fines educativos y demos de investigación: adecuado para demostraciones académicas sobre ajuste fino eficiente con LoRA, no para despliegue en producción.

## Benchmarks y rendimiento

Evaluación documentada en la model card (scorer `numeric_match_locale`, temperatura 0.0, `max_tokens` 2048, intervalos Wilson 95 %):

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0.3222 [0.298, 0.348] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K estándar) en la información disponible. La model card indica explícitamente que no hay referencia del modelo base ("No base reference available (dev evals outside the matrix)").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 6,5 GB, lo que sugiere pesos en precisión completa o mixta del modelo base de 3B más adaptadores.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base (3B), cabría esperar viabilidad en GPUs consumer de gama alta, pero no se documenta.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: el checkpoint es compatible con `transformers` y `text-generation-inference` (tags `text-generation-inference` y `endpoints_compatible`). No se documentan opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo se apoya en `meta-llama/Llama-3.2-3B-Instruct`, pero la ficha no incluye métricas del base ni de otras variantes de la serie `s01c_language_medium`, por lo que no es posible construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento en `su` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama 3.2 3B + LoRA RFT-SFT) | Base 3B (no verificado) | No disponible | 0.3222 en `gsm8k-su` | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | No disponible en la ficha | No disponible | Llama 3.2 Community License | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (presumible) | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo etiqueta como `Research artifact` y remite a los informes del estudio para el alcance; no está pensado para producción.
- Conjunto de entrenamiento muy pequeño (390 filas, cobertura 0.390), lo que limita la generalización y aumenta el riesgo de sobreajuste al dominio GSM8K en `su`.
- Precisión medida del 32,22 % sobre `gsm8k-su`, lejos de niveles utilizables en aplicaciones matemáticas reales.
- No hay referencia del modelo base en la evaluación, por lo que no se puede cuantificar la mejora atribuible al ajuste.
- Riesgo de alucinación en razonamiento matemático y en otros dominios no cubiertos por el dataset.
- Sesgos conocidos: no documentados en la información disponible.
- Cobertura lingüística limitada al idioma `su` en el ajuste; el comportamiento en otros idiomas no está verificado.
- Restricciones de licencia: MIT para el checkpoint, pero el uso debe respetar además la licencia del modelo base `meta-llama/Llama-3.2-3B-Instruct` (Llama 3.2 Community License), que impone condiciones adicionales para uso comercial.
- No se documentan evaluaciones de seguridad, sesgo ni robustez.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft (revisión `aea949aa550a4a515552406caf98c40807848b02`)
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su (revisión `f1708e79`)
