# zjwan461/Qwen3.8-27B-GSQ-RCO-NInfer

## Resumen

Qwen3.8-27B-GSQ-RCO-NInfer es un artefacto de inferencia multimodal derivado de la familia Qwen3.8-27B, publicado por el usuario zjwan461 y basado en la cuantización GGUF de ISTA-DASLab. El repositorio no redistribuye pesos en formato estándar (safetensors, GGUF o similar), sino en el contenedor propietario `.ninfer` (v3) del motor NInfer, un motor de inferencia en C++/CUDA orientado a GPU única. Cada archivo agrupa en un solo contenedor el backbone de texto, la torre de visión, la cabeza de borrador NextN y una cabeza de propuesta indexada de 131 072 filas.

El modelo resuelve el despliegue de un modelo de 27 000 millones de parámetros con capacidades de visión en GPUs de consumo mediante cuantización mixta de 2,56 a 3,50 bits por peso, reduciendo el peso en disco a entre 9,55 GiB y 12,73 GiB. Es relevante ahora porque demuestra que un modelo multimodal de ese tamaño puede ejecutarse en tarjetas de 12 GiB (el autor cita explícitamente la RTX 5060 Ti) combinando cuantización agresiva con decodificación especulativa mediante cabeza MTP y un vocabulario reducido para el borrador.

La advertencia principal es que los artefactos solo funcionan con el fork `zjwan461/ninfer-windows` 0.8.0 o superior; ni transformers, ni llama.cpp, ni vLLM, ni sglang pueden leerlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 64 capas: 48 capas GDN (gated delta network) y 16 capas de atención completa; 24 cabezas Q, 4 cabezas KV, head_dim 256. Torre de visión de 27 capas con merger. Cabeza MTP NextN y cabeza de propuesta indexada |
| Parametros totales | 27B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor nominal; los ejemplos usan `--max-context 4096` y `--max-context 8192`, y el autor indica que las variantes más pequeñas liberan 2,4-3,2 GiB para contexto más largo |
| Tipos de cuantizacion | IQ3_S (3,50 bits/peso), IQ3_XXS (3,06 bits/peso), IQ2_S (2,56 bits/peso); tensores de texto con bloques GGUF originales incluyendo IQ1_S e IQ1_M; tabla de tokens requantizada a q6_g64_fp16; proyección de salida GDN a q5_g64_fp16; torre de visión Q8/Q4/Q5; cabeza MTP en Q6_K; cabeza de propuesta en q4_g64_fp16 |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor nativo del motor NInfer v3); no compatible con GGUF, safetensors ni otros formatos |

Tamaños de archivo por variante:

| Archivo | Bits/peso | Bytes | Tamaño |
|---|---:|---:|---:|
| IQ3_S | 3,50 | 13 674 133 760 | 12,73 GiB |
| IQ3_XXS | 3,06 | 11 092 470 016 | 10,33 GiB |
| IQ2_S | 2,56 | 10 257 623 296 | 9,55 GiB |

## Arquitectura y entrenamiento

El backbone de texto tiene 64 capas con una mezcla de 48 capas GDN (gated delta network, una variante de atención lineal con estado recurrente) y 16 capas de atención completa, con 24 cabezas de consulta, 4 cabezas KV y dimensión de cabeza 256. Esta composición híbrida reduce el coste de atención en contextos largos al mantener solo una fracción de capas con atención cuadrática. La torre de visión tiene 27 capas más un merger, con proyecciones cuantizadas a Q8/Q4/Q5 y normas y sesgos del merger en BF16.

El sistema incluye dos cabezas auxiliares para decodificación especulativa: una cabeza MTP NextN (un bloque más la cabeza compartida, en bloques Q6_K) y una cabeza de propuesta indexada con 131 072 filas (frente a las 248 320 filas del vocabulario completo), almacenada en q4_g64_fp16. El flag `--lm-head-draft` restringe la predicción del borrador a esa cabeza reducida mientras el modelo objetivo verifica contra el vocabulario completo.

