# w732857315/nncoss

## Resumen

`w732857315/nncoss` no es un modelo de lenguaje en sentido estricto, sino un repositorio índice de la organización nncoss que agrupa los paquetes de modelos y datasets publicados por el proyecto. nncoss es un framework de redes neuronales basado en WebAssembly y compilado con LLVM, que permite ejecutar modelos en CPU, GPU Vulkan (`--gpu`), modo híbrido CPU+GPU (`--hybrid`) y WebAssembly con SIMD (`+simd128`). El repositorio en sí no almacena pesos.

El proyecto se encuentra en una fase temprana de implementación: la inferencia de LLM es un prototipo limitado a los formatos y modelos que cada model card verifica. Los modelos se distribuyen como paquetes `.nncoss`, un único archivo por modelo que contiene todo lo necesario para ejecutarlo (decodificadores densos o páginas de expertos cuantizadas/MoE, tokenizador y otros tensores), y solo se cargan en el motor nncoss.

La relevancia del proyecto radica en su enfoque de portabilidad: un mismo paquete `.nncoss` se ejecuta en CPU, GPU Vulkan y WASM sin conversiones adicionales, con resultados de velocidad medidos frente a llama.cpp, ncnn_llm y ncnn-MoE-Runtime sobre las mismas ponderaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio índice de paquetes `.nncoss` (framework basado en WebAssembly y LLVM) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible a nivel de este repositorio; los modelos indexados usan Q4, Q8_0, INT8, Q4_1, Q4_K_S y f32 |
| Idiomas soportados | zh, en (según tags del repositorio) |
| Licencia | No disponible |
| Formato de pesos | `.nncoss` (paquete propio del motor nncoss); algunos modelos indexados incluyen safetensors y GGUF de origen |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia: actúa como catálogo de los modelos y datasets del proyecto nncoss. El framework subyacente compila a WebAssembly y a código nativo mediante LLVM, y su motor de inferencia soporta decodificadores densos, páginas de expertos MoE cuantizadas y ejecución en CPU, GPU Vulkan, modo híbrido CPU+GPU y WASM con SIMD128.

Los modelos indexados son adaptaciones de terceros al formato `.nncoss`: Qwen3-0.6B (Q4 calibrado por destilación, más Q8_0 e INT8 para comparativas de velocidad y un ejemplo de LoRA con `nncoss train`), Qwen3-1.7B (Q4 por mínimos cuadrados sin calibrar), MNN-Pocket-0.3B (Q4, f32 reconstruido desde QAT Q4_1 oficial e INT8 convertido desde GGUF Q8_0), Qwen3-0.6B-school (autoaprendizaje por rechazo de una ronda, `school-r1`), Qwen3-ASR-0.6B (reconocimiento de voz con decodificador de texto en INT8), Qwen3-TTS-12Hz-0.6B-CustomVoice (síntesis de voz con talker y predictor en INT8), Qwen4-35B-A3B-Uncen (MoE disperso nativo en `.nncoss`, 40 capas, 256 expertos, páginas contiguas alineadas a 4 KiB) y nncoss-chestnut-vision (prototipo de inspección visual de castañas, 3,4 MB en f32).

No se dispone de información sobre volúmenes de entrenamiento, composición de datasets ni uso de RLHF o DPO en este repositorio.

## Capacidades

- Indexación y distribución de paquetes de modelos y datasets del proyecto nncoss.
- Ejecución de inferencia LLM en CPU, GPU Vulkan, modo híbrido CPU+GPU y WebAssembly con SIMD128.
- Soporte de decodificadores densos y de modelos MoE con páginas de expertos cuantizadas.
- Modelos indexados con capacidades de generación de texto, razonamiento y código (familia Qwen3), reconocimiento de voz (Qwen3-ASR), síntesis de voz (Qwen3-TTS) y visión aplicada (nncoss-chestnut-vision).
- Ejemplo de ajuste LoRA mediante `nncoss train`.
- Soporte de cuantizaciones Q4, Q8_0, INT8, Q4_1, Q4_K_S y f32 en los modelos del catálogo.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Evaluación comparativa de motores de inferencia en CPU: el repositorio y su dataset `nncoss` permiten reproducir las comparativas de velocidad frente a llama.cpp, ncnn_llm y ncnn-MoE-Runtime con las mismas ponderaciones, útil para decidir motor en despliegues sin GPU.
- Despliegue en navegador o entornos WASM: los paquetes `.nncoss` con SIMD128 permiten ejecutar modelos como Qwen3-0.6B o MNN-Pocket-0.3B en entornos WebAssembly sin recompilación ni conversión de formatos.
- Inferencia híbrida CPU+GPU en equipos modestos: el modo `--hybrid` y el paquete MoE Qwen4-35B-A3B-Uncen (3,76 GiB RSS en 16 GiB de RAM de host, 6,36 tok/s en CPU) permiten servir modelos MoE grandes con hardware limitado.
- Reconocimiento de voz en local: nncoss-Qwen3-ASR-0.6B con decodificador de texto en INT8 se ejecuta con `nncoss asr` en CPU o GPU Vulkan, adecuado para transcripción en dispositivos sin acceso a la nube.
- Síntesis de voz personalizada: nncoss-Qwen3-TTS-12Hz-0.6B-CustomVoice con talker y predictor en INT8 se ejecuta con `nncoss tts` para generación de voz en local.
- Inspección visual en tiempo real: nncoss-chestnut-vision (3,4 MB en f32, 27-31 FPS en CPU, 0-ULP en GPU) sirve como prototipo de control de calidad con clasificación bueno/malo, subclasificación, reidentificación y bloqueo irreversible de piezas defectuosas.
- Ajuste ligero de modelos: el ejemplo LoRA de `nncoss train` sobre Qwen3-0.6B permite adaptar modelos pequeños en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados de velocidad medidos el 2026-11-28 en Intel Core i7-9750H (6 hilos, macOS), en tokens/s, con dos rondas por configuración y las mismas ponderaciones:

| Modelo (mismas ponderaciones) | nncoss prefill / decode | Control prefill / decode |
|---|---|---|
| MNN-Pocket-0.3B Q8_0 | 465,7 / 444,5 · 78,9 / 80,1 | llama.cpp 290,4 / 309,3 · 72,2 / 68,7 |
| Qwen3-0.6B Q8_0 | 276,3 / 275,9 · 37,9 / 41,2 | llama.cpp 206,6 / 179,8 · 32,3 / 36,1 |
| Qwen3-0.6B INT8 (modelo ncnn) | 306,8 / 306,6 · 27,1 / 27,5 | ncnn_llm 400,7 / 397,2 · 16,7 / 17,0; con corrección de LM Head 397,1 / 396,3 · 29,9 / 30,1 |

Para Qwen4-35B-A3B-Uncen (`Q4_K_S`) en CPU: 6,36 tok/s (6,58 tok/s en el tramo final) con 3,76 GiB de RSS en un host de 16 GiB. El autor advierte que estos datos corresponden a una sola máquina y no representan otras plataformas. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma general; depende del modelo indexado. Como referencia, el MoE Qwen4-35B-A3B-Uncen Q4_K_S ocupa 3,76 GiB de RSS en CPU.
- GPU recomendadas: no disponible; el motor soporta Vulkan (`--gpu`) y modo híbrido CPU+GPU (`--hybrid`), pero no se listan modelos de GPU concretos.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: exclusivamente el motor nncoss (paquetes `.nncoss`), con soporte de CPU, Vulkan GPU, híbrido y WASM (`+simd128`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (i7-9750H, 6 hilos): hasta 465,7 tok/s de prefill y 80,1 tok/s de decode en MNN-Pocket-0.3B Q8_0; 6,36 tok/s en el MoE de 35B-A3B cuantizado.

## Comparativa con modelos similares

El repositorio es un índice de framework, no un modelo comparable directamente. Se compara el motor nncoss frente a alternativas de inferencia en CPU con las mismas ponderaciones:

| Motor | Modelo de prueba | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|---|
| nncoss | MNN-Pocket-0.3B Q8_0 | 444,5-465,7 | 78,9-80,1 |
| llama.cpp | MNN-Pocket-0.3B Q8_0 | 290,4-309,3 | 68,7-72,2 |
| nncoss | Qwen3-0.6B Q8_0 | 275,9-276,3 | 37,9-41,2 |
| llama.cpp | Qwen3-0.6B Q8_0 | 179,8-206,6 | 32,3-36,1 |
| nncoss | Qwen3-0.6B INT8 | 306,6-306,8 | 27,1-27,5 |
| ncnn_llm | Qwen3-0.6B INT8 | 397,2-400,7 | 16,7-17,0 |
| ncnn_llm (con LM Head corregido) | Qwen3-0.6B INT8 | 396,3-397,1 | 29,9-30,1 |

No hay comparativa de calidad de modelos porque el repositorio no publica métricas de evaluación de los modelos indexados.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un índice; los modelos reales están en los repositorios enlazados.
- Proyecto en fase temprana: la inferencia LLM es un prototipo y solo cubre los formatos y modelos verificados en cada model card.
- Los paquetes `.nncoss` solo se cargan en el motor nncoss; no son compatibles con otros runtimes.
- Licencia no disponible en la información proporcionada: no se puede confirmar el uso comercial.
- Los benchmarks corresponden a una única máquina (Intel Core i7-9750H, macOS) y no son extrapolables a otras plataformas.
- No se dispone de datos sobre sesgos, tasa de alucinación, límites de contexto ni cobertura idiomática más allá de los tags zh y en.
- El repositorio tiene 0 descargas y 1 like, lo que indica ausencia de validación comunitaria.
- Algunos modelos indexados se describen como experimentos no recomendados (4 modelos de reescritura de pesos en nncoss-Qwen3-0.6B).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/w732857315/nncoss
- Repositorio GitHub del proyecto: https://github.com/732857315/nncoss
- Documentación del formato: https://github.com/732857315/nncoss/blob/main/docs/format.md
- Benchmarks: https://github.com/732857315/nncoss/blob/main/docs/benchmarks.md
- Dataset de resultados de velocidad: https://huggingface.co/datasets/w732857315/nncoss
- Dataset de conocimiento: https://huggingface.co/datasets/w732857315/nncoss-knowledge
- Dataset school-r1: https://huggingface.co/datasets/w732857315/nncoss-qwen3-0.6b-school-r1-data
- Modelos indexados: https://huggingface.co/w732857315/nncoss-Qwen3-0.6B, https://huggingface.co/w732857315/nncoss-Qwen3-1.7B, https://huggingface.co/w732857315/nncoss-MNN-Pocket-0.3B, https://huggingface.co/w732857315/nncoss-Qwen3-0.6B-school, https://huggingface.co/w732857315/nncoss-Qwen3-ASR-0.6B, https://huggingface.co/w732857315/nncoss-Qwen3-TTS-12Hz-0.6B-CustomVoice, https://huggingface.co/w732857315/nncoss-Qwen4-35B-A3B-Uncen, https://huggingface.co/w732857315/nncoss-chestnut-vision
