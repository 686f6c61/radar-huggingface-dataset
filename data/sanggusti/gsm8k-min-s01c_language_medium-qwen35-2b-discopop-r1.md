# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r1

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r1` es un checkpoint de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como artefacto de investigación. El modelo aplica un método denominado DiscOpop, que combina una pérdida DPO (Direct Preference Optimization) con una pérdida SFT sobre la respuesta elegida, sobre un conjunto de pares de preferencia en idioma min (minangkabau) construido a partir de GSM8K.

El entrenamiento se realizó con LoRA de rango 16 sobre todos los módulos lineales, con un máximo de 3072 tokens, 3 épocas y una tasa de aprendizaje de 5e-06. El objetivo declarado es estudiar el ajuste fino por preferencias nativo en un idioma de bajos recursos, por lo que se trata de un artefacto académico y no de un modelo listo para producción.

Su relevancia es metodológica: documenta de forma trazable (revisión de dataset, hiperparámetros, semilla 11, intervalos de confianza de Wilson) el efecto de DiscOpop frente al modelo base, con un delta de +0.08 puntos en min y +0.53 puntos en inglés. El tamaño del repo es de 3.9 GB, coherente con un adaptador LoRA más pesos base en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), según el campo `model_type` de los tags; detalles internos no disponibles |
| Parametros totales | No disponible (el modelo base se denomina "2B", pero el recuento no está verificado; no se infiere tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 3072 tokens (valor de `max_length` usado en entrenamiento; la ventana nativa del modelo base no está documentada en la ficha) |
| Tipos de cuantizacion | No disponible (solo safetensors; no se publican variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; el resto no disponible. El propio autor reporta una evaluación de regresión en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers; tags `transformers`, `safetensors`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con rango `r=16`, `alpha=32`, `dropout=0.05` y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv` e `in_proj_z`. La presencia de módulos `in_proj_*` sugiere componentes de tipo SSM o híbridos en la arquitectura base, aunque la model card no describe la arquitectura interna.

La función de pérdida combina `discopop` y `sft` con pesos `[1.0, 1.0]`, con `beta=0.1` y `discopop_tau=0.05`. El dataset es `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura declarada de 0.329. Otros hiperparámetros: `batch_size=4`, `per_device_batch_size=1`, `gradient_accumulation_steps=4`, `learning_rate=5e-06`, `lr_scheduler_type=cosine`, `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `n_epochs=3`, `train_on_inputs=True`, `truncation_mode=keep_end` y semilla 11.

No se documentan en la información disponible datos sobre número total de tokens de entrenamiento, composición detallada del dataset, ni fases de RLHF adicionales más allá de la pérdida DPO descrita.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`.
- Resolución de problemas aritméticos de estilo GSM8K, evaluada con el scorer `numeric_match_locale` (coincidencia numérica con normalización por configuración regional).
- Ajuste por preferencias orientado a idioma de bajos recursos (`min`, minangkabau).
- Capacidad multilingüe limitada: la evaluación reportada cubre inglés y min; no hay evidencia de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explícito, visión, audio ni modo de pensamiento.
- El checkpoint es un adaptador LoRA entrenado sobre un modelo base; su uso requiere cargar el modelo base `Qwen/Qwen3.5-2B`.

## Casos de uso

- Investigación en ajuste fino por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 11, revisión de dataset fijada) frente al modelo base y frente a otras configuraciones de la serie `s01c_language_medium`.
- Evaluación de métodos DPO frente a SFT puro: al combinar `discopop` y `sft` con pesos iguales, permite aislar el efecto de la señal de preferencia sobre la precisión aritmética en min.
- Reproducción de experimentos académicos: los hiperparámetros y las revisiones de dataset están documentados, lo que facilita replicar el entrenamiento en un entorno con GPU de gama media.
- Estudio de regresión multilingüe: la evaluación en inglés (0.7961 frente a 0.7908 del base) permite analizar si el ajuste en un idioma de bajos recursos degrada el rendimiento en inglés.
- Prototipado de asistentes numéricos en minangkabau: con una precisión del 27,8 % en el split evaluado, es apto para demos internas y análisis de errores, no para atención al cliente en producción.
- Análisis de currículos de entrenamiento: la configuración `truncation_mode=keep_end` y `max_length=3072` permite estudiar el efecto del truncado en problemas de cadena de razonamiento larga.
- Base para experimentos de destilación o fusión de adaptadores: al ser un LoRA de rango 16, se puede combinar o comparar con otros adaptadores de la misma serie.

## Benchmarks y rendimiento

Datos publicados en la model card. Scorer `numeric_match_locale`, temperatura de decodificación 0.0, máximo 2048 tokens, intervalos de confianza de Wilson al 95 %. El delta es la diferencia en puntos de precisión respecto al modelo base evaluado en el mismo split.

| Evaluación | Condición | Precisión | n | Base | Delta | Dataset de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0.7961 [0.773, 0.817] | 1319 | 0.7908 | +0.53 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint DiscOpop nativo | 0.2782 [0.255, 0.303] | 1319 | 0.2775 | +0.08 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible. Los intervalos de confianza se solapan ampliamente con los del modelo base en ambos casos, por lo que la mejora no es concluyente estadísticamente con los datos aportados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño de pesos no está verificado y la ficha advierte explícitamente de no inferir tamaño ni VRAM a partir del recuento de parámetros. El repo ocupa 3.9 GB en disco, lo que da una cota superior aproximada del espacio de almacenamiento, no de la VRAM necesaria.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: la librería declarada es `transformers`, con tag `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`s01c_language_medium-qwen35-2b-discopop-r1`) | No disponible (base "2B") | 3072 (entrenamiento) | GSM8K en: 0.7961; GSM8K min: 0.2782 | MIT | Hugging Face, 66 descargas, 0 likes |
| `Qwen/Qwen3.5-2B` (modelo base) | No disponible | No disponible en esta ficha | GSM8K en: 0.7908; GSM8K min: 0.2775 | No disponible en esta ficha | Hugging Face |
| Otros adaptadores de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas externas de la misma categoría (ajuste por preferencias en idiomas de bajos recursos). Se indica "no disponible".

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo califica como "Research artifact" y remite a los informes del estudio para el alcance; no está validado para producción.
- Precisión baja en el idioma objetivo: 0.2782 en GSM8K min, frente a 0.7961 en inglés. El modelo no es fiable para tareas aritméticas en minangkabau.
- Mejora marginal y no concluyente: los deltas (+0.08 en min, +0.53 en en) están dentro del solapamiento de los intervalos de Wilson con el modelo base.
- Riesgo de alucinación: no se documenta ninguna mitigación; en tareas numéricas la coincidencia exacta con el scorer no garantiza razonamiento correcto.
- Cobertura de idioma muy limitada: solo `min` está declarado; el resto de idiomas no está documentado.
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que no se detallan en esta ficha; conviene verificar la licencia del base antes de cualquier despliegue.
- Es un adaptador LoRA: no es un modelo autónomo; requiere cargar el base `Qwen/Qwen3.5-2B` con la configuración correcta.
- Dataset de entrenamiento pequeño: 329 filas con cobertura 0.329; riesgo de sobreajuste y de generalización pobre fuera de la distribución de GSM8K.
- Sin datos de sesgos, toxicidad ni evaluación de seguridad.
- Sin variantes cuantizadas publicadas, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
