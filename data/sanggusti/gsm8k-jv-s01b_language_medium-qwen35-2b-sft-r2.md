# sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino mediante LoRA y RFT-SFT (rejection fine-tuning seguido de supervisión) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el autor `sanggusti` como parte de un estudio de preference tuning nativo orientado a lenguas con pocos recursos. El objetivo concreto es mejorar el razonamiento matemático en javanés (`jv`) usando el conjunto de datos `sanggusti/gsm8k-jv-rft`, una adaptación al javanés del benchmark GSM8K.

El checkpoint se entrenó con semilla 22, sobre 395 filas del citado dataset (cobertura 0.395), durante 3 épocas con LoRA de rango 16 y alpha 32 aplicado a todos los módulos lineales. La evaluación del autor muestra una mejora de +4,47 puntos porcentuales en exactitud sobre el modelo base en la condición nativa javanesa (0,2798 frente a 0,2350), con una pérdida de 2,05 puntos en la comprobación de regresión en inglés (0,7703 frente a 0,7908).

Es relevante ahora porque documenta de forma reproducible el compromiso entre mejora en un idioma de bajos recursos y olvido catastrófico en inglés, con intervalos de confianza de Wilson explícitos y referencias al modelo base fijadas. El artefacto se distribuye como safetensors en formato transformers, con un tamaño de repositorio de 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (tipo `qwen3_5_text` en los tags del repo) |
| Parametros totales | No disponible de forma verificada; el recuento del Hub es sin verificar y no debe usarse para inferir tamaño de pesos |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; inglés evaluado como comprobación de regresión |
| Licencia | MIT (según la model card); el campo de licencia del Hub figura como no disponible |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamaño del repositorio | 3,9 GB |
| Método de ajuste | LoRA r=16, alpha=32, dropout=0,05, módulos lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_z, in_proj_b, in_proj_a, out_proj) |
| Hiperparámetros | batch_size 4, learning_rate 2e-4, 3 épocas, scheduler coseno, warmup_ratio 0,03, weight_decay 0,0, max_grad_norm 1,0 |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), 395 filas, cobertura 0,395 |
| Modelo base | `Qwen/Qwen3.5-2B` |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5. El ajuste aplica adaptadores de bajo rango (r=16, alpha=32) sobre todos los módulos lineales de atención y MLP, incluyendo las proyecciones específicas de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). El entrenamiento se realizó con `train_on_inputs=True`, 3 épocas, tasa de aprendizaje 2e-4 con scheduler coseno y `warmup_ratio` de 0,03.

El procedimiento combina RFT (rejection fine-tuning) y SFT sobre 395 filas de `sanggusti/gsm8k-jv-rft`, una versión en javanés de GSM8K. La evaluación usa el scorer `numeric_match_locale` con temperatura de decodificación 0,0 y un máximo de 2048 tokens, e informa intervalos de confianza de Wilson al 95 %. El autor no documenta en la model card el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las 395 filas citadas.

## Capacidades

- Generación de texto y razonamiento matemático en javanés, evaluado específicamente sobre problemas aritméticos de estilo GSM8K.
- Razonamiento matemático en inglés con un rendimiento ligeramente degradado respecto al modelo base (regresión de 2,05 puntos).
- Capacidad de seguir instrucciones y responder en formato de cadena de razonamiento corta orientada a la respuesta numérica final, dado el scorer `numeric_match_locale`.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso fuera del dominio matemático evaluado.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.
- Capacidades multilingües limitadas a javanés (entrenamiento) e inglés (evaluación de regresión); no hay datos sobre otros idiomas.

## Casos de uso

