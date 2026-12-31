# zenlm/zen2

## Resumen

Zen 2 (7B) es un modelo de lenguaje de pesos abiertos de tipo denso, presentado como la segunda generación de la familia Zen y distribuido en formato cuantizado de 4 bits para Apple Silicon mediante MLX. Lo publica la organización zenlm, asociada a Hanzo AI, Inc. (San Francisco) y a la Zoo Labs Foundation, y se deriva directamente del checkpoint canónico `Qwen/Qwen2.5-7B-Instruct` de Alibaba, que actúa como modelo base.

El problema que resuelve es la ejecución local eficiente de un modelo de 7B parámetros en hardware Apple: el checkpoint se ofrece cuantizado en 4 bits afines de MLX (`group_size=64`), con un peso total de 5,85 GB repartido en 4 shards `.safetensors`, frente a los aproximadamente 15 GB de un checkpoint BF16 equivalente. Es relevante ahora porque permite desplegar un modelo conversacional con ventana de contexto de 32.768 tokens en equipos con memoria unificada moderada, sin depender de GPUs dedicadas.

La arquitectura subyacente es `Qwen2ForCausalLM` (transformer denso de 28 capas y dimensión oculta de 3.584), con soporte declarado para inglés, chino y multilingüe, y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer denso, 28 capas, dimensión oculta 3.584) |
| Parámetros totales | 7B densos |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | MLX affine 4-bit (`group_size=64`) |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 5,85 GB) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Librería | mlx |
| Tamaño del repositorio | 24,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Zen 2 no es un modelo entrenado desde cero: es una cuantización del checkpoint `Qwen/Qwen2.5-7B-Instruct`, un transformer denso de tipo decoder-only con 28 capas y dimensión oculta de 3.584. La transformación aplicada consiste en cuantización afín de 4 bits para MLX con tamaño de grupo 64, lo que reduce el peso de los parámetros a 5,85 GB distribuidos en cuatro shards `.safetensors`. El repositorio ocupa 24,3 GB, un tamaño coherente con la presencia de artefactos adicionales además de los pesos cuantizados.

La model card no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas propias más allá de la cuantización. Tampoco se mencionan mecanismos como decodificación especulativa o atención lineal. Toda la información sobre el entrenamiento de Qwen2.5-7B-Instruct debe consultarse en la documentación del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas (etiqueta `multilingual`).
- Razonamiento y respuesta a instrucciones heredados del ajuste instructivo de Qwen2.5-7B-Instruct.
- Generación de código y matemáticas: capacidades propias del modelo base, no verificadas de forma independiente en esta ficha.
- Ventana de contexto de 32.768 tokens, adecuada para conversaciones multi-turno y documentos extensos.
- Ejecución local en Apple Silicon mediante `mlx-lm` o `hanzo-engine`.
- Tool calling y function calling: no documentado en la model card; debe verificarse contra las capacidades del modelo base.
- Modo de razonamiento explícito (etiquetas think): no documentado.
- Capacidades de visión o audio: no disponibles; el pipeline es únicamente `text-generation`.

## Casos de uso

- Asistente conversacional local en macOS: con `mlx-lm` o `hanzo-engine` se puede servir el modelo en un Mac con memoria unificada suficiente, gestionando diálogos multi-turno gracias a los 32.768 tokens de contexto y sin enviar datos a la nube.
- Procesamiento de documentos largos en el dispositivo: la ventana de 32k permite resumir, extraer información o responder preguntas sobre contratos, informes o artículos completos sin trocear el texto.
- Generación de código en entornos de desarrollo locales: el modelo base Qwen2.5-7B-Instruct tiene buen rendimiento en código; la versión 4-bit permite autocompletado y explicación de código en un portátil Apple sin GPU dedicada.
- Atención al cliente bilingüe inglés-chino: el soporte declarado de ambos idiomas y la etiqueta multilingüe lo hacen apto para agentes de soporte que atiendan consultas en esas lenguas.
- Prototipado rápido de aplicaciones de IA en Apple Silicon: el formato MLX y la cuantización 4-bit reducen el tiempo de carga y el consumo de memoria, lo que acelera iteraciones de desarrollo.
- Educación e investigación con presupuesto de hardware limitado: permite experimentar con un modelo de 7B en equipos de consumo, comparando el efecto de la cuantización 4-bit frente al checkpoint BF16 original.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, encaja en escenarios donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes, ni comparaciones cuantitativas con el checkpoint BF16 del modelo base.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 5,85 GB solo para los pesos en 4-bit; hay que sumar la caché KV para el contexto. Con 32.768 tokens de contexto la caché puede añadir varios GB, por lo que se recomienda al menos 8-16 GB de memoria unificada según la longitud de las secuencias.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4), dado que el formato es MLX. No es directamente ejecutable en GPUs NVIDIA o AMD con este formato.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple con memoria unificada de 16 GB o más; en 8 GB es ajustado si se usan contextos largos.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine serve --model zenlm/zen2`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con estos pesos MLX.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 2 (7B) MLX 4-bit | 7B densos | 32.768 | MLX affine 4-bit, `group_size=64` | Apache 2.0 | Hugging Face (zenlm/zen2), 485 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B densos | 32.768 | BF16 original y múltiples cuantizaciones de la comunidad | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Qwen2.5-7B-Instruct en GGUF (comunidad) | 7B densos | 32.768 | GGUF Q4_K_M y similares | Apache 2.0 | Hugging Face, ejecutable con llama.cpp/Ollama |

Zen 2 es funcionalmente una variante cuantizada del primero, orientada exclusivamente a MLX. Frente a las versiones GGUF de la comunidad, la diferencia principal es el ecosistema de ejecución (Apple MLX frente a llama.cpp) y no la arquitectura ni el contexto. No hay datos de benchmarks propios que permitan comparar el rendimiento de la cuantización de Zen 2 frente a otras cuantizaciones 4-bit del mismo modelo base.

## Limitaciones y advertencias

- Al ser una cuantización 4-bit, es esperable una degradación de calidad frente al checkpoint BF16 original, especialmente en tareas de razonamiento y matemáticas; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación: inherente a los modelos de 7B; no hay datos específicos de evaluación para esta versión.
- Sesgos conocidos: no documentados en la model card; los sesgos del modelo base Qwen2.5-7B-Instruct se heredan sin cambios.
- Limitaciones de idioma: el soporte declarado se centra en inglés y chino; el rendimiento en castellano no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución al modelo base (`Qwen/Qwen2.5-7B-Instruct`) según el archivo NOTICE del repositorio.
- Compatibilidad restringida: los pesos están en formato MLX, por lo que no se pueden cargar directamente en frameworks como PyTorch, vLLM o llama.cpp sin conversión.
- El tamaño del repositorio (24,3 GB) es muy superior al de los pesos cuantizados (5,85 GB); conviene revisar qué artefactos adicionales contiene antes de descargarlo.
- El recuento de parámetros no está verificado por la plataforma; los datos de arquitectura provienen de la model card del autor.
- El modelo se publica con 0 likes y 485 descargas; no hay evidencia pública de validación independiente de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia: https://huggingface.co/zenlm/zen2/raw/main/LICENSE
- NOTICE con atribución: https://huggingface.co/zenlm/zen2/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