No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. La conversión conserva los bloques GGUF originales, con dos excepciones impuestas por el motor: la tabla de tokens se requantiza a q6_g64_fp16 y la proyección de salida GDN a q5_g64_fp16, reordenando las columnas de entrada del orden por cabezas de llama.cpp al orden agrupado que consume el motor. Los pares gate/up que comparten tipo de bloque se fusionan en un padre único.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas no especificados en la información).
- Entrada multimodal: texto, imagen y vídeo mediante archivos de mensajes con el flag `--vision`.
- Razonamiento con modo thinking, desactivable con `--no-thinking`.
- Decodificación especulativa mediante cabeza MTP NextN y cabeza de propuesta indexada (`--spec mtp --draft-tokens 2`).
- Generación de código (el ejemplo de la model card es una función Python que fusiona dos listas ordenadas).
- Procesamiento de prompts largos con contexto configurable por flag.
- No se menciona soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Asistente de código en estación de trabajo local: con 9,55-12,73 GiB de pesos y decodificación especulativa MTP, el modelo puede generar funciones y fragmentos de código en una GPU de consumo de 12 GiB, sin depender de servicios en la nube.
- Análisis de imágenes en local: la torre de visión integrada en el mismo contenedor permite describir imágenes, responder preguntas sobre capturas o extraer texto de documentos escaneados con `--vision` y un archivo de mensajes JSON.
- Procesamiento de vídeo de corta duración: el pipeline `image-text-to-text` con soporte de vídeo permite resumir clips o extraer eventos en flujos de trabajo offline.
- Evaluación de cuantizaciones en investigación: las tres variantes (IQ3_S, IQ3_XXS, IQ2_S) permiten medir la degradación de calidad frente al ahorro de memoria en una misma GPU, con informes de conversión por tensor en `conversion-*.json`.
- Despliegue en entornos Windows con CUDA: el motor `ninfer-serve.exe` permite exponer el modelo como servicio local en máquinas Windows con CUDA 13.x, útil en entornos sin acceso a Linux.
- Prototipado de decodificación especulativa: la combinación de cabeza MTP y cabeza de propuesta indexada sirve para estudiar el equilibrio entre memoria dedicada al borrador (0,33 GiB) y contexto disponible.
- Razonamiento multimodal con contexto largo: en la variante IQ2_S, los 3,2 GiB liberados respecto a IQ3_S permiten ampliar `--max-context` para tareas que combinan imagen y texto extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado es relativo: mientras la decodificación esté limitada por ancho de banda de memoria, las tres variantes rinden aproximadamente en proporción 1,00 : 1,23 : 1,33 para IQ3_S : IQ3_XXS : IQ2_S, ratios que siguen los tamaños de archivo. El autor advierte que la ganancia de `--lm-head-draft` en un trunk de 12 GiB es de unos pocos por ciento como máximo, a cambio de 0,33 GiB de pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,55 GiB (IQ2_S), 10,33 GiB (IQ3_XXS) y 12,73 GiB (IQ3_S) solo en pesos; hay que sumar el contexto KV y las activaciones, por lo que las variantes pequeñas son las únicas viables en tarjetas de 12 GiB con contexto apreciable.
- GPU recomendadas: el autor cita explícitamente la RTX 5060 Ti (12 GiB) como objetivo; el motor es de GPU única, por lo que no hay soporte multi-GPU documentado.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GiB o más con las variantes IQ3_XXS e IQ2_S; IQ3_S requiere margen adicional para contexto.
- Opciones de despliegue: exclusivamente `ninfer.exe` y `ninfer-serve.exe` del fork `zjwan461/ninfer-windows` 0.8.0 o superior, compilado con CMake, MSVC 2022 y CUDA 13.x, o descargando los binarios precompilados de sus releases. No hay soporte en vLLM, llama.cpp, Ollama, TGI, transformers ni sglang.
- Latencia y throughput: no disponibles; solo se indica que la decodificación está limitada por ancho de banda y que el prefill de las variantes con más tensores IQ1_M (IQ3_XXS e IQ2_S) usa la ruta de dequantización y GEMM en BF16, por lo que conviene medirlo antes de elegir variante para prompts largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GSQ-RCO-NInfer (este) | 27B | no disponible (flags de 4K-8K en ejemplos) | `.ninfer` | Apache 2.0 | Solo motor NInfer fork Windows |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF (base) | 27B | no disponible | GGUF | Apache 2.0 (según este repo) | Runtimes GGUF (llama.cpp y compatibles) |
| Qwen3.8-27B (modelo original) | 27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, licencia y compatibilidad de runtime. La diferencia clave frente al GGUF base es el contenedor `.ninfer`, que integra visión, MTP y cabeza de propuesta en un único archivo, a cambio de perder compatibilidad con cualquier otro motor.

## Limitaciones y advertencias

- Dependencia total del motor: los archivos `.ninfer` no pueden cargarse con transformers, safetensors, sglang, llama.cpp ni vLLM. Sin el fork `zjwan461/ninfer-windows` 0.8.0 o superior los archivos son inservibles, y el NInfer upstream no tiene la ruta de bloques GGUF necesaria.
- Plataforma restringida: el motor está orientado a Windows con MSVC 2022 y CUDA 13.x; no se documenta soporte para Linux ni para otras APIs de GPU.
- GPU única: no hay soporte multi-GPU documentado, lo que limita el contexto disponible en tarjetas de 12 GiB.
- Calidad degradada en las variantes pequeñas: el autor indica que IQ2_S tiene un coste de calidad claramente visible y que IQ3_XXS tiene un coste pequeño; solo IQ3_S se presenta como la opción de mayor calidad.
- Prefill potencialmente más lento en IQ3_XXS e IQ2_S por la mayor proporción de tensores IQ1_M que usan la ruta de dequantización y GEMM en BF16.
- Riesgo de alucinación: no se documenta ninguna evaluación de fiabilidad ni de sesgos; al ser una cuantización de 2,56-3,50 bits, la degradación puede afectar especialmente a tareas sensibles a precisión.
- Idiomas soportados no especificados: no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base original no se detalla en la información disponible y conviene verificarla antes de producción.
- Repositorio pequeño (647 descargas, 0 likes) y de autor individual, sin afiliación con Alibaba ni con ISTA-DASLab; el soporte y la continuidad del fork no están garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjwan461/Qwen3.8-27B-GSQ-RCO-NInfer
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- Fork de NInfer para Windows: https://github.com/zjwan461/ninfer-windows
- Binarios precompilados: https://github.com/zjwan461/ninfer-windows/releases
