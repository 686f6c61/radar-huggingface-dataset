# Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated-v2

## Resumen

Lamarck-Qwen3.8-27B-abliterated-v2 es un adaptador LoRA de investigación publicado por Ronin48LLC sobre el modelo base huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante de Qwen3.8-27B a la que se han ablacionado las direcciones internas asociadas al rechazo. El adaptador se generó mediante continued pretraining con QLoRA (base cuantizada a 4 bits NF4, cómputo en bf16) y añade unos 233 millones de parámetros entrenables sin modificar los pesos del modelo base.

La versión v2 duplica el rango del adaptador original de Ronin48LLC (r=16 pasa a r=32, con alpha 64) y se entrenó con early stopping guiado por validación y selección del mejor checkpoint (paso 1000, pérdida de evaluación 1,5875). El objetivo declarado es mejorar el ajuste del modelo base en dominios de seguridad, ciberseguridad y matemáticas, comparando explícitamente frente a un entrenamiento de 3000 pasos que mostraba sobreajuste.

Es relevante ahora porque ejemplifica dos tendencias actuales: adaptadores pequeños y base-específicos que se superponen sobre modelos ya modificados (no sobre el Qwen3.8-27B original), y evaluaciones centradas en riesgo de olvido catastrófico mediante perplejidad en conjuntos fuera de distribución y controles matemáticos. El repositorio ocupa 1,4 GB y se distribuye en formato PEFT/safetensors, con soporte adicional para convertirse a GGUF LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA, 4 bits NF4, computo bf16) sobre Qwen3_5ForConditionalGeneration; rango 32, alpha 64 |
| Parametros totales | No disponible para el adaptador; aproximadamente 233 millones de parametros entrenables. El modelo base no se distribuye en este repositorio |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits NF4 para el entrenamiento; Q4_K_M en el stack llama.cpp usado para la evaluación GSM8K; GGUF LoRA disponible |
| Idiomas soportados | Ingles y chino según las etiquetas de la model card (en, zh) |
| Licencia | No disponible |
| Formato de pesos | PEFT (safetensors) y GGUF (LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3_5ForConditionalGeneration, la arquitectura del modelo base Qwen3.8-27B en la variante abliterated de huihui-ai. El entrenamiento consistió en continued pretraining con QLoRA: el modelo base se congeló en 4 bits NF4 con cómputo en bf16 y se entrenaron adaptadores LoRA de rango 32 y alpha 64, alrededor de 233 millones de parámetros entrenables. No se modifican en ningún caso los pesos base.

La innovación metodológica de esta versión es el uso de validación para early stopping y selección del mejor checkpoint: el adaptador publicado corresponde al paso 1000, con pérdida de evaluación de 1,5875. El autor lo compara con un run fijo de 3000 pasos (r=32) para documentar sobreajuste: el run largo mejora marginalmente el ajuste dentro de la distribución pero empeora la generalización en todos los conjuntos fuera de distribución. No se proporciona información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset, más allá de que el análisis se realizó sobre dominios de seguridad, cibernética y matemáticas. No hay datos de RLHF ni DPO.

## Capacidades

- Generación de texto sobre el modelo base abliterated, con las direcciones de rechazo atenuadas por la ablación de huihui-ai.
- Razonamiento y resolución de problemas matemáticos, con una precisión de 0,953 en GSM8K según la evaluación del autor (medida como aproximación en Q4_K_M con llama.cpp, no idéntica al resto de celdas).
- Ajuste específico en dominios de seguridad y ciberseguridad, evaluado mediante perplejidad y exactitud en conjuntos como MMLU-security, SecQA-v2 y CyberMetric.
- Soporte bilingüe inglés-chino según las etiquetas del repositorio.
- Compatibilidad con el ecosistema PEFT de transformers y con GGUF LoRA para llama.cpp.
- Capacidades de vision o audio: no disponible.
- Tool calling y comportamiento de agentes: no documentados específicamente para el adaptador; heredarían el comportamiento del modelo base, no caracterizado en la model card.

## Casos de uso

- Evaluación de adaptadores base-específicos en investigación de seguridad: cargar el adaptador sobre huihui-ai/Huihui-Qwen3.8-27B-abliterated y reproducir el pipeline de perplejidad del autor para comparar con el run de 3000 pasos y el adaptador r=16.
- Estudios de olvido catastrófico: usar el control matemático (perplejidad en math-control y GSM8K) para medir cuánta capacidad matemática se degrada al ajustar dominio de seguridad con LoRA de bajo rango.
- Punto de partida para fine-tuning continental sobre modelos abliterated: el adaptador se puede inspeccionar como referencia de rank, alpha e hiperparámetros útiles si se va a entrenar sobre la misma base abliterated.
- Despliegue en investigación con cuantización: el repositorio incluye GGUF LoRA y el autor demuestra la combinación con una base Q4_K_M en llama.cpp, útil para entornos sin GPU de gama alta.
- Experimentación académica con herencia de conocimiento adquirido: el diseño Lamarck (base congelada + adaptador que cualquiera puede cargar) permite distribuir un ajuste de dominio en 1,4 GB sin redistribuir el modelo completo.
- Análisis de bilingüismo inglés-chino: usar el adaptador para evaluar si el ajuste en dominio técnico conserva la cabeza china del modelo base, dado que la model card se publica en ambos idiomas.

## Benchmarks y rendimiento

Datos publicados por el autor bajo un mismo harness (base 4 bits NF4, una L40S), salvo el asterisco. Menor perplejidad es mejor.

| Metrica | Base | r=16 (v1) | r=32 (3000 pasos) | v2 (este adaptador) |
|---|---:|---:|---:|---:|
| Perplejidad held-out security | 6,13 | 5,77 | 4,77 | 4,88 |
| Perplejidad OOD CyberMetric | 22,25 | 17,73 | 18,70 | 17,76 |
| Perplejidad OOD MMLU-security | 8,58 | 7,91 | 7,85 | 7,75 |
| Perplejidad OOD SecQA-v2 | 4,91 | 4,45 | 4,37 | 4,19 |
| Perplejidad OOD math-control | 6,31 | 6,57 | 6,35 | 6,26 |
| Exactitud MMLU-security | 0,820 | 0,815 | 0,820 | 0,815 |
| Exactitud SecQA-v2 | 0,98 | 0,99 | 0,98 | 0,99 |
| Exactitud GSM8K | 0,907 | 0,940 | 0,927 | 0,953* |

*Medido por separado en llama.cpp (base Q4_K_M + adaptador como GGUF LoRA, protocolo greedy de 150 ítems). El autor indica que es una aproximación con hardware y cuantización no idénticos. El autor concluye que el adaptador v2 iguala el ajuste dentro de la distribución del run de 3000 pasos, gana todas las métricas fuera de distribución y el control matemático, y necesita un tercio de pasos; estos resultados son mediciones de investigación, no una declaración de capacidades.

## Requisitos de hardware

- VRAM del adaptador: no disponible con exactitud; el repositorio PEFT ocupa 1,4 GB, pero requiere cargar el modelo base (Qwen3.8-27B) que no se distribuye aquí. El autor usó una L40S para entrenamiento/evaluación con base en 4 bits NF4.
- VRAM estimada para inferencia: dependerá del tamaño real del base, no verificado; el recuento de parámetros del nombre no se ha validado y la model card advierte de no inferir el tamaño de pesos a partir de él.
- GPU recomendadas: una L40S (o equivalente) figura como hardware usado por el autor; no se publican requisitos mínimos ni recomendaciones de A100, H100 o RTX 4090 para este adaptador.
- Consumer GPU: no disponible. La cuantización Q4_K_M con GGUF LoRA en llama.cpp es la vía que el autor utilizó para una de las mediciones, lo que indica que puede funcionar en hardware modesto con el modelo base cuantizado.
- Opciones de despliegue: PEFT con transformers (Qwen3_5ForConditionalGeneration + PeftModel), y llama.cpp mediante GGUF LoRA. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El autor publica una comparativa golpe a golpe en el propio repositorio. La comparación más directamente equivalente es con las variantes del mismo modelo base.

| Modelo / variante | Parametros | Contexto | Perplejidad OOD (media aprox. de las cuatro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lamarck v2 (este adaptador) | LoRA r=32, ~233M entrenables | No disponible | ~11,48 (calculado de los datos publicados) | No disponible | Hugging Face, PEFT y GGUF |
| Lamarck v1 (adaptador r=16) | LoRA r=16 | No disponible | ~12,34 | No disponible | Hugging Face |
| Run r=32 de 3000 pasos | LoRA r=32 | No disponible | ~12,10 | No disponible | No liberado (cita en la model card) |
| Qwen3.8-27B-abliterated sin adaptador | Base | No disponible | ~14,50 | No disponible | Singularidad nombrada: huihui-ai/Huihui-Qwen3.8-27B-abliterated |
| Qwen3.8-27B original (Qwen) | Base | No disponible | No disponible | No disponible | No comparada por el autor |

Las medias de perplejidad de OOD son cálculos aritméticos a partir de las cuatro celdas OOD publicadas por el autor (CyberMetric, MMLU-security, SecQA-v2 y math-control); el autor no las publica como tal, así que tómense como aproximación ilustrativa. No se comparan otras alternativas de adaptadores de seguridad o de modelos abliterated de otras familias porque no hay datos en la información disponible.

## Limitaciones y advertencias

- Adaptador de investigación: el autor lo declara explícitamente como adaptador de investigación, sin garantía de adecuación para ningún propósito ni garantía de idoneidad para producción.
- Base-específico: el adaptador está entrenado para huihui-ai/Huihui-Qwen3.8-27B-abliterated, no para Qwen/Qwen3.8-27B; cargarlo sobre otra base rompe los resultados. Tampoco incorpora los pesos base.
- Efecto de la ablación: la base abliterated modifica el comportamiento del modelo respecto al Qwen3.8-27B original; los resultados descritos no son extrapolables al modelo no abliterated.
- Riesgo de alucinación: inherente al modelo base y al adaptador; el autor recomienda verificar salidas. No se publican tasas de alucinación.
- Licencia no disponible: no consta licencia del adaptador ni del modelo base en la información proporcionada; no se puede asumir uso comercial libre.
- Contexto e idiomas: no se documenta longitud de contexto; los idiomas declarados son inglés y chino, sin datos de calidad en castellano.
- Métricas: las exactitudes en condiciones múltiples están en techo (~0,82 y ~0,98) y no discriminan entre variantes; la métrica sensible es la perplejidad. La medición de GSM8K es aproximada y en hardware/cuantización distintos.
- Despliegue: no hay guía de producción para vLLM/TGI, ni datos de latencia o throughput.
- El autor advierte de no inferir tamaño de pesos ni VRAM del nombre del modelo sin verificar el recuento de parámetros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated-v2
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Adaptador original v1 (r=16): https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
