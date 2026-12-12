# SC117/Inkling-2-Mini-abliterated-Strata

## Resumen

Inkling-2-Mini-abliterated-Strata es una redistribución cuantizada y "abliterated" del modelo Inkling-2-Mini de Thinking Machines, publicada por el usuario SC117 bajo el formato propietario `.strata v1.1`. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Mixture-of-Experts (MoE) de 128 expertos y transformer con bucles (looped transformer), con 26.400 millones de parámetros totales y 5.400 millones de parámetros efectivos activos repartidos en tres pasadas de bucle. El modelo base conserva su licencia Apache 2.0.

La particularidad de esta ficha es que el autor aplica una ablación de atención ("abliterated", en modo attention-only) sobre los checkpoints oficiales de strata-engine/Inkling-2-Mini-Strata, sustituyendo únicamente 20 tensores de salida de atención. El resultado se empaqueta en tres cuantizaciones propietarias (SQ-10, SQ-15 y SQ-20) más un shard de visión en BF16 sin pérdida y un borrador especulativo DSpark embebido.

Es relevante porque combina tres tendencias del ecosistema open source: modelos MoE con bucles para reducir parámetros activos, cuantizaciones agresivas que caben en GPU de consumo (9,75 GiB en SQ-10) y variantes "uncensored" que eliminan los mecanismos de rechazo del modelo original. El repositorio ocupa 44,8 GB y acumula 3.231 descargas y 78 likes desde su creación en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 128 expertos y looped transformer (3 pasadas de bucle) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3,4B base / 5,4B efectivos en 3 pasadas de bucle |
| Longitud de contexto | no disponible (etiqueta long-context sin cifra concreta) |
| Tipos de cuantizacion | SQ-10 (9,75 GiB), SQ-15 (13,36 GiB), SQ-20 (18,02 GiB, lossless); shard de visión BF16; variante FIT-GGUF separada para llama.cpp |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata v1.1` nativo; GGUF disponible en repo separado (Inkling-2-Mini-abliterated-FIT-GGUF) |
| Modelo base | thinkingmachines/Inkling-2-Mini (relación: quantized) |
| Pipeline | image-text-to-text |
| Tamaño del repo | 44,8 GB |
| Drafting especulativo | DSpark embebido |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos de 128 expertos y mecanismo de bucle: el modelo aplica tres pasadas sobre el mismo bloque, de modo que los 3,4B de parámetros base se convierten en 5,4B efectivos por inferencia. Esta técnica reduce el coste de memoria frente a un modelo denso de tamaño equivalente, manteniendo capacidad de cómputo. El modelo base es multimodal (procesa imagen y texto) y está orientado a razonamiento, contexto largo y uso como agente.

Sobre el entrenamiento original (número de tokens, composición del dataset, si hubo RLHF o DPO) no hay información en la model card proporcionada. La modificación de esta versión consiste en una ablación de atención ("abliterated", attention-only): se trasplantan byte a byte 20 tensores de salida de atención desde un checkpoint abliterated sobre los checkpoints oficiales de strata-engine/Inkling-2-Mini-Strata. No se reentrena el modelo; se sustituyen pesos concretos. Adicionalmente, el paquete incluye un borrador especulativo DSpark que permite decodificación especulativa para acelerar la generación, y un shard de visión en BF16 sin pérdida que preserva la torre visual intacta.

## Capacidades

- Generación de texto y razonamiento multi-paso, con etiquetas think para modos de razonamiento explícito.
- Comprensión de imagen y texto (image-text-to-text): descripción, VQA y tareas que combinan entrada visual y textual.
- Generación de código y matemáticas (capacidad inferida del modelo base y de las etiquetas reasoning, aunque sin benchmarks publicados).
- Soporte de tool calling y function calling, orientado a flujos de agente.
- Contexto largo (etiqueta long-context, sin cifra concreta de tokens).
- Multilingüe: inglés, chino y cobertura multilingüe adicional.
- Modo "uncensored": la ablación de atención reduce los rechazos, lo que permite respuestas sobre temas que el modelo base declinaría.
- Decodificación especulativa mediante el borrador DSpark embebido.

## Casos de uso

- Agentes autónomos con tool calling: el modelo puede planificar varios pasos y llamar a funciones externas; su naturaleza MoE mantiene bajo el coste de cómputo por token pese al tamaño total.
- Asistente multimodal de documentación: procesa capturas, diagramas o imágenes junto a texto para responder preguntas sobre manuales técnicos, aprovechando el shard de visión BF16 sin pérdida.
- Generación de código en pipelines de CI/CD: integrado vía tool calling para revisar diffs, proponer parches y ejecutar tests en un bucle de agente.
- Atención al cliente multi-turno: el contexto largo y el soporte multilingüe permiten conversaciones extensas en inglés y chino sin perder el hilo.
- Investigación sobre alineación y seguridad: la variante abliterated sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando con el modelo base.
- Despliegue en GPU de consumo: la cuantización SQ-10 (9,75 GiB) permite ejecutar un MoE de 26,4B en tarjetas de 12-16 GB de VRAM mediante el runtime Strata o la variante GGUF con llama.cpp.
- Razonamiento sobre imágenes en entornos con recursos limitados: el borrador DSpark acelera la decodificación especulativa en despliegues de un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: SQ-10 requiere al menos 9,75 GiB de pesos; SQ-15, 13,36 GiB; SQ-20, 18,02 GiB. Añadir overhead de KV cache y del shard de visión BF16.
- GPU recomendadas: para SQ-20, tarjetas de 24 GB o más (RTX 3090/4090, A10G, L4 con margen). Para SQ-15, GPU de 16-24 GB. Para SQ-10, GPU de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4060 Ti 16 GB).
- Cabe en GPU de consumo: sí, en SQ-10 y SQ-15 en tarjetas de 12-16 GB; SQ-20 en 24 GB.
- Opciones de despliegue: runtime Strata nativo (`.strata v1.1`), llama.cpp mediante la variante FIT-GGUF del mismo autor. No hay confirmación de soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El borrador DSpark está pensado para reducir la latencia mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-Strata (este) | 26,4B | 3,4B base / 5,4B efectivos | no disponible | Apache 2.0 | Strata, GGUF |
| Inkling-2-Mini (base) | 26,4B | 3,4B base / 5,4B efectivos | no disponible | Apache 2.0 | safetensors |
| strata-engine/Inkling-2-Mini-Strata | 26,4B | 3,4B base / 5,4B efectivos | no disponible | Apache 2.0 | Strata |
| Inkling-2-Mini-abliterated-FIT-GGUF | 26,4B | 3,4B base / 5,4B efectivos | no disponible | Apache 2.0 | GGUF |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no incluye modelos de categoría equivalente de otros desarrolladores con datos verificables.

## Limitaciones y advertencias

- La ablación de atención elimina mecanismos de rechazo: el modelo puede generar contenido dañino, sesgado o inapropiado sin las salvaguardas del original. No recomendado para producción orientada al público sin filtros externos.
- Riesgo de alucinación inherente al modelo base; sin benchmarks publicados no hay medida de su fiabilidad en tareas factuales.
- La cuantización SQ-10 y SQ-15 introduce pérdida de precisión respecto a SQ-20 (lossless); el impacto en calidad no está documentado.
- El formato `.strata v1.1` es propietario y requiere el runtime Strata; la portabilidad a otros motores depende de la variante GGUF.
- Cobertura idiomática declarada limitada a en, zh y multilingüe general; el rendimiento en castellano no está verificado.
- No hay información sobre la longitud exacta de contexto ni sobre el entrenamiento (tokens, RLHF), lo que dificulta evaluar su robustez en tareas de agente de largo alcance.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SC117/Inkling-2-Mini-abliterated-Strata
- Variante GGUF: https://huggingface.co/SC117/Inkling-2-Mini-abliterated-FIT-GGUF
- Checkpoint Strata oficial: https://huggingface.co/strata-engine/Inkling-2-Mini-Strata
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- README en chino: https://huggingface.co/SC117/Inkling-2-Mini-abliterated-Strata/blob/main/README.zh-CN.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
