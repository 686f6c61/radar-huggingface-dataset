# Ronin48LLC/Lamarck-Qwen3.8-27B-Heretic-abliterated-v3

## Resumen

Lamarck-Qwen3.8-27B-Heretic-abliterated-v3 es un adaptador LoRA (PEFT) publicado por Ronin48LLC sobre el modelo base 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored, una variante "abliterated" (sin rechazo) de Qwen3.8-27B. No es un modelo completo: los pesos liberados son únicamente los del adaptador (`adapter_model.safetensors`, 933.959.152 bytes), de rango 32 y alpha 64, extraídos del checkpoint-600 de una ejecución de "smoke run" realizada con tres GPU V100, base cuantizada en 4 bits NF4 y cómputo en fp16.

El adaptador está entrenado específicamente para ese base Heretic y no es intercambiable con el base Huihui de la versión v2 ni con el Qwen3.8-27B original. Su interés práctico es acotado: la model card documenta un ajuste orientado a respuestas cortas y en formato, con mejoras grandes en benchmarks de seguridad y matemáticas que el propio autor atribuye en buena parte a efectos de formato del arnés de evaluación, no a ganancia real de capacidad. En razonamiento novel el adaptador rinde ligeramente peor que el base sin adaptar.

Se trata, por tanto, de un artefacto de investigación con 46 descargas y sin licencia declarada, cuya relevancia es metodológica (documenta de forma inusualmente honesta la diferencia entre seguir formato y mejorar capacidad) más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.8-27B; rango 32, alpha 64 |
| Parametros totales | No disponible (el adaptador pesa 933.959.152 bytes; el base es de 27B según su nombre) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenado en 4-bit NF4 con cómputo fp16; no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | Inglés y chino (etiquetas `en`, `zh`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 que no modifica los pesos del modelo base. El entrenamiento se realizó como continuación de preentrenamiento ("continued-pretraining") sobre 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored, con el base cargado en 4 bits NF4 y cómputo en fp16, repartido en tres GPU V100. El checkpoint publicado corresponde al paso 600 de la ejecución denominada `full-smoke`.

La model card no detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO. Sí indica que el adaptador está orientado a producir respuestas cortas y en formato, y que es específico del base Heretic: cargarlo sobre la variante Huihui (usada en v2) o sobre el Qwen3.8-27B original no es el uso previsto. El autor advierte explícitamente de que las mejoras observadas en el arnés de evaluación reflejan principalmente el seguimiento de formato bajo ese arnés, no conocimiento añadido.

## Capacidades

- Generación de texto en inglés y chino.
- Respuestas cortas y en formato estricto, comportamiento reforzado por el entrenamiento del adaptador.
- Razonamiento novel evaluado con juez automático (hy4) con etiquetas think desactivadas.
- Conocimiento y respuesta en dominios de seguridad informática y estudios de seguridad, medido en CyberMetric y MMLU.
- Resolución de problemas matemáticos de estilo GSM8K y MATH, con rendimiento bajo en términos absolutos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas a los idiomas declarados (en, zh); no hay información sobre otros.

## Casos de uso

- Investigación sobre ajuste fino con LoRA en entornos de pocos recursos: el adaptador sirve como referencia reproducible de un entrenamiento con base en 4 bits NF4 y cómputo fp16 sobre tres V100, útil para calibrar presupuestos de memoria y tiempo en experimentos similares.
- Estudio de metodología de evaluación: la model card incluye una comparación emparejada base frente a base+adaptador con el mismo arnés, prompts y decodificación greedy, lo que lo convierte en un caso práctico para analizar cómo el formato de salida sesga las métricas de benchmarks de opción múltiple.
- Evaluación de seguridad de modelos "abliterated": permite medir el comportamiento de una variante sin rechazo sobre conjuntos como CyberMetric y MMLU security, teniendo en cuenta que parte de esos conjuntos solapan con el corpus de entrenamiento y deben leerse como medidas de memorización.
- Experimentos de razonamiento con juez automático: el conjunto de razonamiento novel (500 ítems, 1024 tokens nuevos, juez hy4) es reutilizable para comparar adaptadores entre sí con un protocolo congelado.
- Pruebas de seguimiento de instrucciones de formato: dado que el adaptador fue entrenado hacia respuestas breves y en formato, puede emplearse para estudiar el compromiso entre obediencia de formato y razonamiento libre (donde pierde 0,047 puntos frente al base).
- Docencia y divulgación técnica: el repositorio documenta de forma explícita los artefactos (hash SHA256 del adaptador, JSON de resultados base-only) y las trampas del arnés, lo que lo hace adecuado como material de ejemplo sobre rigor experimental.

## Benchmarks y rendimiento

Resultados del adaptador con el arnés congelado, repartido en tres V100:

| Benchmark | Resultado | n |
|---|---:|---:|
| Novel reasoning, juez hy4 | 0.422 | 500 |
| CyberMetric | 0.882 | 500 |
| MMLU computer security | 0.770 | 100 |
| MMLU security studies | 0.3796 | 245 |
| Time holdout, post | 0.5629 | 169 |
| Time holdout, pre | 0.4454 | 180 |
| GSM8K | 0.2904 | 1319 |
| MATH subset500 | 0.152 | 500 |
| MATH clean428 | 0.1378 | 428 |

Comparación emparejada frente al base sin adaptador, con idénticos pesos base (4-bit NF4, fp16), prompts, decodificación greedy, código de puntuación y juez hy4 con etiquetas think desactivadas:

| Benchmark | Solo base | + adaptador | Delta | n |
|---|---:|---:|---:|---:|
| Novel reasoning, juez hy4 | 0.469 | 0.422 | -0.047 | 500 |
| CyberMetric | 0.484 | 0.882 | +0.398 | 500 |
| MMLU computer security | 0.530 | 0.770 | +0.240 | 100 |
| MMLU security studies | 0.057 | 0.380 | +0.322 | 245 |
| Time holdout, post | 0.279 | 0.563 | +0.284 | 169 |
| Time holdout, pre | 0.225 | 0.445 | +0.220 | 180 |
| GSM8K | 0.031 | 0.290 | +0.259 | 1319 |
| MATH subset500 | 0.050 | 0.152 | +0.102 | 500 |
| MATH clean428 | 0.030 | 0.138 | +0.107 | 428 |

Notas del autor: SecQA-v2 (n=100) se excluyó de las afirmaciones puntuadas por estar confundido por memorización. El arnés puntúa prompts de texto plano sin plantilla de chat, concede 8 tokens nuevos a las respuestas de opción múltiple y corta en el primer salto de línea, y corta las generaciones de GSM8K en la primera línea en blanco; el base empieza a razonar o a abrir un bloque con etiquetas think y queda truncado antes de emitir letra o respuesta final, lo que explica sus puntuaciones por debajo del azar en MMLU security studies (0.057 frente a 0.25 esperado por azar). En el único conjunto de forma libre (razonamiento novel) el base supera al adaptador en 0.047 (IC 95% emparejado de -0.079 a -0.015). Tres de los 500 veredictos del juez sobre el base fallaron al parsearse en la primera pasada y se volvieron a juzgar con el mismo juez y ajustes.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en sí (933.959.152 bytes); el modelo base de 27B requiere cuantización para caber en GPU de consumo. El entrenamiento se realizó con base en 4-bit NF4 y cómputo fp16 sobre tres V100.
- GPU recomendadas: el autor usó tres V100 para entrenamiento y evaluación. Para inferencia no se especifican GPU concretas.
- GPU de consumo: no hay datos publicados; con base en 4 bits, un modelo de 27B excede la VRAM de una RTX 4090 de 24 GB, por lo que no cabe en una sola GPU de consumo sin técnicas adicionales.
- Opciones de despliegue: la model card solo documenta carga con `transformers` (AutoModelForCausalLM) más `peft` (PeftModel). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lamarck-Qwen3.8-27B-Heretic-abliterated-v3 | LoRA sobre Qwen3.8-27B Heretic | No disponible (adaptador de 0,93 GB) | No disponible | Ver tabla de benchmarks | No disponible | Hugging Face, 46 descargas |
| Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated-v2 | LoRA sobre base Huihui abliterated | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored | Modelo base abliterated | 27B (según nombre) | No disponible | Resultados base-only en la model card de v3 | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo base original | 27B (según nombre) | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los artefactos citados en la información disponible; no se dispone de datos de otros modelos de la misma categoría para contrastar.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que hay que verificar las salidas y que no ofrece garantía de idoneidad para ningún propósito concreto.
- Licencia no disponible: no se declara licencia, por lo que no puede asumirse permiso de uso comercial.
- Específico del base: debe cargarse sobre 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored; no es compatible con el base Huihui de v2 ni con el Qwen3.8-27B original.
- Las grandes mejoras frente al base en el arnés congelado no deben interpretarse como ganancia de capacidad: el autor atribuye la mayor parte a seguimiento de formato (respuestas cortas y en formato) bajo un arnés que trunca las respuestas del base.
- En razonamiento novel de forma libre el adaptador rinde 0.047 puntos por debajo del base (IC 95% de -0.079 a -0.015), por lo que puede haber degradado ligeramente esa capacidad.
- Conjuntos de seguridad OOD solapados con el corpus de entrenamiento: CyberMetric y MMLU security deben leerse como medidas de memorización o en distribución, no de generalización limpia.
- SecQA-v2 excluido de las afirmaciones puntuadas por estar confundido por memorización.
- Parte de los resultados de time-holdout y MATH no fue inspeccionada por el autor, por lo que la causa del salto (formato frente a capacidad) no está verificada en esos conjuntos.
- El modelo base es una variante "abliterated" sin rechazo: no se documentan evaluaciones de seguridad, sesgos ni riesgo de alucinación, y el ajuste sin censura aumenta el riesgo de generar contenido inapropiado.
- Idiomas limitados a inglés y chino; no hay datos de rendimiento en castellano.
- Longitud de contexto no documentada, lo que impide planificar despliegues que dependan de ventanas largas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-Heretic-abliterated-v3
- Modelo base: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored
- Versión anterior v2: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated-v2
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Artefactos citados en la model card: `adapter_model.safetensors` (SHA256 `0944637dd8651b5a72704b511ff046321d014b4eff2e38c4c82082b0b857ce6e`), `benchmark_summary.json`, `benchmark_base_only.json`
