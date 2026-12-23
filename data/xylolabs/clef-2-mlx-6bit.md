# Xylolabs/clef-2-MLX-6bit

## Resumen

clef-2-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Cloudflare/clef-2, un modelo multimodal de tipo imagen-texto-a-texto con arquitectura MoE (etiquetada como `qwen4_moe`). Lo publica Xylolabs y está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`. El modelo original en BF16 ocupa 113,87 GB; esta versión reduce el peso a 49,09 GB manteniendo el cabezal de decisión y el codificador de visión en BF16 exacto.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño con cuantización mixta 6/8 bits en hardware Apple, con una degradación de precisión medida y documentada frente al BF16 original. La model card reporta métricas de fidelidad (KL medio del backbone de 0,0426 y Top-1 del 92,68%) evaluadas en una GPU NVIDIA H200 SXM contra el modelo upstream.

El modelo base pertenece a la familia clef-2 de Cloudflare, orientada a tareas de decisión multimodal, y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`), multimodal imagen-texto-a-texto |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits afín (`group_size=64`) en expertos MoE enrutados y shards PLE n-gram; 8 bits (`group_size=64`) en `lm_head`, embeddings, atención, expertos compartidos y `down_proj` en 18 de 40 capas externas; BF16 exacto en cabezal de decisión, `vision_tower`, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, formato afín `mlx-vlm`), más `model-mtp.safetensors` (drafter MTP de 913 MB) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 emplea una arquitectura MoE con 40 capas externas y un cabezal de decisión conjunto (`joint_head.safetensors`) acompañado de un esquema de decisión (`joint_schema_model.py`). Incluye un codificador de visión (`vision_tower`) y routers y normas que se mantienen en BF16 exacto en esta cuantización. La cuantización aplica 6 bits afín a los expertos MoE enrutados y a los shards PLE n-gram, y 8 bits a `lm_head`, embeddings, atención y expertos compartidos, con `down_proj` en 8 bits en 18 de las 40 capas externas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La versión incluye además un drafter MTP (multi-token prediction) de 8 bits (`oMLX`, 913 MB, 76 tensores `mtp.*`), añadido el 2026-12-20, que habilita decodificación especulativa.

## Capacidades

- Generación de texto e imagen-texto-a-texto (pipeline `image-text-to-text`).
- Razonamiento multimodal a partir de entradas de imagen y texto.
- Cabezal de decisión conjunto con esquema de decisión (`joint_schema_model.py`), orientado a tareas de decisión estructurada.
- Decodificación especulativa mediante drafter MTP incluido (`model-mtp.safetensors`).
- Soporte de cuantización mixta 6/8 bits para ejecución en Apple Silicon con `mlx-vlm`.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en Apple Silicon: cargar el modelo con `load_model("Xylolabs/clef-2-MLX-6bit")` en `mlx-vlm` para tareas de imagen-texto-a-texto localmente en equipos Mac con memoria unificada, aprovechando la reducción de 113,87 GB a 49,09 GB.
- Tareas de decisión estructurada: usar el cabezal de decisión conjunto (`joint_head.safetensors`) y su esquema (`joint_schema_model.py`) para clasificación o decisión guiada por esquema sobre entradas multimodales.
- Evaluación de fidelidad de cuantización: emplear las métricas documentadas (KL medio 0,0426, Top-1 92,68%, Top-1 del cabezal conjunto 114/114) como referencia para validar despliegues cuantizados frente al BF16 upstream.
- Prototipado de pipelines visión-lenguaje: integración en flujos de investigación que requieran un modelo multimodal MoE ejecutable en hardware de consumo Apple, con decodificación especulativa mediante el drafter MTP.
- Benchmarking comparativo de cuantizaciones: usar los archivos `BENCHMARKS.md` y `accuracy-by-size.csv` para comparar precisión frente a tamaño entre distintas cuantizaciones del mismo modelo base.
- Despliegue con atribución y licencia permisiva: al estar bajo Apache 2.0 con NOTICE, puede integrarse en productos comerciales respetando la atribución.

## Benchmarks y rendimiento

Medido en una GPU NVIDIA H200 SXM frente al modelo BF16 upstream (`Cloudflare/clef-2` @ `0fe0dd34811c`):

| Precisión | Tamaño | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (mixto 6/8 bits) | 49,09 GB | 0,0426 | 92,68% | 114/114 (100,00%) | 0,000397 | 0,00200 | 5/5 (100,00%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 49,1 GB; el peso cuantizado es de 49,09 GB más el drafter MTP de 913 MB. Se requiere memoria unificada suficiente para cargar el modelo completo más el estado de inferencia.
- GPU recomendadas: la evaluación se realizó en NVIDIA H200 SXM; para ejecución MLX se requiere Apple Silicon (Mac con memoria unificada).
- Cabe en GPU de consumo: no disponible en la información proporcionada; el tamaño de 49,09 GB excede la VRAM de GPUs de consumo típicas.
- Opciones de despliegue: `mlx-vlm` (librería declarada, `load_model("Xylolabs/clef-2-MLX-6bit")`) en Apple Silicon; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-MLX-6bit | no disponible | no disponible | Backbone Top-1 92,68%; Joint-Head Top-1 100% | Apache 2.0 | Hugging Face (MLX) |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | Referencia upstream (113,87 GB) | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL medio del backbone de 0,0426 y Top-1 del 92,68% frente al BF16 upstream; no es una réplica exacta del modelo original.
- El cabezal de decisión, el codificador de visión, los routers y las normas se mantienen en BF16, por lo que el ahorro de memoria no es uniforme en todos los componentes.
- El modelo está empaquetado para MLX y Apple Silicon con `mlx-vlm`; no se documenta soporte para otros runtimes.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 con atribución obligatoria según NOTICE; el uso comercial está permitido respetando los términos.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El contexto máximo no está documentado, lo que limita la planificación de despliegues con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-6bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guía de ejecución: https://modelzoo.xylolabs.com/m/clef-2-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/BENCHMARKS.md
- Datos CSV: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/NOTICE
