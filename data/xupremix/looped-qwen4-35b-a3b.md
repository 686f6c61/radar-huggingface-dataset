# xupremix/Looped-Qwen4-35B-A3B

## Resumen

Looped-Qwen4-35B-A3B es un adaptador de investigación publicado por el usuario xupremix sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un conjunto de pesos ligeros (`ckpt_final.safetensors` + `ckpt_final.json`, 0,2 GB de repositorio) que transforma un subconjunto de capas del modelo base en un núcleo recurrente con pesos compartidos entre pasadas. La propuesta técnica es convertir las capas 12 a 27 en un bloque que se ejecuta varias veces (T=1 a T=4), añadiendo LoRAs condicionadas por pasada en atención, expertos compartidos y router MoE, más un mezclador cruzado (`HCCrossPassMixer`) y un espacio de trabajo con compuerta (`gated_workspace`).

El adaptador se entrenó sobre el modelo base congelado en BF16 durante 600 pasos (400 en la fase S1 y 200 en la S2), con supervisión profunda y ruido de workspace escalado por RMS entre cuantizaciones. El modelo base declarado tiene 40 capas, 256 expertos con 8 activos por token y atención completa cada 4 capas, lo que lo sitúa como un MoE de gran tamaño con un subconjunto pequeño de parámetros activos.

