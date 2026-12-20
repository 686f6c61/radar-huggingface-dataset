# sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigación publicado por el usuario sanggusti que consiste en un adaptador LoRA entrenado mediante KTO (Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B. El objetivo del experimento es el ajuste por preferencias para razonamiento matemático en idioma sundanés (`su`), un idioma de bajos recursos, dentro de un estudio denominado "native-preference-tuning" (configuración de serie `s01a_language_medium`).

El modelo se distribuye como un adaptador LoRA (r=16, alpha=32) con licencia MIT, orientado a investigación y no a producción. La evaluación reportada por el autor muestra una precisión de 0,3222 en el conjunto de desarrollo de GSM8K en sundanés (n=1319) y 0,7998 en el conjunto en inglés (n=1319), sin referencia del modelo base disponible para calcular deltas.

Es relevante porque documenta un intento sistemático de mejorar el razonamiento matemático en un idioma de bajos recursos mediante técnicas de preferencia (KTO) aplicadas sobre un modelo pequeño (2B), un área poco cubierta por la literatura y con implicaciones para la equidad lingüística en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; el checkpoint es un adaptador LoRA) |
| Parametros totales | No disponible (el recuento del repo no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo del ajuste; el modelo base Qwen3.5-2B soporta múltiples idiomas, pero no se detallan en la ficha |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parámetros. El adaptador tiene rango 16, alpha 32 y dropout 0,05, y aplica sobre 12 módulos objetivo: `in_proj_a`, `up_proj`, `v_proj`, `in_proj_b`, `k_proj`, `in_proj_z`, `down_proj`, `out_proj`, `q_proj`, `in_proj_qkv`, `gate_proj` y `o_proj`. La presencia de módulos `in_proj_*` sugiere que el modelo base incorpora capas de atención lineal o híbrida, aunque la ficha no lo detalla.

El método de ajuste es KTO (Kahneman-Tversky Optimization), una técnica de optimización por preferencias que no requiere pares de preferencia emparejados, adecuada para escenarios con datos de retroalimentación binaria. El entrenamiento se realizó con tasa de aprendizaje 5e-6, 3 épocas y la configuración de serie `s01a_language_medium`. No se registran en el repositorio los datos de entrenamiento utilizados ni el número de tokens, y los hiperparámetros más allá de la configuración del adaptador no están documentados. Se trata de un checkpoint de desarrollo (pilot/smoke run) según la propia model card.

## Capacidades

- Generación de texto conversacional en el modelo base, con ajuste específico para razonamiento matemático en sundanés.
- Resolución de problemas aritméticos de tipo GSM8K (problemas de palabras de varios pasos).
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B, aunque el ajuste se centra en `su`.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento extendido, visión ni audio en este checkpoint.
- Capacidad de preferencia: el ajuste KTO busca alinear las respuestas hacia formatos numéricos correctos según el scorer `numeric_match_locale`.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo KTO afecta al razonamiento matemático en sundanés frente al modelo base, dado que la configuración de serie y las revisiones de datos están versionadas en el repositorio.
- Evaluación comparativa de métodos de alineación: permite comparar KTO con DPO o SFT sobre el mismo modelo base y el mismo conjunto GSM8K-su, usando el scorer `numeric_match_locale` y los intervalos de Wilson reportados.
- Educación matemática en sundanés: el modelo puede generar soluciones paso a paso a problemas aritméticos escolares en sundanés, aprovechando la precisión de 0,3222 reportada en el conjunto de desarrollo.
- Generación de datos sintéticos para ampliar corpus matemáticos en sundanés: se puede usar para producir borradores de soluciones que luego se filtran con verificación numérica automática.
- Prototipado de asistentes bilingües sundanés/inglés: el modelo base mantiene un rendimiento de 0,7998 en GSM8K en inglés, lo que permite construir un asistente que responda en ambos idiomas con distinta calidad.
- Estudio de transferencia lingüística: analizar la brecha entre el rendimiento en inglés (0,7998) y en sundanés (0,3222) para cuantificar el coste de adaptar modelos pequeños a idiomas de bajos recursos.
- Base para experimentos de destilación: usar el adaptador como profesor débil en sundanés para entrenar modelos aún más pequeños con datos filtrados por corrección numérica.

## Benchmarks y rendimiento

Evaluación reportada por el autor con el scorer `numeric_match_locale` (intervalos de confianza de Wilson al 95 %):

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| su | dev eval (fuera de la matriz) | 0,3222 [0,298, 0,348] | 1319 | ? | ? |
| en | dev eval (fuera de la matriz) | 0,7998 [0,777, 0,821] | 1319 | ? | ? |

No se dispone de resultados del modelo base ni de deltas, por lo que no es posible determinar si el ajuste KTO mejora o empeora respecto a Qwen/Qwen3.5-2B sin adaptador. Los conjuntos de evaluación referenciados son `sanggusti/gsm8k-su@f1708e79` y `sanggusti/gsm8k-en@7b1298ef`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 2B parámetros, pero el recuento del repositorio no está verificado y la ficha advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible. Para un modelo base de 2B en precisión completa se requerirían aproximadamente 8 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; depende del modelo base Qwen3.5-2B y de la cuantización elegida, no documentada.
- Opciones de despliegue: transformers (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K su | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-su-kto-...-qwen35-2b-pref-r1 | Base 2B + LoRA (no verificado) | No disponible | 0,3222 | 0,7998 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible | No disponible | No disponible en la ficha | Hugging Face |
| Alternativas de ajuste KTO/DPO en sundanés | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros checkpoints comparables de ajuste por preferencias para GSM8K en sundanés. La comparación con el modelo base no es posible porque el autor no reporta sus métricas en los mismos conjuntos de evaluación.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): la propia model card indica que los hiperparámetros más allá de la configuración del adaptador no están registrados, lo que limita la reproducibilidad.
- No hay métricas del modelo base en los mismos conjuntos, por lo que no se puede afirmar que el ajuste KTO aporte una mejora real; el delta es desconocido.
- Precisión baja en sundanés (0,3222) frente a inglés (0,7998): el modelo no es fiable para producción en matemáticas en sundanés.
- Riesgo de alucinación en problemas aritméticos: al ser un modelo de 2B ajustado con LoRA, puede generar cadenas de razonamiento plausibles pero incorrectas.
- Los datos de entrenamiento no están registrados en el repositorio, lo que impide auditar la composición del dataset y detectar posibles sesgos.
- Licencia MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de uso comercial.
- No se documentan cuantizaciones ni formatos de despliegue optimizados, lo que complica su uso en entornos de producción.
- El alcance del recuento de parámetros no está verificado; no debe usarse para estimar requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Conjunto de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
