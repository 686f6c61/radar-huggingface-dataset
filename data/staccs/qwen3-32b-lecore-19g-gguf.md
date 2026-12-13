# staccs/Qwen3-32B-lecore-19g-GGUF

## Resumen

staccs/Qwen3-32B-lecore-19g-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen3-32B, publicada por el usuario staccs bajo licencia Apache 2.0. El modelo base es un transformer denso de 32.762.123.264 parámetros desarrollado por el equipo Qwen de Alibaba, orientado a generación de texto y razonamiento. Esta variante concreta no modifica los pesos originales: la model card indica explícitamente que el modelo no está abliterado y que se trata de un "open bake" sobre el checkpoint original, con dos ficheros de cuantización disponibles.

El interés de esta publicación es fundamentalmente práctico: ofrece el Qwen3-32B en cuantizaciones que caben en GPUs de consumo de 24 GB y en equipos con memoria unificada de 36 GB, mediante llama.cpp, Ollama, LM Studio, HIP, Vulkan y Metal. Los ficheros publicados son `lecore-mix` (17,36 GiB de pesos, 19,36 GiB totales) y `Q4_K_M` (18,40 GiB de pesos, 20,40 GiB totales).

Conviene señalar que la model card incluye una sección de estado ("gate") en la que el propio autor reconoce que varias comprobaciones de integridad y de un supuesto "circuito" embebido están pendientes o han fallado, y que los benchmarks reportados se midieron sobre pesos MLX distintos de los ficheros GGUF publicados. El repositorio incluye además un fichero `model-qwencoin-circuits.safetensors` sin manifiesto asociado, cuya función no está verificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia `Qwen3ForCausalLM` (`model_type: qwen3`) |
| Parámetros totales | 32.762.123.264 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | `lecore-mix` (17,36 GiB de pesos), `Q4_K_M` (18,40 GiB de pesos) |
| Idiomas soportados | inglés (según metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 41,4 GB); el modelo base upstream está en safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3-32B, un transformer decoder-only denso de 32.700 millones de parámetros perteneciente a la familia Qwen3. La model card de esta cuantización no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo original; esa información correspondería a la model card de Qwen/Qwen3-32B, no incluida en la información disponible. El commit upstream referenciado es `9216db5781bf21249d130ec9da846c4624c16137`.

La aportación de esta publicación es la cuantización, no el entrenamiento. El autor describe un esquema propietario denominado `lecore-mix` junto con una cuantización estándar `Q4_K_M`. La model card menciona además un "circuito" que supuestamente se incorporaría a los pesos (con componentes SHA-256, QWork/1 y Leanify/1), pero el propio autor reconoce en la tabla de estado que la comprobación `forward-reads-circuit` falla y que el checkpoint no contiene un mapa de pesos que lo respalde. En la práctica, debe tratarse esta publicación como una cuantización del Qwen3-32B estándar, sin asumir capacidades adicionales derivadas de ese circuito.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3-32B.
- Razonamiento y matemáticas, con el modo de pensamiento (etiquetas think) propio de la familia Qwen3.
- Generación de código y soporte de tool calling, según la sintaxis nativa de la familia (`qwen_hermes` / `qwen_hermes_json`), mencionada en la model card.
- Capacidades multilingües del modelo base: no documentadas en esta ficha; los metadatos del repo solo declaran inglés.
- Ejecución local en llama.cpp, Ollama y LM Studio, con backends HIP, Vulkan y Metal.
- No se documenta soporte de visión ni de audio en esta publicación.

## Casos de uso

