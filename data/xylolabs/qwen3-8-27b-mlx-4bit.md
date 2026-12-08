# Xylolabs/Qwen3.8-27B-MLX-4bit

## Resumen

Qwen3.8-27B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs y convertida al formato MLX para su uso con la libreria `mlx-lm` sobre hardware Apple Silicon. El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`) y cuenta con 26.895.993.856 parametros (aproximadamente 27B), lo que lo situa en la gama media-alta de modelos densos de proposito general. El repositorio ocupa 15,2 GB y los pesos se distribuyen en safetensors cuantizados a 4 bits.

La conversion es exclusivamente de texto: el autor elimina explicitamente la torre de vision y la capa MTP (multi-token prediction) del modelo original, por lo que esta variante no hereda capacidades multimodales ni decodificacion especulativa nativa. El modelo conserva el modo de razonamiento por defecto (thinking mode), que puede desactivarse mediante configuracion de la plantilla de chat. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las obligaciones de atribucion.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 27B en equipos con memoria unificada de 32-36 GB, como un Mac Studio M5 Max con GPU de 32 nucleos, manteniendo una fidelidad respecto a los pesos BF16 del 92,2% en top-1 sobre WikiText-2. Es, por tanto, una opcion orientada a inferencia local en el ecosistema Apple, no a despliegues en GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`); sin torre de vision ni capa MTP en esta conversion |
| Parametros totales | 26.895.993.856 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K segun hardware y cuantizacion; 147K en 4-bit con 36 GB unificados |
| Tipos de cuantizacion | 4 bits (esta variante); el autor publica tambien 3, 6 y 8 bits, y una version GGUF Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors cuantizados, formato MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 con aproximadamente 27B parametros. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron fases de RLHF o DPO; esa informacion corresponde al modelo original Qwen/Qwen3.8-27B y no se reproduce en esta ficha. La innovacion tecnica documentada por el autor de la cuantizacion es el pipeline de conversion a MLX con cuantizacion de 4 bits, que preserva la fidelidad respecto a BF16 con una divergencia KL media de 0,0244 en WikiText-2 y un acuerdo top-1 del 92,245%.

La conversion elimina dos componentes del modelo original: la torre de vision y la capa MTP. La primera implica que esta variante no procesa imagenes; la segunda, que no dispone de decodificacion multi-token especulativa integrada. El modelo conserva el modo de razonamiento por defecto (etiquetas think), desactivable mediante `--chat-template-config '{"enable_thinking": false}'`. No se documentan en la informacion disponible detalles sobre atencion lineal, ventanas deslizantes ni otras variantes arquitectonicas del base.

## Capacidades

- Generacion de texto conversacional y de proposito general en modo texto.
- Razonamiento multi-paso con modo thinking activado por defecto; desactivable para respuestas directas.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3.5, sin benchmarks publicados en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta conversion.
- Capacidades de agente y razonamiento multi-paso: heredadas del base, no verificadas en esta variante.
- Capacidades multilingues: no disponibles en la model card.
- Vision: no soportada (torre de vision eliminada en la conversion).
- Decodificacion especulativa MTP: no disponible (capa MTP eliminada).

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un modelo de 27B en un Mac Studio M5 Max con 36 GB de memoria unificada usando `mlx-lm`, con contexto de hasta 147K tokens en 4 bits. Adecuado para desarrolladores que trabajan sin GPU dedicada.
- Asistente de codigo en el portatil o sobremesa: con 15,1 GB de pesos, el modelo cabe en equipos Apple con 32 GB o mas, permitiendo autocompletado, explicacion y refactorizacion de codigo sin conexion.
- Procesamiento de documentos largos: el contexto de 147K en 4 bits permite analizar contratos, informes o bases de codigo extensas en una sola pasada, con la fidelidad de cuantizacion documentada (92,1% top-1 en held-out).
- Prototipado de agentes conversacionales: el modo thinking por defecto favorece tareas de razonamiento encadenado; la desactivacion del thinking permite respuestas de baja latencia en chat interactivo.
- Analisis y resumen de corpus tecnicos: util para investigadores que necesitan resumir papers o documentacion extensa en local, sin enviar datos a la nube.
- Educacion y experimentacion: al ser Apache 2.0 y ejecutable en hardware de consumo Apple, sirve para docencia y experimentacion con modelos de 27B sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizaciones: el autor publica versiones 3, 4, 6 y 8 bits con metricas KL y top-1, lo que permite medir el compromiso precision/memoria en pipelines de investigacion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a los pesos BF16 del modelo original (KL divergence y acuerdo top-1), no benchmarks de tareas estandar como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 15,133 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% |
| MLX 8-bit | 28,580 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% |
| MLX 6-bit | 21,856 GB | 0,001938 | 97,304% | 0,005080 | 97,804% | 0,003460 | 97,755% |
| GGUF Q4_K_M (referencia) | 16,564 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% |
| MLX 3-bit | 13,401 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria para inferencia: 15,1 GB de pesos en 4 bits; reservar margen para KV cache segun contexto.
- Hardware objetivo: Apple Silicon con memoria unificada. La tabla del autor recomienda Mac Studio M5 Max (32 nucleos GPU, 36 GB) para 4 bits con contexto de 147K.
- GPU NVIDIA: no soportado de forma nativa por `mlx-lm`; requiere conversion a otro formato (GGUF o safetensors estandar) para vLLM, TGI o llama.cpp.
- Cabe en consumer GPU Apple: si, en equipos con 32 GB unificados o mas. En GPUs NVIDIA consumer (RTX 4090, 24 GB) requeriria conversion y cuantizacion adicional.
- Despliegue: `mlx-lm==0.32.2` (comandos `mlx_lm.generate` y `mlx_lm.chat`). Para alternativas en NVIDIA, usar la version GGUF del mismo autor con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-4bit | ~27B | 147K (36 GB) / 256K (64 GB+) | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.8-27B-MLX-8bit | ~27B | 80K-256K segun memoria | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.8-27B-GGUF (Q4_K_M) | ~27B | No disponible | GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27B | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face |

Las alternativas de otros fabricantes en el rango 27B-32B no se detallan en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Sin capacidades de vision: la torre de vision fue eliminada en la conversion; no procesa imagenes.
- Sin decodificacion MTP: la capa de multi-token prediction no esta incluida, por lo que no se beneficia de esa aceleracion.
- Fidelidad limitada en 4 bits: 92,2% de acuerdo top-1 en WikiText-2 frente a BF16; para tareas sensibles a la precision, considerar 6 u 8 bits.
- Contexto dependiente del hardware: 147K con 36 GB unificados; alcanzar 256K requiere 64 GB o mas.
- Idiomas soportados no documentados en esta ficha; verificar en la model card del base Qwen/Qwen3.8-27B.
- Riesgo de alucinacion: inherente a modelos generativos; no se documentan mitigaciones especificas en esta conversion.
- Sesgos: no documentados en la informacion disponible; heredados del dataset del modelo base.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y conservacion del aviso; revisar `NOTICE` del repositorio.
- Solo texto: no apto para pipelines multimodales.
- Dependencia de `mlx-lm==0.32.2`: version fijada por el autor; otras versiones pueden no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
