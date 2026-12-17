# WarlaxZ/Qwen3.8-27B-NVFP4-QAD-NInfer-V100

## Resumen

WarlaxZ/Qwen3.8-27B-NVFP4-QAD-NInfer-V100 es una conversión del checkpoint cuantizado nvidia/Qwen3.8-27B-NVFP4-QAD (derivado a su vez de Qwen/Qwen3.8-27B) al contenedor nativo `.ninfer` del motor de inferencia NInfer, mantenido en el repositorio ashalliants/ninfer-3090. El artefacto empaqueta en un único fichero de 20.386.365.952 bytes los pesos NVFP4/FP8 de NVIDIA, la torre de visión, la cabeza especulativa MTP y el drafter DFlash2, y está orientado a ejecutar el modelo multimodal sobre GPU Tesla V100, hardware sin soporte nativo de FP4 ni FP8.

La relevancia de esta ficha radica en que no es una distribución estándar de Transformers, Safetensors ni GGUF: requiere los ejecutables de NInfer compilados para V100 y no puede cargarse con vLLM, llama.cpp, Ollama o TGI. El modelo base Qwen3.8-27B es un modelo multimodal de 27.000 millones de parámetros con una ventana de contexto de 262.144 tokens, y la variante QAD (quantization-aware distillation) de NVIDIA se entrenó para que sus pesos cuantizados reproduzcan las salidas del modelo BF16, con pérdidas de precisión mínimas según la evaluación publicada por NVIDIA.

