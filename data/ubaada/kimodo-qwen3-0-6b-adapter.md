# ubaada/kimodo-qwen3-0.6b-adapter

## Resumen

Kimodo Qwen3-0.6B Text Encoder Adapter es un adaptador LoRA publicado por el usuario ubaada que sustituye el codificador de texto Llama-3-8B del sistema de generación de movimiento Kimodo de NVIDIA por el modelo de embeddings Qwen3-Embedding-0.6B. El objetivo es reducir drásticamente el coste de inferencia: el adaptador destila las representaciones del codificador original mediante un proyector MLP de 1024 a 4096 dimensiones, de modo que el modelo Kimodo congelado (nvidia/Kimodo-SOMA-RP-v1.2) pueda seguir funcionando sin reentrenar el generador de movimiento.

El resultado es una reducción de VRAM de aproximadamente 17,2 GB a 2,43 GB (unas 7 veces menos) y un tamaño de descarga del codificador de unos 1,27 GB (67 MB de adaptador más 1,2 GB del modelo base Qwen3), frente a los 16,1 GB del Llama-3-8B original. El adaptador mantiene el rendimiento de recuperación texto-movimiento del codificador oficial (R@1 y R@5 idénticos) y una similitud media de movimiento del 90,46% respecto a Llama-3-8B.

