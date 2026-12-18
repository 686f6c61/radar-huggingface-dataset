# staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF

## Resumen

`staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF` es una cuantización en formato GGUF del modelo base `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5`, un transformer de 49.867.145.280 parámetros (aproximadamente 49,9 B) de la familia `DeciLMForCausalLM` (`model_type: nemotron-nas`). El repositorio, publicado por el usuario `staccs`, incluye dos artefactos de pesos: una mezcla propietaria denominada `lecore-mix` (18,37 GiB) y una cuantización estándar `Q4_K_M` (28,14 GiB), con un tamaño total de repositorio de 53,0 GB.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el propio autor declara en la model card que el repositorio se encuentra en estado "open bake" y que varias verificaciones de integridad (`stock-loader`, `forward-reads-circuit`) han fallado, mientras que otras están pendientes. La model card retira explícitamente afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos. El único dato de rendimiento publicado es un MMLU 5-shot del 72,1 % medido sobre subconjuntos reducidos (10 preguntas por asignatura de las 57), con un ruido de muestreo estimado de ±2 a ±4 puntos.

El modelo está orientado a generación de texto en inglés (`language: en`), con licencia `other` heredada del modelo base de NVIDIA, y se distribuye únicamente como GGUF para su uso con llama.cpp, Ollama, LM Studio y runtimes compatibles con HIP, Vulkan y Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia `DeciLMForCausalLM` (`model_type: nemotron-nas`); detalles internos de capas no disponibles |
| Parametros totales | 49.867.145.280 (aproximadamente 49,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `lecore-mix` (18,37 GiB), `Q4_K_M` (28,14 GiB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `other` (heredada de `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5`) |
| Formato de pesos | GGUF (repositorio de 53,0 GB); el modelo base upstream se distribuye en `safetensors` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `DeciLMForCausalLM` con `model_type: nemotron-nas`, lo que indica una arquitectura de búsqueda de arquitectura neuronal (NAS) desarrollada por NVIDIA dentro de la línea Nemotron. La model card de esta cuantización no documenta el número de capas, la dimensión de atención, el tipo de atención (MHA/GQA/MQA), ni si emplea mezcla de expertos; todos esos datos figuran como no disponibles en la información proporcionada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. La model card indica que no existe plantilla de chat (`Chat template: none upstream`) y que la construcción de esta cuantización es "none: no conversion of this family has passed the gate", es decir, que ningún proceso de conversión de esta familia ha superado las verificaciones del autor. La versión de commit upstream referenciada es `420ba7d28211abf116b8b103ab700d92619daf98` y la del bake es `87108f6ddbb7004e3f5a16f8e111d7fc511661ba0a04870f8111435bdbdde5d6`.

## Capacidades

- Generación de texto en inglés, etiquetada como `text-generation` y `conversational` en los metadatos del Hub.
- Razonamiento y matemáticas: el único benchmark publicado es MMLU 5-shot (72,1 %) y GSM8K, aunque este último aparece sin valores en la tabla de resultados.
- Código: no hay evidencia publicada de rendimiento en tareas de programación en la información disponible.
- Soporte de tool calling / function calling: la model card menciona la sintaxis nativa `llama_mistral/llama3_tool_calls` con el formato `<|python_tag|>{"name":...,"parameters":...}`, pero el ítem `tool-slot` de la lista de trabajo está abierto, por lo que no se confirma que el modelo emita llamadas a herramientas de forma fiable.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama y LM Studio; TensorFold (ROCm, MLX, MPS) está anunciado como "coming" con PR abiertos y sin tokens generados todavía desde ningún checkpoint.

## Casos de uso

- Evaluación de cuantizaciones GGUF de modelos Nemotron: el repositorio permite probar el modelo base de 49,9 B en hardware de 24 GB con `lecore-mix` o de 36 GB con `Q4_K_M`, útil para comparar calidad frente a bf16 en tareas de MMLU.
- Despliegue local en estaciones de trabajo con llama.cpp: mediante `llama-cli -hf staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF -p "Hello" -n 256` se puede ejecutar inferencia en GPU con builds HIP, Vulkan o Metal sin infraestructura de servidor.
- Prototipado con Ollama: la model card documenta `ollama run hf.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF:Q4_K_M`, lo que facilita pruebas rápidas de generación conversacional en inglés.
- Uso en Mac de 36 GB de memoria unificada: el archivo `lecore-mix` (18,37 GiB) es el que cabe según la tabla de la model card, adecuado para experimentación local con LM Studio.
- Investigación sobre cuantización mixta: el formato `lecore-mix` es una propuesta del autor que puede servir como objeto de estudio para medir el impacto de esquemas de cuantización no estándar frente a `Q4_K_M`.
- Generación de texto en inglés para tareas generales de chat: el pipeline `conversational` y el tag `text-generation` indican uso conversacional, aunque sin plantilla de chat upstream documentada.
- Evaluación de integridad de artefactos: los gates fallidos (`stock-loader`, `forward-reads-circuit`) y los pendientes (`base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`) convierten el repositorio en un caso práctico para auditar la trazabilidad de cuantizaciones publicadas.

## Benchmarks y rendimiento

La model card publica una única medición con `lm-eval-harness 0.4.9`, ejecutada sobre los pesos enviados dequantizados a bf16 en GPU. MMLU se evalúa en modo 5-shot sobre las primeras 10 preguntas de cada una de las 57 asignaturas; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). El autor advierte que son subconjuntos y que cabe esperar ±2–4 puntos de ruido de muestreo.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,1 % | – | – |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,37 GiB para `lecore-mix` y 28,14 GiB para `Q4_K_M`, según la tabla de la model card.
- Compatibilidad por memoria: `lecore-mix` cabe en GPU de 24 GB, 36 GB y 128 GB (Strix Halo); `Q4_K_M` no cabe en 24 GB, sí en 36 GB y en 128 GB.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la información proporcionada; la model card solo indica builds de llama.cpp para HIP, Vulkan y Metal.
- Cabe en consumer GPU: sí, con `lecore-mix` en tarjetas de 24 GB; `Q4_K_M` requiere al menos 36 GB.
- Opciones de despliegue: llama.cpp (HIP, Vulkan, Metal), Ollama y LM Studio. TensorFold (ROCm, MLX, MPS) está en desarrollo con PR abiertos y sin verificación de generación de tokens.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la información disponible. La única referencia interna es el propio modelo base `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5`, del que esta cuantización deriva y del que no se ofrecen métricas en la model card.

| Modelo | Parametros | Contexto | MMLU 5-shot | Licencia | Formato |
|---|---|---|---|---|---|
| staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF | 49,9 B | no disponible | 72,1 % (subconjunto) | other | GGUF |
| nvidia/Llama-3_3-Nemotron-Super-49B-v1_5 | 49,9 B | no disponible | no disponible | other | safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado de integridad dudoso: el autor declara el bake como "OPEN" y los gates `stock-loader` y `forward-reads-circuit` como fallidos; `DeciLMForCausalLM` no existe en transformers según la propia model card.
- Afirmaciones retiradas: la model card retira explícitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos; no debe asumirse su presencia.
- Fichero huérfano: el repositorio incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra (`qwencoin-circuits.json` ausente).
- Sin plantilla de chat upstream: la model card indica `Chat template: none upstream`, lo que afecta al formato de conversaciones multi-turno.
- Idiomas: solo inglés según los metadatos; no hay evidencia de soporte multilingüe.
- Licencia `other`: las condiciones concretas de uso comercial dependen de la licencia del modelo base de NVIDIA y no se detallan en la información proporcionada.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Benchmarks sobre subconjuntos: el 72,1 % de MMLU se midió sobre 10 preguntas por asignatura, con ruido estimado de ±2–4 puntos, por lo que no es directamente comparable con resultados MMLU completos.
- Tool calling no verificado: el ítem `tool-slot` está abierto y no se confirma que el modelo emita llamadas a herramientas en producción.
- Loader no verificado para `lecore-mix`: la model card indica "lecore loader unverified" para el archivo `lecore-mix`.
- Fecha de creación futura: el repositorio figura creado el 2026-10-15 y actualizado el 2026-12-17, lo que conviene tener en cuenta al citar la ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF
- Modelo base: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional de la model card): https://fullstacc.fun
- Resultados de búsqueda web no relacionados con el modelo: el resto de resultados encontrados corresponden al juego de cartas STACCS (boardgamegeek.com, sticcy.cc, amazon.fr, amazon.com) y no guardan relación con este modelo de lenguaje.
