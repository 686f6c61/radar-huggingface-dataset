# staccs/Qwen3.8-27B-lecore-GGUF

## Resumen

`staccs/Qwen3.8-27B-lecore-GGUF` es una cuantización en formato GGUF del modelo base `Qwen/Qwen3.8-27B`, publicada por el usuario staccs bajo licencia Apache 2.0. El repositorio se presenta explícitamente como un "open bake": un artefacto de trabajo abierto, no una release validada. La model card es inusualmente transparente sobre su propio estado: declara que el "circuito" que supuestamente incorporaría el modelo no está probado en los pesos que se distribuyen, y que por ello el repositorio no lleva ni el nombre "Qwencoin" ni "Leanify".

El modelo base pertenece a la familia `Qwen3_5ForConditionalGeneration` (tipo `qwen3_5`), con 26.895.998.464 parámetros reales según los safetensors del checkpoint original. La arquitectura combina capas de atención lineal (Gated DeltaNet) con SwiGLU, según se desprende de la lista de trabajo del autor. El repositorio GGUF ocupa 35,1 GB e incluye dos archivos de cuantización: `lecore-mix` (14,41 GiB de pesos, 14,91 GiB totales) y `Q4_K_M` (15,41 GiB de pesos, 15,91 GiB totales).

La relevancia de esta ficha es doble: por un lado, documenta un modelo de 27B cuantizado que cabe en GPUs de consumo de 24 GB; por otro, sirve como caso de estudio de buenas prácticas de transparencia (y de sus límites), ya que la propia model card enumera los criterios de validación que no se cumplen. Cualquier uso en producción debería tratar este repositorio con cautela hasta que el estado del "gate" cambie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (Gated DeltaNet) + SwiGLU; familia `Qwen3_5ForConditionalGeneration`, `model_type: qwen3_5` |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | `lecore-mix` (14,41 GiB pesos / 14,91 GiB total) y `Q4_K_M` (15,41 GiB pesos / 15,91 GiB total) |
| Idiomas soportados | inglés (`en`) según los tags del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 35,1 GB); el checkpoint base está en safetensors |
| Modelo base | `Qwen/Qwen3.8-27B` |
| Commit upstream | `37561816e66b5b9153b1b64c10968c18c1e6f4a0` |
| Commit del bake | `1c4279c9d8ef929ecbbd9ad8a85200394c9b4825d8dbbe28e76ea1688d3cb55a` |
| Plantilla de chat | ninguna en el upstream |
| Descargas / likes | 1972 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con 26,9B parámetros. La model card menciona explícitamente capas de atención lineal del tipo Gated DeltaNet combinadas con SwiGLU como "host" donde debería residir el circuito; esto sugiere una arquitectura híbrida que alterna atención lineal y atención estándar, aunque no se detalla la proporción ni la disposición por capas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El repositorio en sí no entrena nada: es una cuantización del checkpoint base. El autor declara que los pesos no han sido modificados ("card revision (no weights changed)") y que la construcción del circuito no ha pasado el gate de validación. Se incluye un archivo separado `model-qwencoin-circuits.safetensors` que, según la propia card, ningún manifiesto cubre. La fila `forward-reads-circuit` del gate figura como "fail" con la justificación de que el checkpoint preparado no tiene mapa de pesos.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling previsto en la sintaxis nativa `qwen_hermes`/`qwen35_xml` (`<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`), aunque el "tool-slot" figura como trabajo abierto y no validado.
- Capacidad de razonamiento multi-paso y uso de agentes: mencionada de forma indirecta en la lista de trabajo (`multi-step reasoning`), no verificada.
- Capacidades multilingües: limitadas al inglés según los metadatos; no se declaran otros idiomas.
- Modo "thinking": no confirmado en la información disponible; la card no menciona etiquetas think para este commit.
- Visión y audio: no disponibles.

## Casos de uso

