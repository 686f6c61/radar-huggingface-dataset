# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 es una cuantización del modelo Ornith-1.5-9B, desarrollada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base, de 9.653 millones de parámetros, procede de ornith-ai y está construido sobre la arquitectura Qwen3.5, que combina capas de atención con capas DeltaNet (atención lineal). Esta variante cuantizada reduce el peso de los pesos de 16 bits a formatos de bloque bfloat4 y bfloat8, lo que permite desplegar el modelo en hardware Tensix con una huella de memoria notablemente menor.

La cuantización aplica bfloat4_b a las entradas de DeltaNet, a las proyecciones Q/K/V de atención y a las capas MLP, mientras que las salidas de DeltaNet y de atención se almacenan en bfloat8_b; el resto de tensores permanece en bf16. El resultado son dos carpetas: una con los pesos desempaquetados (8,231 GB) y otra con los mismos valores empaquetados en tiles de Tensix (9,652 GB). La divergencia media medida frente al modelo en BF16 es de un KL de 0,0545, un dato que el autor publica como referencia de fidelidad de la cuantización.

El modelo es relevante para quienes trabajan con hardware Tenstorrent y necesitan ejecutar un modelo de ~9.700 millones de parámetros con capacidades de texto y visión (la model card emplea `AutoModelForImageTextToText`) sin recurrir a GPUs. La licencia MIT del modelo base y la disponibilidad del código de empaquetado y verificación en abierto facilitan su integración en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas DeltaNet (atención lineal) y atención, basado en Qwen3.5 |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (DeltaNet inputs, Q/K/V, MLP), bfloat8_b (salidas DeltaNet y atención), bf16 (resto); carpetas bfp4 y bfp4-packed |
| Idiomas soportados | en, ko |
| Licencia | MIT (modelo base); Apache 2.0 en componentes upstream de Qwen y en el código tensix-bfp-gptq |
| Formato de pesos | safetensors; tiles Tensix en la carpeta bfp4-packed |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B se construye sobre Qwen3.5, una arquitectura híbrida que alterna capas de atención estándar con capas DeltaNet de atención lineal, lo que reduce el coste computacional en secuencias largas. La model card de esta cuantización no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información corresponde a la release del modelo base (Ornith-1.5: From Self-Scaffolding to Self-Improvement), no incluida aquí.

La innovación técnica de esta ficha es el esquema de cuantización por bloques para Tensix: los tensores se almacenan en formatos bfloat4_b y bfloat8_b, y la carpeta `bfp4-packed/` guarda los mismos valores como bytes de tile Tensix, cargables con tensix-runner (commit 1cd8d64 o posterior). El autor verifica tensor a tensor que los valores empaquetados coinciden con los de la carpeta desempaquetada salvo el signo del cero (-0.0 se carga como +0.0), por lo que las métricas de precisión de `bfp4/` son aplicables a `bfp4-packed/`. El proceso de empaquetado y verificación se realiza con los scripts `pack_tensix.py` y `verify_grid.py` del repositorio tensix-bfp-gptq v0.1.0.

## Capacidades

