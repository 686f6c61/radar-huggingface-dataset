# sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

El modelo `sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti dentro de un estudio de ajuste fino con preferencias nativas (serie `s01a_language_medium`). El modelo aplica el método DiscOpop, que combina DPO con una pérdida SFT sobre la respuesta elegida, usando un conjunto de datos de pares de preferencia en idioma min (minangkabau) con problemas de aritmética de GSM8K adaptados a ese idioma.

Se trata de un checkpoint de desarrollo (pilot/smoke run) con 329 filas de entrenamiento y 3 épocas, orientado a investigación sobre ajuste fino de preferencias en idiomas de bajos recursos. Su relevancia radica en documentar la viabilidad de aplicar DPO+SFT sobre un modelo base de 2B de parámetros en un idioma con pocos recursos, con evaluación en el conjunto de desarrollo de GSM8K en min (27,60 % de precisión) y en inglés (77,56 %).

El repositorio ocupa 3,9 GB y se distribuye en formato safetensors con la librería transformers. La model card indica licencia MIT, aunque la metadata de Hugging Face no la refleja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tag `qwen3_5_text`); el checkpoint incorpora adaptadores LoRA sobre módulos lineales |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Min (minangkabau) según la model card; evaluación también en inglés |
| Licencia | MIT (según la model card; no consta en la metadata de Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5. Sobre esa base se aplica un ajuste fino con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales, incluyendo `gate_proj`, `down_proj`, `up_proj`, `q_proj`, `out_proj`, `k_proj`, `v_proj`, `o_proj` y los módulos de proyección de atención `in_proj_qkv`, `in_proj_a`, `in_proj_z`, `in_proj_b`. El método de entrenamiento es DiscOpop, que suma una pérdida DPO con una pérdida SFT sobre la respuesta elegida, con `train_on_inputs=True`.

Los hiperparámetros registrados son: batch size 4, learning rate 0,0002, 3 épocas, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0 y max grad norm 1,0. El conjunto de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura de 0,329. La semilla es 11. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá de esa referencia.

## Capacidades

- Generación de texto y razonamiento aritmético sobre problemas de tipo GSM8K, tanto en min como en inglés.
- Ajuste de preferencias orientado a respuestas de mayor calidad en el idioma de destino (min).
- Evaluación con scorer `numeric_match_locale` a temperatura 0,0 y máximo 2048 tokens, lo que indica soporte para respuestas numéricas de formato libre.
- Capacidad multilingüe limitada: entrenado y evaluado en min, con evaluación complementaria en inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Investigación sobre ajuste fino de preferencias en idiomas de bajos recursos: el checkpoint sirve como referencia reproducible (semilla 11, hiperparámetros documentados) para comparar DiscOpop frente a DPO puro o SFT en un idioma con pocos datos.
- Evaluación de la transferencia cross-lingüe: al medirse en min (27,60 %) e inglés (77,56 %) sobre el mismo split, permite analizar cuánto del rendimiento aritmético se conserva tras el ajuste en un idioma de bajos recursos.
- Experimentos de ablación de hiperparámetros: la serie `s01a_language_medium` y el nombre del checkpoint (lr5e6, e3, s01a) permiten rastrear variantes de learning rate, épocas y configuración de datos.
- Generación de respuestas numéricas en min para tareas educativas de aritmética elemental, con la cautela de que la precisión en min es baja (0,2760).
- Punto de partida para ajustes posteriores: al ser un checkpoint LoRA sobre Qwen3.5-2B, puede servir como inicialización para experimentos adicionales de preferencias o SFT en min.
- Validación de pipelines de evaluación: el scorer `numeric_match_locale` y los splits `sanggusti/gsm8k-min@d468efb6` y `sanggusti/gsm8k-en@7b1298ef` permiten reproducir la evaluación con intervalos de Wilson al 95 %.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2760 [0,253; 0,301] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7756 [0,752; 0,797] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Los intervalos son Wilson al 95 %. La referencia base y el delta no están disponibles en la model card (aparecen como "?"). El scorer es `numeric_match_locale` con temperatura 0,0 y máximo 2048 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no debe inferirse de ese dato.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica `library_name: transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, ni de métricas de referencia del modelo base (`Qwen/Qwen3.5-2B`) en los mismos splits. No es posible construir una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparámetros más allá del nombre del run no están registrados en el repo.
- Precisión baja en el idioma objetivo: 0,2760 en min frente a 0,7756 en inglés, lo que sugiere una transferencia limitada al idioma de bajos recursos.
- Conjunto de entrenamiento pequeño (329 filas, cobertura 0,329), con riesgo de sobreajuste y de generalización pobre.
- Riesgo de alucinación en respuestas numéricas no cuantificado; el scorer `numeric_match_locale` solo mide coincidencia numérica.
- Licencia: la model card declara MIT, pero la metadata de Hugging Face no la refleja; conviene verificar antes de uso comercial.
- Idiomas soportados no disponibles en la metadata de Hugging Face; la model card solo declara min.
- Longitud de contexto no documentada; la evaluación usa máximo 2048 tokens, pero no se confirma como límite del modelo.
- No se documentan mitigaciones de sesgo ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