Es relevante porque demuestra una técnica práctica de destilación de codificadores de texto para pipelines multimodales: permite ejecutar generación de movimiento 3D en GPUs de consumo o en entornos con VRAM limitada sin sacrificar la calidad de recuperación, y sin tocar los pesos del modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-Embedding-0.6B (encoder de texto) + proyector MLP 1024→4096 |
| Parametros totales | 34,9 M en el adaptador (20,2 M LoRA r=32 + 14,7 M proyector); modelo base Qwen3-Embedding-0.6B de 0,6 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT / LoRA, `adapter.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se compone de dos partes: un módulo LoRA con rango 32 (20,2 M de parámetros) aplicado sobre el modelo base Qwen/Qwen3-Embedding-0.6B, que produce embeddings de 1024 dimensiones con pooling del último token, y un proyector MLP de 1024 a 4096 dimensiones (14,7 M de parámetros) que mapea esos embeddings al espacio de 4096 dimensiones esperado por el codificador Llama-3-8B del sistema Kimodo. El total es de 34,9 M de parámetros entrenables.

El adaptador se destila a partir de McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp y mntp-supervised, es decir, se alinean las representaciones del encoder pequeño con las del encoder grande original. El conjunto de entrenamiento consta de 288 000 prompts de texto procedentes de HumanML3D, Motion-X++, COCO Captions, All-NLI, ShareGPT4V y Wikipedia. No se menciona el uso de RLHF ni DPO; el procedimiento descrito es de destilación supervisada de representaciones.

## Capacidades

- Codificación de texto para generación de movimiento 3D (text-to-motion) en el sistema Kimodo de NVIDIA.
- Recuperación texto-movimiento (text-motion retrieval) con métricas TMR (R@1, R@5, R@10) equivalentes al codificador Llama-3-8B original.
- Sustitución directa (drop-in replacement) del codificador de texto de Kimodo sin reentrenar el modelo generativo congelado nvidia/Kimodo-SOMA-RP-v1.2.
- Generación de secuencias de movimiento a partir de prompts en lenguaje natural (por ejemplo, 120 fotogramas en el ejemplo de la model card).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Generación de animaciones 3D en GPUs de consumo: al reducir la VRAM total del pipeline a 2,43 GB, el sistema Kimodo puede ejecutarse en tarjetas como RTX 3060 o RTX 4060, donde el codificador Llama-3-8B de 17,2 GB no cabe.
- Prototipado rápido de text-to-motion en portátiles o estaciones sin GPU de datacenter: la descarga del codificador baja de 16,1 GB a 1,27 GB, lo que facilita pruebas locales y despliegues en entornos con ancho de banda limitado.
- Integración en pipelines de investigación sobre HumanML3D o Motion-X++: el adaptador mantiene R@1 y R@5 idénticos al codificador oficial, por lo que sirve para reproducir experimentos de recuperación texto-movimiento con menos recursos.
- Servicios de generación de movimiento bajo demanda: un backend que reciba prompts de texto y devuelva secuencias de movimiento puede servir más instancias por GPU al reducir el peso del codificador de texto.
- Evaluación comparativa de codificadores de texto destilados: el adaptador es un caso de estudio de destilación de un encoder de 8B a uno de 0,6B con proyector, útil para medir la pérdida de calidad (similitud de movimiento del 90,46% y MPJPE de 0,232 m).
- Despliegue en entornos con restricciones de memoria (edge, contenedores con límite de VRAM): el pipeline completo cabe en 2,43 GB, lo que permite ejecutarlo en instancias pequeñas de cloud o en dispositivos con GPU integrada de gama alta.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Kimodo-SOMA-RP-v1.2 con 64 prompts reservados:

| Metrica | Llama-3-8B (oficial) | Qwen3-0.6B Adapter |
|---|---|---|
| VRAM total (encoder + Kimodo) | ~17,2 GB | 2,43 GB |
| Tamano de descarga del encoder | ~16,1 GB | ~1,27 GB (67 MB adaptador + 1,2 GB base Qwen) |
| TMR Text-Motion Similarity | 0,8329 | 0,8226 (98,8%) |
| TMR R@1 | 67,2% | 67,2% |
| TMR R@5 | 93,8% | 93,8% |
| TMR R@10 | 96,9% | 95,3% |
| Rango mediano de recuperacion | 1,0 | 1,0 |
| Similitud de movimiento vs. Llama | 1,0000 | 0,9046 (MPJPE 0,232 m) |

## Requisitos de hardware

- VRAM estimada para inferencia: 2,43 GB en total para el pipeline completo (encoder Qwen3-0.6B + adaptador + Kimodo-SOMA-RP-v1.2), frente a ~17,2 GB con el codificador Llama-3-8B.
- GPU recomendadas: cualquier GPU con al menos ~3 GB de VRAM libre; el ejemplo de la model card usa `device="cuda"`. No se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: sí, con 2,43 GB de VRAM total es compatible con tarjetas de gama media y de entrada con 4 GB o más (por ejemplo, RTX 3050, RTX 3060, RTX 4060).
- Opciones de despliegue: el ejemplo oficial usa PyTorch con `transformers`, `peft` y `safetensors` mediante `QwenKimodoEncoder.from_pretrained(...)` y `kimodo.model.load_model(...)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros del encoder | VRAM total del pipeline | Tamano de descarga | TMR R@1 / R@5 | Licencia |
|---|---|---|---|---|---|
| Llama-3-8B (codificador oficial de Kimodo) | 8 B | ~17,2 GB | ~16,1 GB | 67,2% / 93,8% | no disponible en la informacion |
| Qwen3-0.6B Adapter (este modelo) | 0,6 B + 34,9 M adaptador | 2,43 GB | ~1,27 GB | 67,2% / 93,8% | Apache 2.0 |
| McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp (fuente de destilacion) | 8 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La similitud de movimiento frente al codificador Llama-3-8B original es del 90,46% (MPJPE de 0,232 m), por lo que la generación no es idéntica al sistema oficial.
- TMR R@10 baja del 96,9% al 95,3%, lo que indica una ligera pérdida en recuperación de menor precisión.
- Los benchmarks se han evaluado sobre 64 prompts reservados de Kimodo-SOMA-RP-v1.2; no hay datos publicados sobre otros conjuntos o dominios.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de descripciones de movimiento.
- El adaptador está pensado para funcionar con el modelo congelado nvidia/Kimodo-SOMA-RP-v1.2; no se documenta su uso con otras versiones de Kimodo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Embedding-0.6B y el modelo Kimodo tienen sus propias condiciones que deben verificarse por separado.
- No se documentan requisitos de cuantización ni formatos alternativos (GGUF, etc.) para el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ubaada/kimodo-qwen3-0.6b-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo Kimodo congelado: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Fuente de destilacion: https://huggingface.co/McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
