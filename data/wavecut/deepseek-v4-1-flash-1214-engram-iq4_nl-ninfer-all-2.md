# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all

## Resumen

Este artefacto es la tabla Engram del modelo DeepSeek-V4.1-Flash-1214 convertida a un formato propietario denominado NInfer v3, publicada por el usuario WaveCut y destinada exclusivamente a NInfer-all, un fork del motor de inferencia NInfer mantenido por el propio autor. No se trata de un modelo completo: es un componente de memoria N-gram (Engram) que contiene las filas de lookup referenciadas por los bloques 1 y 14 del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214.

El archivo empaqueta las dos tablas Engram del modelo (384.006.168 filas del bloque 1 y 384.016.682 del bloque 14, en total 768.022.850 filas de 256 valores, equivalentes a unos 196,6 mil millones de parámetros) cuantizadas a IQ4_NL con llama.cpp. Su función es permitir que las conversiones de DeepSeek-V4.1-Flash-1214 publicadas sin tabla puedan leer sus filas desde este archivo.

Es relevante ahora porque DeepSeek reentrenó las tablas Engram para la versión 1214 y cada modelo identifica su tabla mediante el SHA-256 de las filas, de modo que NInfer rechaza tablas de la versión 1017. La licencia declarada es MIT y el artefacto acumula 145.059 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de tabla Engram (memoria N-gram) para un modelo base transformer; no es un modelo ejecutable completo |
| Parametros totales | 196,6 mil millones de parametros en la tabla Engram (768.022.850 filas x 256 valores); parametros del modelo base: no disponible |
| Parametros activos | No aplica (artefacto de tabla; datos de activos del modelo base: no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (bloques de 144 bytes por fila, sin matriz de importancia); conversion previa a bf16 con `convert_hf_to_gguf.py --ple-only` |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (`.ninfer`), archivo unico `DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-ninfer-v3.ninfer` de 110.940.717.600 bytes (103,32 GiB); el origen intermedio fue GGUF |

## Arquitectura y entrenamiento

El artefacto corresponde a las tablas Engram del modelo DeepSeek-V4.1-Flash-1214. Los bloques Engram del modelo (bloques 1 y 14) añaden filas de su propia tabla: los n-gramas de 2, 3 y 4 tokens que terminan en una posición, con hash por cabeza, direccionan 24 filas por token en cada bloque. El archivo unifica ambas tablas en un solo componente `engram`, que registra los bloques, sus recuentos de filas, el formato y el SHA-256 de las filas (`7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`).

La cuantización se realizó con llama.cpp en el commit `b74d39007`: primero `convert_hf_to_gguf.py --ple-only --outtype bf16` y después `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl ... IQ4_NL`, sin matriz de importancia. Las tablas fueron reentrenadas por DeepSeek para la versión 1214, y NInfer identifica cada tabla por el SHA-256 de las filas, por lo que rechaza la tabla de la versión 1017 (que tiene la misma forma y constantes de hash). El perfil de filas calientes (hot-row profile, 345 MB para `--ngram-residency ram-hot`) se hereda de la tabla 1017: prioriza las filas según los n-gramas de tokens que las direccionan, calculados solo a partir de texto. No se dispone del detalle del entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), que es anterior a esta conversión.

## Capacidades

- Almacenamiento y recuperación de asociaciones N-gram (2, 3 y 4-gramas) por hash de cabeza para los bloques 1 y 14 del modelo DeepSeek-V4.1-Flash-1214.
- Residencia por bloques calientes (`--ngram-residency ram-hot`) para optimizar el acceso a las filas más direccionadas, con un perfil de 345 MB.
- Compatibilidad verificada mediante SHA-256 de las filas, que impide confundir la tabla 1214 con la 1017.
- No proporciona generación autónoma: requiere un modelo base DeepSeek-V4.1-Flash-1214 convertido a NInfer v3 y el motor NInfer-all (rama `master` de iamwavecut/ninfer-all).
- Capacidades de tool calling, agentes, multilingüismo, visión o razonamiento: dependen del modelo base y no están documentadas en la información disponible.
- No se documentan etiquetas think, modo de razonamiento ni capacidades multimodales específicas de este artefacto.

## Casos de uso

