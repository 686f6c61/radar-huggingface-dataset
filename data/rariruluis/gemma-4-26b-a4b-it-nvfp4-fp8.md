# rariruluis/gemma-4-26B-A4B-it-NVFP4-FP8

## Resumen

`rariruluis/gemma-4-26B-A4B-it-NVFP4-FP8` es una conversión comunitaria en precisión mixta del modelo Gemma 4 26B A4B IT de Google, tomando como punto de partida el checkpoint cuantizado de NVIDIA (`nvidia/Gemma-4-26B-A4B-NVFP4`). Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, orientado a tareas de imagen-texto a texto con soporte de tool calling. La conversión redistribuye la precisión para encajar en hardware de consumo profesional: 15,45 GiB de pesos repartidos en 30 shards `safetensors`.

La relevancia de esta variante radica en que permite servir el contexto completo de 262.144 tokens en una única NVIDIA DGX Spark (GB10) con vLLM 0.35.0, usando una caché KV FP8 de 4 GiB. La combinación de expertos en NVFP4, capas densas en FP8 E4M3 y capas críticas en BF16 reduce el uso de memoria sin necesidad de reentrenamiento ni de dataset de calibración adicional, lo que la convierte en una opción práctica para despliegues con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (30 capas decoder, 128 expertos, top-8 enrutados más MLP compartido) |
| Parámetros totales | 26B (aproximado, según nomenclatura del modelo) |
| Parámetros activos | ~4B (A4B en el nombre) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | NVFP4 (expertos enrutados), FP8 E4M3 (atención, MLP compartido, encoder de visión), BF16 (router, embeddings, LM head, normalización); KV cache FP8 en runtime |
| Idiomas soportados | No disponible (la model card muestra pruebas en japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (30 shards, 15,45 GiB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 30 capas decoder. Cada capa enruta cada token a 8 de 128 expertos y ejecuta además un MLP compartido. Cinco capas de atención leen el contexto completo, mientras que las otras 25 utilizan una ventana deslizante de 1.024 tokens, lo que mantiene la caché KV reducida incluso con contextos de 262.144 tokens. El checkpoint original es de Google; la variante aquí descrita parte del checkpoint de NVIDIA ModelOpt (`a19cfe00`), que ya incluía los expertos cuantizados en NVFP4 con grupos de 16 y escalas de bloque FP8.

La conversión de `rariruluis` preserva los pesos empaquetados de los expertos y transforma las escalas externas a la convención recíproca de `compressed-tensors`; para los 6 de 3.840 pares que diferían, se usa la escala mayor y se ajustan las escalas de bloque FP8. Además, NVIDIA Model Optimizer 0.49.0 convirtió 396 matrices lineales adicionales de BF16 a FP8 E4M3 usando el valor absoluto máximo por canal de salida, sin datos de calibración ni entrenamiento adicional. El tokenizer, chat template, ajustes de generación y configuración del procesador se mantienen sin cambios respecto al checkpoint de NVIDIA. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional en múltiples turnos.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), incluyendo identificación de imágenes.
- Soporte de tool calling y function calling, con parser específico `gemma4` en vLLM.
- Modo de razonamiento opcional (etiquetas think), activable o desactivable mediante `enable_thinking`.
- Capacidades multilingües (la model card incluye pruebas en japonés; no se especifica lista de idiomas).
- Contexto largo de hasta 262.144 tokens con reutilización de prefijo y checkpoints periódicos cada 8.192 tokens.
- Compatible con agentes y razonamiento multi-paso a través de tool calling.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, permitiendo mantener historiales extensos y documentos de referencia en una sola sesión sin truncar.
- Generación de código en producción: el soporte de tool calling y el parser `gemma4` permiten integrarlo en pipelines de CI/CD para generar parches, consultar APIs o ejecutar funciones externas.
- Análisis de documentos largos con imágenes: la combinación de contexto extenso y entrada de imagen permite procesar informes con gráficos o capturas, extrayendo información estructurada en una sola pasada.
- Asistentes de razonamiento con modo think: activando las etiquetas think, el modelo puede resolver problemas matemáticos o de lógica paso a paso antes de emitir la respuesta final.
- Búsqueda y recuperación sobre corpus extensos: con reutilización de prefijo y checkpoints cada 8.192 tokens, es viable servir consultas repetidas sobre un mismo documento de gran tamaño con baja latencia tras la primera carga.
- Despliegue en hardware de borde profesional: gracias a los 15,45 GiB de pesos y la caché KV FP8 de 4 GiB, puede ejecutarse en una DGX Spark o en GPUs con 24-32 GB de VRAM para tareas de inferencia local con privacidad de datos.
- Automatización de tareas con imágenes y herramientas: identificación de contenido visual seguida de llamadas a funciones (por ejemplo, consultar una API meteorológica tras analizar una imagen).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye mediciones de rendimiento de inferencia en una DGX Spark (GB10) con vLLM 0.35.0, decodificación greedy y 64 tokens de salida:

| Tokens de entrada | Velocidad de decodificación | Tiempo por token de salida |
|---:|---:|---:|
| 512 | 44,27 tok/s | 22,6 ms |
| 16.384 | 42,52 tok/s | 23,5 ms |
| 65.536 | 38,93 tok/s | 25,7 ms |
| 262.080 | 29,14 tok/s | 34,3 ms |

Con `--enforce-eager`, la prueba de 512 tokens midió 11,64 tok/s. En una prueba de reutilización de prefijo con 262.128 tokens de entrada, el TTFT fue de 175,51 s en frío, 0,34 s con caché idéntica y 9,83 s tras reemplazar 32 tokens a 4.096 tokens del final.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,45 GiB de pesos más 4 GiB de caché KV FP8, más espacios de trabajo y procesamiento de visión; vLLM reportó 16,08 GiB para carga del modelo y 0,18 GiB para captura de CUDA graphs.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM 12.1) validada; GPUs con al menos 24-32 GB de VRAM para contexto completo.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (por ejemplo, RTX 3090, RTX 4090) si se ajusta la longitud de contexto y el tamaño de la caché KV.
- Opciones de despliegue: vLLM 0.35.0 (probado); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 29-44 tok/s de decodificación según longitud de entrada en DGX Spark; TTFT de 175,51 s en frío para 262.128 tokens y 0,34 s con caché de prefijo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rariruluis/gemma-4-26B-A4B-it-NVFP4-FP8` | 26B totales / ~4B activos | 262.144 | Apache-2.0 | Hugging Face (vLLM) |
| `nvidia/Gemma-4-26B-A4B-NVFP4` | 26B totales / ~4B activos | 262.144 | Apache-2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` | 26B totales / ~4B activos | 262.144 | Apache-2.0 | Hugging Face |

