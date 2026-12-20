# Xylolabs/Speed-2-Decider-Pro-GGUF

## Resumen

Speed-2-Decider-Pro-GGUF es la version cuantizada en formato GGUF, lista para `llama.cpp`, del modelo sKT-Ai-Labs/Speed-2-Decider-Pro. Se trata de un modelo de tipo Mixture-of-Experts (MoE) entrenado desde cero para tomar decisiones tipadas: recibe un estado y un conjunto de opciones y devuelve la eleccion optima junto con probabilidades calibradas. La cuantizacion la firma Xylolabs, que ha convertido de forma sin perdidas el modelo original (`Speed2CausalLM`) a la arquitectura estandar `MixtralForCausalLM` (PCC = 1.000000, KL = 1.91e-08 en FP32).

El modelo es relevante porque propone un enfoque especializado para enrutamiento y decision automatizada en lugar de usar un LLM generalista para tareas de clasificacion con opciones. Su tamano reducido (746.280.448 parametros en los metadatos del Hub) y su empaquetado en GGUF con 13 variantes de cuantizacion lo hacen desplegable en entornos con memoria limitada, desde portatiles hasta servidores.

La ficha cubre la version GGUF publicada por Xylolabs; la model card enlaza ademas otras distribuciones (MLX en 8, 6, 4 y 3 bits, y NVFP4) del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral (`MixtralForCausalLM` tras conversion sin perdidas desde `Speed2CausalLM`) |
| Parametros totales | 746.280.448 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con metodo imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con pesos convertidos a la implementacion estandar de Mixtral en `llama.cpp`. El autor original (sKT-Ai-Labs) lo entrena desde cero para decisiones tipadas: el prompt enumera opciones y el modelo puntua cada una para producir probabilidades normalizadas. La model card de la conversion documenta que la transformacion de `Speed2CausalLM` a `MixtralForCausalLM` es sin perdidas (PCC = 1.000000, KL = 1.91e-08 en FP32), lo que garantiza que las cuantizaciones GGUF representan fielmente el comportamiento del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se ha realizado con metodo imatrix y se acompanan metricas por corpus (KL media, top-1 y acuerdo en 64 prompts de decision) en el archivo BENCHMARKS.md del repositorio, lo que permite evaluar el impacto de cada nivel de cuantizacion.

## Capacidades

- Generacion de texto orientada a decisiones tipadas: dado un estado y un conjunto de opciones, selecciona la optima.
- Salida de probabilidades calibradas por opcion mediante normalizacion softmax de log-probabilidades (la model card incluye una funcion `decide` de referencia).
- Razonamiento de un solo paso orientado a enrutamiento y clasificacion con opciones explicitas.
- Conversacional: la plantilla usa turnos `### User:` / `### Assistant:`.
- Compatible con `llama.cpp` y con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y una lista de equipos como opciones, y devuelve la asignacion con probabilidad. Su tamano reducido permite ejecutarlo en CPU o GPU de gama baja con latencia baja.
- Decisiones de negocio automatizadas: aprobaciones de reembolso, escalado de incidencias o clasificacion de riesgo se modelan como opciones tipadas (`true`/`false` o categorias), aprovechando la salida calibrada para fijar umbrales de confianza.
- Control de flujo en pipelines: elegir la siguiente accion en un workflow (reintentar, escalar, descartar) usando el prompt `Decide the next action.` que aparece en el ejemplo de ejecucion.
- Filtrado y moderacion por categorias: clasificar contenido en un conjunto cerrado de etiquetas con probabilidades que permiten derivar a revision humana cuando la confianza es baja.
- Despliegue en entornos con memoria limitada: las variantes IQ2_XXS a IQ3_S ocupan entre 0,251 GB y 0,371 GB, utiles en dispositivos embebidos o portatiles sin GPU dedicada.
- Evaluacion comparativa de politicas: ejecutar el mismo conjunto de estados contra distintas listas de opciones para medir el acuerdo entre decisiones (la model card reporta un acuerdo de 64 prompts por variante, entre 46/64 y 60/64).
- Integracion en `llama.cpp` via `llama-cli -hf` para prototipado rapido de clasificadores de decision sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente al modelo en FP32:

