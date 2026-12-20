# sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1` es un checkpoint experimental de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo en modelos de bajo recurso. El entrenamiento se realizó con un adaptador LoRA (r=16, alpha=32, dropout=0.05) y se distribuye en formato `safetensors` bajo licencia MIT.

El objetivo declarado es evaluar el ajuste por preferencias para el idioma `min` (minangkabau, una lengua regional de Indonesia) empleando el conjunto de datos GSM8K traducido o adaptado a ese idioma. El checkpoint se enmarca en la serie `s01a_language_medium` y se etiqueta explícitamente como un dev checkpoint de tipo pilot/smoke run, por lo que su valor es principalmente de investigación y trazabilidad experimental, no de producción.

Es relevante ahora porque documenta una línea de trabajo poco explorada: aplicar KTO con LoRA a modelos pequeños (2B) para lenguas de bajos recursos, con evaluación numérica en el idioma objetivo y en inglés para medir transferencia. Los resultados publicados muestran una brecha muy marcada entre el rendimiento en `min` (0,2782) y en `en` (0,7976), lo que evidencia la dificultad del ajuste en la lengua de destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 text (transformer decoder-only), adaptador LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | no disponible (el recuento del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en `safetensors`; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | `min` (minangkabau) como idioma de entrenamiento declarado; el modelo base Qwen3.5-2B soporta multilingüe, pero no se detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 aplicado sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los módulos de proyección de estado `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que indica que el backbone incorpora capas de atención lineal o híbrida con proyecciones de estado.

El método de ajuste es KTO (Kahneman-Tversky Optimization), una técnica de optimización por preferencias que no requiere pares de comparación emparejados y que trabaja con señales binarias de deseabilidad. El entrenamiento se ejecutó sobre el benchmark GSM8K en el idioma `min` (minangkabau), configurado en la serie `s01a_language_medium`. La model card indica que los datos de entrenamiento no están registrados en el repositorio para esta ejecución y que los hiperparámetros más allá de la configuración del adaptador no se documentan; se trata de un checkpoint de desarrollo (pilot/smoke run).

## Capacidades

- Generación de texto conversacional en el idioma `min` (minangkabau) y en inglés, heredadas del modelo base.
- Razonamiento aritmético y resolución de problemas matemáticos tipo GSM8K (evaluado con el scorer `numeric_match_locale`).
- Ajuste por preferencias orientado a mejorar la calidad de respuestas en una lengua de bajos recursos.
- Capacidades multilingües del modelo base Qwen3.5-2B (no se detalla la lista completa en la información disponible).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Investigación en preference tuning para lenguas de bajos recursos: sirve como punto de comparación reproducible para estudiar cómo KTO con LoRA afecta a un modelo de 2B cuando se ajusta en `min` con datos GSM8K, gracias a que la model card documenta la configuración del adaptador y los resultados de evaluación.
- Evaluación de transferencia cross-lingüe: el par de métricas en `min` (0,2782) y en `en` (0,7976) permite analizar cuánto rendimiento en inglés retiene el modelo tras el ajuste en la lengua objetivo, útil para diseñar experimentos de olvido catastrófico.
- Línea base para experimentos de alineación: al ser un checkpoint de la serie `s01a_language_medium`, se puede usar como referencia frente a otros métodos (DPO, ORPO) o configuraciones de datos en la misma matriz experimental.
- Prototipado de asistentes matemáticos en minangkabau: aunque el rendimiento es bajo (27,82 % de acierto), el checkpoint permite explorar el comportamiento del modelo en preguntas aritméticas en `min` antes de escalar a modelos mayores o más datos.
- Reproducción de pipelines de entrenamiento LoRA+KTO: la configuración de hiperparámetros publicada (r=16, alpha=32, dropout=0,05 y lista de módulos objetivo) sirve como plantilla para replicar el ajuste en otros idiomas o modelos de la familia Qwen3.5.
- Docencia y formación en ajuste fino: el checkpoint ilustra de forma práctica las limitaciones de aplicar KTO con LoRA a un modelo de 2B en una lengua de bajos recursos, con métricas e intervalos de confianza Wilson publicados.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale` (primario) sobre GSM8K; intervalos de confianza Wilson al 95 %. No hay referencia del modelo base disponible (las evaluaciones dev quedan fuera de la matriz).

| Eval | Condición | Accuracy | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2782 [0,255, 0,303] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7976 [0,775, 0,818] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio es de 3,9 GB, pero la información advierte de que no se debe inferir el tamaño de pesos ni la VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; no se confirma ni se descarta.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: la información proporcionada no incluye resultados de modelos alternativos ni referencias del modelo base. Como referencia estructural, el checkpoint se apoya en `Qwen/Qwen3.5-2B` (misma familia y tamaño), pero no se han publicado métricas comparables de ese base en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1` | no disponible (base 2B + LoRA) | no disponible | min: 0,2782; en: 0,7976 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre) | no disponible | no disponible | no disponible en la información | Hugging Face |
| Alternativas de 2B para lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): la propia model card lo califica como dev checkpoint, con hiperparámetros más allá del adaptador no registrados en el repositorio.
- Datos de entrenamiento no documentados: la model card indica explícitamente que los datos de entrenamiento no están registrados para esta ejecución, lo que limita la reproducibilidad.
- Brecha de rendimiento muy pronunciada entre idiomas: 0,2782 en `min` frente a 0,7976 en `en` sobre GSM8K, lo que sugiere un ajuste débil en la lengua objetivo y posible olvido o degradación parcial.
- Ausencia de referencia del modelo base: las evaluaciones dev están fuera de la matriz y no hay valor base ni delta, por lo que no se puede cuantificar la mejora atribuible al ajuste.
- Riesgo de alucinación: no se documenta ninguna evaluación de fidelidad o de tasas de alucinación; al tratarse de un modelo de 2B ajustado en una lengua de bajos recursos, el riesgo es relevante y no está medido.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener sus propias condiciones que deben verificarse por separado.
- Idiomas: solo se declara `min` como idioma de entrenamiento; el resto de capacidades multilingües dependen del modelo base y no están verificadas en este checkpoint.
- No apto para producción sin validación adicional: el bajo rendimiento en `min` y la naturaleza experimental del checkpoint desaconsejan su uso directo en aplicaciones reales.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
