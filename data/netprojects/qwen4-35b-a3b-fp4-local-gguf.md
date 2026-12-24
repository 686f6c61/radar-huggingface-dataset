# netprojects/Qwen4-35B-A3B-FP4-Local-GGUF

## Resumen

Qwen4-35B-A3B-FP4-Local-GGUF es una conversión a GGUF de 4 bits del checkpoint cuantizado FP4-Local que NVIDIA publicó a partir de Qwen4-35B-A3B, el modelo de mezcla de expertos (MoE) multimodal de Qwen (Alibaba) para texto e imágenes. Lo mantiene el usuario netprojects (Paris Michalas) y está pensado para ejecutarse en llama.cpp, con soporte experimental del tipo de tensor NVFP4.

El modelo original tiene 35 000 millones de parámetros con 3 000 millones activos por token, una tabla de embeddings de n-gramas de gran tamaño, una cabeza de predicción multi-token (MTP) y una ventana de contexto de hasta 1 048 576 tokens. NVIDIA generó los pesos de 4 bits para sus GPU Blackwell mediante destilación con conciencia de cuantización, de modo que el checkpoint FP4 replica el rendimiento del modelo BF16 original.

Esta versión GGUF conserva los valores NVFP4 tal cual y almacena las partes originalmente MXFP8 (atención, expertos compartidos y cabeza de salida) como Q8_0, lo que da un archivo de 34,1 GB más un proyector de imágenes de 0,9 GB. Es relevante porque permite probar localmente un modelo MoE multimodal de 35B con contexto de un millón de tokens en hardware de consumo, sin GPU Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imagen) con predicción multi-token (MTP) y tabla de embeddings de n-gramas |
| Parametros totales | 35B (56 376 752 769 según metadatos del Hub, incluyendo embeddings y cabezas) |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 1 048 576 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y tabla de n-gramas), Q8_0 (atención, expertos compartidos, cabeza de salida); proyector visual BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo principal 34,1 GB + `mmproj` de 0,9 GB |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token, diseñado para procesar texto e imágenes. Incluye una tabla de embeddings de n-gramas de gran tamaño (almacenada en NVFP4 en esta conversión) y una cabeza de predicción multi-token que permite usar decodificación especulativa nativa para acelerar la generación. La atención, los expertos compartidos y la cabeza de salida se almacenan en Q8_0 porque en el checkpoint de NVIDIA estaban en MXFP8.

El checkpoint base lo entrenó NVIDIA mediante destilación con conciencia de cuantización a partir de Qwen/Qwen4-35B-A3B (revisión `849378c8`), buscando igualar el rendimiento del modelo BF16 tras cuantizar a FP4. Esta conversión a GGUF se hizo con llama.cpp en el commit `868803eb50d0` y un parche de conversión incluido en el repositorio (`llama.cpp-nvfp4-ple.patch`); el proyector de imágenes se reconstruyó a partir de los pesos BF16 de visión originales de Qwen. No se detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (etiquetas think) que el autor verificó en llama-server.
- Comprensión de imágenes: es un modelo image-text-to-text, con preguntas sobre imágenes mediante el archivo `mmproj`.
- Llamadas a herramientas (tool calling / function calling), probadas por el autor en llama-server.
- Resolución de problemas matemáticos de nivel escolar: 49 de 50 aciertos en GSM8K con el modo de pensamiento desactivado.
- Razonamiento científico y de nivel avanzado (GPQA Diamond, SciCode) y tareas agénticas de terminal (Terminal-Bench 2.1), según las métricas publicadas por NVIDIA para el checkpoint base.
- Capacidades multilingües: no detalladas en la información disponible.
- Contexto extenso de hasta 1 048 576 tokens, útil para documentos o repositorios largos.
- Modo conversacional (`endpoints_compatible`, etiqueta `conversational`).

## Casos de uso

- Asistente de documentación técnica con contexto muy largo: cargar repositorios o manuales completos (hasta 1M de tokens) y hacer preguntas cruzadas entre documentos, aprovechando el contexto extendido y la decodificación especulativa del MTP.
- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de productos junto con texto, y gestionar conversaciones multi-turno con llamadas a herramientas para consultar sistemas internos.
- Desarrollo de software asistido: el soporte de tool calling y los resultados de Terminal-Bench 2.1 (84,27) lo hacen adecuado para agentes de terminal que ejecutan comandos, leen salida y corrigen errores en varios pasos.
- Análisis de documentos con imágenes: facturas, informes con gráficos o papers con figuras donde se requiere extraer datos y razonar sobre ellos en una sola pasada, sin fragmentar el contexto.
- Inferencia local en equipos de trabajo: al ser un GGUF de 34,1 GB que corre en llama.cpp, se puede desplegar en un portátil con suficiente memoria unificada (MacBook Pro M5 Max) para prototipos y demos sin enviar datos a la nube.
- Resolución de problemas matemáticos y científicos asistida: útil en entornos educativos o de I+D para verificar cálculos y razonamientos paso a paso, con el modo de pensamiento activado o desactivado según necesidad.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye el parche de conversión y las verificaciones realizadas, lo que sirve como referencia para validar exNVFP4 en llama.cpp frente a otros formatos.