- Investigación en ajuste de idiomas de bajos recursos: el checkpoint sirve como punto de referencia reproducible para estudiar el compromiso entre mejora en javanés y olvido en inglés, con métricas e intervalos de confianza publicados.
- Evaluación comparativa de métodos de preference tuning: al estar etiquetado como parte de la serie `s01b_language_medium`, permite comparar RFT-SFT con LoRA frente a otras variantes del mismo estudio sobre el mismo split.
- Tutoría matemática en javanés: el modelo puede resolver problemas aritméticos de primaria en javanés con una exactitud del 27,98 %, útil como base para experimentos de fine-tuning adicional o destilación.
- Generación de datos sintéticos en javanés: puede usarse para producir borradores de soluciones matemáticas en javanés que luego se filtran con un verificador numérico, aprovechando el scorer `numeric_match_locale`.
- Análisis de olvido catastrófico: la comprobación de regresión en inglés (0,7703 frente a 0,7908 del base) permite cuantificar el coste del ajuste en un idioma concreto sobre las capacidades generales del modelo base.
- Reproducción de experimentos académicos: la model card documenta semilla, hiperparámetros, revisión del dataset y configuración de la serie, lo que facilita replicar el entrenamiento en entornos de investigación.
- Prototipado de pipelines de evaluación multilingüe: el checkpoint y sus scripts de evaluación asociados pueden integrarse en suites que midan exactitud numérica con intervalos de Wilson en varios idiomas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %, n=1319 en cada condición.

| Evaluación | Condición | Exactitud | n | Base | Delta (pp) | Dataset de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (comprobación de olvido) | 0,7703 [0,747; 0,792] | 1319 | 0,7908 | -2,05 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Nativa (idioma de entrenamiento y evaluación coinciden) | 0,2798 [0,256; 0,305] | 1319 | 0,2350 | +4,47 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (pro1) | Nativa sobre la reinstanciación pro1 | 0,2631 [0,240; 0,288] | 1319 | 0,2085 | +5,46 | `sanggusti/gsm8k-jv-pro1@7c93d442` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3,9 GB en safetensors; el recuento de parámetros del Hub está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se documenta si cabe en tarjetas como RTX 4090 o RTX 3090.
- Opciones de despliegue: el repo declara librería `transformers`, por lo que la vía natural es `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar este checkpoint con alternativas concretas de la misma categoría (ajustes LoRA de Qwen3.5-2B para idiomas de bajos recursos). La model card solo referencia el propio modelo base `Qwen/Qwen3.5-2B` como línea base de evaluación.

| Modelo | Parámetros | Contexto | Exactitud jv (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r2 | No disponible de forma verificada | No disponible | 0,2798 | MIT (según model card) | Hub de Hugging Face, 71 descargas |
| Qwen/Qwen3.5-2B (base) | No disponible de forma verificada | No disponible | 0,2350 | No disponible en esta ficha | Hub de Hugging Face |
| Otras variantes de la serie s01b | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Exactitud absoluta baja en javanés: 0,2798 sobre GSM8K-jv, es decir, más del 72 % de los problemas evaluados no se resuelven correctamente. No debe usarse como tutor matemático fiable sin verificación.
- Olvido catastrófico en inglés: la comprobación de regresión muestra una caída de 2,05 puntos porcentuales respecto al base (0,7703 frente a 0,7908), lo que sugiere que el ajuste degrada capacidades generales en inglés.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado explícitamente; los problemas matemáticos de GSM8K exigen una respuesta numérica exacta, y el scorer `numeric_match_locale` penaliza respuestas incorrectas, pero no mide alucinación en texto libre.
- Limitaciones de contexto: la longitud de contexto no está documentada; la evaluación usa máximo 2048 tokens de generación, pero no se indica el contexto máximo del modelo.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia del Hub figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de uso comercial.
- Cobertura de entrenamiento limitada: solo 395 filas del dataset con cobertura 0,395; el ajuste es pequeño y puede no generalizar a dominios matemáticos distintos de GSM8K.
- Idiomas: solo se documenta javanés como idioma de entrenamiento e inglés como comprobación de regresión; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Sin cuantizaciones publicadas: no hay pesos GGUF ni versiones cuantizadas, lo que complica el despliegue en hardware de consumo.
- Recuento de parámetros sin verificar: el Hub advierte explícitamente de que el recuento no está verificado; no debe usarse para dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación en javanés (pro1): https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
