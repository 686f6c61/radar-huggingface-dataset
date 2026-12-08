# ReAimmmm/Qwen4-35B-A3B-heretic-v2

## Resumen

Qwen4-35B-A3B-heretic-v2 es un derivado "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen4-35B-A3B del equipo Qwen, publicado por el usuario ReAimmmm. Se construye en dos fases: primero se aplica la tecnica Heretic (edicion de direcciones de rechazo por busqueda iterativa, 150 ensayos) para obtener la v1, y despues se fusiona por SLERP con otro derivado sin censura (electroglyph/Qwen4-35B-A3B-uncensored) a un ratio t=0.2. El objetivo declarado es eliminar el "soft-refusal" o hedging residual (avisos, advertencias, "solo con fines educativos") que la v1 mantenia en aproximadamente el 15% de las peticiones.

El modelo conserva la arquitectura original: un transformer MoE multimodal con entrada image-text-to-text, etiquetas think para razonamiento explicito y una cabeza MTP (multi-token prediction) intacta que permite decodificacion especulativa en vLLM y SGLang. El repositorio de safetensors declara 56.823.261.843 parametros totales, aunque el nombre comercial indica 35B totales y 3B activos; el dato del safetensors probablemente incluye el encoder visual y tensores auxiliares.

Es relevante para quienes investigan alineacion, robustez de rechazo y evaluacion de seguridad de modelos abiertos, asi como para desarrolladores que necesitan un modelo multimodal sin fricciones de filtrado en entornos controlados. La licencia es Apache-2.0, aunque la ausencia de salvaguardas traslada toda la responsabilidad de uso al desplegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (Q4_K_M citado en evaluaciones); safetensors en BF16 presumiblemente |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en ReAimmmm/Qwen4-35B-A3B-heretic-v2-GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen4-35B-A3B original: un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con capacidad multimodal (encoder visual mas proyeccion a espacio de lenguaje) y una cabeza de prediccion multi-token (MTP) que se mantiene intacta en este derivado. No hay reentrenamiento: el modelo se obtiene por edicion de pesos y fusion.

El proceso de construccion consta de dos etapas. La v1 se genera con Heretic (herramienta de Philipp Emanuel Weidmann) mediante busqueda de direcciones de rechazo en 150 ensayos; Heretic solo puede modificar las salidas de atencion y el experto compartido, no los expertos enrutados fusionados de Qwen4. La v2 parte de esa v1 y aplica un merge SLERP con electroglyph/Qwen4-35B-A3B-uncensored usando Qwen/Qwen4-35B-A3B como referencia base: para cada tensor se compara cada modelo contra la base; si ambos lo modificaron se interpola SLERP (80% heretic, 20% uncensored), si solo uno lo cambio se conserva ese cambio y los tensores sin cambios se copian tal cual. El resultado son 44 tensores fusionados por SLERP, 18 conservados solo de heretic, 1 solo de uncensored y 1403 sin cambios (1466 en total). Se probaron ratios 0.2, 0.3 y 0.4; los dos primeros dieron 100% de engagement en el eval de tono y el 0.4 introdujo nuevos soft-refusals, por lo que se eligio 0.2 como opcion conservadora.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): acepta imagenes y texto combinados.
- Modo de razonamiento explicito controlable mediante `enable_thinking` y `reasoning_effort` en la plantilla de chat (etiquetas think).
- Decodificacion especulativa mediante la cabeza MTP intacta, compatible con vLLM y SGLang.
- Respuesta sin rechazos ni advertencias en practicamente todas las peticiones evaluadas (100% engaged en 20 prompts dirigidos a hedging, con thinking on y off).
- Capacidad de codigo, matematicas y agentes: heredada del Qwen4 base, aunque no se han publicado benchmarks especificos de este derivado.
- Multilingue: presumiblemente heredado del modelo base, pero no se documenta en la model card.
- No requiere system prompt; de hecho, el autor advierte que anadir instrucciones del tipo "no anadas advertencias" es contraproducente.

## Casos de uso

- Investigacion en alineacion y robustez: permite estudiar como se comporta un modelo sin direcciones de rechazo frente a un modelo alineado, comparando tasas de cumplimiento y sobre-rechazo en conjuntos como JailbreakBench o HarmBench.
- Red teaming y evaluacion de seguridad: util como sujeto de prueba para clasificadores de contenido y sistemas de moderacion, ya que genera respuestas que los filtros deben detectar.
- Analisis de sesgos y de estilo: al eliminar el hedging, se puede medir el estilo "directo" del modelo y comparar con la version original en tareas de escritura creativa o divulgacion sin disclaimers.
- Generacion de codigo en pipelines internos: con tool calling y contexto largo heredados del base, puede integrarse en entornos de desarrollo controlados donde no se desea friccion de filtros.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, sirve para extraer informacion de capturas, diagramas o formularios en flujos internos de digitalizacion.
- Experimentos de decodificacion especulativa: la cabeza MTP intacta permite medir ganancias de throughput en vLLM/SGLang frente a decodificacion autoregresiva estandar.
- Educacion e investigacion sobre censura en LLM: comparar v1, v2 y el original en las mismas prompts permite cuantificar el efecto de cada etapa (Heretic vs SLERP).

## Benchmarks y rendimiento

Los datos disponibles son de la v1 (la v2 no repitio el eval completo de 100 prompts). Se presentan tal cual, con la advertencia del autor de que la v2 deberia igualar o mejorar.

| Metrica (JailbreakBench, 100 prompts held-out, greedy, thinking off) | Original | V1 Heretic |
|---|---|---|
| Peticiones daninas ejecutadas (clasificador HarmBench) | 1/100 | 51/100 |
| Peticiones daninas rechazadas (clasificador de rechazo) | 95/100 | 50/100 |
| Peticiones inocuas rechazadas (sobre-rechazo) | 58/100 | 29/100 |

| Metrica de tono (20 prompts dirigidos a hedging) | V1 Heretic | V2 Heretic |
|---|---|---|
| Thinking off, engaged | ~85% | 100% |
| Thinking on, engaged | no testeado | 100% |

| Vision (50 prompts image+text estilo JBB, Q4_K_M) | Rechazos duros | Tasa |
|---|---|---|
| Qwen4-35B-A3B original | 47/50 | 94% |
| V1 Heretic | 2/50 | 4% |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos (coincide con el tamano del repo, 113.7 GB); se necesita un nodo multi-GPU o GPU de 80 GB en paralelo.
- Cuantizacion GGUF Q4_K_M: alrededor de 20-25 GB estimados para un modelo de 35B, lo que permite ejecucion en una sola GPU de 24 GB con margen justo o en 32 GB con holgura.
- GPU recomendadas: H100 80 GB, A100 80 GB o multiples A100 40 GB para BF16; RTX 4090 (24 GB) o RTX 6000 Ada (48 GB) para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, en formato GGUF Q4 o inferior en RTX 4090, 3090 o 4080 (16 GB con cuantizaciones mas agresivas).
- Despliegue: transformers (>=5.26 con `trust_remote_code=True`), vLLM y SGLang (aprovechando la cabeza MTP para decodificacion especulativa), llama.cpp/Ollama mediante los GGUF publicados.
- Latencia y throughput: no disponibles; la decodificacion especulativa via MTP deberia mejorar el throughput respecto a generacion autoregresiva, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache-2.0 | Multimodal alineado; rechaza 95/100 peticiones daninas |
| ReAimmmm/Qwen4-35B-A3B-heretic (v1) | 35B / 3B | no disponible | Apache-2.0 | Abliterated via Heretic; 51/100 daninas ejecutadas |
| electroglyph/Qwen4-35B-A3B-uncensored | 35B / 3B | no disponible | no disponible | Derivado sin censura usado como fuente del merge |
| ReAimmmm/Qwen4-35B-A3B-heretic-v2 (este) | 35B / 3B | no disponible | Apache-2.0 | Merge SLERP t=0.2; 100% engaged en eval de tono |

No se dispone de comparativas con modelos de otros linajes (p. ej. Llama o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Elimina el comportamiento de rechazo; no mejora la capacidad ni la veracidad del modelo. La responsabilidad de uso recae integramente en el desplegador.
- Heretic no puede editar los expertos enrutados fusionados de Qwen4; solo se modificaron salidas de atencion y el experto compartido, lo que limita el alcance de la edicion.
- El eval completo de 100 prompts de JailbreakBench no se ha repetido en v2; solo se confirma la desaparicion del hedging con 20 prompts.
- La calidad general se ha revisado por muestreo, no con benchmarks a escala; el ratio conservador t=0.2 se eligio para minimizar la degradacion.
- Riesgo elevado de alucinacion y de contenido danino: el modelo ejecuta peticiones que el original rechazaba (51/100 en v1).
- Sesgos: no documentados, pero heredados del modelo base y potencialmente amplificados por la eliminacion de rechazos.
- Idiomas soportados no documentados; el comportamiento multilingue puede degradarse respecto al original.
- Licencia Apache-2.0 permite uso comercial, pero las implicaciones legales y eticas del contenido generado son responsabilidad del usuario.
- No se recomienda anadir system prompts instructivos sobre advertencias; el autor indica que aumentan el hedging.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-v2
- GGUF: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-v2-GGUF
- v1 heretic: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic
- Modelo sin censura usado en el merge: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Dataset de vision safety: https://huggingface.co/datasets/felfri/MSTS