El interés práctico está en el rendimiento reportado: 99 tok/s en código y 64 tok/s en prosa con MTP3 en V100, y la posibilidad de servir dos carriles que comparten el contexto completo de 262.144 tokens a través de un endpoint compatible con OpenAI y con la API de Messages de Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención, proyecciones GDN y torre de visión; cabeza especulativa MTP y drafter DFlash2 |
| Parametros totales | 27B (según el nombre del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (compartidos entre dos carriles en la configuración servida) |
| Tipos de cuantizacion | NVFP4 (MLP, lm_head y la mayor parte de proyecciones GDN), FP8 (atención y resto de GDN), Q8 (embeddings de tokens), INT8 KV cache en inferencia |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (NVIDIA Open Model Agreement) |
| Formato de pesos | `.ninfer` (contenedor nativo de NInfer; no es Safetensors ni GGUF) |

## Arquitectura y entrenamiento

El checkpoint original fue producido por NVIDIA con Model Optimizer mediante destilación con conciencia de cuantización (QAD): el modelo BF16 Qwen3.8-27B proporciona objetivos a nivel de token y los pesos cuantizados se entrenan para que sus valores NVFP4 coincidan con los del BF16. La conversión a NInfer copia palabra por palabra los códigos y escalas de los pesos NVFP4, copia los códigos FP8 redondeando la escala por matriz a BF16 por fila (ganancia dentro de 2^-8), genera los embeddings de tokens en Q8 a partir del BF16 del checkpoint, y conserva la torre de visión del checkpoint. La cabeza MTP se toma del último shard de Qwen/Qwen3.8-27B porque la exportación de NVIDIA solo conserva 11 de sus 15 tensores, y el drafter DFlash2 se añadió el 2026-11-27 copiando byte a byte sus 66 tensores desde WarlaxZ/Qwen3.8-27B-NInfer-3090.

Como la Tesla V100 carece de hardware FP4 y FP8, NInfer ensancha estos pesos exactamente en software y los ejecuta por las mismas rutas de streaming y tensor cores que sus formatos Q4/Q5 propios. La decodificación especulativa se sirve con MTP3 por defecto o con DFlash2 en modo K=7 con copias de n-gramas, y la caché KV se mantiene en INT8. El drafter DFlash2 se entrenó contra el modelo BF16 y no contra este checkpoint, por lo que acepta menos borradores aquí que en la build Q4/Q5.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con la torre de visión en residencia overlay.
- Razonamiento y matemáticas, evaluados en GPQA Diamond, IFBench y AA-LCR.
- Generación de código y tareas de terminal, evaluadas en SciCode y Terminal-Bench 2.1.
- Decodificación especulativa mediante cabeza MTP (por defecto, MTP3) y drafter DFlash2 (K=7 con copias de n-gramas).
- Servido como endpoint compatible con OpenAI y con la API de Messages de Anthropic.
- Dos carriles de servicio que comparten el contexto completo.
- No se documenta soporte explícito de tool calling, function calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistencia de código en local sobre V100: el modelo sirve 99 tok/s en código con MTP3 y puede exponerse como endpoint compatible con OpenAI para integrarse en editores o pipelines de CI/CD, evitando el envío de código a servicios externos.
- Análisis de documentos e imágenes largos: con 262.144 tokens de contexto y torre de visión, se pueden pasar informes extensos con figuras o capturas para extracción de datos y resúmenes en una sola pasada.
- Razonamiento científico y técnico: los resultados de GPQA Diamond (87,94 en NVFP4 QAD) y SciCode (48,82) lo hacen adecuado para asistentes de investigación que responden preguntas de dominio con justificación.
- Automatización de tareas de terminal: Terminal-Bench 2.1 con 76,69 puntos indica capacidad para generar y depurar comandos en entornos de shell, útil en agentes de operaciones internas.
- Servicio multiusuario en hardware legacy: los dos carriles que comparten contexto permiten atender dos sesiones concurrentes en una única V100, aprovechando una GPU que de otro modo no podría ejecutar modelos cuantizados en FP4/FP8.
- Generación de JSON y código estructurado: el modo DFlash2 con copias de n-gramas es más rápido en código y JSON que en prosa, lo que lo hace preferible para pipelines de extracción estructurada.
- Evaluación comparativa de cuantización: al incluir los resultados BF16 frente a NVFP4 QAD, sirve como referencia para medir el impacto real de la cuantización en tareas de razonamiento y visión.

## Benchmarks y rendimiento

Evaluación de NVIDIA (BF16 frente a NVFP4 QAD, ejecutada en vLLM/SGLang, no en NInfer):

| Benchmark | BF16 | NVFP4 QAD |
|---|---:|---:|
| GPQA Diamond | 88,19 | 87,94 |
| IFBench | 79,25 | 79,04 |
| MMMU Pro | 75,78 | 75,61 |
| SciCode | 48,34 | 48,82 |
| Terminal-Bench 2.1 | 77,25 | 76,69 |
| AA-LCR | 78,63 | 79,13 |

Rendimiento de decodificación en V100 (MTP3, servido), según la model card:

| Build | Código | Prosa |
|---|---:|---:|
| qwen38-27b (Q4/Q5, por defecto) | 110 tok/s | 77 tok/s |
| qwen38-27b-qad (esta build) | 99 tok/s | 64 tok/s |

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 20.386.365.952 bytes (18,99 GiB); hay que sumar la caché KV en INT8 y la residencia overlay de la torre de visión, no cuantificada en la información disponible.
- GPU objetivo: Tesla V100, con guía de compilación específica en el repositorio (docs/tesla-v100.md).
- No cabe en GPU de consumo de 24 GB en esta configuración completa; la model card menciona una variante para RTX 3090 sin detallar requisitos.
- Despliegue: exclusivamente NInfer (build desde master posterior al 2026-11-26, script `scripts/v100_build.sh ninfer-serve`, descarga con `scripts/download-model.sh qwen38-27b-qad` y arranque con `scripts/run-v100.sh`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 99 tok/s en código y 64 tok/s en prosa con MTP3; el modo DFlash2 K=7 es más rápido en código y JSON y más lento en prosa, sin cifras concretas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| WarlaxZ/Qwen3.8-27B-NVFP4-QAD-NInfer-V100 | 27B | 262.144 | 99 tok/s código, 64 tok/s prosa (V100, MTP3); GPQA 87,94 | nvidia-open-model-license | `.ninfer` |
| WarlaxZ/Qwen3.8-27B-NInfer-3090 | 27B | 262.144 | 110 tok/s código, 77 tok/s prosa (V100, MTP3) | no disponible | `.ninfer` |
| nvidia/Qwen3.8-27B-NVFP4-QAD | 27B | no disponible | GPQA 87,94, MMMU Pro 75,61 | nvidia-open-model-license | no disponible |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | GPQA 88,19, MMMU Pro 75,78 | no disponible | no disponible |

La build Q4/Q5 de NInfer es más rápida pero con menor precisión; la QAD de NVIDIA es la referencia de calidad y la BF16 el techo de precisión. Esta ficha ocupa el punto intermedio: precisión cercana a BF16 con una penalización de velocidad frente a la build Q4/Q5.

## Limitaciones y advertencias

- No es un checkpoint de Transformers, Safetensors ni GGUF: sin los ejecutables de NInfer compilados para V100 el artefacto es inutilizable.
- La licencia nvidia-open-model-license impone condiciones específicas para uso comercial; es necesario revisar el NVIDIA Open Model Agreement antes de desplegar en producción.
- El drafter DFlash2 se entrenó contra el modelo BF16 y no contra este checkpoint, por lo que su tasa de aceptación de borradores es menor que en la build Q4/Q5.
- La cabeza MTP no proviene íntegramente del checkpoint de NVIDIA: 4 de sus 15 tensores se toman de Qwen/Qwen3.8-27B.
- Los benchmarks publicados por NVIDIA se obtuvieron en vLLM/SGLang, no en NInfer, por lo que no reflejan el rendimiento exacto de esta conversión.
- La V100 no tiene hardware FP4/FP8: el ensanchamiento en software añade coste y puede introducir diferencias numéricas frente a la ejecución nativa.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El repositorio tiene 652 descargas y 1 like, lo que indica una validación comunitaria muy limitada.
- La información sobre soporte de tool calling y agentes no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/WarlaxZ/Qwen3.8-27B-NVFP4-QAD-NInfer-V100
- Modelo base cuantizado: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build alternativa Q4/Q5: https://huggingface.co/WarlaxZ/Qwen3.8-27B-NInfer-3090
- Repositorio del motor NInfer: https://github.com/ashalliants/ninfer-3090
- Guía para Tesla V100: https://github.com/ashalliants/ninfer-3090/blob/master/docs/tesla-v100.md
- Documentación de conversión de pesos: https://github.com/ashalliants/ninfer-3090/blob/master/docs/weight-conversion.md
- Model Optimizer de NVIDIA: https://github.com/NVIDIA/Model-Optimizer
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
