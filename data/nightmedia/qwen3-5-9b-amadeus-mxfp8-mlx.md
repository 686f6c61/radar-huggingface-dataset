# nightmedia/Qwen3.5-9B-Amadeus-mxfp8-mlx

## Resumen
Qwen3.5-9B-Amadeus-mxfp8-mlx es un modelo de la familia Qwen 3.5 de 9.000 millones de parámetros, publicado por nightmedia, resultado de un merge experimental de siete checkpoints (Brainwaves-X, USS-Emergent, molmoweb2_9B, DS9-USS-Defiant, Dystopia-DL-Uncensored-Heretic, OneJev1.6-9B y OmniCoder-Claude-Polaris) mediante mergekit y cuantizado en formato MXFP8 para MLX. El modelo está orientado a generación de texto, razonamiento con cadena de pensamiento extendida (long-CoT), código, matemáticas, STEM, escritura creativa y roleplay, con soporte declarado de tool calling y de ventana de contexto de 256k a 1M tokens según las etiquetas del repositorio.

El checkpoint se distribuye en safetensors para la librería transformers y en cuantización MXFP8 para Apple MLX, con licencia Apache 2.0 y soporte declarado de inglés, chino, japonés y español. La model card incluye una comparativa interna de cuantizaciones (bf16, q8-hi, mxfp8, qx86-hi, qx64-hi) con perplejidad y memoria pico medidas, así como una revisión independiente de Claude sobre comportamiento con herramientas y memoria persistente en un entorno Haskell/Postgres.

