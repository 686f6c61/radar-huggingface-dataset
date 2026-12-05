# Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4

## Resumen

Gemma 4 12B para Tenstorrent Tensix es una versión cuantizada del modelo base google/gemma-4-12B, publicada por Xylolabs y optimizada específicamente para su ejecución en NPUs de Tenstorrent mediante el stack tt-metal/ttnn/tt-forge. El modelo conserva los 12.966.363.184 parámetros del original, pero sus capas de atención y MLP se almacenan en formatos de coma flotante por bloques (block floating point) BFP4 (bfloat4_b) o BFP8 (bfloat8_b), mientras el resto de pesos permanece en bf16. Esta cuantización está pensada para explotar el formato de datos nativo de los núcleos Tensix, no para GPUs convencionales.

La relevancia de esta publicación es doble. Por un lado, permite desplegar un modelo de 12B en hardware de inferencia alternativo a NVIDIA, con un tamaño empaquetado de 8,146 GB en BFP4 y 13,596 GB en BFP8, lo que reduce sustancialmente los requisitos de memoria frente a los aproximadamente 24 GB en bf16. Por otro, incluye herramientas de empaquetado (pack_tensix.py, verify_grid.py) y un mapa de cuantización por capa (quant4.json) que documentan exactamente qué matrices usan qué formato, algo poco habitual en repositorios de cuantización.

El repositorio se publicó el 13 de noviembre de 2026 y se actualizó el 5 de diciembre de 2026, fusionando en un único repo las variantes BFP4 y BFP8 que antes estaban separadas. La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es any-to-any, aunque la model card solo documenta generación de texto con AutoModelForCausalLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 12.966.363.184 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP con resto en bf16; BFP8 (bfloat8_b) en atencion y MLP con resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json e index.json) |
| Tamano empaquetado | 8,146 GB (BFP4); 13,596 GB (BFP8) |
| Divergencia KL media vs BF16 | 0,07334 (BFP4); 0,00201 (BFP8) |
| Libreria | transformers |
| Hardware objetivo | NPUs Tenstorrent Tensix (tt-metal, ttnn, tt-forge) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint google/gemma-4-12B, no un modelo entrenado desde cero. La model card no describe la arquitectura interna del base (número de capas, dimensión oculta, mecanismo de atención, uso de MoE o de atención lineal), por lo que esos detalles deben consultarse en el informe técnico Gemma 4 (arXiv:2607.02770) citado por el autor. Lo que sí se documenta es el esquema de cuantización: las matrices de atención y MLP se convierten a block floating point BFP4 o BFP8, un formato en el que un exponente compartido por bloque acompaña a mantisas de 4 u 8 bits, y el resto de tensores (embeddings, normas, cabezas, etc.) permanece en bf16.

El proceso de cuantización se apoya en el proyecto tensix-bfp-gptq v0.1.0, que incluye las herramientas de empaquetado y verificación. La evaluación de la degradación se hace con divergencia KL sobre 8.184 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano), con un límite de KL media de 1,5 veces la referencia Q4_K_M. Los valores reportados son 0,07334 para BFP4 y 0,00201 para BFP8, lo que indica que BFP8 es prácticamente indistinguible del bf16 en esa métrica y BFP4 introduce una degradación modesta pero medible. No se documentan datos de entrenamiento, número de tokens, RLHF/DPO ni innovaciones de decodificación.

## Capacidades

- Generación de texto autoregresiva: la model card muestra un ejemplo de continuación de texto ("The capital of France is") con AutoModelForCausalLM.
- Modelo preentrenado sin plantilla de chat: el autor indica explícitamente que "continúa texto y no tiene chat template", por lo que no está ajustado para diálogo directo.
- Pipeline declarado any-to-any: la etiqueta del repo sugiere capacidades multimodales, pero la model card solo demuestra uso de texto y no detalla vision, audio ni otras modalidades.
- Idiomas: la evaluación KL cubre inglés y coreano; no se declara una lista oficial de idiomas soportados.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución en Tenstorrent Tensix: capacidad diferencial del repo, con empaquetado nativo a ttnn.bfloat4_b y ttnn.bfloat8_b y verificación de round-trip en DRAM del dispositivo.

## Casos de uso

