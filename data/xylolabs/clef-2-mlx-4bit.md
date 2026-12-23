# Xylolabs/clef-2-MLX-4bit

## Resumen

clef-2-MLX-4bit es una cuantización en 4 bits del modelo multimodal Cloudflare/clef-2, publicada por Xylolabs y empaquetada en el formato MLX de Apple para su ejecución en silicio de Apple (M1/M2/M3/M4). El modelo base es un transformer MoE con arquitectura etiquetada como `qwen4_moe`, con capacidad de entrada imagen-texto y salida de texto, y una cabeza de decisión específica (`joint_head`) que sugiere un uso orientado a tareas de clasificación o enrutamiento de decisiones.

La cuantización reduce el peso original en BF16 de 113,87 GB a 35,82 GB, aplicando un esquema mixto: 4 bits afines (`group_size=64`) en los expertos MoE enrutados con `down_proj` a 5 bits en 33 de las 40 capas, 4 bits en los fragmentos PLE de n-gramas y 8 bits en `lm_head`, embeddings, atención y expertos compartidos. La cabeza de decisión, el codificador de visión, los routers y las normas se mantienen en BF16 exacto.

Es relevante porque demuestra que un MoE multimodal de gran tamaño puede ejecutarse en equipos Apple Silicon con una pérdida de fidelidad medida y documentada (KL media de 0,0837 en el backbone y 100% de coincidencia Top-1 en la cabeza de decisión sobre 114 preguntas), algo poco habitual en cuantizaciones de modelos MoE con componentes de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (etiqueta `qwen4_moe`), con codificador de visión y cabeza de decisión |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4 bits (`group_size=64`) en expertos enrutados y PLE; 5 bits en `down_proj` de 33 de 40 capas; 8 bits en `lm_head`, embeddings, atención y expertos compartidos; BF16 exacto en cabeza de decisión, visión, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribución en NOTICE) |
| Formato de pesos | safetensors (MLX), más `joint_head.safetensors`, `joint_head_config.json`, `joint_schema_model.py`, `model-mtp.safetensors` (drafter MTP 8 bits) y ficheros de tokenizer/processor Qwen4 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 emplea una arquitectura Mixture-of-Experts multimodal con 40 capas, expertos enrutados por capa y un codificador de visión independiente. La cuantización de Xylolabs respeta esa estructura: los routers y las normas permanecen en BF16 para no degradar el enrutamiento, los expertos enrutados se comprimen a 4 bits (con `down_proj` a 5 bits en la mayoría de capas) y los componentes sensibles a precisión (`lm_head`, embeddings, atención, expertos compartidos) se mantienen a 8 bits. Los datos del entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

Como innovación destacable, la publicación incluye un drafter MTP (`model-mtp.safetensors`, 913 MB, 76 tensores `mtp.*`) en 8 bits para decodificación especulativa sobre MLX, lo que permite acelerar la generación en Apple Silicon. También se incluye una cabeza de decisión (`joint_head`) separada, con su propio esquema y modelo Python, que se mantiene en BF16 exacto para preservar la fidelidad en tareas de decisión.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto (`image-text-to-text`).
- Razonamiento y clasificación mediante la cabeza de decisión `joint_head`, evaluada con 114 preguntas y 100% de coincidencia Top-1 frente al modelo BF16.
- Procesamiento de imágenes mediante el codificador de visión (`vision_tower`), evaluado con 5 preguntas multimodales y 100% de acierto.
- Decodificación especulativa mediante el drafter MTP incluido (`model-mtp.safetensors`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo de pensamiento explícito: no disponible.

## Casos de uso

- Inferencia multimodal local en Mac: cargar el modelo con `mlx-vlm` en un Apple Silicon para clasificar o describir imágenes sin depender de la nube, aprovechando que el codificador de visión se mantiene en BF16 exacto.
- Enrutamiento y toma de decisiones automatizada: usar la cabeza `joint_head` (100% Top-1 frente al BF16 en 114 preguntas) para clasificar solicitudes, tickets o entradas estructuradas en pipelines internos.
- Prototipado de asistentes visuales en escritorio: integrar el modelo en una aplicación macOS que reciba capturas de pantalla y devuelva texto, con el drafter MTP para reducir la latencia percibida.
- Evaluación de cuantizaciones en investigación: emplear el paquete como referencia reproducible (con `BENCHMARKS.md` y `accuracy-by-size.csv`) para medir el impacto de esquemas mixtos 4/5/8 bits en modelos MoE.
- Procesamiento por lotes de documentos con imagen en equipos Apple: ejecutar el modelo sobre lotes de imágenes y texto en un Mac Studio con memoria unificada amplia, evitando costes de GPU en la nube.
- Base para ajuste fino o destilación sobre MLX: partir de los pesos cuantizados y del `joint_schema_model.py` para adaptar la cabeza de decisión a un dominio concreto sin reentrenar el backbone completo.

## Benchmarks y rendimiento

Medido en una GPU NVIDIA H200 SXM frente al modelo BF16 original (`Cloudflare/clef-2` @ `0fe0dd34811c`):

| Precision | Size | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (mixed 4/5/8-bit) | 35.82 GB | 0.0837 | 90.18% | 114/114 (100.00%) | 0.000486 | 0.00222 | 5/5 (100.00%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 35,8 GB; se necesita memoria unificada suficiente para cargar los pesos más la caché KV (no disponible el tamaño exacto de la caché).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada amplia; la evaluación de fidelidad se realizó en NVIDIA H200 SXM, pero el formato MLX está pensado para Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple con 48 GB o más de memoria unificada; no está pensado para GPUs NVIDIA de consumo en este formato.
- Opciones de despliegue: `mlx-vlm` (`load_model("Xylolabs/clef-2-MLX-4bit")`) sobre Apple Silicon; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se incluye un drafter MTP de 913 MB para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-2-MLX-4bit | no disponible (repo 35,8 GB) | no disponible | Backbone Top-1 90,18%, Joint-Head Top-1 100% frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Cloudflare/clef-2 (BF16) | no disponible (113,87 GB) | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de clef-2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una divergencia medible en el backbone (KL media 0,0837, Top-1 90,18%): no es equivalente bit a bit al modelo BF16.
- El formato MLX está orientado a Apple Silicon; no es directamente desplegable en GPUs NVIDIA con vLLM o TGI.
- Los idiomas soportados no están declarados; no se puede garantizar cobertura multilingüe.
- No hay datos publicados sobre sesgos, tasas de alucinación ni comportamiento en dominios fuera de los evaluados (114 preguntas de decisión y 5 multimodales).
- La evaluación multimodal se limita a 5 preguntas, una muestra demasiado pequeña para extraer conclusiones robustas.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar la atribución indicada en NOTICE.
- El drafter MTP añadido el 2026-12-20 es un componente adicional; su impacto en latencia no está cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guía de ejecución: https://modelzoo.xylolabs.com/m/clef-2-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo
