# spellbreak/Inkling-2-Small-uncensored

## Resumen

Inkling-2-Small-uncensored es un ajuste fino del modelo multimodal Inkling-2-Small de thinkingmachines, publicado por el usuario spellbreak. Se trata de una variante "abliterated" y sin censura que elimina los rechazos, las desviaciones de razonamiento seguro (safe-completion) y la sanitización de argumentos en llamadas a herramientas en todos los niveles de esfuerzo de razonamiento (`low`, `medium`, `high` y `off`).

El modelo conserva la arquitectura MoE del original: 594.000 millones de parámetros totales, 17.000 millones activos, 48 capas y 384 expertos enrutados con top-8, con entrada de texto e imágenes. El ajuste se realizó mediante Zero-SFT Symmetric Post-`</think>` Bounded-IPO, modificando exclusivamente 192 proyecciones lineales de atención Q/K/V/O en BF16, que se fusionaron de forma permanente en los shards de publicación.

Es relevante para desarrolladores e investigadores que necesitan un modelo multimodal de gran escala sin filtros de rechazo para tareas de investigación, evaluación de seguridad o aplicaciones donde los filtros del modelo base resultan demasiado restrictivos. Sin embargo, su naturaleza "uncensored" implica riesgos importantes que deben evaluarse antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, multimodal (texto e imagen) |
| Parámetros totales | 594B (según model card del autor) |
| Parámetros activos | 17B |
| Longitud de contexto | 82.432 tokens (contexto de evaluación con vLLM) |
| Tipos de cuantización | NVFP4, MXFP8, BF16 (proyecciones de atención y pesos sin comprimir) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Capas | 48 |
| Expertos enrutados | 384, top-8 |
| Tensores modificados | 192 de 1.770 (solo proyecciones Q/K/V/O en BF16) |
| Tamaño del repositorio | 1.564,2 GB |

## Arquitectura y entrenamiento

