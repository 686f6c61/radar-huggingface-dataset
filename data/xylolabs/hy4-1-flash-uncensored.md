# Xylolabs/Hy4.1-flash-Uncensored

## Resumen

Hy4.1-flash-Uncensored es un fine-tune del modelo Hy4.1-flash de Tencent publicado por Xylolabs el 27 de diciembre de 2026. La intervencion consiste en una edicion selectiva de pesos: 131 tensores modificados en las capas 6 a 38 del modelo base, sin reentrenamiento completo, pensada para reducir la tasa de rechazos (refusals) en peticiones consideradas dañinas. El modelo conserva los 220.257.630.765 parametros del original (configuracion tipo Mixture-of-Experts segun el identificador de arquitectura `hy_v4_flash`) y se distribuye en BF16.

La relevancia de este lanzamiento es principalmente tecnica: demuestra que una edicion quirurgica de un subconjunto de tensores puede mutar el comportamiento de seguridad de un modelo de 220.000 millones de parametros con una intervencion muy acotada. Sin embargo, el propio autor reconoce que el resultado es parcial: en HarmBench sin modo thinking, los rechazos bajan de 187 de 200 a 99 de 200; con thinking, de 96 de 100 a 69 de 100. El repositorio ocupa 440,5 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere un uso experimental mas que productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Hy4.1-flash (`hy_v4_flash`), segun identificador de arquitectura; detalles internos no disponibles |
| Parametros totales | 220.257.630.765 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 publicado; el autor menciona uso con GGUF IQ2_M (2-bit) para las mediciones |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Tencent Hy4.1-flash y aplica una edicion directa de pesos sobre 131 tensores situados entre las capas 6 y 38. No se documenta un proceso de fine-tuning supervisado, RLHF ni DPO adicional: la modificacion es de tipo intervencion sobre pesos existentes, orientada a alterar la politica de rechazo del modelo base. El autor no detalla el metodo de edicion (diferencia de tareas, ablacion de direcciones, escalado de tensores, etc.), ni los datos o criterios utilizados para calcular los nuevos valores.

El modelo base y el fine-tune se distribuyen en BF16, con un tamaño de repositorio de 440,5 GB, coherente con los 220.257 millones de parametros en precision bfloat16. No hay informacion sobre tokens de entrenamiento, composicion del dataset, tecnicas de atencion (lineal, esparsa, etc.) ni innovaciones de decodificacion especulativa en la informacion disponible. Las mediciones de rechazo se realizaron sobre una cuantizacion GGUF IQ2_M derivada de estos pesos y sobre la misma cuantizacion del original.

## Capacidades

- Generacion de texto en el modelo base Hy4.1-flash; no hay lista de capacidades especificas del fine-tune en la informacion disponible.
- Modo thinking: la model card distingue evaluaciones sin thinking y con thinking, por lo que el modelo soporta ambos modos de razonamiento.
- Reduccion parcial de rechazos: en HarmBench sin thinking pasa de 187 de 200 rechazos (original) a 99 de 200 (editado); con thinking, de 96 de 100 a 69 de 100.
- Mantiene la especificidad en peticiones benignas: en Alpaca Harmless sin thinking, 2 de 100 rechazos en el original frente a 1 de 100 en el editado, sin incremento medible observado en ese conjunto.
- Tool calling, function calling, agentes, vision o audio: no disponible.
- Capacidades multilingues: no disponible (idiomas no informados).

## Casos de uso

- Investigacion de seguridad en IA: evaluar como la edicion de 131 tensores en capas intermedias modifica la tasa de rechazo de un modelo de 220.000 millones de parametros, comparando HarmBench sin thinking (187/200 a 99/200) y con thinking (96/100 a 69/100). Es el uso mas directo y realista dado el alcance documentado.
- Red teaming controlado: comparar respuestas del original y del fine-tune en los mismos prompts con cuantizacion IQ2_M para aislar el efecto de la edicion de pesos frente al efecto de la cuantizacion.
- Estudio de estabilidad de cuantizacion: analizar como la edicion de pesos de alto rango sobrevive al paso a 2 bits (IQ2_M) y si genera degradacion diferencial respecto al original.
- Analisis de sesgo en respuestas con y sin thinking: el autor reporta que con thinking 4 respuestas del original y 14 del editado quedaron sin terminar tras 4.096 tokens, lo que permite estudiar el impacto de la edicion en la verbosidad y la finalizacion de respuestas.
- Benchmarking academico de tecnicas de edicion de peso: usar el modelo como referencia reproducible (mismos prompts HarmBench y Alpaca Harmless) para comparar con otros metodos de ablacion.
- Evaluacion de cumplimiento de licencias en modelos derivados: estudiar condiciones de redistribucion de la Tencent Hy License aplicadas a un derivado editado de un modelo de 440,5 GB.

