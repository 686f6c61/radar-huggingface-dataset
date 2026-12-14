# Xylolabs/clef-2-NVFP4

## Resumen

clef-2-NVFP4 es una cuantización de 4 bits en formato NVFP4 del modelo Cloudflare/clef-2, publicada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre una arquitectura MoE (etiquetada como qwen4_moe) con una cabeza de decisión específica (decision head) que lo orienta a tareas de decisión estructurada, no solo a generación de texto libre. El paquete reduce el peso original en BF16 de 113,87 GB a 47,09 GB, manteniendo la cabeza de decisión en BF16 exacto.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización agresiva (W4A16 NVFP4 con micro-escalas E4M3 y grupo de 16) aplicada a las proyecciones de expertos de un MoE; por otro, preserva en precisión completa los componentes sensibles (cabeza de decisión, codificador visual, embeddings, atención, routers y normas), lo que permite usar el modelo en producción con un coste de memoria aproximadamente un 59 % menor que el modelo base.

La model card reporta una evaluación sobre GPU NVIDIA H200 SXM comparando contra el BF16 upstream, con una divergencia KL media de 0,0820 en el backbone y una coincidencia del 100 % en la cabeza de decisión (114/114 preguntas). El modelo se distribuye bajo licencia Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe), multimodal image-text-to-text con decision head |
| Parametros totales | no disponible (el recuento de parametros del repo esta sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1 con micro-escalas E4M3, group_size=16) en proyecciones de expertos; FP8 E4M3 en shards de embedding PLE; BF16 exacto en cabeza de decision, vision encoder, embeddings, lm_head, atencion, expertos compartidos, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt, compatible con vLLM, TensorRT-LLM y SGLang) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un transformer con mezcla de expertos (MoE) y capacidad multimodal (procesa imagen y texto para producir texto). La variante NVFP4 conserva intacta la estructura del modelo original y solo cuantiza las 30.720 proyecciones de expertos enrutados a 4 bits E2M1 con micro-escalas E4M3 y tamano de grupo 16, ademas de convertir los 128 shards de embedding PLE (n-gram) a FP8 E4M3. Los componentes que determinan la calidad de la decisión (joint_head.safetensors, joint_schema_model.py, codificador de visión, embeddings, lm_head, capas de atención, expertos compartidos, routers y capas de normalización) se mantienen en BF16 exacto del upstream.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ni sobre innovaciones de decodificación. La model card se limita a describir el proceso de cuantización y la evaluación de fidelidad respecto al modelo BF16, identificado con el commit 0fe0dd34811c.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline image-text-to-text, admite entradas de imagen y texto.
- Decisión estructurada: la cabeza de decisión (joint head) produce salidas de decisión evaluadas de forma específica, con un esquema definido en joint_schema_model.py.
- Procesamiento de imágenes: incluye codificador visual en BF16 exacto.
- Embeddings n-gram (PLE): 128 shards de embedding PLE cuantizados a FP8, orientados a representaciones léxicas o de n-gramas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Clasificación y decisión automatizada sobre documentos con imagen: el modelo puede recibir una imagen y texto y emitir una decisión estructurada mediante la joint head, útil en triaje de tickets con capturas o formularios escaneados.
- Moderación de contenido multimodal: la combinación de visión y cabeza de decisión permite evaluar imágenes y texto asociado y producir una etiqueta de decisión binaria o categórica.
- Enrutamiento de solicitudes en pipelines: la salida de decisión puede usarse como clasificador previo para dirigir peticiones a otros modelos o servicios, aprovechando que la cabeza se conserva en BF16 exacto.
- Despliegue en infraestructura con memoria limitada: al reducir de 113,87 GB a 47,09 GB, permite servir el modelo en GPUs con menos VRAM que el BF16 original, usando vLLM, TensorRT-LLM o SGLang en formato ModelOpt.
- Evaluación de fidelidad de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, útiles como referencia para comparar técnicas de cuantización en MoE multimodales.
- Investigación sobre cuantización selectiva: sirve como caso de estudio de qué componentes preservar en BF16 (routers, expertos compartidos, atención) frente a qué cuantizar (expertos enrutados, embeddings PLE).
- Extracción de información de documentos con componente visual: combinando el codificador de visión y la generación de texto, para resumir o estructurar contenido de imágenes.

## Benchmarks y rendimiento

Evaluación reportada en la model card, medida en NVIDIA H200 SXM contra Cloudflare/clef-2 BF16 (commit 0fe0dd34811c):

| Precision | Tamano | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 preguntas) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 preguntas) |
|---|---:|---:|---:|---:|---:|---:|---:|
| W4A16_NVFP4 + FP8 PLE | 47,09 GB | 0,0820 | 90,12 % | 114/114 (100,00 %) | 0,000829 | 0,00313 | 5/5 (100,00 %) |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de la competencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 47,09 GB en pesos NVFP4; se necesita margen adicional para activaciones, caché KV y el codificador visual en BF16. No se dispone de una estimación oficial de VRAM total.
- GPU recomendadas: la evaluación se realizó en NVIDIA H200 SXM; para producción se recomiendan GPUs con al menos 80 GB (H100, H200, A100 80 GB) por el tamano de pesos y el margen de activaciones.
- GPU de consumo: no se confirma que quepa en GPUs consumer de 24 GB o 48 GB; el tamano de pesos (47,09 GB) supera la VRAM de una RTX 4090 (24 GB) y queda al límite en una RTX 6000 Ada (48 GB) sin margen para activaciones.
- Opciones de despliegue: vLLM, TensorRT-LLM y SGLang en formato ModelOpt NVFP4; también es posible la dequantización a PyTorch en ClefModel.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-NVFP4 (este) | no disponible | no disponible | NVFP4 W4A16 + FP8 PLE, 47,09 GB | Apache 2.0 | Hugging Face (Xylolabs) |
| Cloudflare/clef-2 (base) | no disponible | no disponible | BF16, 113,87 GB | Apache 2.0 | Hugging Face (Cloudflare) |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal con cabeza de decisión) en la documentación proporcionada. La comparación directa más relevante es contra el modelo base BF16, que ocupa 113,87 GB frente a los 47,09 GB de esta variante, con una fidelidad de backbone Top-1 del 90,12 % y coincidencia total en la cabeza de decisión.

## Limitaciones y advertencias

- La cuantización introduce una divergencia respecto al BF16: KL media de 0,0820 en el backbone y Top-1 del 90,12 %, por lo que un 9,88 % de las predicciones del backbone pueden diferir del modelo original.
- La cabeza de decisión se conserva en BF16 exacto, pero depende de representaciones del backbone cuantizado; errores acumulados en capas previas pueden propagarse a la decisión final.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni evaluación de alucinación.
- El recuento de parámetros del repositorio está sin verificar; no debe inferirse el tamano del modelo a partir de él.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Cloudflare/clef-2 y de los componentes de terceros incluidos.
- El despliegue requiere runtimes compatibles con ModelOpt NVFP4 (vLLM, TensorRT-LLM o SGLang); no es un checkpoint utilizable directamente en llama.cpp u Ollama sin conversión adicional.
- Al ser una cuantización de un modelo base, hereda cualquier limitación del modelo original, que no está documentada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y accuracy-by-size.csv: incluidos en el repositorio de Hugging Face (rutas relativas a la raíz del repo)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