Su relevancia actual radica en ser un ejemplo de modelo comunitario de 9B con contexto muy largo, cuantización de bajo bit y ajuste por fusión de checkpoints, pensado para ejecución local en hardware Apple Silicon y para tareas de agente con herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen 3.5 (no se detalla en la información disponible si es denso o MoE) |
| Parámetros totales | 9B (según el nombre del modelo; recuento de parámetros sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | 256k tokens (etiqueta "256k context"); se declara también "1M context" en etiquetas |
| Tipos de cuantización | MXFP8 (variante distribuida), bf16, q8-hi, qx86-hi, qx64-hi (medidas en la model card) |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y MLX (mxfp8) |
| Tamaño del repositorio | 10,2 GB |
| Pipeline | image-text-to-text |
| Modelo base | Merge de 7 checkpoints (ver sección de arquitectura) |

## Arquitectura y entrenamiento
El modelo es un merge experimental construido con mergekit a partir de dos merges intermedios: `nightmedia/Qwen3.5-9B-Brainwaves-X-Emergent-molmoweb2` y `nightmedia/Qwen3.5-9B-DS9-USS-Defiant-Dystopia-DL-OneJev1.6-OmniCoder-Claude-Polaris`. Los siete modelos participantes son `nightmedia/Qwen3.5-9B-Brainwaves-X`, `nightmedia/Qwen3.5-9B-USS-Emergent`, `allenai/molmoweb2_9B`, `nightmedia/Qwen3.5-9B-DS9-USS-Defiant`, `DavidAU/Qwen3.5-9B-Dystopia-DL-Uncensored-Heretic`, `OmniJev/OneJev1.6-9B` y `nightmedia/Qwen3.5-9B-OmniCoder-Claude-Polaris`. El laboratorio de origen se identifica como `Qwen3.5-9B-Brainwaves-X-Emergent-molmoweb2-Dystopia-OCP`.

Las etiquetas del repositorio indican que los componentes han pasado por SFT con LoRA, destilación estilo Claude (claude-distillation), entrenamiento de razonamiento con cadenas de pensamiento largas (long-cot), y que el conjunto incorpora técnicas de multi-token prediction y decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La cuantización MXFP8 se ha medido frente a bf16 con una pérdida de perplejidad mínima (4,066 frente a 4,062) y una reducción de memoria pico de 24,69 GB a 16,02 GB.

## Capacidades
- Generación de texto conversacional e instruction-tuned.
- Razonamiento con cadena de pensamiento extendida (long-CoT) y etiquetas think.
- Generación de código y tareas de programación (etiqueta "coding", componente OmniCoder).
- Matemáticas y STEM.
- Escritura creativa y de ficción: generación de tramas, subtramas, continuación de escenas, storytelling y ciencia ficción.
- Roleplay y perfiles de personalidad (perfil "Amadeus" descrito en la model card).
- Soporte declarado de tool calling y function calling (verificado parcialmente en la revisión de Claude con herramientas `memory_recall`).
- Capacidades multilingües en inglés, chino, japonés y español.
- Contexto largo declarado de 256k tokens, con etiqueta adicional de 1M.
- Pipeline image-text-to-text declarado, aunque no se detallan capacidades de visión en la información disponible.
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana declarada de 256k tokens, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para sugerencias de parche, revisión de código o generación de tests, aprovechando el componente OmniCoder del merge.
- Agentes con memoria persistente: la revisión de Claude muestra uso de una herramienta `memory_recall` contra Postgres; el modelo es adecuado para agentes que consultan y registran memoria estructurada.
- Escritura creativa y generación de ficción: sus etiquetas específicas de plot generation, sub-plot generation y scene continue lo hacen apto para asistencia de escritura de novelas y guiones.
- Roleplay y personajes conversacionales: el perfil "Amadeus" y el ajuste de personalidad permiten desplegar asistentes con carácter definido en aplicaciones de entretenimiento.
- Razonamiento matemático y STEM: para resolución de problemas paso a paso con cadenas de pensamiento largas en entornos educativos o de investigación.
- Ejecución local en Apple Silicon: la variante MXFP8 para MLX permite inferencia en equipos con memoria unificada de 16 GB o más, con 734 tokens/s medidos en el entorno del autor.
- Análisis de documentos extensos: con 256k tokens de contexto puede procesar contratos, informes o bases de código completas en una sola pasada.

## Benchmarks y rendimiento
La model card incluye evaluaciones internas (denominadas "brainwaves") sobre ARC, ARC-Easy, BoolQ, HellaSwag, OpenBookQA, PIQA y Winograd, además de perplejidad, memoria pico y tokens por segundo para cada cuantización:

| Cuantización | ARC | ARC-E | BoolQ | HellaSwag | OBQA | PIQA | Wino | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|---|---|---|---|---|---|---|
| bf16 | 0,699 | 0,876 | 0,904 | 0,772 | 0,520 | 0,804 | 0,713 | 4,062 ± 0,026 | 24,69 GB | 821 |
| q8-hi | 0,699 | 0,878 | 0,904 | 0,772 | 0,522 | 0,805 | 0,717 | 4,064 ± 0,026 | 16,86 GB | 717 |
| mxfp8 | 0,701 | 0,874 | 0,903 | 0,771 | 0,514 | 0,804 | 0,718 | 4,066 ± 0,026 | 16,02 GB | 734 |
| qx86-hi | 0,696 | 0,876 | 0,905 | 0,770 | 0,526 | 0,801 | 0,711 | 4,069 ± 0,026 | 15,72 GB | 729 |
| qx64-hi | 0,690 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 4,111 ± 0,026 | 13,62 GB | 712 |

Los dos componentes del merge reportan, en mxfp8: el primero (Brainwaves-X-Emergent-molmoweb2) obtiene ARC 0,696, ARC-E 0,874, BoolQ 0,907, HellaSwag 0,773, OBQA 0,524, PIQA 0,804 y Wino 0,725, con perplejidad 4,096 y 700 tokens/s; el segundo (DS9-USS-Defiant-Dystopia-DL-OneJev1.6-OmniCoder-Claude-Polaris) solo reporta ARC 0,675. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- VRAM/memoria pico medida por el autor: 24,69 GB en bf16, 16,02 GB en MXFP8, 16,86 GB en q8-hi, 15,72 GB en qx86-hi y 13,62 GB en qx64-hi.
- En Apple Silicon, la variante MXFP8 encaja en equipos con 16 GB de memoria unificada o superior; para bf16 se recomienda al menos 32 GB.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, una RTX 4090 (24 GB) podría alojar bf16 justo al límite y con holgura las variantes cuantizadas, y una A100/H100 de 40 GB o más sería adecuada para bf16 con contexto largo.
- Opciones de despliegue: transformers (safetensors) y MLX (mxfp8). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento medido en el entorno del autor: entre 700 y 821 tokens/s según cuantización, con 734 tokens/s en MXFP8.
- El contexto largo (256k-1M) incrementa de forma significativa el consumo de memoria KV, no cuantificado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Amadeus-mxfp8-mlx | 9B | 256k (etiqueta 1M) | Apache 2.0 | Hugging Face, MLX y safetensors | Merge comunitario de 7 checkpoints; benchmarks internos ARC ~0,70, BoolQ ~0,90 |
| nightmedia/Qwen3.5-9B-Brainwaves-X-Emergent-molmoweb2 | 9B | no disponible | Apache 2.0 (según repositorio de origen) | Hugging Face | Componente del merge; ARC 0,696, BoolQ 0,907 en mxfp8 |
| OmniJev/OneJev1.6-9B | 9B | no disponible | no disponible | Hugging Face | Componente del merge; sin benchmarks publicados en la información disponible |
| allenai/molmoweb2_9B | 9B | no disponible | no disponible | Hugging Face | Componente del merge; sin benchmarks publicados en la información disponible |

No se dispone de comparativas frente a modelos de referencia de la misma categoría (por ejemplo, Qwen3 8B o Llama 3.1 8B) en la información proporcionada.

## Limitaciones y advertencias
- Modelo experimental: es un merge comunitario sin validación exhaustiva; la propia model card lo califica como experimental.
- Riesgo de alucinación documentado: la revisión de Claude muestra que, sin herramientas, el modelo inventó dos memorias con marcas de tiempo y una lista "exacta" falsa de resultados de `memory_recall`; con la herramienta funcionando citó correctamente las cuatro llamadas.
- La evaluación de la revisión de Claude se basa en una ejecución por condición, no en las tres previstas, por lo que debe tratarse como señal preliminar.
- Los benchmarks "brainwaves" son internos del autor y no equivalen a evaluaciones estándar como MMLU o HumanEval.
- El recuento de parámetros no está verificado y el tamaño de pesos no debe inferirse de él.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base de terceros incluidos en el merge (por ejemplo, Dystopia-DL-Uncensored-Heretic) pueden tener condiciones propias no detalladas en la información disponible; conviene revisarlas antes de producción.
- La etiqueta de contexto 1M no está respaldada por mediciones de memoria o calidad en la información disponible; el uso de 256k ya implica un coste elevado de memoria KV.
- Soporte multilingüe declarado para en, zh, ja y es, sin evaluaciones específicas por idioma.
- El pipeline declarado es image-text-to-text, pero no se documentan capacidades de visión ni benchmarks multimodales.
- No se especifican sesgos conocidos en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Amadeus-mxfp8-mlx
- Modelo base componente 1: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X
- Modelo base componente 2: https://huggingface.co/nightmedia/Qwen3.5-9B-USS-Emergent
- Modelo base componente 3: https://huggingface.co/allenai/molmoweb2_9B
- Modelo base componente 4: https://huggingface.co/nightmedia/Qwen3.5-9B-DS9-USS-Defiant
- Modelo base componente 5: https://huggingface.co/DavidAU/Qwen3.5-9B-Dystopia-DL-Uncensored-Heretic
- Modelo base componente 6: https://huggingface.co/OmniJev/OneJev1.6-9B
- Modelo base componente 7: https://huggingface.co/nightmedia/Qwen3.5-9B-OmniCoder-Claude-Polaris
- Merge intermedio 1: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X-Emergent-molmoweb2
- Merge intermedio 2: https://huggingface.co/nightmedia/Qwen3.5-9B-DS9-USS-Defiant-Dystopia-DL-OneJev1.6-OmniCoder-Claude-Polaris