- Inferencia de texto en NPUs Tenstorrent: el caso principal del repo. Se descarga la carpeta bfp4/ o bfp8/, se empaqueta con pack_tensix.py y se ejecuta en un dispositivo Tensix, aprovechando el formato nativo de los núcleos. Es adecuado porque evita la penalización de conversión en tiempo de ejecución.
- Servicio de continuación de texto y generación libre: al ser un modelo preentrenado, encaja en tareas de completado, redacción asistida y generación de borradores donde no se requiere un formato de chat estricto.
- Evaluación comparativa de cuantizaciones: el repo incluye BENCHMARKS.md con KL media frente a bf16 y frente a Q4_K_M, lo que permite usar el modelo como referencia para estudiar el impacto de BFP4 frente a BFP8 en un mismo checkpoint.
- Investigación en formatos block floating point: los scripts pack_tensix.py y verify_grid.py documentan el mapeo por capa y permiten reproducir el empaquetado, útil para estudiar cómo afecta la cuantización selectiva de atención y MLP.
- Despliegue con memoria reducida: con 8,146 GB en BFP4, el modelo cabe en aceleradores con DRAM limitada donde un checkpoint bf16 de ~24 GB no entraría, siempre que el hardware sea Tensix.
- Pipeline de preprocesado de texto en inglés y coreano: la validación KL sobre WikiText-2 y Wikipedia coreana respalda su uso en tareas de modelado de lenguaje en esos dos idiomas, aunque no se garantiza calidad equivalente en otros.

## Benchmarks y rendimiento

La model card solo publica métricas de divergencia KL, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 8,146 | 13,596 |
| KL media vs BF16 | 0,07334 | 0,00201 |
| Posiciones evaluadas | 8.184 | 8.184 |
| Corpus de evaluacion | WikiText-2 test (ingles) + Wikipedia coreana | WikiText-2 test (ingles) + Wikipedia coreana |
| Limite de referencia | 1,5x KL de Q4_K_M | 1,5x KL de Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a BENCHMARKS.md para la comparación completa con rivales, pero ese contenido no está incluido en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix con el stack tt-metal, ttnn y tt-forge. No está pensado para GPUs NVIDIA ni para CPU.
- Memoria: 8,146 GB de pesos empaquetados en BFP4 y 13,596 GB en BFP8, más el resto de tensores en bf16 y las activaciones; el total en DRAM del dispositivo será superior al tamaño del checkpoint.
- GPU consumer: no aplica; el modelo no está diseñado para RTX 4090 ni similares. La model card no menciona despliegue en CUDA.
- Opciones de despliegue: transformers con AutoModelForCausalLM (dtype bfloat16, device_map auto) para uso de referencia, y empaquetado nativo con ttnn.as_tensor a TILE_LAYOUT y DRAM_MEMORY_CONFIG para ejecución en Tensix.
- Herramientas incluidas: pack_tensix.py (con opción --device para round-trip por DRAM) y verify_grid.py.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B Tensix BFP4 | 12,97B | BFP4 + bf16 | 8,146 GB | Apache 2.0 | Tenstorrent Tensix |
| Xylolabs gemma-4-12B Tensix BFP8 | 12,97B | BFP8 + bf16 | 13,596 GB | Apache 2.0 | Tenstorrent Tensix |
| google/gemma-4-12B (base) | 12,97B | bf16 | ~24 GB (estimado) | Apache 2.0 | GPU/TPU/CPU |
| Referencia Q4_K_M citada | 12,97B | Q4_K_M | no disponible | no disponible | GPU/CPU (llama.cpp) |

La comparación con otras cuantizaciones de gemma-4-12B (GPTQ, AWQ, GGUF) no está disponible en la información proporcionada. El único punto de comparación cuantitativo es la referencia Q4_K_M usada como umbral de KL en la model card, sin valores numéricos publicados en el texto disponible.

## Limitaciones y advertencias

- Modelo preentrenado sin plantilla de chat: no está ajustado para diálogo ni instrucciones; usarlo como asistente requiere ajuste fino o prompting específico.
- Degradación por cuantización: BFP4 presenta una KL media de 0,07334 frente a bf16, unas 36 veces superior a la de BFP8 (0,00201); para tareas sensibles conviene BFP8.
- Dependencia de hardware: los pesos están empaquetados para Tensix; ejecutarlos en GPU requiere desempaquetar y reinterpretar los formatos, algo que la model card no documenta.
- Idiomas: la validación se limita a inglés y coreano; no hay garantías para castellano ni para otras lenguas.
- Capacidades multimodales inciertas: el pipeline any-to-any sugiere modalidades adicionales, pero la model card solo demuestra texto y no las detalla.
- Sesgos y alucinación: no se documentan análisis de sesgo ni tasas de alucinación; al heredar el comportamiento del base, arrastra sus sesgos, que no están cuantificados aquí.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base google/gemma-4-12B y conservar el NOTICE con los cambios.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas de contexto largo.
- Madurez: 136 descargas y 0 likes en el momento de la consulta; ecosistema pequeño y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