La relevancia de esta ficha es doble: por un lado, documenta una técnica emergente (looped transformers aplicados mediante adaptadores sobre modelos ya entrenados) y, por otro, sirve de advertencia metodológica, ya que los propios datos del autor muestran que la mejora en perplejidad de validación no se traduce en precisión en tareas de razonamiento: el modelo base acierta el 50 % de los ítems del benchmark interno y las variantes con bucle aciertan el 0 %. El repositorio no incluye pipeline, idiomas declarados ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente (looped transformer) insertado mediante adaptador; capas 12-27 recurrentes, coda LoRA en capas 32-39 |
| Parametros totales | no disponible (el adaptador ocupa 0,2 GB; el modelo base Qwen4-35B-A3B no detalla recuento exacto en la información disponible) |
| Parametros activos | 8 expertos activos de 256 por token (modelo base); recuento exacto no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrena sobre base BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`ckpt_final.safetensors`) + JSON de configuración (`ckpt_final.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 40 capas, 256 expertos y 8 activos por token, con atención completa cada 4 capas (`full_attention_interval=4`), 4 cabezas de compuerta (`hc_count=4`) y una capa de embeddings posicionales (`ple_layer_ids=[2]`). Sobre esa base congelada, el adaptador convierte las capas 12 a 27 en un núcleo recurrente que se reutiliza en cada pasada del bucle, con LoRAs específicas por pasada en atención, expertos compartidos y router MoE. Añade además un `gated_workspace` que transporta estado entre pasadas, un `HCCrossPassMixer` para mezclar representaciones entre iteraciones y supervisión profunda en cada pasada. Las últimas 8 capas (32-39) llevan LoRAs de coda que se activan en la primera pasada.

El entrenamiento consta de 600 pasos totales (400 en S1 y 200 en S2) con ruido de workspace escalado por RMS entre cuantizaciones, y en la iteración 2 se afinó un drafter DFlash2 sobre las capas [19, 23, 27, 31, 35], alineado con RadixArk/Qwen4-35B-A3B-Dflash2; en la iteración 1 los puentes DFlash estaban desactivados (`enable_dflash_bridges: false`). No se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación principal es la de aplicar recurrencia con pesos compartidos sobre un modelo ya entrenado mediante adaptadores de bajo rango, en lugar de entrenar un looped transformer desde cero.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B, modulados por el bucle recurrente.
- Modo de razonamiento con etiquetas think, según el benchmark interno del autor (el modelo base genera una media de 87 tokens think y 125,7 tokens de respuesta).
- Codificación y matemáticas: no hay evidencia específica en la información disponible; se asumen las capacidades del modelo base, no verificadas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el bucle interno no equivale a razonamiento multi-paso verificado.
- Capacidades multilingües: no disponible.
- Capacidades especiales: núcleo recurrente con T configurable (1 a 4 pasadas), supervisión profunda y drafter DFlash2 en la iteración 2.

## Casos de uso

- Investigación sobre looped transformers: el adaptador permite experimentar con recurrencia de pesos compartidos sobre un MoE grande sin reentrenar el modelo base, comparando T=1, 2, 3 y 4 con el mismo checkpoint congelado.
- Estudio de eficiencia de cómputo: al reutilizar las capas 12-27 en varias pasadas, se puede medir el compromiso entre pasadas adicionales y calidad, aunque los datos del autor muestran que T=2 y T=4 no mejoran la precisión en su benchmark.
- Análisis de calibración y perplejidad: el adaptador reduce la NLL de validación de 0,5110 (base) a 0,3304 (T=4), lo que lo hace útil para estudiar cómo la recurrencia afecta a la distribución de probabilidad sin cambiar el modelo base.
- Reproducción de experimentos de destilación de pasadas: la configuración por pasada (LoRAs de atención, expertos y router) permite analizar qué componentes absorben la recurrencia y cuáles se saturan.
- Pruebas de decodificación especulativa: la integración con el drafter DFlash2 en la iteración 2 permite evaluar aceleración de inferencia con decodificación especulativa sobre un modelo con núcleo recurrente.
- Docencia y divulgación: como ejemplo práctico de adaptadores ligeros (0,2 GB) sobre modelos de gran tamaño, sirve para explicar técnicas de modificación arquitectónica sin reentrenamiento completo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (validación retenida, solo tokens de asistente):

| Modo | Val NLL | Val PPL | Delta vs base | Delta vs T=1 |
|---|---:|---:|---:|---:|
| Base (adaptador desactivado) | 0,5110 | 1,667 | +0,0000 | +0,0000 |
| T=1 (coda activa) | 0,4126 | 1,511 | -0,0984 | +0,0000 |
| T=2 | 0,3318 | 1,394 | -0,1791 | -0,0807 |
| T=3 | 0,3309 | 1,392 | -0,1801 | -0,0817 |
| T=4 | 0,3304 | 1,392 | -0,1805 | -0,0821 |

Benchmark interno de razonamiento y eficiencia de tokens (6 ítems):

| Modo | Exactitud | Tokens think medios | Tokens respuesta medios | Tokens totales medios | Eficiencia (aciertos / 1k think) |
|---|---:|---:|---:|---:|---:|
| Base Qwen4-35B | 50,0 % (3/6) | 87,0 | 125,7 | 212,7 | 574,7 |
| Looped T=2 | 0,0 % (0/6) | 256,0 | 0,0 | 256,0 | 0,0 |
| Looped T=4 | 0,0 % (0/6) | 256,0 | 0,0 | 256,0 | 0,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB, pero requiere cargar el modelo base Qwen4-35B-A3B en BF16 para funcionar; el requisito real de VRAM es el del modelo base, no disponible en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (MoE de 35B con 8 expertos activos), se necesitan GPUs de centro de datos con memoria suficiente; no se documentan modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; el adaptador no reduce el peso del modelo base.
- Opciones de despliegue: el tag `vllm-looped` sugiere soporte mediante una extensión de vLLM, pero no se documentan instrucciones, versiones ni otros runners (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles. Cabe esperar un coste proporcional a T pasadas sobre el núcleo recurrente, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B (este) | Adaptador sobre MoE de 35B (activos no disponibles) | no disponible | NLL 0,3304 en validación interna; 0 % en benchmark de razonamiento propio | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | MoE de 35B, 8 expertos activos de 256 | no disponible | NLL 0,5110; 50 % en benchmark de razonamiento propio | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | MoE de 35B con drafter DFlash2 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar con alternativas de la misma categoría (otros looped transformers o adaptadores de recurrencia).

## Limitaciones y advertencias

- Degradación en razonamiento: el benchmark interno del autor muestra 0 % de acierto con T=2 y T=4 frente al 50 % del modelo base, con respuestas vacías (0 tokens de respuesta) y consumo completo del presupuesto de 256 tokens think. No debe usarse en producción para tareas de razonamiento sin validación adicional.
- Sesgos: no documentados; se heredan los del modelo base, no evaluados en la información disponible.
- Alucinación: no evaluada; el adaptador no incluye mecanismos específicos de mitigación.
- Contexto e idiomas: no se declaran longitudes de contexto ni idiomas soportados, por lo que no se puede garantizar el comportamiento multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen4-35B-A3B, cuyos términos deben verificarse por separado.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el 4 de diciembre de 2026, sin pipeline declarado; es un artefacto de investigación, no un modelo listo para producción.
- Dependencia de tooling específico: el tag `vllm-looped` implica una extensión no estándar de vLLM; la compatibilidad con otros runners no está documentada.
- El benchmark de razonamiento tiene solo 6 ítems, por lo que sus resultados tienen baja potencia estadística tanto para confirmar como para descartar el método.

## Enlaces

- Hugging Face: https://huggingface.co/xupremix/Looped-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