La variante de `rariruluis` añade capas densas en FP8 E4M3 sobre el checkpoint de NVIDIA, reduciendo el tamaño de pesos a 15,45 GiB y permitiendo el despliegue con vLLM en DGX Spark. El checkpoint original de Google no está cuantizado en esta configuración mixta.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos ni sobre evaluación de alucinación.
- La lista de idiomas soportados no está documentada; las pruebas de la model card se centran en japonés.
- La cuantización NVFP4/FP8 puede introducir degradación de precisión frente al modelo original en BF16, aunque no se han publicado comparativas de calidad.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base de Google.
- El despliegue validado usa una única petición simultánea (`--max-num-seqs 1`) y una imagen por prompt; no se ha probado concurrencia alta.
- La reutilización de prefijo depende de que los bloques de caché sigan residentes; las ediciones tempranas en documentos muy largos pueden invalidar gran parte de la caché.
- El TTFT en frío para contextos de 262.128 tokens es de 175,51 s, lo que limita su uso interactivo sin caché previa.
- Los resultados de rendimiento se midieron con el reloj de GPU limitado a 2.200 MHz y con otros servicios residentes en la misma máquina.

## Enlaces

- Hugging Face: https://huggingface.co/rariruluis/gemma-4-26B-A4B-it-NVFP4-FP8
- Modelo base en NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Checkpoint de NVIDIA ModelOpt: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4/tree/a19cfe00be84568a6867111c9a68c9c44fdcffe6
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
