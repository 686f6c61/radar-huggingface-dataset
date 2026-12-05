# SargeDev/Arete-Dflash2

## Resumen

Arete-Dflash2 es un modelo borrador (draft model) de decodificación especulativa, no un modelo generativo autónomo. Lo desarrolla SargeDev sobre el borrador DFlash2 de Z-Lab, afinado a partir de la variante de incoai, y su función es proponer tokens candidatos que un modelo verificador de mayor tamaño valida en una sola pasada. Con 1.924.404.480 parámetros (1,92B) y pesos en safetensors, se distribuye en el formato de exportación de Z-Lab (`DFlash2DraftModel` más `dflash_config`) y se integra directamente como configuración especulativa en vLLM.

El modelo está entrenado para acelerar sin pérdida de calidad cuatro objetivos concretos: Arete-27B, Arete-27B-Uncensored, Qwen3.8-27B y Qwen3.8-27B-Uncensored. La promesa es velocidad de inferencia idéntica en salida: el verificador puntúa los borradores y acepta un prefijo, de modo que el resultado codicioso coincide con el del modelo objetivo sin borrador (verificado 5/5 en todas las combinaciones). Es relevante ahora porque la decodificación especulativa se ha consolidado como la vía práctica para reducir latencia en despliegues de modelos de 27B sin recurrir a cuantización agresiva.

El borrador se entrenó con 6.903 filas generadas on-policy desde Arete-27B-Uncensored, con estados ocultos extraídos de las capas 6, 20, 34, 48, 62 y 64 del objetivo, y con el entrenador `vllm-project/speculators` 0.9.0a0. Su rendimiento depende fuertemente del estilo del prompt: rinde mejor en contenido técnico estructurado que en prosa libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 draft model (decodificacion especulativa, exportacion `DFlash2DraftModel` + `dflash_config`) |
| Parametros totales | 1.924.404.480 (1,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (probado con objetivo a 262k tokens de contexto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (borrador base); el objetivo Arete-27B es cc-by-nc-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un modelo borrador para decodificación especulativa por bloques de 7 tokens: propone un bloque de candidatos y el verificador (el modelo de 27B) los puntúa en una única pasada de forward, aceptando el prefijo válido. La exportación sigue el formato de Z-Lab (`DFlash2DraftModel` con `dflash_config`), lo que lo hace compatible con `--speculative-config` de vLLM. El borrador base procede de `z-lab/Qwen3.8-27B-DFlash2`, con una variante afinada por incoai sobre la que SargeDev aplica su propio ajuste.

El entrenamiento consistió en 7 épocas de fine-tuning sobre 6.903 filas generadas on-policy desde Arete-27B-Uncensored (con las filas de bucle en cuarentena). Los estados ocultos del profesor se extrajeron de las capas 6, 20, 34, 48, 62 y 64 del modelo objetivo, con forma BF16 `[seq, 6, 5120]`, y se publican junto al conjunto de entrenamiento. El entrenador empleado es `vllm-project/speculators` 0.9.0a0, tipo de especulador DFlash2, ejecutado en un clúster de 2x GB10 con vLLM 0.28. La innovación clave es la pérdida de fidelidad nula: la salida codiciosa con borrador es idéntica a la del objetivo sin borrador.

## Capacidades

- Decodificación especulativa: propone bloques de 7 tokens para validación por el verificador, con ganancia de velocidad sin alterar la salida codiciosa.
- Compatibilidad con múltiples objetivos: Arete-27B, Arete-27B-Uncensored, Qwen3.8-27B y Qwen3.8-27B-Uncensored, verificado con pérdida nula 5/5 en todas las combinaciones.
- Integración directa en vLLM mediante `--speculative-config` con `method: dflash`.
- Aceptación adaptativa al estilo: mayor tasa de aceptación en contenido técnico estructurado que en prosa libre.
- No genera texto de forma autónoma: no es un modelo de chat, razonamiento ni código por sí mismo; su única función es proponer tokens para otro modelo.
- Capacidades multilingües, tool calling o visión: no disponibles (no documentadas; dependen del modelo verificador, no del borrador).

## Casos de uso

- Aceleración de un despliegue de Qwen3.8-27B en producción: se sirve el objetivo con `--speculative-config` apuntando a este borrador y se obtiene una tasa de borrador del 40,0% con longitud de aceptación de 3,80, reduciendo la latencia por token sin tocar la calidad de salida.
- Servicio de Arete-27B-Uncensored en bf16 con TP2 y contexto de 262k: en cargas de pentesting estructurado se alcanza una longitud de aceptación de hasta 4,71 y una tasa de borrador del 53,0%, útil para reducir coste por petición en ventanas largas.
- Evaluación de seguridad ofensiva y análisis de contenido técnico: al entrenarse sobre datos de estilo estructurado, el borrador rinde mejor en prompts de pentesting y documentación técnica, escenario en el que la aceptación es máxima.
- Reducción de latencia en asistentes de código o documentación técnica: los prompts estructurados favorecen la aceptación del borrador (2,6–3,9 de longitud en ventanas generales), lo que se traduce en menor tiempo hasta el primer token efectivo en pipelines interactivos.
- Investigación en decodificación especulativa: el conjunto de entrenamiento y los estados ocultos publicados permiten reproducir el ajuste y experimentar con nuevos objetivos o configuraciones de bloques.
- Despliegue de bajo coste en clústeres GB10: el autor documenta entrenamiento y servicio en 2x GB10 con vLLM 0.28, lo que sirve de referencia para montar inferencia acelerada en hardware no datacenter de gama alta.
- Comparación de tasas de aceptación entre objetivos: permite medir qué modelo verificador se beneficia más del borrador (Qwen3.8-27B supera a las variantes Arete en aceptación) para decidir qué objetivo desplegar.

## Benchmarks y rendimiento

Datos publicados por el autor (vLLM 0.28, GB10, un solo objetivo servido, bloques de 7 tokens, greedy):

| Objetivo | Longitud de aceptación | Tasa de borrador |
|---|---|---|
| Arete-27B-Uncensored | 3,00 | 28,6% |
| Arete-27B (censored) | 2,97 | 28,2% |
| Qwen3.8-27B | 3,80 | 40,0% |

Prueba en vivo con Arete-27B-Uncensored bf16 TP2 (contexto 262k, carga de pentesting): longitud de aceptación de hasta 4,71 con 53,0% de tasa de borrador en ventanas estructuradas; 2,6–3,9 de longitud de aceptación y 23–41% en ventanas generales. Pérdida nula codiciosa verificada 5/5 en todas las combinaciones objetivo-borrador. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un generador autónomo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1,92B parámetros en bf16 el borrador ocupa aproximadamente 3,8 GB (coincide con el tamaño del repo), a lo que se suma la memoria del modelo verificador de 27B.
- GPU recomendadas: el autor documenta entrenamiento y servicio en 2x GB10 con vLLM 0.28; para el objetivo de 27B se requiere hardware de clase datacenter o clústeres de gama alta (A100, H100, GB10), no una única GPU de consumo.
- GPU de consumo: el borrador por sí solo cabría en GPUs consumer de 8 GB o más, pero no tiene utilidad sin el verificador de 27B, que excede la VRAM de una GPU consumer.
- Opciones de despliegue: vLLM con `--speculative-config` (`method: dflash`, `num_speculative_tokens: 7`); no se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas; las métricas publicadas son de aceptación (longitud de aceptación y tasa de borrador), no de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SargeDev/Arete-Dflash2 | 1,92B | no disponible | Borrador especulativo para objetivos de 27B | Apache-2.0 | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | 1,92B (según model card) | no disponible | Borrador especulativo base afinado | no disponible | Hugging Face |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible | no disponible | Borrador especulativo original de Z-Lab | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos borradores en la información proporcionada; la única comparación publicada es la tasa de aceptación frente a distintos objetivos, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, razonamiento, código ni ninguna tarea de generación sin un verificador de 27B compatible.
- Dependencia estricta del objetivo: solo está validado para Arete-27B, Arete-27B-Uncensored, Qwen3.8-27B y Qwen3.8-27B-Uncensored; su uso con otros modelos no está verificado.
- Rendimiento dependiente del estilo del prompt: la tasa de aceptación cae en prosa libre (23–41%) frente a contenido técnico estructurado (hasta 53,0%).
- Licencia mixta: el borrador es Apache-2.0, pero el objetivo Arete-27B es cc-by-nc-4.0, lo que restringe el uso comercial del sistema completo según el modelo verificador empleado.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe del borrador.
- Riesgo de alucinación: no aplica al borrador en sí, ya que la salida final la determina el verificador; la pérdida nula codiciosa está verificada, pero no se documenta comportamiento con muestreo no codicioso.
- Contexto máximo no documentado: aunque se probó con objetivo a 262k tokens, no se especifica el límite propio del borrador.
- Advertencia de contenido: el ajuste se realizó sobre datos de Arete-27B-Uncensored, lo que puede orientar la aceptación hacia estilos concretos y no garantiza un comportamiento neutro en dominios ajenos al entrenamiento.
- Madurez: 207 descargas y 1 like en el momento de la consulta; proyecto de un único autor sin validación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SargeDev/Arete-Dflash2
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Borrador original de Z-Lab: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Objetivo no censurado: https://huggingface.co/SargeDev/Arete-27B-Uncensored-V2
- Objetivo original: https://huggingface.co/NousResearch/Arete-27B
- Objetivo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Conjunto de entrenamiento: https://huggingface.co/datasets/SargeDev/arete-dflash2-trainset
- Estados ocultos del profesor: https://huggingface.co/datasets/SargeDev/arete-dflash2-hidden-states
- Entrenador: https://github.com/vllm-project/speculators
