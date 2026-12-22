# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con función de pérdida sigmoid) desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste de preferencias nativo (`s01c_language_medium`, semilla 33) orientado a mejorar el rendimiento en balinés (`ban`), una lengua de bajos recursos de Indonesia, sobre el conjunto de datos `sanggusti/gsm8k-ban-rft-pairs`.

El modelo aborda un problema concreto: la degradación del razonamiento matemático en lenguas de bajos recursos cuando se parte de un modelo base multilingüe. Mediante LoRA (r=16, alpha=32) sobre todos los módulos lineales y DPO sigmoid, se busca mejorar la precisión en problemas GSM8K traducidos al balinés sin sacrificar el rendimiento en inglés.

Es relevante como artefacto de investigación reproducible: documenta hiperparámetros completos, revisiones fijadas del dataset y métricas de evaluación con intervalos de confianza de Wilson, lo que permite auditar el efecto del ajuste de preferencias en un idioma de bajos recursos. El tamaño del repositorio es de 3,9 GB y la licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 3072 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Balinés (`ban`); el modelo base es multilingüe, pero la ficha solo declara `ban` |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene aplicando LoRA sobre el modelo base Qwen/Qwen3.5-2B. Los módulos objetivo del adaptador incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, además de módulos específicos de la arquitectura base (`in_proj_z`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `out_proj`), lo que sugiere una arquitectura híbrida con componentes de proyección adicionales. Los hiperparámetros del adaptador son r=16, alpha=32, dropout=0.05 y entrenamiento sobre todos los módulos lineales.

El ajuste se realiza con DPO de pérdida sigmoid (beta=0.1) sobre 364 filas del dataset `sanggusti/gsm8k-ban-rft-pairs` (revisión `c8727510c990e33585e938b9f9c8461d2ec12a66`, cobertura 0.364). Se usan 3 épocas, learning rate 5e-6 con scheduler coseno (0.5 ciclos, warmup ratio 0.03), batch efectivo de 16 (batch 4, acumulación de gradientes 4, batch por dispositivo 1), `max_length` 3072, truncado `keep_end`, `train_on_inputs=True` y weight decay 0.0.

## Capacidades

- Generación de texto conversacional (`pipeline: text-generation`, etiqueta `conversational`).
- Razonamiento matemático en balinés: el objetivo declarado del ajuste es mejorar la precisión en GSM8K traducido a `ban`.
- Razonamiento matemático en inglés: el checkpoint mantiene (y ligeramente mejora) el rendimiento en el conjunto GSM8K en inglés.
- Capacidad multilingüe heredada del modelo base Qwen/Qwen3.5-2B, aunque la ficha solo declara soporte para `ban`.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Investigación en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla fija, revisión de dataset fijada) para estudiar cómo DPO sigmoid afecta a un idioma de bajos recursos frente al modelo base.
- Evaluación de regresión multilingüe: permite medir si el ajuste en balinés degrada el rendimiento en inglés, con datos de evaluación emparejados (`gsm8k-ban` y `gsm8k-en`, n=1319 en ambos).
- Prototipado de tutores matemáticos en balinés: el modelo puede generar respuestas a problemas aritméticos de tipo GSM8K en `ban`, útil para experimentos de educación asistida en esa lengua.
- Línea base para posteriores ajustes: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir de punto de partida para experimentos adicionales de SFT o RLHF en la misma familia de modelos.
- Estudio de métodos de pérdida DPO: al documentar `loss_types: ['sigmoid']` y todos los hiperparámetros, es adecuado para comparar variantes de DPO (sigmoid frente a otras) en el mismo pipeline.
- Despliegue experimental en entornos de investigación: con `transformers` y compatibilidad con endpoints, puede servirse en infraestructura de laboratorio para pruebas internas, no para producción orientada a usuarios finales.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale` (principal), temperatura de decodificación 0.0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %; delta es la diferencia en puntos de precisión respecto al modelo base evaluado en el mismo split.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| ban | Checkpoint DPO-sigmoid nativo | 0.2229 [0.201, 0.246] | 1319 | 0.1827 | +4.02 | `sanggusti/gsm8k-ban@cfd6043c` |
| en | Regresión en inglés, checkpoint DPO | 0.7998 [0.777, 0.821] | 1319 | 0.7908 | +0.91 | `sanggusti/gsm8k-en@675872dd` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el recuento de parámetros no está verificado y no se debe inferir del tamaño del repositorio, 3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r3 | No disponible | No disponible | ban: 0.2229; en: 0.7998 | MIT | Hugging Face (27 descargas) |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | ban: 0.1827; en: 0.7908 | No disponible | Hugging Face |
| Otros checkpoints DPO de la misma serie (`s01c_language_medium`) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoría (ajuste de preferencias para lenguas de bajos recursos).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está pensado para producción.
- Precisión baja en balinés: 0.2229 en GSM8K-ban, aunque supone una mejora de +4,02 puntos sobre el base. El rendimiento absoluto sigue siendo limitado.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de alucinación.
- Cobertura de datos reducida: el entrenamiento usa 364 filas con cobertura 0.364 del dataset, lo que limita la generalización.
- Sesgos: no se documentan análisis de sesgos; el modelo hereda los del base Qwen/Qwen3.5-2B.
- Idioma: la ficha solo declara `ban`; el soporte multilingüe depende del modelo base y no está verificado en este checkpoint.
- Licencia MIT: permite uso comercial, pero el modelo base tiene su propia licencia que debe revisarse por separado (no disponible en la información proporcionada).
- Sin datos de cuantización ni de requisitos de hardware: no se puede garantizar su despliegue en GPU de consumo sin verificación previa.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluación (ban): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
