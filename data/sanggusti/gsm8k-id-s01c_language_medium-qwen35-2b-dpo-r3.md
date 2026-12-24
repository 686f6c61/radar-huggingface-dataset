# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino por preferencias (DPO con pérdida sigmoide) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` dentro de un estudio de ajuste con preferencias nativas en datos (`s01c_language_medium`). El objetivo concreto es mejorar el rendimiento en razonamiento aritmético de tipo GSM8K en indonesio (`id`) manteniendo la capacidad en inglés.

Se trata de un artefacto de investigación de bajo rango: adaptadores LoRA (r=16, alpha=32) entrenados durante 3 épocas sobre el conjunto `sanggusti/gsm8k-id-rft-pairs` (388 filas, revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con semilla 33 y温度 de decodificación 0.0 en evaluación. El modelo es relevante como ejemplo reproducible de preferencia-tuning para un idioma de bajos recursos, con evaluación pareada frente al base en el mismo split.

El repositorio ocupa 3.9 GB y se distribuye en formato safetensors con licencia MIT. Las métricas reportadas muestran una mejora de +2,58 puntos en indonesio (0,6876 frente a 0,6619 del base) y +1,29 puntos en inglés (0,8036 frente a 0,7908), medidas con el scorer `numeric_match_locale` sobre 1319 ejemplos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en `Qwen/Qwen3.5-2B` (type `qwen3_5_text`), con adaptadores LoRA |
| Parámetros totales | no disponible (repo de 3.9 GB; parámetros del base según nomenclatura: 2B, sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length` 3072 con truncado `keep_end`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | indonesio (`id`) como idioma de entrenamiento; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA (`lora_r` 16, `lora_alpha` 32, `lora_dropout` 0.05) sobre todos los módulos lineales: `gate_proj`, `down_proj`, `q_proj`, `o_proj`, `k_proj`, `v_proj`, `up_proj`, `out_proj`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`. El ajuste es de tipo DPO con función de pérdida sigmoide (`loss_types: ['sigmoid']`, `beta` 0.1).

El entrenamiento se realizó durante 3 épocas con `learning_rate` 5e-06, scheduler coseno (`min_lr_ratio` 0.0, `scheduler_num_cycles` 0.5), `warmup_ratio` 0.03, `weight_decay` 0.0, `max_grad_norm` 1.0, `batch_size` efectivo 4 (`per_device_batch_size` 1 × `gradient_accumulation_steps` 4), `max_length` 3072 con truncado `keep_end` y `train_on_inputs: True`. Los datos provienen del conjunto de pares de preferencias `sanggusti/gsm8k-id-rft-pairs` (388 filas, cobertura 0.388), derivado de GSM8K en indonesio.

## Capacidades

- Generación de texto conversacional (`pipeline: text-generation`), con soporte multi-turno por su base Qwen.
- Razonamiento aritmético de problemas verbales tipo GSM8K, con mejora específica en indonesio.
- Capacidad en inglés como idioma secundario, con mejora reportada de +1,29 puntos.
- Ajuste por preferencias que optimiza la calidad de respuestas según pares de preferencia.
- Tool calling / function calling: no descrito en la model card.
- Soporte de agentes y multi-step reasoning: no descrito explícitamente; el razonamiento aritmético implica pasos múltiples.
- Multilingüismo: entrenado específicamente para `id`, con evaluación en `id` y `en`.
- Capacidad especial: `endpoints_compatible`, apto para despliegue en Inference Endpoints.

## Casos de uso

- Evaluación reproducible de preferencia-tuning en idiomas de bajos recursos: sirve como punto de referencia para investigar el efecto del DPO sigmoide sobre un modelo de 2B en indonesio frente al base.
- Generación de soluciones a problemas matemáticos en indonesio: el checkpoint mejora en +2,58 puntos sobre el base en GSM8K-id, adecuado como componente de un sistema de resolución de problemas verbales con evaluador numérico.
- Investigación de regresión multilingüe: el checkpoint permite estudiar cómo un ajuste DPO en un idioma afecta la capacidad en inglés (+1,29 puntos aquí), monitorizando el equilibrio entre idiomas.
- Pruebas de pipelines de ajuste LoRA y DPO: la configuración completa (hiperparámetros, módulos objetivo, datos) está documentada y permite replicar el experimento en otros modelos base.
- Servicio de text-generation vía endpoints compatibles: apto para despliegue ligero en entornos de pruebas con la librería transformers.
- Docencia y estudio de alineación: sus métricas con intervalos Wilson 95% (0,6876 [0,662, 0,712] en `id`; 0,8036 [0,781, 0,824] en `en`) sirven como material para explicar evaluación de checkpoints ajustados.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, intervalos Wilson 95%, `n` = 1319 por condición.

| Benchmark | Condición | Exactitud | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| GSM8K-en | Regresión en inglés, checkpoint DPO | 0,8036 [0,781, 0,824] | 1319 | 0,7908 | +1,29 pp | `sanggusti/gsm8k-en@675872dd` |
| GSM8K-id | Checkpoint DPO sigmoide nativo | 0,6876 [0,662, 0,712] | 1319 | 0,6619 | +2,58 pp | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el modelo base es de 2B y el repo ocupa 3.9 GB, pero no se infiere VRAM a partir de estos datos.
- GPU recomendadas: no disponibles en la información.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` y `endpoints_compatible` para Inference Endpoints; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3` | 2B base (no verificado) | no disponible | GSM8K-id 0,6876; GSM8K-en 0,8036 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B | no disponible | GSM8K-id 0,6619; GSM8K-en 0,7908 | no disponible | Hugging Face |
| Otros modelos de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | MIT | no disponible |

Los únicos datos comparables disponibles son los del propio modelo base en el mismo split; no hay información sobre modelos terceros equiparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación; el propio autor indica que debe consultarse el informe del estudio para conocer su alcance.
- Evaluación limitada a un solo benchmark (GSM8K) en dos idiomas (`id`, `en`); no hay métricas de razonamiento general, código ni MMLU.
- No se documentan sesgos, riesgos de alucinación ni comportamientos en otros dominios.
- El entrenamiento usó solo 388 filas de datos de preferencias, lo que limita la generalización del ajuste.
- El repositorio pesa 3.9 GB y no se documentan requisitos de VRAM ni opciones de cuantización; no se infiere su tamaño efectivo.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero al ser un checkpoint de investigación no hay garantías de idoneidad en producción.
- No se documentan capacidades de tool calling, agentes ni manejo de contexto en más de 3072 tokens de entrenamiento.

## Enlaces

- [Hugging Face del modelo](https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3)
- Modelo base: [Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- Conjunto de datos: [sanggusti/gsm8k-id-rft-pairs](https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs)
- Conjunto de evaluación (referencia de la model card): `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-id@4123fdb5`, sin URL explícita en la información disponible.