- Despliegue completo de DeepSeek-V4.1-Flash-1214 en NInfer-all: el archivo se carga como componente `engram` junto a una conversión del modelo base (por ejemplo, las variantes GSQ-RCO IQ1_M, IQ2_XXS o Uncensored GSQ-RCO IQ2_XXS enlazadas) para que los bloques 1 y 14 dispongan de sus filas de memoria N-gram.
- Inferencia de bajo presupuesto de memoria con cuantización agresiva: al combinarse con conversiones IQ1_M o IQ2_XXS del modelo base, este artefacto IQ4_NL aporta las filas Engram en bloques de 144 bytes por fila, permitiendo ejecutar el modelo en GPUs con poca VRAM a costa de la precisión de la tabla.
- Investigación sobre memoria N-gram en LLMs: la tabla y su perfil de filas calientes permiten analizar qué n-gramas se direccionan y con qué frecuencia, útil para estudiar el papel de las memorias Engram en tareas de recuperación factual.
- Reproducción de resultados del modelo 1214: el SHA-256 de las filas registrado en el componente `engram` facilita verificar que una conversión emplea la tabla correspondiente a la versión 1214 y no la 1017.
- Servicio de inferencia en contenedor: el artículo se distribuye con la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta), lo que permite empaquetar el componente en pipelines de despliegue contenerizados.
- Auditoría de integridad de artefactos cuantizados: los archivos `SHA256SUMS`, `NOTICE` y `LICENSE` junto al informe de conversión permiten validar la provenance de la cuantización IQ4_NL y rastrear el commit de llama.cpp utilizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/tamaño en disco: el archivo `.ninfer` ocupa 103,32 GiB (110.940.717.600 bytes); el perfil de filas calientes añade 345 MB en el modo `--ngram-residency ram-hot`.
- GPU recomendadas: no disponibles; el artefacto se ejecuta mediante NInfer-all, con imágenes Docker para CUDA 13.4 y CUDA 12.9 (esta última para arquitecturas Pascal y Volta).
- GPU de consumo: no disponible la confirmación de ejecución en consumer GPU; el tamaño de 103,32 GiB y las dependencias de CUDA indican requisitos de memoria muy elevados.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all, instalable desde GitHub Releases o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`). Las compilaciones estándar de NInfer no pueden leerlo, y el formato `gguf_*` de este modelo solo existe en esa línea de desarrollo; llamas, vLLM, Ollama y TGI no están soportados según la documentación.
- Latencia y throughput: no disponibles.
- Financiación: el autor indica que paga los alquileres de GPU de NInfer-all de su bolsillo y busca patrocinadores a largo plazo.

## Comparativa con modelos similares

| Modelo/artefacto | Naturaleza | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL (este) | Tabla Engram IQ4_NL para NInfer-all | 103,32 GiB | MIT | Hugging Face (WaveCut) |
| DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all (tabla 1017) | Tabla Engram IQ4_NL de la versión 1017, filas de ISTA-DASLab | 103 GiB aproximadamente (no confirmado) | no disponible | Hugging Face (WaveCut); rechazada por NInfer junto al modelo 1214 |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_M NInfer-all | Conversión del modelo completo en IQ1_M | no disponible | no disponible | Hugging Face (WaveCut) |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS NInfer-all | Conversión del modelo completo en IQ2_XXS | no disponible | no disponible | Hugging Face (WaveCut) |

Las comparaciones de parámetros, contexto y rendimiento frente al modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo contiene la tabla Engram; sin un modelo base convertido a NInfer v3 y sin NInfer-all no puede ejecutarse.
- Compatibilidad restringida: las compilaciones estándar de NInfer, y por extensión herramientas como llama.cpp, vLLM, Ollama o TGI según la documentación, no leen este artefacto (los formatos `gguf_*` de esta familia solo existen en la línea NInfer-all).
- Riesgo de confusión de versión: NInfer rechaza la tabla 1017 si se empareja con el modelo 1214, pero el perfil de filas calientes se tomó de la tabla 1017, una discrepancia potencial en el comportamiento de residencia aunque el hash de filas sea el correcto.
- Cuantización agresiva: la tabla IQ4_NL se generó sin matriz de importancia, lo que puede introducir pérdida de precisión en las asociaciones N-gram; no se publican métricas que cuantifiquen el impacto.
- Sesgos y alucinación: dependen del modelo base y de las tablas Engram; no hay información sobre sesgos, idiomas ni tasas de alucinación de este artefacto.
- Licencia MIT declarada por el autor de la conversión; las condiciones de la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no están disponibles en la información proporcionada y conviene verificarlas antes de uso comercial.
- Descargas y popularidad: 145.059 descargas y solo 2 likes; no hay señales de validación comunitaria extensa del artefacto.
- Mantenimiento: el proyecto depende de un único mantenedor que declara no poder costear indefinidamente los alquileres de GPU, riesgo de continuidad para producción.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer (upstream): https://github.com/Neroued/ninfer
- Commit de llama.cpp usado en la cuantización: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Conversión asociada GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Conversión asociada GSQ-RCO IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Conversión Uncensored GSQ-RCO IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- Contacto para patrocinio: https://selit.ski/#contact