- Asistente de código en local: con 19-20 GiB totales, el modelo cabe en una RTX 4090 (24 GB) o en un Mac de 36 GB, lo que permite autocompletado y generación de código sin enviar datos a la nube.
- Atención al cliente autoalojada: el modelo puede gestionar conversaciones multi-turno en infraestructura propia, con la ventaja de que la licencia Apache 2.0 permite uso comercial sin restricciones de facturación por token.
- Procesamiento por lotes de textos en estaciones de trabajo: la cuantización Q4_K_M permite ejecutar tareas de resumen y clasificación en GPUs de consumo mediante llama.cpp, con throughput razonable para volúmenes moderados.
- Prototipado de agentes con tool calling: la sintaxis de herramientas de la familia Qwen3 permite integrar el modelo en pipelines de agentes que invocan funciones externas, ejecutándolo en local con Ollama.
- Despliegue en hardware AMD o Apple Silicon: los builds HIP, Vulkan y Metal permiten usar el modelo en GPUs Radeon y en chips M-series, ampliando el parque de hardware compatible más allá de CUDA.
- Evaluación e investigación de cuantizaciones: el repositorio publica dos variantes (`lecore-mix` y `Q4_K_M`) con tamaños distintos, lo que permite comparar calidad y consumo de memoria en un mismo hardware.
- Entornos con requisitos de soberanía del dato: al ejecutarse íntegramente en local, es adecuado para sectores regulados que no pueden delegar inferencia a APIs externas.

## Benchmarks y rendimiento

La model card reporta resultados medidos con lm-eval-harness 0.4.9 sobre los pesos MLX dequantizados a bf16 en GPU, no sobre los ficheros GGUF publicados. MMLU se evalúa en 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias, y GSM8K en 5-shot sobre los primeros 100 problemas de test; son subconjuntos, con un ruido de muestreo estimado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore MLX export (no son los GGUF publicados) | 85,3 % | 27,0 % | 34,0 % |
| stock 3-bit affine, group 64 (simulado) | 80,9 % | 83,0 % | 78,0 % |

El propio autor advierte que los ficheros GGUF de este repositorio no fueron evaluados con benchmarks. No se han publicado resultados de benchmarks de los ficheros GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 19,4 GiB totales para `lecore-mix` y 20,4 GiB para `Q4_K_M`, según la tabla del autor.
- Compatibilidad declarada: cabe en GPU de 24 GB, en equipos de 36 GB de memoria unificada y en un Strix Halo de 128 GB.
- GPU de consumo: sí, en RTX 4090 (24 GB) y en Mac con 36 GB de memoria unificada; el autor recomienda el fichero `lecore-mix` para el Mac de 36 GB.
- Backends: llama.cpp con builds HIP, Vulkan y Metal; Ollama; LM Studio. El soporte de TensorFold (ROCm, MLX, MPS) está en PRs abiertos y, según el autor, todavía no ha generado tokens desde ningún checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3-32B-lecore-19g-GGUF | 32,7 B | no disponible | Apache 2.0 | GGUF en HF, Ollama, LM Studio | Cuantización de Qwen3-32B; benchmarks GGUF no publicados |
| Qwen/Qwen3-32B (base) | 32,7 B | no disponible | Apache 2.0 | Safetensors en HF | Modelo original; referencia de calidad |
| Otras cuantizaciones GGUF de Qwen3-32B (Q4_K_M estándar) | 32,7 B | no disponible | Apache 2.0 | GGUF en HF | Alternativa convencional; el autor incluye una Q4_K_M en este mismo repo |

No se dispone de datos de benchmarks comparables de los ficheros GGUF de este repositorio frente a otras cuantizaciones, por lo que la comparación de rendimiento queda como no disponible.

## Limitaciones y advertencias

- La model card reconoce que la comprobación de integridad del circuito embebido falla (`forward-reads-circuit: fail`) y que varias verificaciones están pendientes; no debe asumirse ninguna capacidad adicional más allá del Qwen3-32B estándar.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, de función no verificada.
- Los benchmarks publicados se midieron sobre pesos MLX distintos de los GGUF distribuidos; no son representativos de estos ficheros.
- Los resultados de GSM8K del export MLX (27,0 % strict) son muy inferiores a los del modelo simulado de referencia (83,0 %), lo que sugiere posibles problemas de calidad en esa exportación; conviene validar el modelo en la tarea concreta antes de usarlo en producción.
- Los metadatos solo declaran inglés; el soporte multilingüe del modelo base no está documentado en esta ficha.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación específica publicada para esta cuantización.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- El soporte de TensorFold para ROCm, MLX y MPS está en PRs abiertos y no verificado con generación real de tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- PR de TensorFold n.º 4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold n.º 5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold n.º 6: https://github.com/staccDOTsol/TensorFold/pull/6
