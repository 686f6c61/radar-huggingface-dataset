# Xylolabs/granite-3.0-8b-base-MLX-4bit

## Resumen
`Xylolabs/granite-3.0-8b-base-MLX-4bit` es una cuantización a 4 bits en formato MLX del modelo base `ibm-granite/granite-3.0-8b-base` de IBM, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-lm`. El modelo original es un transformer decoder-only denso de 8.000 millones de parámetros orientado a generación de texto en inglés, con una ventana de contexto de 32.000 tokens según la documentación del autor de la cuantización.

El aporte de esta ficha no está en el modelo base, sino en la cuantización: el repositorio ocupa 5,99 GB (frente a los 8,68 GB de la variante 8-bit de la misma casa) gracias a un esquema mixto de precisión 4/6/8 bits con cuantización affine de grupo 64 y normas, escalas y sesgos en BF16. Según la model card, la KL media frente a la referencia BF16 en WikiText-2 es de 0,024944 con un 92,05 % de coincidencia top-1, lo que permite ejecutar un modelo de 8B en MacBook Air o Mac mini con 16 GB de memoria unificada.

Es relevante ahora porque el ecosistema MLX está creciendo como alternativa local a llama.cpp en hardware Apple, y esta cuantización ofrece un compromiso medido y explícito entre tamaño (5,99 GB) y fidelidad (92 % top-1), con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base `ibm-granite/granite-3.0-8b-base`) |
| Parámetros totales | 8.000 millones (según el nombre del modelo base; recuento sin verificar en esta ficha) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (según la tabla de hardware de la model card) |
| Tipos de cuantización | 4-bit MLX, esquema mixto 4/6/8 bits, cuantización affine con grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`) |
| Tamaño del repositorio | 5,99 GB |
| Descargas / likes | 269 descargas, 0 likes |
| Modelo base | `ibm-granite/granite-3.0-8b-base` (`4fad7f8a`) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del modelo base de IBM Granite 3.0 de 8B: un transformer decoder-only denso con atención multi-cabeza estándar y aproximadamente 8.000 millones de parámetros. Los detalles concretos de capas, dimensión de embeddings, número de cabezas y datos de entrenamiento (tokens totales, composición del corpus, si hubo RLHF o DPO) no están recogidos en la información disponible y deben consultarse en la model card del modelo base.

La innovación de esta publicación está en el proceso de cuantización: Xylolabs aplica un esquema mixto de precisión 4/6/8 bits con cuantización affine de grupo 64, manteniendo las normas, escalas y sesgos en BF16 para reducir el error de acumulación. El autor acompaña la publicación con una evaluación de fidelidad frente a la referencia BF16 (KL media y coincidencia top-1 en WikiText-2 y en prosa retenida), lo que permite comparar el coste de la compresión. No se han publicado datos sobre el entrenamiento original del modelo base ni sobre si la cuantización se aplicó con GPTQ, OBS u otro método fuera de lo indicado en la model card.

## Capacidades
- Generación de texto a partir de un prompt, en modo "base" (sin ajuste de instrucciones ni plantilla de chat).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada (el modelo es base, sin ajuste de instrucciones, por lo que no se espera soporte nativo).
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card no describe ningún modo de razonamiento ni formateo estructurado.
- Capacidad de visión o audio: no disponible.
- Modo "thinking": no soportado (modelo base).
- Ejecución local en Apple Silicon mediante `mlx-lm`, incluida la generación con el CLI `mlx_lm.generate`.

