# samsau3b/Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled-ST

## Resumen

Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled-ST es un ajuste fino (fine-tuning) del modelo base ukisai/Swift-Qwen4-35B-A3B, publicado por el usuario samsau3b en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen4, orientado a tareas de generación de texto e imagen-texto, con especial enfasis —segun su nombre— en destilacion para codigo (Coding-Distilled) y un supuesto modo de razonamiento ("ST", probablemente "thinking" o "step-by-step").

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con transformers y text-generation-inference. El repositorio ocupa 113,7 GB, lo que sugiere pesos en precision alta (posiblemente bf16/fp16) para un modelo MoE de gran tamano. La model card es minima: no incluye detalles sobre datos de entrenamiento, hiperparametros, benchmarks ni capacidades especificas, por lo que gran parte de la informacion tecnica debe marcarse como no disponible.

Su relevancia actual es limitada pero informativa: sirve como ejemplo de un fine-tuning comunitario realizado con Unsloth y TRL sobre un modelo MoE de Qwen4, y puede interesar a desarrolladores que quieran evaluar variantes destiladas para codigo o experimentar con la familia Qwen4 MoE en entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer decoder-only (inferido de la etiqueta qwen4_moe) |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se especifican cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ukisai/Swift-Qwen4-35B-A3B, etiquetada como qwen4_moe. Esto implica un transformer decoder-only con capas de mezcla de expertos (MoE), con aproximadamente 35B parametros totales y 3B activos por token (según el nombre, no verificado). La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la longitud de contexto nativa.

El entrenamiento consistio en un fine-tuning realizado con Unsloth y la libreria TRL de Hugging Face, que el autor declara como "2x faster". No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o destilacion supervisada. El sufijo "Fable-5-Coding-Distilled-ST" sugiere un proceso de destilacion orientado a codigo y un posible modo de razonamiento paso a paso, pero no hay evidencia tecnica en la informacion proporcionada que lo confirme. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Procesamiento de imagen-texto (pipeline image-text-to-text), lo que implica capacidades multimodales de entrada visual, aunque no se detallan.
- Generacion de codigo (inferido del nombre "Coding-Distilled", no verificado con benchmarks).
- Razonamiento paso a paso o modo "thinking" (inferido del sufijo "ST", no confirmado; la model card no menciona etiquetas think).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: limitadas a ingles segun la etiqueta language.
- Capacidades especiales (vision, audio, thinking mode): vision probable por el pipeline image-text-to-text; audio no disponible.

## Casos de uso

- Generacion de codigo asistida en entornos de investigacion: el modelo puede emplearse para completar funciones o generar snippets en ingles, aprovechando su supuesta destilacion en codigo, aunque sin benchmarks publicados conviene validar su calidad antes de usarlo en produccion.
- Experimentacion con arquitecturas MoE: al ser un fine-tuning de un MoE de 35B con 3B activos, es adecuado para estudiar el comportamiento de modelos MoE destilados y comparar con el base ukisai/Swift-Qwen4-35B-A3B.
- Evaluacion de tecnicas de fine-tuning con Unsloth: sirve como referencia practica para replicar pipelines de entrenamiento rapido con TRL y Unsloth sobre modelos Qwen4 MoE.
- Prototipado de asistentes conversacionales en ingles: el tag "conversational" indica que el modelo esta ajustado para dialogos, por lo que puede usarse en demos de chatbot de un solo idioma.
- Tareas image-text-to-text exploratorias: el pipeline declarado permite alimentar imagenes junto con texto para generar descripciones o respuestas, aunque la falta de documentacion exige validacion previa.
- Investigacion academica sobre destilacion de modelos de codigo: el modelo puede actuar como caso de estudio de destilacion comunitaria y sus limitaciones frente a modelos oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa (no confirmada por el autor), un MoE de 35B en bf16 requeriria del orden de 70 GB de VRAM para pesos, mas overhead de activaciones y KV cache; en cuantizacion 4-bit podria reducirse a ~20-25 GB, pero no se ofrecen cuantizaciones en el repo.
- GPU recomendadas: no disponible. Por tamano, encajaria en A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU solo con cuantizacion agresiva (no disponible en el repo).
- Cabe en consumer GPU: no de forma directa con los pesos safetensors actuales (113,7 GB de repo); requeriria cuantizacion externa no documentada.
- Opciones de despliegue: transformers y text-generation-inference (tags oficiales); Unsloth para fine-tuning. No se mencionan vLLM, llama.cpp, Ollama ni TGI con cuantizaciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled-ST | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Fine-tuning comunitario con Unsloth |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B / 3B (no verificado) | no disponible | no disponible | Hugging Face | Modelo base del que deriva |
| Qwen4 MoE oficial (si existe) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada no incluye benchmarks ni especificaciones detalladas de modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado solo en ingles, puede presentar sesgos linguisticos y culturales propios de ese idioma.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones de fidelidad, el riesgo es desconocido y potencialmente alto en tareas de codigo o razonamiento.
- Limitaciones de contexto o idioma: solo ingles declarado; longitud de contexto no disponible, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base ukisai/Swift-Qwen4-35B-A3B no tiene licencia explicitada en la informacion disponible, lo que introduce incertidumbre sobre la cadena de licencias.
- Caveats para produccion: la model card es minima (sin datos de entrenamiento, benchmarks ni evaluaciones); el repo tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion comunitaria; el tamano del repo (113,7 GB) implica requisitos de hardware elevados; no se ofrecen cuantizaciones para despliegue en consumer GPU; el pipeline image-text-to-text no esta documentado en cuanto a capacidades visuales reales.

## Enlaces

- Hugging Face: https://huggingface.co/samsau3b/Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled-ST
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
