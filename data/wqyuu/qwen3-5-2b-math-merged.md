# WqYuu/Qwen3.5-2B-Math-Merged

## Resumen

Qwen3.5-2B-Math-Merged es un modelo de lenguaje de 1.882 millones de parametros (aproximadamente 1,88 B) especializado en resolucion de problemas matematicos, publicado por el usuario WqYuu en Hugging Face. Se construye mediante una fusion de pesos (merge) entre dos modelos: el base Qwen/Qwen3.5-2B, de proposito general, y el modelo de dominio XINLI1997/DN-MOPD-Qwen3.5-2B-teacher-math, orientado a matematicas. El resultado hereda la arquitectura Qwen3_5ForCausalLM y el tokenizador de la familia Qwen 3.5.

El modelo se distribuye en pesos BF16 con licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines existentes basados en Transformers. Su interes practico radica en que ofrece un punto de partida compacto para tareas de razonamiento matematico y, en general, para evaluar tecnicas de model merging en modelos de ~2 B parametros. El autor no documenta el metodo de fusion empleado ni resultados de evaluacion, por lo que su rendimiento real debe validarse de forma independiente.

La ficha se basa en los metadatos del Hub y en la model card del autor; la mayoria de datos de entrenamiento, contexto y benchmarks no estan disponibles publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (familia Qwen 3.5, transformer decoder-only) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | No disponible (no es MoE segun los metadatos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion oficial; los pesos se ofrecen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForCausalLM, una arquitectura transformer decoder-only de tipo causal propia de la familia Qwen 3.5, y se carga mediante la clase `Qwen3_5ForCausalLM` de Transformers. El autor indica que la construccion se realizo con "nuestro propio metodo de fusion de modelos", pero no detalla las tecnicas concretas (por ejemplo, SLERP, TIES, DARE o weighted averaging) ni los hiperparametros usados. El modelo resultante combina dos fuentes: el modelo base Qwen/Qwen3.5-2B y el modelo de dominio matematico XINLI1997/DN-MOPD-Qwen3.5-2B-teacher-math.

No se publica informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el procedimiento de fusion. Tampoco se documentan innovaciones tecnicas adicionales. La model card indica que el template de conversacion permite desactivar el modo de razonamiento con `enable_thinking=False`, lo que sugiere soporte para etiquetas think en el chat template, aunque no se detalla su comportamiento ni su longitud.

## Capacidades

- Generacion de texto y conversacion multi-turno a traves del template de chat de Qwen.
- Resolucion de problemas matematicos, que es el dominio objetivo declarado del modelo.
- Modo de razonamiento opcional mediante etiquetas think, desactivable con `enable_thinking=False`.
- Razonamiento general y seguimiento de instrucciones (heredado del modelo base Qwen3.5-2B, no verificado en este merge).
- Generacion de codigo y soporte de tool calling o function calling: no disponible de forma explicita en la informacion proporcionada; depende del soporte del modelo base.
- Capacidades multilingues: no disponibles en los metadatos.
- Vision o audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Resolucion asistida de ejercicios matematicos: el modelo puede resolver problemas de aritmetica, algebra o calculo paso a paso, dado que se ha construido fusionando un modelo de dominio matematico.
- Tutoria educativa en matematicas: integrado en un chat con template conversacional, puede servir como asistente para explicar procedimientos a estudiantes, con el modo think activado para problemas complejos.
- Generacion de datos sinteticos de matematicas: puede usarse para producir pares pregunta-respuesta que sirvan como corpus de entrenamiento o evaluacion preliminar.
- Prototipado de pipelines de razonamiento: su tamano de ~1,88 B parametros facilita experimentar con decodificacion en entornos de investigacion antes de escalar a modelos mayores.
- Evaluacion de tecnicas de model merging: sirve como caso de estudio para comparar el efecto de la fusion de pesos frente a los modelos padre en tareas matematicas.
- Despliegue en entornos con recursos limitados: al caber en GPUs de gama media en BF16 o cuantizado, puede ejecutarse en estaciones de trabajo locales para tareas puntuales de matematicas.
- Validacion de respuestas matematicas en pipelines automatizados: con el modo think desactivado puede aportar respuestas rapidas para filtrado preliminar (conviene combinarlo con verificadores simbolicos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,8 GB solo para pesos; con overhead de activaciones y cache KV, del orden de 5-6 GB para contextos moderados (estimacion propia, el autor no la publica).
- VRAM estimada cuantizado a 8 bits: alrededor de 2 GB; a 4 bits: alrededor de 1-1,5 GB (estimaciones teoricas, no verificadas con este modelo).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090). En GPUs de datacenter, A100, H100 o L40S son sobradas para el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: Transformers (verificado por el autor con PyTorch 2.12.0 y Transformers 5.20.2); vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo concreto, aunque vLLM suele dar soporte a la familia Qwen una vez integrada la arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WqYuu/Qwen3.5-2B-Math-Merged | 1,88 B | No disponible | Merge matematico | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B | 2 B (aprox.) | No disponible | Proposito general | Apache 2.0 | Hugging Face |
| XINLI1997/DN-MOPD-Qwen3.5-2B-teacher-math | 2 B (aprox.) | No disponible | Dominio matematico | No disponible | Hugging Face |

No hay benchmarks publicados que permitan comparar el rendimiento del merge con sus modelos padre ni con alternativas de otros autores.

## Limitaciones y advertencias

- No se publican datos de evaluacion; no hay evidencia documentada de que el merge mejore a los modelos padre en tareas matematicas.
- El metodo de fusion no esta descrito, lo que dificulta reproducir el resultado o diagnosticar degradaciones.
- El autor no indica los idiomas soportados; la documentacion del modelo esta en chino, por lo que conviene verificar el comportamiento en castellano.
- Riesgo de alucinacion en razonamiento matematico: sin verificacion simbolica o numerica, las respuestas pueden contener errores sutiles.
- La longitud de contexto no esta documentada; no asumir el contexto nominal del modelo base sin comprobarlo.
- El modelo tiene 0 descargas y 0 "likes" en el Hub y fue publicado el mismo dia de esta ficha; no existe validacion de la comunidad.
- Licencia Apache 2.0 declarada en el Hub, pero el autor remite a las licencias upstream; conviene revisar LICENSE y NOTICE del repositorio y las paginas de los modelos padre antes de un uso comercial.
- El repo ocupa 3,8 GB, coherente con pesos BF16; no incluye cuantizaciones GGUF precalculadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WqYuu/Qwen3.5-2B-Math-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo de dominio: https://huggingface.co/XINLI1997/DN-MOPD-Qwen3.5-2B-teacher-math