## Casos de uso
- Generación de texto local en MacBook Air o Mac mini de 16 GB: el modelo cabe con 5,99 GB de pesos y 32K de contexto en una máquina sin GPU dedicada, ideal para prototipado y experimentos de PLN en portátil.
- Completado de texto y extracción de entidades en documentos ingleses: al ser un modelo base encaja en tareas de fill-in-the-blank y completado condicional, no en diálogo.
- Investigación sobre cuantización: comparar la variante 4-bit (KL 0,0249, top-1 92,05 %) con la 8-bit (KL 0,0008, top-1 98,28 %) para estudiar el impacto de la precisión en la perplejidad y la calidad de generación.
- Evaluación de model serving en MLX: medir latencia y throughput de un 8B contra alternativas GGUF en infraestructura Apple con memoria unificada de 16-128 GB.
- Fine-tuning continuado en Apple Silicon: partir de los pesos cuantizados o del original para tareas específicas con LoRA, verificando previamente la viabilidad del proceso en MLX.
- Integración en pipelines de generación condicional (traducción, resumen, clasificación) donde no se requiere ajuste por instrucciones y el coste de inferencia en nube no está justificado.
- Benchmark interno de fidelidad post-cuantización: usar las métricas de KL y top-1 del autor para validar cuantizaciones propias y tomar decisiones de precisión.

## Benchmarks y rendimiento
El autor publica métricas de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa retenida. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixto, g=64, BF16 auxiliares) | 5,99 GB | 0,024944 | 92,05 % | 0,020731 | 91,77 % |
| Xylolabs MLX 8-bit | 8,68 GB | 0,0008088 | 98,28 % | 0,0009477 | 98,11 % |

## Requisitos de hardware
- VRAM/memoria unificada estimada: 5,99 GB de pesos; con overhead de activaciones y KV cache, 6-8 GB en inferencia a contexto moderado; la model card confirma ejecución con 32K de contexto en equipos desde 16 GB de memoria unificada.
- Macs soportan el modelo: MacBook Air y Mac mini de 16 GB (con 32K), MacBook Pro y Mac mini de 24, 36, 48 y 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB (según la tabla del autor).
- GPU dedicadas: no aplica; el formato MLX está orientado a Apple Silicon. No se indica compatibilidad con CUDA.
- Cabe en consumer GPU/equipo: sí, en Apple Silicon desde 16 GB unificados; en GPUs NVIDIA consumer habría que reconvertir los pesos a otro formato (GGUF, safetensors) y cuantizar de nuevo.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`), y los flujos descritos en el Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---:|---|---|---|
| Xylolabs/granite-3.0-8b-base-MLX-4bit | Cuantización 4-bit MLX (4/6/8 mixto) | 8B | 32K | Apache 2.0 | MLX safetensors | Disponible, 269 descargas |
| ibm-granite/granite-3.0-8b-base | Modelo base original BF16 | 8B | No disponible en esta ficha | Apache 2.0 | safetensors | Disponible |
| Xylolabs/granite-3.0-8b-base-MLX-8bit | Cuantización 8-bit MLX | 8B | No disponible | Apache 2.0 | MLX safetensors | 8,68 GB, KL 0,0008, top-1 98,28 % |

Se desconocen otras cuantizaciones equivalentes (GGUF o GPTQ) del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias
- Al ser un modelo base sin ajuste de instrucciones, no sigue instrucciones ni mantiene formatos conversacionales; el usuario debe construir las plantillas de prompt.
- La cuantización 4-bit introduce un error medible: KL 0,024944 y top-1 del 92,05 % en WikiText-2; en tareas sensibles a la perplejidad conviene evaluar la variante 8-bit (KL 0,0008).
- El esquema de cuantización es mixto 4/6/8 bits con grupo 64 en auxiliares BF16; no es estándar y puede no ser compatible con cargadores MLX genéricos sin ajustes.
- El modelo está haciendo uso de una cuantización de terceros (Xylolabs) sobre pesos de IBM; los fallos de fidelidad provienen de la compresión y no del modelo base.
- La model card no declara idiomas soportados; no asuma multilingüismo sin verificarlo en el modelo base.
- Los sesgos heredados del modelo base no están documentados en la información disponible; en producción conviene añadir filtros de contenido.
- Riesgo de alucinación: no evaluado en la información proporcionada; al ser un modelo base, la generación no está alineada y puede producir contenido plausible pero incorrecto.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribución y distribución del aviso de licencia; no hay restricciones de campo de uso indicadas.
- No se indican requisitos de hardware para GPUs NVIDIA; el formato MLX está limitado a Apple Silicon para su ejecución directa.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
