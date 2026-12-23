# wren6991/Ling-3.2-Air-oQ5e

## Resumen

Ling-3.2-Air-oQ5e es una cuantización de precisión mixta de 5 bits del modelo inclusionAI/Ling-3.2-air, producida por el usuario wren6991 con la herramienta oQ de oMLX (v0.8.9). No es un modelo nuevo: es un derivado del modelo padre en el que la arquitectura, los pesos y el tokenizador permanecen sin cambios, y solo se modifica el formato de almacenamiento de los pesos lineales. El resultado es un checkpoint MLX de 81,728 GiB en disco (87,8 GB de repositorio) que comprime un original FP8 de aproximadamente 120 GB manteniendo 124.848B de pesos lógicos con una media efectiva de 5,623 bits por peso.

El modelo base es un MoE híbrido con torre de visión (`BailingMoeV3VLForConditionalGeneration`, arquitectura `bailing_moe_v3_vl`): 42 capas de texto (2 densas y 40 MoE), 512 expertos enrutados con 8 activos por token, 1 experto compartido, dimensión oculta 2560, 32 cabezas, vocabulario de 157.184 tokens y una ventana de contexto máxima de 262.144 tokens. La torre de visión es un encoder estilo Qwen3-VL de 27 capas con dimensión oculta 1152 y salida de 4608.

