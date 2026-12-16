# sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un experimento de investigación (checkpoint de desarrollo o "pilot/smoke run") orientado al idioma min (un idioma regional de Indonesia) y centrado en el método DiscOpop, que combina DPO con una pérdida de SFT sobre la respuesta elegida. El modelo está pensado para evaluar técnicas de preference tuning en escenarios de bajos recursos lingüísticos, no como un modelo listo para producción.

El autor lo enmarca dentro de un estudio denominado "native-preference-tuning" (configuración de serie `s01a_language_medium`, semilla 11), con un dataset de pares de preferencia derivado de GSM8K en min (`sanggusti/gsm8k-min-rft-pairs`, 329 filas). El ajuste se realizó con LoRA sobre todos los módulos lineales durante 3 épocas. Es relevante ahora porque documenta de forma reproducible un flujo completo de DPO + SFT en un idioma de bajos recursos, con métricas de evaluación numérica en min e inglés.

El modelo se distribuye en formato safetensors con la librería transformers y ocupa 3,9 GB en el repositorio. La model card declara licencia MIT, aunque la ficha de Hugging Face no la expone en el campo de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros de Hugging Face no esta verificado; el nombre del checkpoint indica base Qwen3.5-2B, pero no se confirma el tamano exacto) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se documentan variantes GGUF, AWQ, GPTQ, etc.) |
| Idiomas soportados | Min (declarado en la model card); evaluado tambien en ingles |
| Licencia | MIT (segun la model card); no expuesta en el campo de licencia de Hugging Face |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 en su variante de texto. Sobre esa base se aplicó un ajuste fino con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales listados: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`. Los módulos `in_proj_*` sugieren componentes de estado o atención lineal en la arquitectura base, aunque la model card no detalla la arquitectura interna.

El método de entrenamiento es DiscOpop, descrito como DPO más una pérdida de SFT sobre la respuesta elegida (chosen). Se entrenó durante 3 épocas con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max grad norm 1,0 y `train_on_inputs=True`. El dataset de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188...`), con 329 filas y una cobertura de 0,329. No se documenta el número de tokens de entrenamiento ni la composición completa del dataset más allá de su origen en GSM8K en min.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas de GSM8K (el dataset de entrenamiento y evaluación es de matemáticas de nivel escolar).
- Evaluación específica en idioma min y en inglés mediante el scorer `numeric_match_locale`, con decodificación greedy (temperatura 0,0) y máximo 2048 tokens.
- Ajuste por preferencias (DPO) que debería favorecer respuestas alineadas con las preferencias del dataset, aunque no se documentan capacidades de tool calling, agentes ni modo thinking.
- Capacidad multilingüe limitada: solo se declara min y se evalúa en inglés; no hay evidencia de soporte para otros idiomas.
- No se documentan capacidades de visión, audio ni function calling.

## Casos de uso

- Investigación en preference tuning para idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar DPO + SFT (DiscOpop) frente a otras variantes en min, gracias a las métricas de evaluación publicadas y a los pines de dataset y configuración.
- Evaluación de razonamiento aritmético en min: se puede usar para medir la precisión en problemas GSM8K traducidos al min (0,2798 en dev eval) y comparar con el modelo base.
- Estudio de transferencia cross-lingüe: al evaluarse también en inglés (0,7854 en dev eval), permite analizar cuánto del rendimiento matemático se conserva tras el ajuste en min.
- Reproducción de experimentos de alineación: la model card documenta hiperparámetros, semilla y revisión del dataset, lo que facilita replicar el run en un pipeline de investigación.
- Análisis de regresión de capacidades: útil para detectar si el ajuste por preferencias degrada el rendimiento en inglés respecto al base (la columna Delta aparece como "?" en la model card, por lo que la comparación queda pendiente).
- Prototipado de asistentes matemáticos en min: como checkpoint de desarrollo, puede servir para pruebas internas de generación de soluciones paso a paso, siempre con validación humana y sin uso en producción.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2798 [0,256; 0,305] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7854 [0,762; 0,807] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Los intervalos son Wilson al 95 %. El scorer es `numeric_match_locale` con temperatura 0,0 y máximo 2048 tokens. La referencia base y el delta no están registrados en la model card (aparecen como "?").

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 3,9 GB en safetensors; el nombre del checkpoint indica una base de 2B, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; dependería del tamaño real de la base Qwen3.5-2B y del tipo de cuantización, que no se documenta.
- Opciones de despliegue: la model card indica `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DiscOpop sobre Qwen3.5-2B) | No verificado (base 2B segun nombre) | No disponible | GSM8K min 0,2798; en 0,7854 | MIT (model card) | Hugging Face, 42 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Alternativas de preference tuning en idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la model card no incluye resultados del modelo base ni de otros métodos.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el propio autor advierte que los hiperparámetros más allá del nombre del run no están registrados en el repositorio.
- Precisión baja en min (0,2798): no es adecuado para uso en producción en tareas matemáticas en ese idioma.
- El delta frente al modelo base no está publicado (aparece como "?"), por lo que no se puede confirmar que el ajuste mejore al base.
- Dataset de entrenamiento pequeño (329 filas) y con cobertura parcial (0,329), lo que limita la generalización.
- Sesgos no documentados: no se describen sesgos conocidos ni análisis de alucinación.
- Licencia: la model card declara MIT, pero el campo de licencia de Hugging Face no la expone; conviene verificar antes de un uso comercial.
- Soporte de idiomas limitado a min e inglés según la evaluación; no hay evidencia de otros idiomas.
- No se documentan cuantizaciones ni formatos alternativos, lo que dificulta el despliegue en entornos con recursos limitados.
- El recuento de parámetros de Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
