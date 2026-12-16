# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

Checkpoint experimental de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de "native preference tuning" (configuración s01c_language_medium, semilla 55). El objetivo del experimento es medir cómo un ajuste fino con KTO y LoRA sobre un conjunto de datos de preferencias derivado de GSM8K afecta al rendimiento en el idioma minoritario `min` (minangkabau) y en inglés.

El modelo se entrenó con el dataset `sanggusti/gsm8k-min-rft-pairs` (329 filas) usando LoRA con r=16, alpha=32, sobre todos los módulos lineales, con 3 épocas, learning rate 5e-6 y beta=0.1. La evaluación reportada muestra una mejora de +4,25 puntos de precisión en `min` (de 0,2775 a 0,3199) a costa de una regresión de -2,20 puntos en inglés (de 0,7908 a 0,7688).

Es relevante como artefacto de investigación reproducible sobre ajuste fino de preferencias en lenguas de bajos recursos, no como un modelo listo para producción. El repositorio ocupa 3,9 GB y tiene 58 descargas y 0 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), ajuste fino con LoRA sobre Qwen/Qwen3.5-2B |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; inglés evaluado como referencia |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un ajuste fino con LoRA (r=16, lora_alpha=32, lora_dropout=0.05) sobre todos los módulos lineales, incluyendo `gate_proj`, `down_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_z`, `in_proj_b` y `out_proj`. El método de optimización es KTO (Kahneman-Tversky Optimization) con beta=0.1 y loss_type `kto`, lo que indica un ajuste basado en preferencias en lugar de supervisión directa clásica.

El entrenamiento usó el dataset `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y cobertura 0,329. Hiperparámetros: batch_size 4, gradient_accumulation_steps 2, per_device_batch_size 2, learning_rate 5e-6, 3 épocas, lr_scheduler_type cosine con 0,5 ciclos, warmup_ratio 0,03, weight_decay 0,0, max_grad_norm 1,0, max_length 3072 y train_on_inputs=True. No se reporta el número de tokens de entrenamiento ni la composición completa del dataset más allá de las filas indicadas.

## Capacidades

- Generación de texto y resolución de problemas matemáticos de tipo GSM8K (evaluado con el scorer `numeric_match_locale`).
- Razonamiento numérico en el idioma `min` (minangkabau) y en inglés, con precisión medida en ambos.
- Ajuste por preferencias mediante KTO, orientado a alinear respuestas en el idioma objetivo.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-2B (no detalladas en la información proporcionada).
- Soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste de preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 55, configuración s01c_language_medium) para medir el efecto de KTO frente a otros métodos sobre el idioma `min`.
- Evaluación de regresión multilingüe: permite cuantificar el compromiso entre mejora en el idioma objetivo (+4,25 puntos en `min`) y pérdida en inglés (-2,20 puntos), útil para diseñar estrategias de mitigación de olvido catastrófico.
- Reproducción de experimentos: los hiperparámetros y las revisiones de dataset están fijados, lo que facilita replicar el entrenamiento y auditar resultados.
- Estudio de métodos de preferencia (KTO frente a DPO u otros): el checkpoint es un artefacto concreto para comparar curvas de aprendizaje y estabilidad con beta=0,1 y LoRA r=16.
- Docencia y formación en ajuste fino con LoRA: el repositorio documenta módulos objetivo, scheduler y configuración de evaluación, útil como ejemplo práctico.
- Base para experimentos posteriores de ajuste en minangkabau: puede servir como punto de partida para ampliar el dataset o ajustar la mezcla de idiomas.
- Evaluación de pipelines de inferencia con transformers: el modelo se carga con la librería transformers y permite probar decodificación con temperatura 0,0 y max_tokens 2048, condiciones usadas en la evaluación reportada.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0, max_tokens 2048, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de precisión (checkpoint menos base).

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7688 [0,745, 0,791] | 1319 | 0,7908 | -2,20 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint KTO nativo | 0,3199 [0,295, 0,346] | 1319 | 0,2775 | +4,25 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería transformers; no se detallan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (ajuste KTO sobre Qwen3.5-2B para minangkabau) ni datos de referencia más allá del propio modelo base Qwen/Qwen3.5-2B, cuyos resultados en el mismo split se recogen en la tabla de benchmarks (0,7908 en inglés y 0,2775 en `min`).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Regresión en inglés: el ajuste empeora la precisión en inglés en 2,20 puntos (de 0,7908 a 0,7688), lo que indica olvido parcial del idioma de origen.
- Precisión absoluta baja en el idioma objetivo: 0,3199 en `min`, con intervalo de Wilson [0,295, 0,346], lejos de un uso fiable en aplicaciones reales.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el dominio evaluado es numérico (GSM8K) con scorer de coincidencia numérica, no de fidelidad factual.
- Limitaciones de contexto e idioma: solo se declara `min` en la model card; la longitud de contexto del modelo base no se detalla. El entrenamiento usó max_length 3072.
- Restricciones de licencia: la model card declara MIT, aunque el campo de licencia de la ficha de Hugging Face figura como "no disponible"; conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B antes de uso comercial.
- Dataset pequeño: 329 filas con cobertura 0,329, lo que limita la generalización del ajuste.
- Recuento de parámetros sin verificar: no se debe inferir el tamaño de pesos ni la VRAM a partir del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