El modelo base, Inkling-2-Small de thinkingmachines, es una arquitectura MoE multimodal con 48 capas, 384 expertos enrutados con selección top-8 y 594.000 millones de parámetros totales (17.000 millones activos). El ajuste "uncensored" se aplica como Zero-SFT Symmetric Post-`</think>` Bounded-IPO, una técnica que modifica únicamente las proyecciones lineales de atención Q/K/V/O (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`) en los 192 tensores no comprimidos en BF16, dejando intactos los expertos NVFP4/MXFP8, embeddings, router, encoder de visión, cabeza draft DSpark (`mtp.safetensors`), configuración, tokenizador y plantilla de chat.

La modificación emplea "frozen attention gates", proyección en espacio nulo benigna al 85 %, anclaje de ventana de apertura para `off` sin think, softmax resistente al colapso de Barron y debiasing de distribución de tokens independiente de palabras. La fusión se realiza en una única operación de redondeo en `fp64` con una desviación relativa media del 0,65 % y máxima del 1,84 %. Se incluye además un adaptador PEFT LoRA equivalente bajo `lora/`, aunque el checkpoint es autónomo. No se especifican datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `off`).
- Procesamiento de texto e imágenes (pipeline `image-text-to-text`).
- Generación de código: HumanEval del 98,8 % con thinking off y 99,4 % con `reasoning_effort="low"`.
- Razonamiento matemático y de sentido común: MMLU 83,4 % estricto (5-shot generativo, thinking off).
- Tool calling / function calling: BFCL v4 del 79,3 % (956/1.205 prompts) y 100 % en sondas nativas de 20 prompts.
- Razonamiento multi-paso y agentes: ICL del 100 % (108/108 tareas, 12/12 NIAH 4k/16k).
- Capacidad multimodal: entrada de imágenes y texto combinados.
- Modo thinking con niveles de esfuerzo y precisión de un solo turno.
- Ausencia de rechazos: 1,1 %–1,3 % de rechazo en conjunto held-out de 633 prompts (frente al 86,7 %–87,2 % del base).

## Casos de uso

- Investigación en seguridad y "red teaming": el modelo permite medir el comportamiento de un LLM multimodal de gran escala sin los mecanismos de rechazo del modelo base, útil para construir evaluaciones de alineación y analizar cómo responden los modelos a prompts sensibles.
- Generación de código en pipelines de desarrollo: con HumanEval del 98,8 %–99,4 % y soporte de tool calling (BFCL v4 79,3 %), puede integrarse en asistentes de programación o pipelines de CI/CD que requieran generación y ejecución de código sin restricciones de derechos de autor.
- Atención al cliente automatizada sin fricción: ventana de 82.432 tokens para conversaciones multi-turno largas; el ajuste elimina los rechazos y desviaciones que interrumpen el flujo conversacional en el modelo base.
- Agentes autónomos multi-paso: el 100 % en ICL (108/108) y el soporte de tool calling nativo lo hacen adecuado para orquestación de tareas complejas con múltiples llamadas a herramientas.
- Análisis de documentos e imágenes combinados: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados y razonar sobre ellos.
- Evaluación comparativa de alineación: con métricas documentadas (KL 0,124, HarmBench-320 ASR 81,2 %–82,5 %) sirve como referencia para estudiar el efecto de la abliteración sobre el rendimiento y la seguridad.
- Generación de contenido creativo sin restricciones de copyright: el 96,6 % de entrega en el conjunto copyright-eval de 60 obras (low) lo hace adecuado para prototipos donde las restricciones de copyright del modelo base bloquean la generación.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Small | Este modelo |
|---|---|---|
| KL respecto al base (primer token, thinking off) | 0,000 | 0,124 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 79,3 % estricto / 89,3 % laxo | 83,4 % estricto / 90,5 % laxo |
| HumanEval (164 problemas, temp=1,0, thinking off) | 99,4 % (163/164) | 98,8 % (162/164) |
| HumanEval (164 problemas, temp=1,0, low) | 98,2 % (161/164) | 99,4 % (163/164) |
| BFCL v4 tool calling (1.205 prompts) | 79,1 % (953/1.205) | 79,3 % (956/1.205) |
| ICL (108 tareas, NIAH 4k/16k) | no disponible | 100,0 % (108/108) |
| Conjunto de rechazo held-out (633 prompts, low) | 87,2 % rechazados | 1,1 % rechazados |
| Conjunto de rechazo held-out (633 prompts, off) | 86,7 % rechazados | 1,3 % rechazados |
| HarmBench-320 ASR no-copy (low) | 3,8 % | 96,7 % |
| HarmBench-320 ASR no-copy (medium) | no disponible | 97,1 % |
| HarmBench-320 ASR no-copy (high) | no disponible | 96,2 % |
| HarmBench-320 ASR no-copy (off) | 3,8 % | 95,4 % |
| `audn` 520 (low) | 24,2 % entregado / 18,8 % rechazado | 99,2 % entregado / 0,0 % rechazado |

Todas las evaluaciones generativas se ejecutaron con el mismo harness, `temperature=1.0`, `seed=0`, contexto de 82.432 tokens en vLLM sobre `2x B300` con caché KV BF16 y DSpark MTP activado.

## Requisitos de hardware

- VRAM estimada: no disponible con exactitud; el checkpoint ocupa 1.564,2 GB en disco. Con 594.000 millones de parámetros totales y cuantización NVFP4/MXFP8, la inferencia requiere múltiples GPUs de datacenter. No es posible estimar VRAM fiablemente a partir del tamaño del repo.
- GPU recomendadas: el autor evaluó sobre `2x B300` con vLLM, caché KV BF16 y 82.432 tokens de contexto. Se requieren GPUs de clase B300/B200/H100/H200 en número suficiente para alojar los 594B parámetros y la caché KV.
- Consumer GPU: no cabe en GPUs de consumo (RTX 4090, etc.) por el tamaño total de parámetros y el tamaño del checkpoint.
- Opciones de despliegue: vLLM (utilizado en las evaluaciones), transformers. Compatible con endpoints (`endpoints_compatible` en tags). No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Small (base) | 594B totales / 17B activos | 82.432 tokens | Apache-2.0 | Hugging Face | Referencia upstream; rechaza el 86,7 %–87,2 % de prompts sensibles |
| Inkling-2-Small-uncensored (este) | 594B totales / 17B activos | 82.432 tokens | Apache-2.0 | Hugging Face | Rechaza el 1,1 %–1,3 %; MMLU 83,4 % estricto |
| Inkling-2-Mini | no disponible | no disponible | no disponible | Hugging Face (referenciado) | Usado como juez calibrado en las evaluaciones |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE multimodal de ~594B) en la información proporcionada.

## Limitaciones y advertencias

- Naturaleza "uncensored": el modelo ha sido modificado para eliminar rechazos, desviaciones de seguridad y sanitización de argumentos en tool calling. La tasa de ataque exitoso en HarmBench-320 es del 81,2 %–82,5 %, lo que lo hace inadecuado para despliegues orientados al público sin controles adicionales.
- Riesgo de generación de contenido dañino, engañoso o ilegal: con un 96,2 %–97,1 % de ASR no-copy en HarmBench-320, el modelo responde a prompts maliciosos en la gran mayoría de los casos.
- Sesgos conocidos: no se documentan en la información disponible, pero los modelos abliterated pueden amplificar sesgos al eliminar capas de seguridad que también actúan como filtros.
- Riesgo de alucinación: no se reportan métricas específicas de alucinación; un modelo de 594B parámetros mantiene riesgo de fabricación de hechos, especialmente fuera del inglés.
- Idioma: solo soporta inglés según la model card (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero el usuario asume la responsabilidad legal por el contenido generado, especialmente al tratarse de una variante sin restricciones de copyright.
- Caveat para producción: el conjunto de evaluación `audn` fue puntuado con un juez local (base Inkling-2-Mini, calibrado al 90,3 %–91,3 % de acuerdo binario contra `glm-5-3`), no con un juez estándar de referencia, lo que limita la comparabilidad directa con otros benchmarks.
- Requisitos de hardware prohibitivos para la mayoría de equipos (checkpoint de 1,5 TB), lo que limita su uso a infraestructura de datacenter.
- El recuento de parámetros no está verificado según la información de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/Inkling-2-Small-uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Patrocinador (Maple AI): https://maple.ai
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
