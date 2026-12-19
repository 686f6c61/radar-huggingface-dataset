# sanggusti/dev-gsm8k-en-1epoch-r1

## Resumen

`sanggusti/dev-gsm8k-en-1epoch-r1` es un checkpoint de ajuste fino (LoRA) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" en fase de desarrollo. Se trata de un adaptador entrenado con la técnica RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre datos del benchmark GSM8K en inglés, con el objetivo de mejorar el razonamiento aritmético de un modelo pequeño de 2 mil millones de parámetros.

El modelo es relevante no por su rendimiento absoluto, sino como artefacto de investigación reproducible: documenta hiperparámetros del adaptador LoRA, una evaluación con intervalo de confianza de Wilson y referencias a un registro de experimentos. Su licencia MIT y su compatibilidad con el ecosistema `transformers` lo hacen fácilmente desplegable, aunque su naturaleza de checkpoint de desarrollo (pilot/smoke run) implica que no está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (modelo base: Qwen/Qwen3.5-2B, ~2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Ingles (segun la model card: `language: [en]`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (rango `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`) aplicado sobre `Qwen/Qwen3.5-2B`. Los módulos objetivo del adaptador cubren las proyecciones de atención y MLP del transformer (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) y varios módulos específicos de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que sugiere que el modelo base incorpora capas con proyecciones de estado o atención lineal/híbrida.

El método de entrenamiento declarado es RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning) sobre datos GSM8K en inglés, en una sola época. La model card indica explícitamente que los datos de entrenamiento no están registrados en el repositorio para esta ejecución y que los hiperparámetros más allá de la configuración del adaptador tampoco se documentan. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generacion de texto en ingles con el modelo base Qwen3.5-2B.
- Razonamiento aritmetico y resolucion de problemas matematicos de nivel escolar (GSM8K), objetivo principal del ajuste.
- Razonamiento multi-paso orientado a problemas de palabras (word problems).
- Conversacion (etiqueta `conversational` en la metadata).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni function calling.
- No se documenta soporte multilingue mas alla del ingles; las etiquetas `indonesian-languages` aparecen en la metadata pero la model card declara `language: [en]`.

## Casos de uso

- Evaluacion de investigacion en razonamiento aritmetico: el checkpoint sirve como punto de comparacion en estudios de RFT-SFT sobre modelos de 2B, con metricas reproducibles (numeric_match_locale, Wilson 95%).
- Experimentos de ajuste fino con LoRA: la configuracion del adaptador (r=16, alpha=32, modulos objetivo completos) es directamente reutilizable como plantilla para nuevos experimentos sobre Qwen3.5-2B.
- Prototipado de tutores de matematicas basicas: el modelo puede resolver problemas de palabras de primaria/secundaria en ingles, adecuado para demos locales en GPU de consumo.
- Generacion de datasets sinteticos de razonamiento: el checkpoint puede usarse para producir trazas de solucion paso a paso sobre GSM8K que alimenten otros pipelines de entrenamiento.
- Validacion de pipelines de evaluacion: el scorer `numeric_match_locale` y los intervalos de Wilson documentados permiten integrar el modelo en harness de evaluacion reproducibles.
- Baseline en estudios de preferencia: al formar parte de un estudio de "native-preference-tuning", sirve como condicion de referencia frente a variantes con DPO/RLHF.
- Despliegue local en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 2B, puede cargarse en GPUs consumer para inferencia de bajo coste.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en (GSM8K) | dev eval (fuera de la matriz) | 0.6823 [0.657, 0.707] | 1319 | ? | ? |

Los intervalos son de Wilson al 95%. No se proporciona referencia del modelo base ni deltas, y la evaluacion se realizo fuera de la matriz principal del estudio. No hay resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo base de ~2B en fp16 requiere del orden de 4-5 GB de VRAM, pero este dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles. Por tamano del modelo base, cabria esperar ejecucion en GPUs consumer (RTX 3060/4060/4090) en cuantizacion, pero no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo base (2B), aunque no hay confirmacion en la model card.
- Opciones de despliegue: `transformers` (libreria declarada), con posible compatibilidad con vLLM, llama.cpp u Ollama tras fusionar el adaptador LoRA con el modelo base; no documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-en-1epoch-r1 | ~2B (base) + LoRA | No disponible | RFT-SFT sobre GSM8K | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | Modelo base generalista | No disponible | Hugging Face |
| Modelos 2B ajustados en GSM8K (p. ej. variantes de Qwen2.5-1.5B/3B) | 1.5-3B | 32K-128K tipicamente | SFT/RL sobre matematicas | Apache 2.0 / MIT | Hugging Face |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; los datos del modelo base Qwen3.5-2B (contexto, licencia exacta) no se han incluido en la ficha fuente.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): no esta pensado para produccion y los hiperparametros completos no estan registrados.
- Los datos de entrenamiento no estan documentados en el repositorio para esta ejecucion, lo que impide auditar composicion, sesgos o posibles fugas de evaluacion.
- Evaluacion limitada a un unico benchmark (GSM8K en ingles) y fuera de la matriz principal del estudio; no hay referencia del modelo base ni deltas.
- Riesgo de alucinacion inherente a modelos de 2B en tareas de razonamiento; la precision del 68,23% en GSM8K indica un margen de error considerable.
- Soporte de idiomas limitado al ingles segun la model card, pese a las etiquetas `indonesian-languages` en la metadata.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones adicionales que deben verificarse antes de redistribuir.
- No hay informacion sobre sesgos, contexto maximo efectivo ni comportamiento en dominios fuera de matematicas escolares.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-1epoch-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion: `sanggusti/gsm8k-en@7b1298ef` (referenciado en la model card)