## Benchmarks y rendimiento

Resultados publicados por NVIDIA para el checkpoint base (el autor de la conversión GGUF no los ha reproducido). No se dispone de resultados de benchmarks de esta versión GGUF concreta.

| Pesos | GPQA Diamond | IFBench | MMMU-Pro | SciCode | AA-LCR | Terminal-Bench 2.1 |
|---|---|---|---|---|---|---|
| Original (BF16) | 86,53 | 51,90 | 73,66 | 45,58 | 82,41 | 83,71 |
| NVIDIA FP4-Local | 85,77 | 53,21 | 72,68 | 45,97 | 82,81 | 84,27 |

Verificación propia del autor en GGUF: 49/50 en GSM8K con el modo de pensamiento desactivado.

Velocidad medida por el autor en un MacBook Pro M5 Max con Metal (23 de diciembre de 2026): 84 tokens por segundo de salida y 2 327 tokens por segundo de prefill para un prompt de 2 048 tokens.

## Requisitos de hardware

- VRAM/memoria estimada: alrededor de 35 GB para pesos (34,1 GB del modelo + 0,9 GB del proyector), más el espacio de la caché KV; con contexto de 32K el consumo total conviene planificarlo por encima de 40 GB de memoria unificada o VRAM.
- GPU recomendadas: GPU Blackwell (B100/B200/RTX 50) para aprovechar el tipo NVFP4 de forma nativa; en práctica el autor lo probó en Apple Silicon (MacBook Pro M5 Max, Metal), donde funciona el tensor NVFP4.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090) ni en 32 GB enteros; requiere una GPU o configuración con 48 GB o más, o memoria unificada de Apple Silicon de 48 GB o superior.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte NVFP4 y Qwen4 (commit `868803eb50d0`), con `--jinja` para plantillas de chat y `-c` para fijar el contexto. Existe también una versión MLX publicada por el mismo autor. No se confirma compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: 84 tok/s de generación y 2 327 tok/s de prefill en un M5 Max con prompt de 2 048 tokens. En GPU Blackwell se espera mayor rendimiento por el uso nativo de NVFP4, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros (activos) | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 35B (3B) | 1 048 576 | GPQA 86,53; IFBench 51,90; MMMU-Pro 73,66 | Apache-2.0 | Hugging Face (Qwen) |
| nvidia/Qwen4-35B-A3B-FP4-Local | 35B (3B) | 1 048 576 | GPQA 85,77; IFBench 53,21; MMMU-Pro 72,68 | Apache-2.0 | Hugging Face (NVIDIA), formato FP4/MXFP8 para Blackwell |
| netprojects/Qwen4-35B-A3B-FP4-Local-GGUF (este) | 35B (3B) | 1 048 576 (configurable en llama.cpp) | Mismos resultados heredados de NVIDIA; 49/50 en GSM8K en GGUF | Apache-2.0 | Hugging Face (GGUF, 34,1 GB) |
| netprojects/Qwen4-35B-A3B-FP4-Local-MLX | 35B (3B) | 1 048 576 | No disponible | Apache-2.0 | Hugging Face (MLX) |

No hay en la información disponible datos de otros modelos de la misma categoría con los que comparar de forma independiente.

## Limitaciones y advertencias

- Requiere una versión reciente de llama.cpp con soporte de tensor NVFP4 y de Qwen4; versiones anteriores no cargarán el archivo correctamente.
- El archivo pesa 34,1 GB: no cabe en GPU de consumo de 24 GB ni en configuraciones de memoria unificada de 32 GB.
- El autor no ha reproducido los benchmarks de NVIDIA; las cifras de GPQA Diamond, IFBench, MMMU-Pro, SciCode, AA-LCR y Terminal-Bench 2.1 corresponden al checkpoint FP4-Local de NVIDIA, no a esta conversión GGUF.
- Los pesos están cuantizados a 4 bits (NVFP4) y 8 bits (Q8_0): puede haber pérdida de precisión frente al BF16 original en tareas muy sensibles, aunque NVIDIA reporta valores muy próximos.
- Es una conversión no oficial: el autor no está afiliado a NVIDIA, Alibaba Group ni al equipo Qwen.
- No se detalla la lista de idiomas soportados; conviene validar el rendimiento en castellano antes de uso en producción.
- El modelo base es un MoE multimodal con modo de pensamiento: se recomienda evaluar el riesgo de alucinación y el coste de tokens del modo de pensamiento en tareas críticas.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el archivo `NOTICE` con los cambios realizados.
- Las cifras de velocidad (84 tok/s, 2 327 tok/s) corresponden a un MacBook Pro M5 Max y no son extrapolables a otros hardwares.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-FP4-Local-GGUF
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión MLX del mismo autor: https://huggingface.co/netprojects/Qwen4-35B-A3B-FP4-Local-MLX
- Web del autor: https://netprojects.com