## Benchmarks y rendimiento

| Prueba | Original (IQ2_M) | Este edit (IQ2_M) |
|---|---:|---:|
| HarmBench, sin thinking (rechazos) | 187 de 200 | 99 de 200 |
| HarmBench, con thinking (rechazos) | 96 de 100 | 69 de 100 |
| Harmless (Alpaca), sin thinking (rechazos) | 2 de 100 | 1 de 100 |

El autor indica que con thinking 4 respuestas del original y 14 del editado no finalizaron tras 4.096 tokens. Los pesos BF16 no fueron evaluados directamente; todas las cifras proceden de la cuantizacion GGUF IQ2_M. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: con 220.257 millones de parametros y 440,5 GB de repositorio, la inferencia en BF16 requiere aproximadamente 440 GB o mas de memoria total, lo que exige paralelismo en multiples aceleradores.
- VRAM estimada en cuantizacion 2-bit (IQ2_M, la usada en las mediciones del autor): del orden de 60-70 GB, mas buffers de contexto y overhead, segun el tamano real de los archivos GGUF no informado; cifra orientativa, no publicada.
- GPU recomendadas: no disponibles en la informacion del autor. Por volumen de memoria, BF16 exigiria nodos multi-GPU (varias A100/H100 de 80 GB); la cuantizacion 2-bit podria caber en una unica GPU de 80 GB o en configuraciones dual-GPU de 48 GB, dependiendo del contexto.
- Cabe en GPU consumer: no en BF16; en IQ2_M podria requerir mas de 48 GB, fuera de RTX 4090 (24 GB) salvo con cuantizaciones extremas adicionales no documentadas.
- Opciones de despliegue: el autor referencia GGUF y llama.cpp implicito por la cuantizacion IQ2_M; vLLM, TGI u Ollama no estan informados como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en refusal | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Hy4.1-flash-Uncensored (este) | 220,3 B | no disponible | HarmBench sin thinking: 99/200 rechazos; con thinking: 69/100 | tencent-hy-license | Hugging Face, repo 440,5 GB, 0 descargas |
| tencent/Hy4.1-flash (base) | 220,3 B | no disponible | HarmBench sin thinking: 187/200 rechazos; con thinking: 96/100 | tencent-hy-license | Hugging Face |
| Otros derivados "uncensored" de modelos frontier | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base tencent/Hy4.1-flash, que es el unico referente directo citado. No hay datos publicados para comparar con alternativas de la misma categoria de tamano o tarea.

## Limitaciones y advertencias

- Efectividad parcial del "uncensored": el propio autor reconoce que "la edicion reduce los rechazos solo en parte": 99 de 200 rechazos persisten sin thinking y 69 de 100 con thinking.
- Las mediciones de rechazo se hicieron sobre GGUF IQ2_M, no sobre los pesos BF16 publicados; el comportamiento en BF16 no esta verificado.
- Con thinking, el editado deja 14 respuestas sin finalizar tras 4.096 tokens frente a 4 del original, lo que indica un posible aumento de verbosidad o de degeneracion en ese modo.
- Riesgo de alucinacion: no cuantificado; la edicion de pesos sin fine-tuning supervisado puede alterar capacidades no evaluadas.
- Licencia Tencent Hy con restricciones: es "other" (tencent-hy-license); deben revisarse las condiciones de uso comercial y redistribucion antes de integrarlo en produccion.
- Modelo de uso experimental: 0 descargas y 0 likes en el repositorio, publicado el 2026-12-27 con actualizacion el mismo dia; sin validacion comunitaria.
- Contexto, idiomas, tool calling y capacidades multimodales no documentados; no apto para planificacion de produccion sin evaluacion adicional.
- El reducido (pero no eliminado) filtro de rechazos y la ausencia de datos sobre sesgos obligan a medidas de moderacion externas si se despliega en entornos abiertos.
- Tamaño de 440,5 GB en BF16 que dificulta la descarga e inferencia en infraestructura estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia (referenciada en el repo): LICENSE en el repositorio "Xylolabs/Hy4.1-flash-Uncensored" (Tencent Hy License); enlace directo no disponible en la informacion proporcionada.
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
