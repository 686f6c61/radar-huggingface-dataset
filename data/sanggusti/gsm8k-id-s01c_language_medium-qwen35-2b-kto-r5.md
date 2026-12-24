# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5` es un checkpoint de ajuste fino por preferencias con KTO (Kahneman-Tversky Optimisation) del modelo base Qwen/Qwen3.5-2B, desarrollado por el autor «sanggusti» como parte de un estudio de investigación de preferencias nativas centrado en el indonesio (`id`) como lenguaje de entrenamiento. El modelo se orienta a aritmética de tipo GSM8K en indonesio, un escenario de recursos lingüísticos escasos, y persigue una mejora medible en esa tarea sin degradar el rendimiento en inglés.

Técnicamente, se trata de un adaptador LoRA sobre el modelo de texto Qwen3.5-2B (arquitectura Qwen3.5 con módulos lineales ajustados en todas las proyecciones), entrenado durante 3 épocas con 388 pares de preferencia del dataset `sanggusti/gsm8k-id-rft-pairs`, longitud máxima de 3072 tokens, `lora_r=16` y `lora_alpha=32`. La relevancia actual radica en que publica tanto el incremento de precisión en indonesio (+1,44 puntos) como un control de regresión en inglés (+1,14 puntos), documentando requisitos y evaluación reproducibles.

El checkpoint pesa 3,9 GB y se distribuye en formato safetensors bajo licencia MIT. Al ser un artefacto de investigación con solo 75 descargas en el momento de la consulta, debe tratarse como material experimental y no como un modelo de producción listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer text-generation (Qwen3.5), con ajuste fino LoRA KTO sobre modelo base Qwen/Qwen3.5-2B |
| Parametros totales | No disponible de forma verificable; el repo pesa 3,9 GB y el modelo se denomina 2B, pero el recuento no está verificado |
| Parametros activos | No aplica (no se indica arquitectura MoE) |
| Longitud de contexto | No disponible; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se listan variantes GGUF o AWQ) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; inglés como control de regresión en evaluación |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca transformers) |
| Pipeline | text-generation |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | KTO (preferencias), LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) |
| Dataset de entrenamiento | sanggusti/gsm8k-id-rft-pairs (revision 8452b953..., 388 filas) |
| Hyperparametros clave | `learning_rate=5e-06`, `batch_size=4`, `gradient_accumulation_steps=2`, `per_device_batch_size=2`, 3 épocas, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `beta=0.1`, `weight_decay=0.0`, `max_grad_norm=1.0` |
| Modulos entrenados | `v_proj`, `up_proj`, `q_proj`, `in_proj_b`, `in_proj_a`, `out_proj`, `in_proj_qkv`, `k_proj`, `gate_proj`, `down_proj`, `o_proj`, `in_proj_z` |
| Fecha de creacion | 2026-12-10 |
| Ultima actualizacion | 2026-12-21 |
| Descargas | 75 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de generación de texto. Sobre él se aplica un ajuste fino LoRA dirigido a todas las proyecciones lineales relevantes (atención, MLP y proyecciones híbridas/salientes del bloque Qwen3.5), con rango 16 y alpha 32, y `train_on_inputs=True`. El objetivo de optimización es KTO con `beta=0.1`, una pérdida de preferencias que penaliza de forma asimétrica las salidas deseables e indeseables, adecuada para datasets pequeños de pares de preferencia.

El entrenamiento use 388 pares del dataset `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), durante 3 épocas, con longitud máxima 3072, lote efectivo de 4 (2×2 con acumulación 2), tasa de aprendizaje 5e-06 con calendario coseno y `warmup_ratio=0.03`. El autor indica que es un checkpoint derivado de un estudio de preferencias nativas (`s01c_language_medium`), semilla 55, con evaluación primaria mediante `numeric_match_locale`, temperatura de decodificación 0.0 y máximo de 2048 tokens generados. No se dispone de detalles sobre composición del dataset más allá de las 388 filas, ni sobre cascadas RLHF/DPO adicionales.

## Capacidades

- Generación de texto en indonesio (`id`), con evaluación específica en tareas aritméticas tipo GSM8K.
- Resolución de problemas matemáticos de tipo GSM8K en indonesio, mediante emparejamiento numérico (`numeric_match_locale`).
- Conversación multirronda: el tag `conversational` aparece en la información del repositorio, aunque no se detalla el formato de chat empleado.
- Capacidad de actuación como modelo de texto generalista heredada de Qwen3.5-2B (generación, razonamiento básico), aunque no está validada específicamente en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso explícito: no disponible.
- Capacidades multilingües: limitadas a indonesio e inglés en evaluación; no se declaran más idiomas.
- Capacidades de visión y audio: no disponibles (el tag de arquitectura es `qwen3_5_text`, orientado a texto).

## Casos de uso

- Investigación en ajuste fino por preferencias de bajo coste: el checkpoint sirve como referencia reproducible para reproducir el estudio `s01c_language_medium` (semilla 55, KTO sobre LoRA) y comparar el efecto de distintas configuraciones de datos en indonesio.
- Evaluación de aritmética en indonesio: útil como línea base para medir el impacto del ajuste KTO en GSM8K-indonesio (0,6763 de precisión en el split de evaluación frente a 0,6619 del base).
- Control de regresión en inglés: el autor reporta 0,8021 de precisión en GSM8K-inglés, lo que permite usar el checkpoint para comparar cómo afecta el ajuste en indonesio a las capacidades en inglés.
- Prototipado de asistentes matemáticos educativos en indonesio: el modelo puede utilizarse en entornos controlados (temperatura 0.0) como base de tutores que resuelven problemas numéricos, siempre que se valide su fiabilidad antes de llevarlo a producción.
- Pruebas de pipelines de evaluación: la selección de hiperparámetros y sondas (KTO, `numeric_match_locale`, intervalos Wilson 95%) hacen del modelo un candidato para probar herramientas de evaluación.
- Validación de datasets de preferencia en idiomas de baja disponibilidad: el checkpoint ejemplifica cómo emplear pares RFT (388 filas) en un idioma de recursos escasos y puede servir como plantilla para nuevos idiomas o tareas.
- Base para experimentos de adaptación ligera: al ser un adaptador LoRA pequeño sobre Qwen3.5-2B, puede cargarse junto al modelo base en flujos de investigación que necesiten experimentar con variacion de hiperparámetros.

## Benchmarks y rendimiento

Datos publicados en la model card. Métrica primaria: `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens; intervalos Wilson 95%; "base" es el modelo base fijado en el mismo split; delta = checkpoint - base en puntos de precisión.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresión en ingles, checkpoint KTO | 0,8021 [0,780; 0,823] | 1319 | 0,7908 | +1,14 | sanggusti/gsm8k-en@675872dd |
| id | Checkpoint KTO nativo en indonesio | 0,6763 [0,651; 0,701] | 1319 | 0,6619 | +1,44 | sanggusti/gsm8k-id@4123fdb5 |

