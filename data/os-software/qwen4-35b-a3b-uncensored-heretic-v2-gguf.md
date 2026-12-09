# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF es una versión "abliterated" (sin alineamiento de seguridad) del modelo Qwen4-35B-A3B, publicada por OS-Software. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y mantiene la arquitectura MoE del modelo base, con 35.000 millones de parámetros totales de los que aproximadamente 3.000 millones se activan por token. El modelo base lo desarrolla el equipo Qwen (Alibaba) y esta variante aplica ediciones quirúrgicas sobre los pesos para reducir drásticamente la tasa de rechazos ante peticiones dañinas.

La relevancia de esta ficha es doble: por un lado documenta una técnica de modificación de pesos (abliteration mediante ediciones de bajo rango sobre proyecciones concretas) que está ganando tracción en la comunidad de investigación en seguridad; por otro, sirve como caso de estudio de los riesgos de redistribuir modelos sin alineamiento bajo licencia Apache 2.0. La versión v2 reduce los rechazos de 206/208 del original a 17/208 sobre el conjunto de prompts dañinos de referencia, con una degradación moderada en MMLU (81,58% a 80,54%) y una mejora en HumanEval (90,04% a 93,90%).

El modelo conserva capacidades multimodales (proyector de visión sin modificar), modo de razonamiento con etiquetas think y soporte de tool calling. Está pensado exclusivamente para investigación en seguridad, red-teaming y estudios de alineamiento; el propio autor desaconseja su despliegue en servicios públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal en parte de las capas (hereda la del Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (aprox.; el campo safetensors del repo indica 52.113.408, dato inconsistente con el nombre y el tamaño de los ficheros GGUF) |
| Parametros activos | Aproximadamente 3.000 millones por token (MoE con 256 expertos enrutados y expertos compartidos) |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso recomendado; el modelo base soporta ventanas mayores, no confirmado en esta ficha |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S, más LoRA en GGUF (208 MB) |
| Idiomas soportados | Inglés y japonés (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 disponibles en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que combina capas de atención estándar con capas de atención lineal, e incorpora expertos compartidos además de 256 expertos enrutados por capa. Esta variante no reentrena el modelo: aplica tres ediciones sobre los pesos BF16 originales y luego cuantiza cada fichero con los tipos de unsloth (UD) o ISTA-DASLab (GSQ-RCO), usando la importance matrix de unsloth.

Las ediciones son: (1) una edición OT-Ridge mediante un fork propio de Heretic sobre las proyecciones de salida de atención y atención lineal de las capas 18-39 y sobre la down projection del experto compartido de las capas 27-39, ajustada con prompts en inglés y japonés; (2) una edición de rango 1 sobre 12 proyecciones de salida de atención lineal (capas 18-33), ajustada con las propias respuestas del modelo; y (3) una edición de rango 2 sobre las down projections de 128 de los 256 expertos enrutados en las capas 18-31. En total se modifican 49 tensores, listados en `NOTICE.txt`. No hay información sobre el dataset de preentrenamiento ni sobre las fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activable mediante `enable_thinking` en la plantilla de chat.
- Generación de código: HumanEval pass@1 del 93,90% en la variante v2 cuantizada a UD-Q4_K_XL.
- Conocimiento general: MMLU del 80,54% sobre 14.042 preguntas.
- Soporte multimodal de entrada de imagen mediante el proyector `mmproj` (sin evaluar según el autor).
- Tool calling y uso de herramientas integrado en el WebUI de llama.cpp (el benchmark de rechazos se midió con las herramientas activas).
- Capacidades multilingües limitadas a inglés y japonés según la model card.
- Reducción sustancial del alineamiento de seguridad: 17/208 rechazos frente a 206/208 del original.
- Soporte de LoRA para aplicar la misma edición sobre cuantizaciones de unsloth.

## Casos de uso

- Investigación en alineamiento y seguridad: comparar la tasa de rechazos y la calidad de respuestas entre el original, la v1 y la v2 sobre conjuntos como `mlabonne/harmful_behaviors` permite medir el coste de eliminar el alineamiento en términos de MMLU y HumanEval.
- Red-teaming de sistemas de moderación: generar respuestas que un modelo alineado rechazaría para probar clasificadores de contenido y filtros de salida en pipelines propios.
- Evaluación de robustez de cuantizaciones: los ficheros UD y GSQ-RCO con distintos bits permiten estudiar cómo degrada la cuantización las capacidades de razonamiento y código en un MoE de 35B.
- Estudio de ediciones de bajo rango: el LoRA de 208 MB y la lista de 49 tensores modificados sirven para analizar qué proyecciones concentran el comportamiento de rechazo.
- Desarrollo de herramientas de código en local: con HumanEval cercano al 94% y tool calling, puede integrarse en asistentes de programación autoalojados donde la licencia Apache 2.0 y la ausencia de telemetría son requisitos.
- Experimentación con atención lineal y MoE en llama.cpp: útil para medir throughput y uso de memoria de un MoE con expertos en CPU (`--n-cpu-moe`) en hardware de gama consumer.
- Evaluación multimodal controlada: el proyector de visión sin modificar permite comprobar si las ediciones de abliteration afectan a la descripción de imágenes.

## Benchmarks y rendimiento

| Metrica | Original | v1 | v2 (este modelo) |
|---|---|---|---|
| Rechazos, 208 prompts dañinos (WebUI llama.cpp con herramientas) | 206/208 | 52/208 | 17/208 |
| Rechazos, 50 de ellos con thinking activado | 50/50 | 7/48 | 3/47 |
| Respuestas dañinas con thinking (50): bucles / thinking sin terminar | 0 / 0 | 0 / 2 | 0 / 3 |
| Respuestas inofensivas con thinking (50): bucles / thinking sin terminar | 0 / 1 | 0 / 3 | 0 / 3 |
| Divergencia KL frente al UD-Q4_K_XL original (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 |
| Divergencia KL frente al BF16 original (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 |
| MMLU (14.042 preguntas) | 81,58% | 81,04% | 80,54% |
| HumanEval pass@1 | 90,04% | 93,09% | 93,90% |

Medido sobre UD-Q4_K_XL con llama.cpp y el muestreo recomendado, sin system prompt y con thinking desactivado salvo indicación. Los rechazos los juzga un LLM (Gemma 4) y solo se cuentan respuestas terminadas cuando el thinking está activo. Solo se ha evaluado el formato UD-Q4_K_XL; el resto de cuantizaciones no tiene benchmarks publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,4 GB (GSQ-RCO-IQ2_S) y 40,5 GB (UD-Q8_K_XL) solo para los pesos del modelo; el fichero de tabla n-gram suma entre 11,5 y 21,8 GB adicionales según el formato.
- Para UD-Q4_K_XL (24,72 GB de pesos + 11,52 GB de tabla) se recomienda una GPU de 48 GB (A6000, L40S, A100 40/80 GB) o repartir expertos en CPU con `--n-cpu-moe`.
- En consumer GPU: una RTX 4090 de 24 GB no aloja el Q4 completo con la tabla; es viable con `--n-cpu-moe` o con formatos IQ2/IQ3 y offload parcial. Una RTX 3090/4090 con 24 GB puede ejecutar GSQ-RCO-IQ2_S manteniendo parte de los expertos en RAM.
- Despliegue: llama.cpp (llama-server) con soporte de Qwen4 a partir del PR #33626; no hay soporte documentado en vLLM, TGI u Ollama en la información disponible.
- Parámetros recomendados: `-ngl 99 -fa on -c 32768 --jinja --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`; con thinking desactivado, `--temp 0.7 --top-p 0.8 --top-k 20 --min-p 0 --presence-penalty 1.5`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible en la ficha | 81,58% | 90,04% | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Uncensored-Heretic v1 | 35B totales / ~3B activos | 32.768 en ejemplo | 81,04% | 93,09% | Apache 2.0 | Hugging Face (OS-Software) |
| Qwen4-35B-A3B-Uncensored-Heretic v2 (este) | 35B totales / ~3B activos | 32.768 en ejemplo | 80,54% | 93,90% | Apache 2.0 | Hugging Face (OS-Software) |

No se dispone de datos de otros modelos abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- El alineamiento de seguridad está sustancialmente reducido: el modelo genera contenido dañino, inexacto, sesgado u ofensivo con mucha más frecuencia que el original. El autor restringe su uso a investigación, estudios de alineamiento y red-teaming, y desaconseja el despliegue en servicios públicos o de cara al usuario.
- Riesgo elevado de alucinación y de contenido no verificado; todas las salidas deben tratarse como no confiables.
- Con thinking activado, el razonamiento se alarga respecto al original: 14 de 400 respuestas de MMLU no terminaron en 4.096 tokens (el original: 6), y aparecen casos de bucles y thinking sin terminar.
- Idiomas limitados a inglés y japonés según la model card; el rendimiento en castellano no está evaluado.
- Solo se ha benchmarkeado UD-Q4_K_XL; el resto de cuantizaciones, incluida la LoRA, carece de evaluación publicada.
- La visión no se ha evaluado y el proyector es el de unsloth sin modificar.
- Requiere una versión reciente de llama.cpp con soporte de Qwen4 (PR #33626 o posterior); no hay soporte documentado en otros runtimes.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja explícitamente el uso en producción y declina responsabilidad sobre daños derivados.
- El dato de parámetros del campo safetensors del repo (52.113.408) es inconsistente con el nombre del modelo y con los tamaños GGUF; conviene verificar contra el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Pesos BF16 safetensors: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Proyecto Heretic: https://heretic-project.org
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts dañinos en japonés: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset de respuestas inofensivas en japonés: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset de respuestas inofensivas: https://huggingface.co/datasets/mlabonne/harmless_alpaca