- **Despliegue local en GPU de consumo**: con 14,91 GiB totales para `lecore-mix`, el modelo cabe en una RTX 4090 (24 GB) y en un Mac de 36 GB. Adecuado para prototipado e investigación en máquina única sin depender de la nube.
- **Evaluación de cuantizaciones**: el repositorio publica métricas comparativas entre su export MLX y una cuantización afín de 3 bits simulada, lo que lo convierte en un banco de pruebas útil para estudiar la degradación por cuantización en modelos de ~27B.
- **Generación de texto en inglés con contexto conversacional**: para asistentes de chat de un solo idioma, siempre que se acepte el estado "open bake" y se validen las salidas.
- **Investigación sobre arquitecturas híbridas de atención lineal**: la familia `qwen3_5` con Gated DeltaNet es un objeto de estudio interesante para quienes trabajan en eficiencia de atención; el repo permite cargar los pesos en llama.cpp con el arco `qwen35`.
- **Integración en pipelines con llama.cpp/Ollama**: la card documenta comandos concretos para Ollama, LM Studio y `llama-cli -hf`, lo que facilita la incorporación a flujos de CI o scripts de evaluación.
- **Pruebas de tool calling experimentales**: la sintaxis `qwen_hermes`/`qwen35_xml` está descrita, pero el slot de herramienta figura como pendiente; sirve para experimentar, no para producción.
- **Reproducibilidad de artefactos**: los commits upstream y de bake están fijados, lo que permite auditar exactamente qué bytes se distribuyen.

## Benchmarks y rendimiento

Los datos publicados corresponden al export MLX del autor, no a los archivos GGUF de este repositorio (la propia card lo advierte). Se ejecutaron con lm-eval-harness 0.4.9 sobre los pesos desquantizados a bf16 en GPU, con subconjuntos reducidos (MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas, greedy, 320 tokens nuevos, sin plantilla de chat). El autor estima un ruido de muestreo de ±2–4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore MLX export (no son estos GGUF) | 84,9% | 91,0% | 89,0% |
| stock 3-bit affine, group 64 (simulado) | 81,4% | 60,0% | 62,0% |

No se han publicado resultados de benchmarks de los archivos GGUF de este repositorio en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: `lecore-mix` 14,91 GiB totales; `Q4_K_M` 15,91 GiB totales. Añadir margen para el contexto KV según la longitud de secuencia.
- **GPU compatibles**: 24 GB (RTX 4090, A10G 24 GB, L4 24 GB), 36 GB (Mac con memoria unificada), 128 GB Strix Halo. La card confirma "yes" para 24 GB, 36 GB y 128 GB en ambas cuantizaciones.
- **Consumer GPU**: sí, en RTX 4090 y en Mac de 36 GB (el archivo `lecore-mix` es el recomendado para 36 GB según el autor).
- **Backends**: llama.cpp (arco `qwen35`), HIP, Vulkan y Metal. Ollama (`ollama run hf.co/staccs/Qwen3.8-27B-lecore-GGUF:Q4_K_M`), LM Studio. TensorFold (ROCm, MLX, MPS) está en PRs abiertos y, según la card, aún no ha generado tokens desde ningún checkpoint.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| staccs/Qwen3.8-27B-lecore-GGUF | 26,9B | no disponible | Apache 2.0 | GGUF | open bake, gate incompleto |
| Qwen/Qwen3.8-27B (base) | 26,9B | no disponible | Apache 2.0 | safetensors | checkpoint upstream |
| stock 3-bit affine group 64 (simulado) | 26,9B | no disponible | Apache 2.0 | cuantización simulada | referencia de la card |

No se dispone de datos de benchmarks de los GGUF de este repositorio para comparar rendimiento real frente a alternativas; la única comparación publicada es la del export MLX frente a una cuantización de 3 bits simulada.

## Limitaciones y advertencias

- **Estado "open bake" no validado**: el gate de validación tiene filas en `fail` (`stock-loader`, `forward-reads-circuit`) y en `pending` (`base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`). El autor retira explícitamente las afirmaciones de versiones anteriores sobre circuitos en los pesos.
- **Incompatibilidad de cargador**: la config declara `Qwen3_5ForConditionalGeneration` mientras la receta nombra `Qwen3_5ForCausalLM`; el cargador estándar falla según la propia card.
- **Sin plantilla de chat upstream**: puede afectar la calidad conversacional y la reproducibilidad de evaluaciones.
- **Idioma**: solo inglés declarado; no se garantiza rendimiento en castellano ni en otros idiomas.
- **Riesgo de alucinación**: no cuantificado; al ser un modelo base sin RLHF documentado, el riesgo es el habitual en modelos de su clase.
- **Sesgos**: no documentados en la información disponible.
- **Uso comercial**: la licencia Apache 2.0 lo permite, pero el estado de validación del artefacto hace desaconsejable su uso en producción sin una evaluación propia.
- **Archivo huérfano**: `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto, lo que complica la auditoría.
- **Benchmarks no representativos de los GGUF**: las cifras publicadas son del export MLX, no de estos archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