No se han publicado más resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma verificable. El recuento oficial de parámetros (marcado como no verificado en la información) no permite inferir con fiabilidad el tamaño de pesos ni la VRAM; el repositorio pesa 3,9 GB en safetensors.
- GPU recomendadas: no disponible. Al partir de Qwen/Qwen3.5-2B (nomenclatura 2B), cabría esperar que se ejecute en GPU de consumo con suficiente VRAM, pero no hay confirmación en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: transformers es la librería declarada; vLLM, llama.cpp, Ollama, TGI y similares no se mencionan. No hay variantes GGUF ni cuantizaciones publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparaciones con modelos alternativos de la misma categoría (ajustes KTO/LoRA en indonesio sobre modelos de ~2B). Se ofrecen únicamente referencias internas:

| Modelo | Parametros | Contexto | Rendimiento (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5 | no verificados (repo: 3,9 GB) | max_length entrenamiento 3072 | en 0,8021; id 0,6763 (numeric_match_locale, n=1319) | MIT | Publico en Hugging Face (75 descargas) |
| Qwen/Qwen3.5-2B (base) | no disponibles | no disponible | en 0,7908; id 0,6619 (misma evaluacion) | no disponible | Público (base referenciada) |
| Modelos alternativos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo describe explícitamente como «Research artifact; see the study reports for scope», por lo que no debe asumirse calidad de producción.
- Entrenamiento con solo 388 pares de preferencia y 3 épocas; el pequeño tamaño de datos aumenta el riesgo de un ajuste aprendiz con baja generalización fuera de la distribución evaluada.
- Riesgo de alucinación: no se han publicado datos específicos sobre tasas de alucinación; el modelo no dispone de evaluaciones de fidelidad ni de calibración más allá de la precisión en GSM8K.
- Cobertura lingüística limitada: el ajuste se centra en indonesio y las evaluaciones de control en inglés; no hay datos sobre otros idiomas ni sobre rendimiento fuera de tareas aritméticas.
- El aviso del estudio indica que el recuento de parámetros no está verificado, de modo que no deben inferirse tamaños de pesos o requisitos de VRAM directamente del nombre «2b».
- Es un adaptador LoRA: debe cargarse junto a Qwen/Qwen3.5-2B y las dependencias compatibles de transformers; no se publica versión fusionada ni cuantizada.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado para este checkpoint, aunque este disponible en el modelo base, no hay validación en esta adaptación.
- Licencia MIT del checkpoint: permite uso comercial según el texto de la licencia, pero el uso comercial está condicionado por la licencia del modelo base Qwen/Qwen3.5-2B, cuyos términos no se incluyen en la información disponible.
- Contexto de entrenamiento de 3072 tokens: se desconocen los límites efectivos de contexto en inferencia; no se debe asumir una ventana mayor.
- No se publican cuantizaciones (GGUF, AWQ, etc.), por lo que el despliegue en hardware limitado no está contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5
- Dataset de entrenamiento: sanggusti/gsm8k-id-rft-pairs (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, no se proporciona URL directa en la información).
- Modelo base: Qwen/Qwen3.5-2B (no se proporciona URL directa en la información).
- Datasets de evaluación: sanggusti/gsm8k-en@675872dd y sanggusti/gsm8k-id@4123fdb5 (sin URL directa en la información).
- Repositorio y documentación del estudio: no disponibles (la model card menciona `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/` y `docs/experiments.md` sin enlaces).
