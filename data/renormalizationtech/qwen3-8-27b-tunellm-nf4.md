# RenormalizationTech/Qwen3.8-27B-tuneLLM-NF4

## Resumen

Qwen3.8-27B-tuneLLM-NF4 es una cuantización de 4 bits en formato NF4 (NormalFloat4 de bitsandbytes) del modelo Qwen/Qwen3.8-27B, publicada por RenormalizationTech como parte de su proyecto tuneLLM. El paquete es una extracción solo-texto: excluye los componentes de visión y MTP (multi-token prediction) del modelo original y conserva únicamente la torre de texto, con pesos almacenados en 17.653.667.512 bytes (17,7 GB). No incluye adaptadores de tarea, adaptadores fusionados ni steering de activaciones.

El modelo base pertenece a la familia Qwen3.5 (clase `Qwen3_5ForCausalLM`), con 26.895.998.464 parámetros totales (~26,9 mil millones) en el checkpoint cuantizado. La relevancia de esta ficha es doble: por un lado, ofrece una vía práctica para ejecutar un modelo de ~27B en una sola GPU de 48 GB (RTX A6000) con cuantización NF4 nativa de Hugging Face; por otro, el autor documenta de forma inusualmente explícita el alcance y las limitaciones de su propia evaluación, incluyendo un fallo de equivalencia numérica no resuelto.

