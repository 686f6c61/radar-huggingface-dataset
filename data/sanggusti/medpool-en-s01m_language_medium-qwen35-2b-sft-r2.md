# sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2

## Resumen

`medpool-en-s01m_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino (SFT con LoRA) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` en Hugging Face. Forma parte de un estudio denominado "native-preference-tuning" (configuración de serie `s01m_language_medium`), con idioma de entrenamiento `en` y semilla 22. El entrenamiento se realizó sobre el dataset `sanggusti/medpool-en-rft`, lo que sugiere un propósito de investigación centrado en preferencias y datos de baja disponibilidad (la model card incluye las etiquetas `low-resource`, `preference-tuning` y `research`).

El modelo se publica con licencia MIT según la model card, aunque el campo de licencia de la ficha de Hugging Face aparece como no disponible. El repositorio ocupa 3,9 GB y usa el formato `safetensors` con la librería `transformers`. No se han publicado evaluaciones del checkpoint: la propia model card indica explícitamente que está "unevaluated".

Su relevancia es limitada y de carácter experimental: se trata de un checkpoint de investigación sin benchmarks publicados, sin métricas de rendimiento y con información incompleta sobre el dataset de entrenamiento (filas y cobertura marcadas como desconocidas). Es útil como referencia para estudios de ajuste fino con LoRA sobre Qwen3.5-2B, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, familia `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros de la ficha no está verificado; no debe inferirse del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Inglés (`en`) según la model card; otros idiomas no disponibles |
| Licencia | MIT según la model card; campo de licencia de la ficha como no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | SFT con LoRA (RFT-SFT) |
| Dataset de entrenamiento | sanggusti/medpool-en-rft (revisión no fijada; filas y cobertura desconocidas) |
| Semilla | 22 |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base `Qwen/Qwen3.5-2B`, de la familia Qwen3.5 (tag `qwen3_5_text`). No se dispone de detalles adicionales sobre la arquitectura interna (número de capas, dimensión de atención, mecanismos de atención, etc.) en la información proporcionada.

El ajuste se realizó mediante SFT con LoRA sobre el dataset `sanggusti/medpool-en-rft`. Los hiperparámetros publicados son: `batch_size` 4, `learning_rate` 0.0002, `lora_alpha` 32, `lora_dropout` 0.05, `lora_r` 16, módulos entrenables `all-linear` con `target_modules` que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj`, `gate_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`; `lr_scheduler_type` cosine con `scheduler_num_cycles` 0.5, `warmup_ratio` 0.03, `max_grad_norm` 1.0, `weight_decay` 0.0, `n_epochs` 3 y `train_on_inputs` True. La presencia de módulos `in_proj_*` sugiere componentes de tipo SSM o híbridos en el modelo base, aunque no se confirma en la información disponible.

No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card indica que el checkpoint no fue evaluado ("unevaluated") y que las celdas de la matriz de evaluación estaban planificadas pero nunca se ejecutaron.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen3.5-2B.
- Ajuste orientado a preferencias (preference-tuning) y datos de baja disponibilidad según las etiquetas de la model card.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada (el pipeline es `text-generation`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card; otros idiomas no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre ajuste fino con LoRA: el checkpoint sirve como referencia reproducible para estudiar el efecto de SFT con LoRA sobre Qwen3.5-2B con una configuración concreta de hiperparámetros (r=16, alpha=32, 3 épocas, semilla 22).
- Experimentos de preference-tuning en inglés: útil para comparar metodologías de ajuste por preferencias en modelos pequeños de 2B, siempre que se validen con evaluaciones propias.
- Generación de texto en inglés en entornos de prototipado: puede usarse como base para pruebas de generación de texto en pipelines de investigación, dado su tamaño reducido y formato safetensors compatible con `transformers`.
- Estudio de reproducibilidad: la model card documenta linaje (configuración de serie, pines de datos, exportaciones de evaluación y ledger de experimentos), lo que facilita auditar el proceso de entrenamiento en un contexto académico.
- Punto de partida para ajustes posteriores: al ser un checkpoint SFT sobre Qwen3.5-2B, puede servir como inicialización para experimentos adicionales de ajuste con LoRA o cuantización.
- Evaluación comparativa de checkpoints de la misma serie: permite contrastar variantes (`s01m_language_medium`, distintas rondas `r2`) dentro del mismo estudio, aunque sin métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint está "unevaluated" y que las celdas de la matriz de evaluación planificada nunca se ejecutaron.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo de 3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` (librería declarada); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medpool-en-s01m_language_medium-qwen35-2b-sft-r2 | No disponible (base Qwen3.5-2B) | No disponible | Sin evaluar | MIT (model card) | Hugging Face, 312 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 2B (según nombre) | No disponible | No disponible | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01m_language_medium` | No disponible | No disponible | Sin evaluar | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint sin evaluar: la model card confirma que no se ejecutaron evaluaciones, por lo que no hay evidencia de rendimiento.
- Dataset de entrenamiento incompleto: filas y cobertura del dataset `sanggusti/medpool-en-rft` aparecen como desconocidas y la revisión no está fijada.
- Idioma limitado al inglés según la model card; no se garantiza soporte multilingüe.
- Licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Riesgo de alucinación: no evaluado; al ser un ajuste sobre un modelo de 2B, el riesgo es relevante en producción.
- Sesgos conocidos: no documentados.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con contexto largo.
- Uso en producción: no recomendado sin evaluación previa propia, dado el estado experimental y la ausencia de métricas.
- El recuento de parámetros de la ficha no está verificado; no deben inferirse requisitos de VRAM a partir del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/medpool-en-rft