- Generación de texto en inglés y coreano, los dos idiomas declarados en la model card.
- Procesamiento de entradas de texto e imagen: la model card carga el modelo con `AutoModelForImageTextToText`, lo que sugiere soporte multimodal heredado del modelo base.
- Modo de razonamiento controlable mediante el parámetro `enable_thinking` de la plantilla de chat (etiquetas think), según el ejemplo de uso publicado.
- Generación determinista con `do_sample=False`, útil para tareas de extracción y respuesta factual.
- Cuantización optimizada para NPUs Tenstorrent Tensix, con empaquetado en tiles y verificación de integridad incluidos.
- No se documentan en la información disponible capacidades de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Inferencia sobre NPUs Tenstorrent: el caso principal del artefacto es ejecutar un modelo de ~9.700 millones de parámetros en aceleradores Tensix, empaquetando los pesos con `pack_tensix.py` y cargándolos con tensix-runner, lo que evita depender de GPUs.
- Despliegue con restricciones de memoria: la carpeta `bfp4/` ocupa 8,231 GB frente a los ~19 GB que ocuparía el modelo en bf16, lo que permite alojar el modelo en nodos con memoria limitada.
- Generación de texto en inglés y coreano: atención al cliente o generación de contenido para mercados angloparlantes y coreanohablantes, aprovechando los dos idiomas declarados.
- Procesamiento de documentos con imagen y texto: al cargarse con `AutoModelForImageTextToText`, puede emplearse en tareas de descripción de imágenes o extracción de información de capturas y documentos escaneados, siempre que el modelo base confirme esa capacidad.
- Respuestas deterministas para pipelines de extracción: con `do_sample=False` y `max_new_tokens` acotado, encaja en tareas de clasificación, respuesta a preguntas cerradas y normalización de texto donde se requiere reproducibilidad.
- Validación de cuantizaciones en producción: los scripts de verificación permiten comprobar tensor a tensor que los pesos empaquetados coinciden con los desempaquetados, útil en pipelines de CI que validan artefactos antes de desplegarlos.
- Investigación en cuantización de bajo bit: la métrica de KL media (0,0545) frente a BF16 sirve como referencia para estudiar el impacto de bfloat4 en modelos híbridos con DeltaNet.

## Benchmarks y rendimiento

La model card publica únicamente la divergencia de cuantización frente a BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros):

| Metrica | bfp4 | bfp4-packed |
|---|---|---|
| Tamano empaquetado (GB) | 8,231 | 9,652 |
| KL media frente a BF16 | 0,0545 | 0,0545 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el artefacto está destinado a NPUs Tenstorrent Tensix; como referencia, la carpeta `bfp4/` ocupa 8,231 GB y `bfp4-packed/` 9,652 GB.
- GPU recomendadas: no disponibles para esta variante; el modelo base en bf16 (~19 GB de pesos) requeriría GPUs con al menos 24 GB de memoria (RTX 4090, A100 40 GB, H100) para inferencia sin offload.
- Cabe en GPU de consumo: no se documenta para esta cuantización; el formato bfloat4_b/bfloat8_b es específico de Tensix y no es directamente compatible con kernels CUDA estándar.
- Opciones de despliegue: tensix-runner (commit 1cd8d64 o posterior) para la carpeta empaquetada; transformers con `AutoModelForImageTextToText` para la carpeta `bfp4/`; scripts `pack_tensix.py` y `verify_grid.py` de tensix-bfp-gptq v0.1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 | 9.653 M | no disponible | bfloat4_b / bfloat8_b | MIT | Tenstorrent Tensix |
| ornith-ai/Ornith-1.5-9B (base) | 9.653 M | no disponible | bf16 | MIT | GPU / CPU |
| Qwen3.5 (upstream de la arquitectura) | no disponible | no disponible | no disponible | Apache 2.0 | GPU / CPU |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas de este modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a bfloat4 introduce una divergencia media de KL de 0,0545 frente a BF16; no se publican métricas por tarea que cuantifiquen la degradación en razonamiento o código.
- El formato bfloat4_b/bfloat8_b y los tiles Tensix son específicos de hardware Tenstorrent; no son portables a GPUs sin conversión previa.
- Solo se declaran los idiomas inglés y coreano; el rendimiento en castellano no está documentado y probablemente sea inferior.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deben asumirse en producción.
- La model card no detalla sesgos conocidos, riesgo de alucinación ni limitaciones de contexto del modelo base.
- La licencia MIT del modelo base convive con componentes Apache 2.0 (Qwen y tensix-bfp-gptq); es necesario conservar los avisos de copyright de `UPSTREAM_QWEN_LICENSE` y `NOTICE` al redistribuir.
- El repositorio tiene 167 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Release del modelo base: https://ornith.ai/ornith_1_5.html
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Comparativa de benchmarks del autor: BENCHMARKS.md en el repositorio del modelo
