# SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.1-rc1

## Resumen

Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.1-rc1 es un checkpoint experimental de tipo mixture-of-experts (MoE) publicado por SharkQuant, derivado del modelo base ukisai/Swift-Qwen4-35B-A3B. Se distribuye cuantizado en formato EXL3 a 4,17 bits por peso (bpw) y esta orientado a su ejecucion en GPUs Intel Arc Pro B70 mediante el servidor xe-serve con kernels personalizados, no siendo compatible con la carga estandar de Transformers.

El checkpoint integra en los pesos las actualizaciones GatedDeltaNet de un blend de modelos (Fable, DeepSeek y Kimi, sin GLM) comprimido a rango 64, de modo que el usuario no necesita descargar el modelo Swift original ni aplicar LoRA en tiempo de ejecucion. El repositorio ocupa 20,3 GB e incluye seis ficheros safetensors indexados, tokenizer, configuracion y metadatos de cuantizacion. La release se etiqueta como "balanced research release" y el propio autor indica que no cumple los criterios prespecificados de mejora de eficiencia o calidad, por lo que su uso previsto es comparativo y de investigacion.

La relevancia actual radica en que documenta una receta reproducible de fusion de expertos y cuantizacion agresiva para hardware Intel Arc, un nicho poco cubierto frente a los ecosistemas CUDA habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con proyecciones GatedDeltaNet; 30 capas modificadas en 90 proyecciones GDN |
| Parametros totales | 35B (segun el identificador del modelo; no se detalla desglose) |
| Parametros activos | 3B (segun el identificador A3B) |
| Longitud de contexto | 524.288 tokens compartidos en la configuracion de evaluacion (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | EXL3 a 4,17 bpw; KV cache INT8 en la evaluacion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (seis ficheros indexados) con metadatos de cuantizacion EXL3 |

## Arquitectura y entrenamiento

El modelo parte de ukisai/Swift-Qwen4-35B-A3B, un MoE de la familia Qwen4 con 35B parametros totales y 3B activos, donde cada token utiliza 8 de 256 expertos enrutados. Sobre esa base, SharkQuant aplica un blend de contribuciones iguales (un tercio cada una) de Fable, DeepSeek y Kimi, comprimido a rango 64 con fuerza global 1,00; la receta omite GLM. Solo se modifican 90 proyecciones GatedDeltaNet repartidas en 30 capas, mientras que la atencion completa, los expertos compartidos y los expertos enrutados conservan los valores originales de Swift. Las actualizaciones GDN quedan horneadas en los pesos.

La cuantizacion EXL3 a 4,17 bpw reduce el checkpoint a 20,28 GB. El runtime requiere ficheros externos adicionales: una tabla PLE INT8 (ngram_int8_row128.bin, unos 22,5 GB en total con el resto de activos), pesos de vision (qwen4_vision.safetensors) y un modelo draft Glimpse v1 para decodificacion especulativa adaptativa de hasta siete tokens. La evaluacion emplea prefill en bloques de 4.096 tokens, ocho slots y snapshots de prefijo en host deshabilitados. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo de razonamiento configurable (la evaluacion usa "low reasoning effort").
- Codigo y depuracion multiarchivo, segun los dominios evaluados por el autor.
- Matematicas, ciencia, finanzas cuantitativas y planificacion.
- Uso exacto de herramientas (tool use) evaluado como dominio especifico.
- Capacidades de vision a traves del fichero externo qwen4_vision.safetensors requerido por el launcher.
- Decodificacion especulativa adaptativa mediante el draft Glimpse v1 (hasta siete tokens).
- Contexto compartido de hasta 524.288 tokens en la configuracion probada, con ocho slots.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion comparativa de tecnicas de fusion de expertos: el checkpoint sirve como referencia reproducible para medir el efecto de blends a rango 64 sobre un MoE Qwen4, comparando frente a v1.0 y al Swift original con la misma bateria de 1.400 tareas.
- Investigacion de cuantizacion EXL3 de baja precision: permite estudiar el impacto de 4,17 bpw en accuracy y consumo energetico en GPUs Intel Arc Pro B70, un hardware con escasa cobertura en la literatura.
- Despliegue en infraestructura Intel Arc: con xe-serve 0.16.0 y los kernels personalizados, el modelo se sirve como API local en http://127.0.0.1:18196 con identificador qwen4-35b-a3b-xebit4, util para entornos sin GPUs NVIDIA.
- Tareas de codigo y depuracion multiarchivo en modo de bajo razonamiento: el modelo resuelve tareas sinteticas de programacion con temperatura cero y limite de 512 tokens, adecuado para pipelines de evaluacion automatizada.
- Planificacion y uso de herramientas en agentes: el dominio de "exact tool use" evaluado sugiere su uso en flujos de llamada a funciones, aunque sin garantias de paridad de calidad demostrada.
- Analisis cuantitativo y financiero: el modelo cubre tareas de finanzas cuantitativas dentro de la bateria de evaluacion, aplicable a prototipos de analisis numerico con contexto largo.
- Experimentacion con decodificacion especulativa: la integracion de Glimpse v1 permite medir ganancias de throughput en un MoE de 3B activos con draft adaptativo.

## Benchmarks y rendimiento

Evaluacion del autor en una unica Intel Arc Pro B70, 1.400 tareas sinteticas (200 por dominio en siete dominios), temperatura cero, semilla 472, limite de 512 tokens, KV INT8, ocho slots y 524.288 tokens de contexto compartido:

| Checkpoint | Aciertos estrictos / 1.400 | Precision | Aciertos por minuto | Julios de tarjeta por acierto |
|---|---:|---:|---:|---:|
| Swift EXL3 original | 1.167 | 83,36 % | 74,87 | 189,44 |
| Fusion v1.0 | 1.154 | 82,43 % | 81,70 | 173,78 |
| Fusion v1.1-rc1 | 1.165 | 83,21 % | 80,23 | 177,10 |

Diferencias con intervalos de confianza del 95 %: v1.1-rc1 frente a v1.0, +0,79 puntos (-0,64 a +2,29); v1.1-rc1 frente a Swift, -0,14 puntos (-1,64 a +1,43); v1.0 frente a Swift, limite inferior de -2,50 puntos. El autor declara que la paridad de calidad no esta demostrada y que el RC no cumple los criterios de mejora de eficiencia o calidad. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 20,28 GB en EXL3 4,17 bpw; con KV cache INT8 y overhead de runtime se recomienda disponer de al menos 24 GB de memoria de GPU dedicada.
- GPU recomendadas: Intel Arc Pro B70 (unica plataforma probada por el autor, con Level Zero).
- GPU consumer: no consta soporte en GPUs consumer NVIDIA o AMD; la carga con Transformers estandar no es compatible con los ficheros EXL3.
- Almacenamiento: al menos 21 GB para el checkpoint mas espacio para el runtime y los activos externos (unos 22,5 GB adicionales); el directorio de activos debe estar en NVMe.
- Despliegue: xe-serve 0.16.0 con kernels personalizados y el parche de motor incluido (engine-change.patch), sobre el commit fijado 18ebd6bddff8d14ebc0518e3a2fffd5a452e03f4 del repositorio SergiioB/xe-serve. CPU 0-11, Python 3.11+, Bash. vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Verificacion: el script verify.py comprueba el checkpoint completo y 108 dependencias de runtime; el verifier exige hashes exactos de binario y kernels.
- Latencia y throughput: 80,23 aciertos por minuto y 177,10 julios por acierto en la bateria de evaluacion sobre una B70; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision evaluada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Fusion v1.1-rc1 (este) | 35B totales / 3B activos | 524.288 tokens en evaluacion | 83,21 % (1.400 tareas) | apache-2.0 | Hugging Face, formato EXL3 |
| Swift-Fusion v1.0 | 35B totales / 3B activos | 524.288 tokens en evaluacion | 82,43 % (1.400 tareas) | apache-2.0 | Hugging Face, formato EXL3 |
| Swift EXL3 original | 35B totales / 3B activos | 524.288 tokens en evaluacion | 83,36 % (1.400 tareas) | no disponible | Hugging Face, formato EXL3 |

Los tres comparten base ukisai/Swift-Qwen4-35B-A3B y la misma bateria de evaluacion. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Release experimental: el propio autor indica que no cumple los criterios prespecificados de mejora de eficiencia o calidad y que la paridad de calidad con Swift no esta demostrada.
- Las diferencias de precision tienen intervalos de confianza que incluyen el cero en las comparaciones principales.
- Riesgo de alucinacion: no evaluado de forma especifica; la bateria de 1.400 tareas sinteticas no mide tasas de alucinacion en uso abierto.
- Compatibilidad restringida: no funciona con Transformers estandar; requiere xe-serve 0.16.0 con kernels personalizados y hashes exactos, lo que limita su portabilidad.
- Dependencia de activos externos: la tabla PLE INT8, los pesos de vision y el draft Glimpse v1 se descargan por separado bajo sus propios terminos.
- Idiomas soportados no documentados; no hay garantia de rendimiento multilingue.
- Resultados medidos en una unica B70 y en tareas sinteticas; el autor advierte que pueden diferir en otras cargas o hardware.
- Uso comercial: la licencia apache-2.0 lo permite, pero el estado experimental y la falta de pruebas de produccion desaconsejan su despliegue sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.1-rc1
- Checkpoint v1.0: https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.0-Experimental
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Tabla PLE: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE/tree/7bccf9854a0c670cd7e57d70567c0c19d7538c52
- Pesos de vision: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9/tree/8718441be0bdf303c1a4483ae7f6de93db93c7a1
- Draft Glimpse v1: https://huggingface.co/SergiioB/Glimpse-Qwen4-35B-A3B/tree/8b259dd604d7c5141ac29b0c4c860921f85565d6
- xe-serve (commit fijado): https://github.com/SergiioB/xe-serve/tree/18ebd6bddff8d14ebc0518e3a2fffd5a452e03f4