Su relevancia práctica es de despliegue: permite ejecutar un modelo multimodal de más de 124.000 millones de parámetros lógicos en entornos Apple Silicon mediante MLX, con un ahorro de aproximadamente un 30% de almacenamiento frente al checkpoint FP8 de origen y con overrides selectivos a 8 bits en las capas más sensibles (atención, router MoE, expertos compartidos, embeddings y `lm_head`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `BailingMoeV3VLForConditionalGeneration` (`bailing_moe_v3_vl`), MoE híbrido con torre de visión |
| Parámetros totales | 124.848B lógicos (124.414B en el modelo de lenguaje + 0.434B en visión) |
| Parámetros activos | 8 expertos enrutados de 512 + 1 experto compartido (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Affine 5-bit grupo 64 (base), affine 8-bit grupo 64/128 (overrides), BF16 (tensores no cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo padre) |
| Formato de pesos | MLX safetensors con entradas de cuantización por capa en `config.json` |

## Arquitectura y entrenamiento

El modelo padre es un transformer MoE híbrido con atención lineal y torre de visión. La parte de texto consta de 42 capas: las dos primeras son MLP densos y las 40 restantes son capas MoE con 512 expertos enrutados, de los cuales se activan 8 por token, más un experto compartido. La dimensión oculta es 2560 con 32 cabezas de atención, vocabulario de 157.184 tokens y contexto máximo de 262.144 tokens. La torre de visión es un encoder de 27 capas estilo Qwen3-VL con dimensión oculta 1152 y dimensión de salida 4608. El checkpoint original incluía una capa MTP (`model.layers.42.*`), que fue eliminada durante la cuantización normalizando `num_nextn_predict_layers` a 0.

El proceso de cuantización se realizó con el cuantizador streaming `quantize_oq_streaming` de oMLX en nivel oQ5e (5 bits base con cuantización ponderada por imatrix, oQe). Se partió del checkpoint FP8 (E4M3) de inclusionAI/Ling-3.2-air (~120 GB) y se calibró con 128 muestras de 512 tokens, transmitidas capa a capa sin cargar el modelo completo. Se instrumentaron 573 módulos (439 Linear, 14 MultiLinear, 120 SwitchLinear) y se recogieron 566 entradas de imatrix con cobertura del 100% de expertos. La sensibilidad se midió por capa sobre los pesos reales del checkpoint FP8, y se aplicó un refit LSQ ponderado por imatrix sobre 559 tensores con una reducción de error Hessiano de aproximadamente el 9,3%. Solo se cuantizan los tensores `.weight` con dos o más dimensiones; sesgos, normas y otros tensores no-peso pasan en bfloat16. El router MoE (`mlp.gate.weight`), los sesgos, las normas y el encoder de visión no se cuantizan.

El reparto de bytes resultante es: 120.796B de pesos en affine 5-bit grupo 64 (77,344 GiB, 5,50 bits/peso efectivos), 3.380B en affine 8-bit grupo 64 (3,345 GiB, 8,50 bits/peso), 0.236B en affine 8-bit grupo 128 (0,227 GiB, 8,25 bits/peso) y 0.436B en BF16 (0,813 GiB, 16 bits/peso). Los overrides a 8 bits cubren 455 entradas: 287 proyecciones de atención, 120 expertos compartidos, 40 proyecciones de gate del router MoE, 6 proyecciones MLP densas de las dos primeras capas, `lm_head` y `model.word_embeddings`.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala con 262.144 tokens de contexto.
- Procesamiento multimodal: la torre de visión de 27 capas permite entrada de imágenes junto con texto.
- Codificación y matemáticas: capacidades esperables de un modelo de su escala, aunque no se han publicado benchmarks en la información disponible.
- Soporte multilingüe: no confirmado en la información disponible (el vocabulario de 157.184 tokens sugiere cobertura amplia, pero no hay lista de idiomas).
- Tool calling y function calling: no documentado en la model card.
- Modo de razonamiento extendido y agentes multi-paso: no documentado en la model card.
- Capacidad de predicción multi-token (MTP): la capa MTP del checkpoint original fue eliminada en esta cuantización, por lo que no está disponible.
- Ejecución en Apple Silicon mediante MLX (oMLX o mlx-lm).

## Casos de uso

- Despliegue local en Apple Silicon de un modelo multimodal de gran escala: con 81,7 GiB en disco y cuantización de 5 bits, es viable en equipos Mac con memoria unificada de 128 GB o superior, usando oMLX o mlx-lm, sin depender de GPU NVIDIA.
- Asistentes de documento largo con imágenes: la ventana de 262.144 tokens permite procesar informes extensos, contratos o manuales técnicos junto con capturas y diagramas en una sola pasada.
- Análisis de documentación técnica y código: el contexto de 262K tokens permite cargar repositorios completos o especificaciones extensas y hacer preguntas sobre ellos.
- Investigación y evaluación de cuantizaciones: este checkpoint sirve como referencia para estudiar el impacto de la cuantización mixta 5-bit/8-bit con imatrix en un MoE de 124B, comparando su calidad frente al FP8 original.
- Prototipado de pipelines de visión-lenguaje: la torre de visión estilo Qwen3-VL permite integrar el modelo en flujos de extracción de información de imágenes (facturas, formularios, capturas) en entornos locales.
- Generación de texto y resumen en entornos con restricciones de memoria: la reducción de ~120 GB a 81,7 GiB hace posible ejecutar el modelo en máquinas donde el checkpoint FP8 no cabría.
- Fine-tuning y experimentación con MLX: al ser un layout estándar de MLX safetensors con entradas de cuantización por capa en `config.json`, se puede cargar y adaptar con el ecosistema mlx-lm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el checkpoint ocupa 81,728 GiB en disco; en memoria se necesita al menos esa cantidad más overhead de activaciones y KV cache. Para un contexto de 262.144 tokens el KV cache añade una cantidad significativa adicional (no cuantificada en la información disponible).
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (M-series con memoria unificada). No hay soporte documentado para GPU NVIDIA en esta información.
- Cabe en consumer GPU: no en GPUs consumer con 24 GB o 48 GB; requiere equipos Apple con 128 GB o más de memoria unificada.
- Opciones de despliegue: oMLX (v0.8.9 o superior) y mlx-lm. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-Air-oQ5e (este) | 124.848B lógicos (MoE, 8 activos de 512) | 262.144 | MIT | MLX safetensors 5-bit mixto | Hugging Face, 0 descargas |
| inclusionAI/Ling-3.2-air (padre, FP8) | 124.848B lógicos | 262.144 | MIT | FP8 (E4M3), ~120 GB | Hugging Face |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo documentado en la información es el modelo padre inclusionAI/Ling-3.2-air en FP8, del que este checkpoint es un derivado cuantizado. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un derivado del modelo padre, hereda los sesgos de este.
- Riesgo de alucinación: no cuantificado; la cuantización a 5 bits puede degradar la precisión respecto al FP8 original, aunque el refit LSQ con imatrix reduce el error Hessiano en ~9,3%.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto máximo es de 262.144 tokens, pero el KV cache a esa longitud puede exceder la memoria disponible en muchos equipos.
- Restricciones de licencia: MIT, permite uso comercial con atribución; heredada del modelo padre.
- La capa MTP del checkpoint original fue eliminada, por lo que no se dispone de decodificación especulativa multi-token nativa.
- El modelo está en formato MLX, por lo que no es directamente ejecutable en entornos CUDA sin conversión.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria publicada.
- El recuento de parámetros no está verificado por la plataforma; los datos de tamaño provienen de la model card del autor.
- La cuantización se calibró con 128 muestras de 512 tokens; una calibración más amplia podría mejorar la fidelidad en dominios específicos.

## Enlaces

- Hugging Face: https://huggingface.co/wren6991/Ling-3.2-Air-oQ5e
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
