# WaveCut/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

WaveCut/DeepSeek-V4.1-Flash-1214-GGUF es un repositorio de componentes GGUF derivados de deepseek-ai/DeepSeek-V4.1-Flash-1214, el modelo multimodal de DeepSeek con licencia MIT. No contiene el modelo de texto completo: reúne las tres piezas auxiliares que un GGUF de texto de este modelo necesita para funcionar en llama.cpp, es decir, la tabla Engram de n-gramas, el drafter DSpark de decodificación especulativa y la torre de visión.

El repositorio suma 259,4 GB y declara 196.613.849.600 parámetros en los metadatos del Hub, correspondientes al modelo base completo, no a los componentes empaquetados. La tabla Engram en IQ4_NL ocupa 110,60 GB, el drafter DSpark en Q8_0 ocupa 7,98 GB y la torre de visión en BF16 ocupa 0,97 GB. Los tres se convirtieron con llama.cpp en revisión 8108c1f4.

Su relevancia es práctica: permite reproducir en llama.cpp el esquema de cuantización empleado por Unsloth e ISTA-DASLab en sus builds de 1017, sin depender de los shards propietarios de otros repositorios. Los idiomas soportados no están declarados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con tabla Engram de n-gramas y drafter DSpark (decodificacion especulativa); detalles internos del modelo base no disponibles |
| Parametros totales | 196.613.849.600 (metadatos del Hub, referidos al modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (tabla Engram), Q8_0 (drafter DSpark), BF16 (torre de vision); expertos enrutados del drafter en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio distribuye únicamente componentes de apoyo de un modelo base de DeepSeek con arquitectura etiquetada como deepseek_v41 y pipeline image-text-to-text. La tabla Engram corresponde al tensor per_layer_token_embd.weight, una tabla de n-gramas por capa que se cuantiza a IQ4_NL sin matriz de importancia. El drafter DSpark es un modelo auxiliar de decodificación especulativa con matrices Q8_0 y expertos enrutados en MXFP4, según el mapa de tipos por tensor tomado del GGUF de Unsloth. La torre de visión se entrega en BF16.

La conversión se realizó con convert_hf_to_gguf.py en la revisión 8108c1f4 de llama.cpp (commit b74d3900), escribiendo las filas FP8 de la tabla como BF16 exacto y conservando los expertos enrutados del drafter como MXFP4. La cuantización de la tabla se hizo con llama-quantize y tipo IQ4_NL; la del drafter, con --allow-requantize y el mapa de tipos por tensor. No se dispone de datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: dependen del modelo de texto que se combine con estos componentes, no incluido en el repositorio.
- Visión: la torre mmproj en BF16 habilita entrada de imágenes en el pipeline image-text-to-text.
- Decodificación especulativa: el drafter DSpark acelera la inferencia; en la verificación del autor se aceptó el 74,5 % de los tokens redactados, con 3,83 tokens por ronda.
- Memoria de n-gramas: la tabla Engram aporta el mecanismo per_layer_token_embd del modelo base.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Despliegue local con llama.cpp: combinar estos tres GGUF con un GGUF de texto del mismo modelo base para ejecutar inferencia multimodal en local sin depender de los shards de otros repositorios.
- Aceleración de inferencia en GPU de consumo: usar el drafter DSpark Q8_0 junto con el modelo de texto para reducir la latencia de generación en una RTX 4090, con las cifras de aceptación reportadas por el autor.
- Reproducción de cuantizaciones: reutilizar el mapa de tipos por tensor del drafter (recipe/dspark-Q8_0.tensor-types.txt) para reconstruir el mismo esquema Q8_0 con MXFP4 en expertos enrutados.
- Validación de artefactos: comparar la tabla Engram IQ4_NL con las filas de otros builds (por ejemplo, el shard IQ2_XXS de Atomic Chat) para verificar consistencia byte a byte.
- Integración de visión en pipelines de texto: añadir el mmproj BF16 a un servidor llama.cpp para tareas de descripción de imágenes, como la verificación del autor con una imagen de prueba.
- Investigación sobre decodificación especulativa: medir tasas de aceptación y tokens por ronda del drafter DSpark en distintos modelos de texto compatibles.
- Empaquetado de distribuciones GGUF: usar estos componentes como base para generar artefactos NInfer o builds propias con tipos de cuantización alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la verificación del autor en una RTX 4090: 74,5 % de tokens redactados aceptados y 3,83 tokens por ronda con DSpark, además de una descripción correcta de una imagen de prueba.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo completo; los componentes suman 119,55 GB (110,60 GB de tabla Engram IQ4_NL, 7,98 GB de drafter Q8_0 y 0,97 GB de torre de visión BF16).
- GPU recomendadas: el autor verificó los componentes en una RTX 4090; para el modelo de texto completo se requiere hardware de mayor capacidad, no especificado.
- GPU de consumo: los componentes por separado caben en GPUs de consumo de gama alta, pero el conjunto con un modelo de texto de 196.613.849.600 parámetros no cabe en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp (conversión y cuantización con convert_hf_to_gguf.py y llama-quantize); NInfer para artefactos empaquetados; vLLM, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles, salvo la tasa de aceptación del drafter (74,5 %, 3,83 tokens por ronda).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Contenido | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-1214-GGUF | 196.613.849.600 (modelo base) | no disponible | MIT | Tabla Engram IQ4_NL, drafter DSpark Q8_0, mmproj BF16 | Repositorio GGUF, 259,4 GB |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | Shards propios de Engram, mmproj y DSpark | Repositorio GGUF |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | no disponible | GGUF completos (texto y componentes) | Repositorio GGUF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 196.613.849.600 | no disponible | MIT | Pesos originales del modelo base | Hugging Face |

La diferencia clave es que este repositorio solo aporta los componentes auxiliares en los formatos de Unsloth e ISTA-DASLab (tabla IQ4_NL sin matriz de importancia y drafter Q8_0), mientras que los otros incluyen también el modelo de texto o shards propios.

## Limitaciones y advertencias

- El repositorio no contiene el modelo de texto: sin un GGUF de texto compatible del mismo modelo base, los componentes no son utilizables por sí solos.
- La tabla Engram IQ4_NL se cuantizó sin matriz de importancia, lo que puede degradar la calidad frente a cuantizaciones con imatrix.
- El drafter DSpark requiere --allow-requantize porque sus expertos enrutados ya están en MXFP4 en el GGUF BF16.
- No hay datos declarados de idiomas soportados, contexto, sesgos ni riesgo de alucinación.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar la procedencia y las condiciones de los componentes derivados de terceros (mapa de tipos de Unsloth).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- El tamaño total de 259,4 GB y los 196.613.849.600 parámetros del modelo base implican requisitos de almacenamiento y memoria elevados para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de referencia de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- GGUF de Unsloth (build 1017): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Artefacto NInfer del autor: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
