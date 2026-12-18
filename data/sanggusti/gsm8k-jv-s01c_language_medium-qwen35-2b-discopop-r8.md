# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r8

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r8` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de investigación denominado "native-preference-tuning" (configuración `s01c_language_medium`, semilla 88) orientado a mejorar el razonamiento matemático en javanés (`jv`), un idioma de bajos recursos.

El método empleado es DiscOpop, una variante de optimización por preferencias que combina la pérdida DPO con una pérdida SFT sobre la respuesta elegida (`loss_types: ['discopop', 'sft']`, pesos `[1.0, 1.0]`). El ajuste se realizó mediante LoRA (r=16, alpha=32, todos los módulos lineales) sobre el conjunto de datos `sanggusti/gsm8k-jv-rft-pairs` (325 filas, cobertura 0,325), con una longitud máxima de 3072 tokens.

Su relevancia es acotada: se trata de un artefacto de investigación con fines experimentales, no de un modelo listo para producción. Los resultados de evaluación muestran que el ajuste no mejora la precisión respecto al modelo base en javanés (-0,08 puntos) y produce una ligera regresión en inglés (-1,06 puntos), lo que sugiere que el estudio explora metodologías de ajuste en idiomas de bajos recursos más que una mejora efectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; adaptador LoRA r=16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma objetivo de entrenamiento; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre `Qwen/Qwen3.5-2B`, una arquitectura transformer de la familia Qwen3.5. El ajuste se aplica como adaptador LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones específicas de Qwen (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`).

El entrenamiento usa DiscOpop, que combina DPO (beta 0,1, tau 0,05) con pérdida SFT sobre la respuesta elegida. Hiperparámetros clave: batch efectivo de 16 (batch_size 4 con acumulación de gradientes 4), learning rate 5e-6, scheduler coseno con warmup del 3%, 3 épocas, `max_length` 3072, truncamiento `keep_end` y `train_on_inputs=True`. El conjunto de datos tiene 325 filas con cobertura del 32,5%.

## Capacidades

- Generación de texto en javanés e inglés (idioma de entrenamiento principal: javanés).
- Razonamiento matemático orientado a problemas tipo GSM8K, con evaluación mediante `numeric_match_locale`.
- Ajuste por preferencias para alinear respuestas con pares de preferencia del dataset `gsm8k-jv-rft-pairs`.
- Capacidades heredadas del modelo base Qwen3.5-2B (no detalladas en la información disponible).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación en estudios sobre DPO/DiscOpop aplicados a javanés, permitiendo reproducir el experimento con la semilla 88 y la configuración `s01c_language_medium`.
- Evaluación de regresión multilingüe: útil para medir cómo el ajuste en javanés afecta al rendimiento en inglés (se observa una caída de 1,06 puntos), lo que permite estudiar el olvido catastrófico en ajustes LoRA.
- Análisis de metodologías de pérdida combinada: al usar pesos `[1.0, 1.0]` entre DiscOpop y SFT, permite comparar el efecto de esta combinación frente a DPO puro en tareas matemáticas.
- Reproducción de experimentos académicos: el modelo incluye referencias a `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json` y `docs/experiments.md`, facilitando la trazabilidad de resultados.
- Estudio de truncamiento `keep_end` en secuencias largas: con `max_length` 3072 y truncamiento por el final, es adecuado para analizar cómo afecta el recorte de contexto en problemas matemáticos extensos.
- Punto de partida para ajustes posteriores en javanés: al ser un adaptador LoRA ligero sobre Qwen3.5-2B, puede servir como inicialización para experimentos adicionales en el mismo idioma.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de confianza Wilson al 95%.

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7801 [0,757, 0,802] | 1319 | 0,7908 | -1,06 |
| jv | Checkpoint DiscOpop nativo | 0,2343 [0,212, 0,258] | 1319 | 0,2350 | -0,08 |

Los datos muestran que el ajuste no mejora la precisión en javanés respecto al modelo base y produce una ligera regresión en inglés.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El modelo base es Qwen3.5-2B y el repositorio ocupa 3,9 GB, pero no se detallan requisitos de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: biblioteca `transformers` (según la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA DiscOpop) | Base 2B + LoRA r=16 | No disponible | jv 0,2343; en 0,7801 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | jv 0,2350; en 0,7908 | No disponible | Hugging Face |
| Otros modelos de la serie s01c | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance.
- Sin mejora demostrada: el ajuste no supera al modelo base en javanés (-0,08 puntos) y lo empeora ligeramente en inglés (-1,06 puntos).
- Precisión baja en javanés (0,2343), lo que limita su uso en aplicaciones reales.
- El conjunto de entrenamiento es pequeño (325 filas, cobertura 0,325), lo que restringe la generalización.
- Idiomas: entrenado específicamente para javanés; el resto de capacidades multilingües no están documentadas.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones adicionales no detalladas aquí.
- No se documentan sesgos conocidos, riesgo de alucinación ni latencia.
- No apto para producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Referencias internas del estudio (no enlazadas): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md`
