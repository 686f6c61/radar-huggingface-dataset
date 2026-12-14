# Xylolabs/clef-2-MLX-8bit

## Resumen

clef-2-MLX-8bit es una cuantizacion en 8 bits del modelo Cloudflare/clef-2, un modelo de decision multimodal (image-text-to-text) construido sobre una arquitectura Qwen4 MoE. La publica Xylolabs mediante su herramienta Tensix BFP-GPTQ y el formato affine de mlx-vlm. El objetivo es reducir el peso del modelo original en BF16 (113,87 GB) hasta 61,21 GB manteniendo una fidelidad muy alta respecto al modelo de referencia, de modo que pueda ejecutarse en hardware Apple Silicon a traves de MLX.

El modelo base, Cloudflare/clef-2, esta etiquetado por el autor como "decision-model" y combina un backbone tipo transformer con mezcla de expertos (MoE), atencion lineal (`linear_attn`), expertos compartidos (`shared_expert`) y shards de n-gramas PLE (probablemente "parallel lookup embeddings" o similar). Incluye ademas una cabeza de decision especifica (`joint_head`) y un codificador de vision, lo que lo convierte en un modelo multimodal orientado a tareas de decision y clasificacion estructurada, no solo a generacion de texto libre.

La relevancia de esta ficha radica en que la cuantizacion demuestra que es posible llevar un modelo MoE multimodal de gran tamano a un formato MLX de 8 bits con perdida minima: segun los datos del autor, el backbone mantiene un Top-1 del 93,14% y la cabeza de decision acierta el 100% de las 114 preguntas de evaluacion, con un KL medio de 0,0385. Es, por tanto, una opcion practica para desplegar clef-2 en Macs con memoria unificada suficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con atencion lineal (`linear_attn`), expertos compartidos y shards PLE n-gram; incluye vision tower y joint head |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group_size=64) en MLX; pesos BF16 exactos en atencion, embeddings y cabeza de decision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribucion en NOTICE) |
| Formato de pesos | safetensors (MLX, `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos enrutada (routed MoE) combinado con capas de atencion lineal (`linear_attn`) y un `shared_expert`, segun los tags y la descripcion de la model card. Incorpora ademas un vision tower para entrada de imagenes y una `joint_head` que actua como cabeza de decision sobre un esquema estructurado (`joint_schema_model.py`). Los shards PLE de n-gramas y las proyecciones de hiper-conexion completan el diseno. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; la model card no lo detalla.

La cuantizacion de Xylolabs aplica 8 bits affine con `group_size=64` a los expertos MoE enrutados, los shards PLE, `linear_attn`, `shared_expert` y `lm_head`. En cambio, mantiene en BF16 exacto del modelo original `embed_tokens`, las 10 capas de `self_attn`, las proyecciones de hiper-conexion, las proyecciones clave/valor de PLE, la `joint_head`, `joint_schema_model.py`, el vision tower, los routers y las normas. Esta estrategia mixta explica que la degradacion sea tan baja: las partes mas sensibles a la cuantizacion permanecen intactas.

## Capacidades

- Generacion de texto y razonamiento sobre entradas multimodales (image-text-to-text).
- Toma de decisiones estructurada mediante la `joint_head` y el esquema `joint_schema_model.py`.
- Procesamiento de imagenes a traves del vision tower (5/5 aciertos en la evaluacion multimodal del autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y decision multimodal en local: usar la `joint_head` para tareas de decision estructurada sobre pares imagen-texto, aprovechando que la cabeza se mantiene en BF16 exacto y conserva el 100% de acierto en la evaluacion del autor.
- Despliegue en Apple Silicon: cargar el modelo con `mlx-vlm` en un Mac con memoria unificada suficiente para ejecutar inferencia multimodal sin GPU dedicada, gracias a los 61,21 GB del checkpoint cuantizado.
- Prototipado de pipelines de decision: integrar el modelo en flujos donde se necesita decidir entre opciones discretas a partir de una imagen y una instruccion, usando el esquema JSON de la `joint_head`.
- Evaluacion comparativa de cuantizaciones: servir como referencia para medir la perdida de fidelidad de otras tecnicas de cuantizacion sobre el mismo modelo base, dado que el autor publica KL, Top-1 y prob gap.
- Investigacion en eficiencia de MoE: estudiar el impacto de cuantizar solo expertos enrutados y `linear_attn` mientras se preserva la atencion en BF16, replicando la receta de Tensix BFP-GPTQ.
- Analisis de documentos con componente visual: procesar capturas, formularios o diagramas y producir una salida de decision estructurada, siempre que el contexto de la tarea encaje en la ventana del modelo (no documentada).

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA H200 SXM frente al modelo BF16 original (Cloudflare/clef-2 @ 0fe0dd34811c):

| Precision | Tamano | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 preguntas) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 preguntas) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (con attn/embed en BF16) | 61,21 GB | 0,0385 | 93,14% | 114/114 (100,00%) | 0,000567 | 0,00207 | 5/5 (100,00%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 61,21 GB; la inferencia requiere memoria unificada o VRAM adicional para el estado de activaciones y el contexto. Cifra exacta de pico: no disponible.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (el autor lo ejecuta via MLX). En la evaluacion se uso una NVIDIA H200 SXM como referencia, pero el formato MLX esta pensado para Apple Silicon.
- Cabe en consumer GPU: no en GPUs de consumo convencionales por el tamano del checkpoint; en Macs con memoria unificada de gama alta (por encima de 64 GB) es el escenario previsto.
- Opciones de despliegue: `mlx-vlm` (libreria indicada por el autor, con `load_model("Xylolabs/clef-2-MLX-8bit")`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/clef-2-MLX-8bit | no disponible | no disponible | Apache 2.0 | Hugging Face, formato MLX | Cuantizacion 8-bit del clef-2; 61,21 GB |
| Cloudflare/clef-2 | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base en BF16; 113,87 GB |
| Otros modelos de decision multimodal comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas identificadas en la informacion proporcionada |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no debe inferirse el tamano ni la VRAM a partir de el.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- La cuantizacion introduce una degradacion medible (KL medio de 0,0385 en el backbone, Top-1 del 93,14%), por lo que en tareas sensibles conviene validar frente al modelo BF16.
- El formato MLX limita el despliegue a entornos Apple Silicon con `mlx-vlm`; no es directamente compatible con vLLM, TGI u otros servidores de inferencia convencionales.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener la atribucion indicada en NOTICE.
- El modelo esta etiquetado como "decision-model"; su uso como generador de texto general no esta documentado ni evaluado.
- Fecha de creacion del repositorio: 2026-12-14; con 0 descargas y 0 likes, no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y accuracy-by-size.csv: referenciados en la model card dentro del repositorio de Hugging Face (no se proporciona URL directa)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