| Variante | Pesos (GB) | KL media | Top-1 medio | Acuerdo en 64 prompts |
|---|---:|---:|---:|---:|
| IQ2_XXS | 0,251 | 0,251306 | 58,00% | 46/64 (71,9%) |
| IQ2_XS | 0,270 | 0,230826 | 59,03% | 45/64 (70,3%) |
| IQ2_S | 0,289 | 0,221304 | 60,13% | 45/64 (70,3%) |
| IQ2_M | 0,307 | 0,132268 | 67,21% | 46/64 (71,9%) |
| Q2_K | 0,310 | 0,125229 | 67,99% | 52/64 (81,2%) |
| IQ3_XXS | 0,343 | 0,114105 | 69,52% | 50/64 (78,1%) |
| IQ3_S | 0,371 | 0,107446 | 70,55% | 53/64 (82,8%) |
| Q3_K_M | 0,416 | 0,058347 | 78,54% | 57/64 (89,1%) |
| IQ4_XS | 0,451 | 0,051667 | 79,57% | 57/64 (89,1%) |
| Q4_K_M | 0,527 | 0,022396 | 88,02% | 58/64 (90,6%) |
| Q5_K_M | 0,604 | 0,018663 | 89,23% | 60/64 (93,8%) |
| Q6_K | 0,658 | 0,018480 | 89,36% | 58/64 (90,6%) |
| Q8_0 | 0,804 | 0,017804 | 89,61% | 58/64 (90,6%) |

Las variantes por debajo de 4,5 bpw estan marcadas por el autor como destinadas a entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada: entre 0,25 GB (IQ2_XXS) y 0,80 GB (Q8_0) solo para los pesos; anadir el overhead de contexto y del runtime de `llama.cpp`.
- Cabe en practicamente cualquier GPU de consumo, incluidas GTX 1060, RTX 3060 o RTX 4090, y tambien en CPU.
- Para maxima fidelidad se recomienda Q5_K_M o superior (acuerdo de decision del 90,6%-93,8%).
- Despliegue: `llama.cpp` (`llama-cli -hf Xylolabs/Speed-2-Decider-Pro-GGUF:Speed-2-Decider-Pro-Q4_K_M.gguf`), y por tanto compatible con Ollama y otros frontales basados en `llama.cpp`. La model card tambien enlaza variantes MLX (8, 6, 4 y 3 bits) y NVFP4 para otros runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo es un MoE especializado en decisiones tipadas de ~746 millones de parametros, sin alternativas equivalentes documentadas en la ficha. Como referencia de categoria, los modelos MoE tipo Mixtral de mayor tamano (por ejemplo, Mixtral 8x7B) comparten arquitectura pero no la especializacion en decision; no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Modelo especializado en decisiones tipadas con opciones explicitas; no esta pensado como asistente generalista ni para generacion libre extensa.
- Riesgo de alucinacion en tareas fuera de dominio: no se documentan evaluaciones de robustez.
- Idiomas soportados no disponibles; no hay evidencia de cobertura multilingue.
- Longitud de contexto no disponible; no se recomienda para estados o listas de opciones muy extensas sin validacion previa.
- Las cuantizaciones por debajo de 4,5 bpw degradan notablemente la fidelidad (KL media de 0,22-0,25 y acuerdo de decision en torno al 70% en IQ2_XS/IQ2_S); para produccion se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base y de la conversion.
- La model card original usa `trust_remote_code=True` en la carga en Transformers; con GGUF via `llama.cpp` no es necesario, pero conviene auditar el codigo remoto si se usa la version base.
- El ejemplo de la model card aparece truncado en la informacion disponible; la funcion `decide` de referencia puede no estar completa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Repositorio del autor (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas de cuantizacion (BENCHMARKS.md): incluido en el repositorio GGUF enlazado arriba
