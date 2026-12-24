# Xylolabs/Qwen3.6-27B-NVFP4

## Resumen

Xylolabs/Qwen3.6-27B-NVFP4 es una cuantización mixta de precisión NVFP4 (W4A16) del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs con el formato `compressed-tensors` para su uso en vLLM y CUDA. El modelo base es un transformer multimodal (pipeline `image-text-to-text`) de aproximadamente 18.519.880.432 parámetros según los metadatos del Hub, con una arquitectura compatible con la familia `qwen3_5` y una ventana de contexto operativa de 32.768 tokens en la configuración de referencia proporcionada por el autor.

La cuantización reduce el peso del repositorio a 21,9 GB, lo que permite servir el modelo en una única GPU NVIDIA H200 con vLLM 0.35.0. La estrategia de precisión es selectiva: las MLP densas y las capas de atención completa usan NVFP4 con grupos de 16, la atención lineal y la `lm_head` usan FP8, y la visión, el MTP, las normas y los embeddings permanecen en BF16.

Su relevancia radica en que ofrece una pérdida de calidad muy medida respecto al BF16 original: divergencia KL media de 0,02325, concordancia top-1 del 94,35 % y perplejidad de 9,4 frente a 9,3 del BF16 en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal compatible con `qwen3_5` (atención completa + atención lineal) |
| Parametros totales | 18.519.880.432 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuración recomendada en vLLM) |
| Tipos de cuantizacion | W4A16 NVFP4 (grupos de 16) en MLP densas y atención completa; FP8 en atención lineal y `lm_head`; BF16 en visión, MTP, normas y embeddings |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen/Qwen3.6-27B, es un transformer multimodal de la familia `qwen3_5` que combina capas de atención completa con capas de atención lineal, según se deduce del esquema de cuantización descrito por el autor. La cuantización NVFP4 se aplica en formato W4A16 con grupos de 16 en las MLP densas y en las capas de atención completa, mientras que la atención lineal y la `lm_head` se cuantizan a FP8 y los módulos sensibles (visión, MTP, normas y embeddings) se mantienen en BF16. Esta mezcla persigue minimizar la degradación de calidad sin renunciar a la reducción de memoria.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO), ya que la información proporcionada no los incluye. Como innovación técnica destacable del artefacto cuantizado, el autor indica que en la actualización del 23 de diciembre de 2026 se reemplazaron los pesos para que las capas que vLLM fusiona compartan una única escala, evitando una pérdida de precisión considerable que sufrían los archivos anteriores.

## Capacidades

- Generación de texto y conversación multi-turno, con etiqueta `conversational` en el Hub.
- Procesamiento de imagen y texto (`image-text-to-text`), gracias a los módulos de visión conservados en BF16.
- Razonamiento y generación de código atribuibles al modelo base Qwen3.6-27B, aunque la información disponible no detalla benchmarks específicos.
- Soporte de cuantización compatible con vLLM para despliegue de alto rendimiento en CUDA.
- Ventana de contexto de 32.768 tokens en la configuración de servicio recomendada.
- No se confirma en la información disponible el soporte explícito de *tool calling*, agentes o modos de razonamiento adicionales.

## Casos de uso

- Servicio de chat multimodal en producción: el modelo puede atender conversaciones que combinan texto e imagen en una ventana de 32.768 tokens, desplegado con una única H200 mediante `vllm serve`.
- Asistentes con entrada de documentos escaneados: la preservación de la torre de visión en BF16 permite describir, resumir o extraer información de imágenes y capturas sin degradación adicional por cuantización.
- Evaluación de modelos en pipelines de investigación: la divergencia KL medida (0,02325 de media) frente al BF16 convierte este checkpoint en una opción para benchmarks donde prima el ahorro de VRAM sobre la fidelidad exacta.
- Despliegue de un modelo de 27B en hardware limitado: con 21,9 GB de pesos, entra en GPUs de 24-32 GB en configuraciones ajustadas y en una H200 con margen amplio para el KV cache.
- Generación de contenido multimodal por lotes: la integración con vLLM permite servirlo con batching continuo para tareas de descripción de imágenes o resúmenes a gran escala.
- Sustitución del checkpoint BF16 en entornos CUDA existentes: el formato `compressed-tensors` y la configuración documentada permiten migrar con mínimos cambios en el stack de servicio.

## Benchmarks y rendimiento

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 (base) |
|---|---:|---:|
| Tamano | 21,86 GB | No disponible |
| WikiText-2 KL | 0,02037 | Referencia |
| Chat KL | 0,02398 | Referencia |
| Held-out KL | 0,02540 | Referencia |
| Mean KL | 0,02325 | Referencia |
| Top-1 agreement | 94,35 % | Referencia |
| Respuestas correctas | 6/7 | 6/7 |
| Perplejidad WikiText-2 | 9,4 | 9,3 |
| Perplejidad held-out | 12,6 | 12,5 |

Las métricas se calcularon sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, usando las escalas de pesos que aplica vLLM 0.35.0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 21,86 GB solo para pesos; el KV cache añade memoria adicional según la longitud de contexto.
- GPU recomendada por el autor: una única NVIDIA H200 con vLLM 0.35.0.
- Compatibilidad con GPUs de consumo: no confirmada explícitamente; por tamaño de pesos podría plantearse en tarjetas de 24-32 GB con contexto reducido, pero la información disponible no lo garantiza.
- Opciones de despliegue: vLLM (recomendado, comando documentado); el autor ofrece además versiones GGUF, MLX (8/6/4/3 bits) y Tenstorrent Tensix en repositorios separados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-NVFP4 | 18.519.880.432 | 32.768 | safetensors (compressed-tensors, NVFP4/FP8/BF16) | Apache 2.0 | Mean KL 0,02325 vs BF16; 21,9 GB |
| Qwen/Qwen3.6-27B | No disponible en la informacion | No disponible | No disponible | Apache 2.0 | Modelo base BF16 de referencia |
| Xylolabs/Qwen3.6-27B-GGUF | No disponible | No disponible | GGUF | Apache 2.0 | Variante para llama.cpp |
| Xylolabs/Qwen3.6-27B-MLX-8bit | No disponible | No disponible | MLX | Apache 2.0 | Variante para Apple Silicon |

La información disponible no incluye comparativas con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible: KL media de 0,02325 y concordancia top-1 del 94,35 % respecto al BF16, con degradación de perplejidad de 0,1 puntos.
- Los archivos anteriores a la actualización del 23 de diciembre de 2026 producían una precisión considerablemente menor en vLLM; es imprescindible usar la versión actual.
- El formato NVFP4 está orientado a vLLM y CUDA; no es directamente portable a otros runtimes sin usar las versiones GGUF, MLX o Tenstorrent publicadas aparte.
- No se dispone de información sobre sesgos, riesgos de alucinación ni idiomas soportados.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales conocidas; el proyecto es independiente y no está afiliado a Tenstorrent Inc.
- Proyecto comunitario con 183 descargas y 0 likes en el momento de la consulta: el soporte y el mantenimiento no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