La licencia es Apache 2.0, heredada del modelo upstream, lo que permite uso comercial. El autor publica además artefactos de procedencia (`evaluation.json`, `verification.json`, `provenance`) con hashes y comandos de reproducción, y advierte que el modelo puede producir afirmaciones científicas no respaldadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, clase `Qwen3_5ForCausalLM`); componentes de visión y MTP excluidos en este paquete |
| Parametros totales | 26.895.998.464 (~26,9B) en el checkpoint cuantizado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NF4 (bitsandbytes, 4 bits) nativa; el autor publica tambien GGUF Q4_K_M y BF16 GGUF como referencias de medicion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,7 GB); existen variantes GGUF publicadas por el autor para pruebas |
| Revision upstream fijada | `37561816e66b5b9153b1b64c10968c18c1e6f4a0` |
| Entorno de referencia | PyTorch 2.12.0+cu130, Transformers 5.23.0, bitsandbytes 0.49.2, PEFT 0.21.0, Accelerate 1.12.0 |
| Hardware de evaluacion | RTX A6000 48 GB (una GPU por brazo NF4/Q4; dos GPU para la referencia BF16 GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, orientado a generación de texto conversacional. El paquete distribuido por RenormalizationTech no entrena ni afina el modelo: aplica una extracción solo-texto (eliminando visión y MTP), excluye esos componentes del grafo y cuantiza los pesos restantes a NF4 con bitsandbytes. La model card es explícita en que no hay adaptador de tarea, adaptador fusionado ni steering de activaciones, y en que los pesos guardados ya están cuantizados, por lo que no deben recuantizarse.

En el plano técnico, el autor documenta que la ruta NF4 de Hugging Face utiliza los kernels de referencia de PyTorch para GDN y convolución causal, sin instalar los paquetes optimizados FLA/causal-conv. También advierte que la preparación PEFT convierte los módulos en coma flotante a FP32 y define un runtime medido distinto, por lo que los adaptadores separados requieren esa preparación. No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla `apply_chat_template` y soporte de modo thinking desactivable (`enable_thinking=False`).
- Razonamiento de un solo turno en modo no-thinking con decodificación greedy, según el protocolo de evaluación del autor.
- Resolución de preguntas de opción múltiple estilo MMLU mediante likelihood de cuatro letras (evaluación zero-shot personalizada).
- Razonamiento aritmético y problemas matemáticos de varios pasos (evaluado con GSM8K, incluyendo variante de fallback numérico).
- Comprensión de documentos largos y respuesta a preguntas sobre texto (evaluado con QASPER en el subconjunto de desarrollo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión: explícitamente excluida en este paquete (solo texto).
- MTP (multi-token prediction): explícitamente excluido en este paquete.

## Casos de uso

- Despliegue de un LLM de ~27B en una sola GPU de 48 GB: la cuantización NF4 reduce el peso a 17,7 GB, lo que permite cargar el modelo en una RTX A6000 con margen para KV cache y contexto, sin necesidad de sharding multi-GPU.
- Evaluación comparativa de cuantizaciones: el autor publica brazos NF4 nativo, GGUF Q4_K_M y BF16 GGUF con el mismo protocolo, lo que sirve para estudiar la degradación por cuantización en tareas de MMLU, GSM8K y QASPER.
- Investigación en reproducibilidad: los artefactos `evaluation.json`, `verification.json` y los hashes de llama.cpp permiten replicar el screen y auditar la procedencia de cada peso.
- Prototipado de asistentes conversacionales de dominio científico: el modelo responde preguntas de física y matemáticas (el ejemplo de la model card es "Explain a band gap in two sentences"), adecuado para demos y pruebas de concepto con advertencia de posible alucinación científica.
- Fine-tuning ligero sobre texto: al ser un checkpoint base sin adaptador, puede servir como punto de partida para PEFT/LoRA, teniendo en cuenta que la preparación PEFT castea módulos a FP32 y cambia el runtime medido.
- Extracción de respuestas sobre documentos: el screen con QASPER sugiere uso en QA extractivo sobre pasajes largos, útil para pipelines de búsqueda aumentada siempre que se valide con un conjunto independiente.
- Benchmarking de backends (transformers/bitsandbytes vs llama.cpp): permite medir diferencias de calidad y latencia entre representaciones, con la cautela de que NF4 y Q4 difieren tanto en representación como en backend.

## Benchmarks y rendimiento

Resultados publicados por el autor en subconjuntos fijos y pequeños (batch uno, generación greedy no-thinking, tope de 512 tokens). MMLU usa likelihoods personalizados de cuatro letras en zero-shot.

| Representación en runtime | MMLU general | GSM8K fallback numérico | GSM8K estricto |
|---|---:|---:|---:|
| HF/bitsandbytes NF4 (nativo) | 30/32 | 26/32 | 26/32 |
| llama.cpp Q4_K_M | 29/32 | 27/32 | 26/32 |
| llama.cpp BF16 GGUF (referencia local) | 29/32 | 26/32 | 25/32 |

Además, el screen incluye 35 preguntas de desarrollo de QASPER (subconjunto primario de texto completo: 27 preguntas por brazo). El autor advierte que estos datos solapan fixtures de desarrollo y retención y no constituyen un benchmark final independiente. No se ejecutó una referencia BF16 en Transformers, por lo que el efecto propio de la cuantización NF4 no se aisló. El diagnóstico de equivalencia estricta de logits en caché/prefix completo de NF4 excedió la tolerancia (diferencia absoluta máxima observada de 0,125) y el fallo se conserva en la documentación. No se reclama benchmark aislado de TTFT.

## Requisitos de hardware

- VRAM estimada: los pesos NF4 ocupan 17,7 GB; con KV cache y overhead de runtime, se recomienda al menos 24 GB para contextos moderados y 48 GB para contexto largo y margen de seguridad.
- GPU recomendadas: RTX A6000 48 GB (hardware usado por el autor), A100 40/80 GB, H100 80 GB; en consumer, RTX 4090 24 GB puede ser ajustada para contextos cortos, y RTX 3090 24 GB con precaución.
- Cabe en consumer GPU: sí, en GPUs de 24 GB con contexto limitado; en 16 GB no es viable sin cuantización adicional (no recomendada por el autor).
- Opciones de despliegue: transformers + bitsandbytes (ruta nativa validada), llama.cpp con GGUF Q4_K_M (brazo medido por el autor), y potencialmente vLLM/TGI (no validado en la información disponible).
- Latencia y throughput: no disponibles de forma aislada; el autor indica que los tiempos incluyen carga del modelo y tareas registradas, con jobs concurrentes y una referencia BF16 shardeada, lo que limita las comparaciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-tuneLLM-NF4 | ~26,9B | no disponible | NF4 4-bit | Apache 2.0 | Hugging Face (83 descargas) |
| Qwen/Qwen3.8-27B (upstream) | no disponible en la informacion | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| Variante GGUF Q4_K_M del mismo autor | ~26,9B | no disponible | Q4_K_M | Apache 2.0 | Publicada por el autor |
| Referencia BF16 GGUF local | ~26,9B | no disponible | BF16 | Apache 2.0 | Artefacto de evaluacion |

No se dispone en la información proporcionada de comparaciones con modelos de otros autores (por ejemplo, otras familias de ~27B); indicar "no disponible" para esos casos.

## Limitaciones y advertencias

- El fallo de equivalencia numérica estricta en el diagnóstico de logits NF4 (diferencia máxima 0,125) sigue sin resolverse; la recarga funcional y el replay de tokens cortos no demuestran equivalencia numérica.
- El screen de evaluación es pequeño (32 ítems en MMLU y GSM8K, 35 en QASPER) y solapa fixtures de desarrollo; no es un benchmark final independiente.
- No se ejecutó una referencia BF16 en Transformers, por lo que no se aisló el efecto de la cuantización NF4 frente al modelo original.
- El modelo puede producir afirmaciones científicas no respaldadas; el screen no establece fiabilidad científica.
- Visión y MTP están excluidos: no debe esperarse capacidad multimodal ni decodificación multi-token predictiva.
- No se deben recuantizar los pesos guardados; hay que cargar la configuración de cuantización tal cual.
- La preparación PEFT castea módulos a FP32 y define un runtime distinto; los adaptadores separados requieren esa preparación y el checkpoint base no incluye adaptador.
- Idiomas soportados no documentados; el comportamiento multilingüe no está validado.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo upstream.
- El repositorio tiene solo 83 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenormalizationTech/Qwen3.8-27B-tuneLLM-NF4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto tuneLLM: https://github.com/RenormalizationTech/tuneLLM
