# void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt es un paquete de pesos cuantizado en formato `.basalt` del modelo DeepSeek-V4.1-Flash-1017, preparado por el usuario void-mckenzie para el motor de inferencia local Basalt. Se trata de una conversión derivada de la cuantización UD-IQ2_XXS publicada por Unsloth en GGUF, a la que se ha añadido la tabla Engram en Q6_K como sexto shard, junto con el proyector de visión y un drafter DSpark.

El modelo base es un transformer de arquitectura MoE (mixture of experts) con 384 expertos por capa y 40 capas, según los metadatos del paquete. La ventana de contexto nativa va de 1.024 a 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto muy largo. El paquete ocupa 313,1 GiB (336.159.163.025 bytes) e incluye cuantizaciones mixtas: expertos en IQ2_XXS, proyecciones en Q6_K y Q8_0, normas y sesgos en F32, y tensores de compresor e indexador en BF16.

Su relevancia es operativa más que algorítmica: permite ejecutar un modelo MoE de gran tamaño en GPUs NVIDIA Blackwell (sm_120) mediante un formato de empaquetado específico, con decodificación especulativa integrada (DSpark) y soporte de visión dinámica sobre las superficies API de OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos por capa, 40 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 a 1.048.576 tokens (nativo); 614.400 con 2 slots en la configuración de ejemplo |
| Tipos de cuantizacion | UD-IQ2_XXS (expertos), Q6_K (Engram y output head), Q8_0 (token embedding), F32 (normas, sesgos), BF16 (compresor, indexador, mmproj), FP8/FP4 (KV cache) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt), derivado de GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 384 expertos enrutados por capa y 40 capas, según la sección `experts` del paquete (layout v5). El paquete conserva además una tabla `per_layer_token_embd.weight` en la sección `engram` con 768.022.850 filas × 256 valores en Q6_K (210 bytes por fila, 161.284.798.500 bytes en total, 150,2 GiB), que se transmite desde disco por defecto. Las proyecciones densas están en Q6_K y Q8_0, el token embedding en Q8_0, la cabeza de salida en Q6_K, las normas, pesos de hiperconexión, sinks y sesgos de router en F32, y los tensores de compresor e indexador en BF16.

El paquete incorpora dos componentes adicionales: `mmproj-BF16.gguf` como `vision/mmproj` y un drafter DSpark como `dspark/gguf`, que se usa por defecto para decodificación especulativa. El tokenizador es BPE a nivel de byte (`joyai-llm`) con la plantilla de chat heredada del GGUF de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos no aparecen en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1017 (capacidades específicas no detalladas en la información disponible).
- Decodificación especulativa mediante el drafter DSpark integrado en el paquete.
- Procesamiento de imágenes a través del proyector de visión `mmproj-BF16.gguf`, activable con `--vision dynamic` en las superficies API de OpenAI y Anthropic.
- Contexto largo nativo de hasta 1.048.576 tokens, con configuración de 614.400 tokens y 2 slots en el ejemplo de ejecución.
- Gestión de KV cache en FP8 (ventana FP8, filas comprimidas FP4, claves de índice, 920 bytes por posición) o FP16 (3.200 bytes por posición).
- Soporte de tool calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: el contexto nativo de hasta 1.048.576 tokens permite analizar libros completos, expedientes o bases de código en una sola pasada sin técnicas de chunking, con la configuración de 614.400 tokens y 2 slots como ajuste práctico.
- Análisis de imágenes en flujos de trabajo con API compatible con OpenAI o Anthropic: el proyector `mmproj-BF16.gguf` habilita entrada de imágenes con `--vision dynamic`, útil para extracción de información de capturas, diagramas o documentos escaneados.
- Inferencia local en GPUs Blackwell (sm_120): el formato `.basalt` está optimizado para este hardware, lo que permite desplegar un MoE de gran tamaño en estaciones de trabajo con dos GPUs en modo peer (`--gpu 0,1 --gpu-mode peer`).
- Generación de texto con baja latencia relativa: el drafter DSpark actúa por defecto para acelerar la decodificación especulativa, adecuado para asistentes interactivos donde importa el tiempo por token.
- Experimentación e investigación sobre cuantización extrema: el paquete combina IQ2_XXS en expertos con Q6_K en la tabla Engram, lo que lo convierte en un caso de estudio para evaluar el impacto de cuantizaciones mixtas agresivas en la calidad de salida.
- Servicio de chat multi-turno con KV cache en FP8: la configuración `--kv fp8` reduce el consumo de memoria por posición a 920 bytes frente a 3.200 bytes en FP16, lo que permite mantener conversaciones largas con menor huella de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del paquete: 313,1 GiB (336.159.163.025 bytes) en disco; la tabla Engram (150,2 GiB) se transmite desde disco por defecto, por lo que se recomienda almacenamiento NVMe.
- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo de ejecución usa dos GPUs en modo peer (`--gpu 0,1 --gpu-mode peer`), lo que sugiere que el modelo no cabe en una sola GPU de consumo.
- GPU recomendadas: NVIDIA Blackwell (sm_120), según la documentación del motor Basalt. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el requisito de arquitectura sm_120 y el tamaño del paquete apuntan a GPUs de gama alta o profesionales.
- Opciones de despliegue: motor Basalt (`basalt serve`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en el formato `.basalt`.
- KV cache: FP8 (920 bytes por posición) o FP16 (3.200 bytes por posición).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt | no disponible (MoE, 384 expertos, 40 capas) | 1.024 a 1.048.576 | `.basalt` | MIT | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | MIT (heredada) | Hugging Face |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | no disponible | no disponible | GGUF | MIT (heredada) | Hugging Face |
| void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt | no disponible | no disponible | `.basalt` | no disponible | Hugging Face |

Los tres primeros son el modelo base y su cuantización GGUF de origen; el cuarto es una versión más reciente del mismo autor (pack 1214 con MXFP8E). No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización IQ2_XXS en los expertos es extremadamente agresiva (aproximadamente 2 bits por peso), lo que previsiblemente degrada la calidad respecto al modelo base; no hay evaluaciones publicadas que cuantifiquen esa pérdida.
- El formato `.basalt` es específico del motor Basalt y requiere GPUs NVIDIA Blackwell (sm_120); no es portable a otros motores de inferencia como llama.cpp o vLLM.
- El paquete no admite `--resident-experts` ni `--kv int8` (según la documentación, son opciones exclusivas de qwen4exp).
- La tabla Engram se transmite desde disco por defecto, lo que introduce dependencia de la velocidad del almacenamiento y puede afectar a la latencia.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia de uso en producción ni validación comunitaria.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del modelo original antes de uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específica de esta conversión.
- El autor recomienda un pack más reciente (1214 con MXFP8E) en lugar de este, lo que sugiere que este paquete puede considerarse obsoleto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantización GGUF de origen: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Pack más reciente del mismo autor: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt
