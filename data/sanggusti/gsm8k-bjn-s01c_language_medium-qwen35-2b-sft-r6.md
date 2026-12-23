# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de preference tuning nativo (serie `s01c_language_medium`). El modelo está especializado en razonamiento aritmético en banjar (`bjn`), una lengua de Indonesia con recursos limitados, y se entrena sobre el dataset `sanggusti/gsm8k-bjn-rft` (529 filas, revisión fijada).

El propósito del checkpoint es evaluar si el ajuste fino con RFT-SFT (rejection fine-tuning seguido de supervisión) mejora la precisión numérica en un idioma de bajos recursos sin degradar el rendimiento en inglés. Según la evaluación del autor, el modelo alcanza un 41,55 % de precisión en banjar nativo (frente al 34,50 % del base, +7,05 puntos) y mantiene un 79,38 % en inglés (frente al 79,08 % del base, +0,30 puntos), lo que sugiere una mejora localizada sin olvido catastrófico apreciable.

Es relevante como artefacto de investigación reproducible: documenta hiperparámetros completos de LoRA, revisiones de dataset, intervalos de confianza de Wilson y una comprobación explícita de regresión en inglés. No está pensado como modelo de producción generalista, sino como evidencia empírica de una metodología de ajuste para lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, módulo `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Banjar (`bjn`), inglés (evaluado como control de regresión) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con módulos de atención y MLP estándar (los módulos objetivo del LoRA incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, además de `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`, lo que indica componentes de atención lineal o híbrida en el base). Sobre él se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y `all-linear` como módulos entrenables.

El entrenamiento es RFT-SFT (rejection fine-tuning seguido de supervisión) con 3 épocas, batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup del 3 %, `max_grad_norm` 1,0 y `weight_decay` 0,0. Se entrena con `train_on_inputs=True` sobre 529 filas de `sanggusti/gsm8k-bjn-rft` (revisión `790e4430`), con semilla 66. La evaluación usa el scorer `numeric_match_locale`, temperatura 0,0 y máximo de 2048 tokens.

## Capacidades

- Generación de texto conversacional en banjar e inglés.
- Razonamiento aritmético de tipo GSM8K (problemas verbales de matemáticas de varios pasos).
- Respuesta numérica evaluada con coincidencia exacta localizada (`numeric_match_locale`).
- Capacidad multilingüe limitada: banjar como idioma objetivo e inglés como idioma de control.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Ajuste de preferencias mediante RFT-SFT, orientado a mejorar la fidelidad de la respuesta numérica.

## Casos de uso

- Investigación en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible para estudiar si RFT-SFT con LoRA mejora el razonamiento aritmético en banjar frente al base Qwen3.5-2B, con intervalos de Wilson y control de regresión en inglés.
- Evaluación de olvido catastrófico: permite medir el delta en inglés (+0,30 puntos) tras el ajuste en banjar, útil para diseñar experimentos de ajuste multilingüe que preserven capacidades del idioma dominante.
- Generación de soluciones matemáticas en banjar para conjuntos GSM8K traducidos: el modelo produce respuestas numéricas evaluables con `numeric_match_locale`, adecuado para pipelines de evaluación automática en investigación.
- Estudio de hiperparámetros de LoRA: los módulos objetivo documentados (`in_proj_qkv`, `in_proj_a`, etc.) permiten replicar el experimento y comparar configuraciones de rango, alpha y scheduler en un base de 2B.
- Prototipado de asistentes educativos en banjar: con 2B de parámetros y licencia MIT, puede desplegarse en entornos de investigación para generar explicaciones paso a paso de problemas aritméticos, siempre con validación humana.
- Benchmarking de metodologías de preference tuning: el checkpoint forma parte de una serie (`s01c_language_medium`) con ledger de experimentos, útil para comparar RFT-SFT frente a otras variantes de ajuste en el mismo base y dataset.
- Reproducción de experimentos: las revisiones fijadas de dataset (`790e4430`, `87328ed9`, `7133d325`, `675872dd`) y la configuración de la serie permiten reconstruir el entrenamiento y la evaluación.

## Benchmarks y rendimiento

Evaluación del autor con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %, n=1319 en cada condición. El delta es la diferencia en puntos de precisión respecto al base fijado evaluado en el mismo split.

| Eval | Condición | Precisión | n | Base | Delta | Dataset de evaluación |
|---|---|---|---|---|---|---|
| bjn | nativo (idioma de entrenamiento y evaluación coinciden) | 0,4155 [0,389, 0,442] | 1319 | 0,3450 | +7,05 | `sanggusti/gsm8k-bjn@87328ed9` |
| bjn (pro1) | nativo sobre la reinstanciación pro1 | 0,3859 [0,360, 0,412] | 1319 | 0,3161 | +6,97 | `sanggusti/gsm8k-bjn-pro1@7133d325` |
| en | regresión en inglés (control de olvido) | 0,7938 [0,771, 0,815] | 1319 | 0,7908 | +0,30 | `sanggusti/gsm8k-en@675872dd` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros del repo no está confirmado y no se infiere del tamaño de pesos (3,9 GB en el repo, que incluye adaptador y artefactos). Como referencia cualitativa, el base es Qwen/Qwen3.5-2B, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño real del base y de la cuantización, no documentados aquí.
- Opciones de despliegue: `transformers` (librería declarada), con `endpoints_compatible` en los tags. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r6 | No disponible (base 2B) | No disponible | bjn nativo 41,55 %; en 79,38 % (GSM8K, numeric match) | MIT | Hugging Face, 82 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del base) | No disponible | bjn nativo 34,50 %; en 79,08 % | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (según este repo) | No disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada; la única comparación documentada es frente al base Qwen/Qwen3.5-2B en las tres condiciones de evaluación.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica `pool_exclude` y un LID (language identification) por debajo del umbral de 0,90, lo que cuestiona la pureza del corpus banjar.
- Riesgo de alucinación en razonamiento aritmético: la precisión en banjar es del 41,55 %, lejos de ser fiable para uso en producción sin verificación.
- Contexto máximo no documentado; la evaluación usa 2048 tokens como máximo de generación, no como ventana de contexto.
- Licencia MIT permite uso comercial, pero el modelo es un artefacto de investigación con métricas bajas; no se recomienda su despliegue en producción sin evaluación adicional.
- No se documentan sesgos específicos, pero el ajuste sobre un dataset pequeño (529 filas) y un idioma de bajos recursos implica cobertura limitada de dominios y estilos.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir del tamaño del repo (3,9 GB).
- No hay soporte documentado de tool calling, agentes, visión ni modo de razonamiento extendido; cualquier uso en esos escenarios requeriría validación propia.
- La evaluación en inglés (+0,30 puntos) sugiere ausencia de olvido apreciable en esa métrica, pero no cubre otras capacidades del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluación banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación banjar pro1: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluación inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
