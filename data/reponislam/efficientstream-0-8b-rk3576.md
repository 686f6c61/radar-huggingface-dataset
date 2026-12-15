# reponislam/EfficientStream-0.8B-RK3576

## Resumen

EfficientStream-0.8B-RK3576 es una conversión optimizada para hardware Rockchip RK3576 del modelo EfficientStream-0.8B, un ajuste fino orientado a comprensión de vídeo en streaming desarrollado por ahmedheakl sobre la base de Qwen3.5-0.8B. El paquete, publicado por el usuario reponislam, incluye artefactos listos para ejecutar tanto en la NPU del RK3576 (formatos RKNN y RKLLM) como en CPU mediante llama.cpp (GGUF), lo que lo convierte en una opción práctica para desplegar un modelo multimodal de 752 millones de parámetros en placas como la Radxa Rock 4D.

El modelo base emplea una arquitectura híbrida Qwen3_5ForConditionalGeneration con 24 capas (combinación de atención linear Gated-DeltaNet y atención completa), un encoder visual ViT de 12 capas con parches de 16×16 y un vocabulario de 248.320 tokens. La conversión mantiene los pesos idénticos al original salvo por la eliminación de la cabeza MTP (multi-token-prediction) y el almacenamiento en bf16 de dos tensores que originalmente estaban en fp32, por lo que cualquier runtime compatible con Qwen3.5-0.8B puede ejecutarlo.

Su relevancia radica en que demuestra un flujo completo de cuantización y empaquetado para NPU de bajo consumo, con cuantizaciones w4a16 y w8a8 para el modelo de lenguaje y fp16 para el encoder visual, además de versiones GGUF Q4_0 y Q8_0 con proyector multimodal para servir como línea base en CPU o en dispositivos móviles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (híbrida: Gated-DeltaNet linear attention + full attention + ViT) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en la demo de RKLLM (configurable; el modelo base soporta más, no especificado en la información disponible) |
| Tipos de cuantización | RKLLM w4a16 y w8a8; GGUF Q4_0 y Q8_0; encoder visual RKNN fp16; proyector GGUF F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | RKNN, RKLLM, GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base EfficientStream-0.8B deriva de Qwen3.5-0.8B y conserva su arquitectura híbrida: 24 capas con un patrón que alterna tres capas de Gated-DeltaNet (atención linear con estado recurrente) por cada capa de atención completa, dimensión oculta de 1024 y vocabulario de 248.320 tokens. El encoder visual es un ViT de 12 capas con parches de 16×16 y fusión 2×2 que produce representaciones de 1024 dimensiones. En la conversión se han eliminado 15 tensores correspondientes a la cabeza MTP y se han almacenado en bf16 los tensores `A_log` y `linear_attn.norm` que en el original estaban en fp32, resultando en 473 tensores con nombres y formas idénticos al modelo base.

El ajuste fino de EfficientStream está orientado a la generación de descripciones cortas y orientadas a eventos para vídeo en streaming. El bucle de streaming original (chunks de 1 segundo, reutilización de KV-cache, volcado a disco de chunks antiguos y un token de estado por chunk con valores Silence/Observe/Summary/Response) reside en el código Python/PyTorch oficial y no forma parte de estos artefactos; las demos incluidas procesan una imagen y un prompt cada vez. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y comprensión de imagen (pipeline image-text-to-text).
- Descripción de imágenes y generación de subtítulos cortos orientados a eventos, gracias al ajuste fino específico del modelo base.
- Comprensión de vídeo en streaming cuando se integra con el bucle oficial de EfficientStream (no incluido en estos artefactos).
- Soporte de conversación multiturno en la demo de RKLLM (comandos `clear` y `exit`).
- Ejecución en NPU Rockchip RK3576 con RKLLM/RKNN v1.3.1 y en CPU mediante llama.cpp.
- Soporte de cuantización mixta (w4a16, w8a8) para reducir huella de memoria en placa.
- No se especifica soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Vigilancia y monitorización en el borde: el modelo puede procesar fotogramas o chunks de vídeo de 1 segundo en una Rock 4D para generar descripciones breves de eventos (presencia de personas, cambios en la escena) sin enviar vídeo a la nube, aprovechando la NPU del RK3576 y la cuantización w4a16 de 1,07 GB.
- Asistente visual embebido en dispositivos IoT: integrado en una placa RK3576 con cámara, el modelo responde a preguntas sobre la imagen capturada (`<image>¿Qué sostiene la persona?`) con un contexto de 2048 tokens suficiente para prompts cortos y 196 tokens de imagen.
- Clasificación y etiquetado automático de imágenes en fábrica: el encoder RKNN fp16 de 224 MB procesa imágenes de 448×448 y el modelo genera etiquetas textuales; adecuado para inspección visual con latencia controlada en NPU.
- Línea base de rendimiento en CPU con llama.cpp: las versiones GGUF Q4_0 (501 MB) y Q8_0 (812 MB) con proyector F16 (205 MB) permiten ejecutar el modelo en los cuatro núcleos grandes del RK3576 o en teléfonos, útil para comparar latencia NPU frente a CPU antes de decidir el despliegue.
- Prototipado de aplicaciones de vídeo en streaming en móvil: el modelo base está diseñado para comprensión de vídeo en tiempo real en dispositivos móviles según el paper asociado, y las versiones GGUF sirven como punto de partida en dispositivos Android con llama.cpp.
- Evaluación y reproducción de conversiones: el directorio `convert/` y el script `rock4d/run_bench.sh` permiten reproducir la cuantización y medir prefill/generate tokens por segundo y memoria pico, útil para equipos que quieran adaptar el flujo a otros fine-tunes de Qwen3.5-0.8B.
- Educación e investigación en despliegue edge: el paquete documenta paso a paso la compilación de rknn-llm v1.3.1 y la ejecución del demo multimodal, sirviendo como referencia para desplegar modelos multimodales en NPU Rockchip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras en placa RK3576 aún no se han medido y que se espera que los usuarios ejecuten `rock4d/run_bench.sh` y envíen los logs `bench_*.log`. Únicamente se reporta una verificación cualitativa en host x86: la versión GGUF Q4_0 con mmproj describe correctamente la imagen de prueba.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el paquete completo ocupa 4,1 GB en disco; los artefactos individuales van desde 205 MB (proyector) hasta 1,32 GB (RKLLM w8a8). En placa se recomienda disponer de al menos 4 GB libres en disco y RAM suficiente para cargar el modelo de lenguaje más el encoder visual.
- GPU/NPU recomendadas: NPU integrada del Rockchip RK3576 (Radxa Rock 4D y placas similares) con driver NPU ≥ 0.9.8 y RKLLM/RKNN v1.3.1. Para la ruta GGUF, CPU de cuatro núcleos grandes del RK3576 o CPU de teléfono.
- Cabe en hardware de consumo: sí, en placas RK3576 de bajo coste y en teléfonos mediante llama.cpp. No se especifican requisitos para GPU de escritorio.
- Opciones de despliegue: RKLLM/RKNN (demo multimodal C++ de airockchip/rknn-llm), llama.cpp (`llama-bench`, `llama-mtmd-cli`), y descarga mediante `wget` o la CLI de Hugging Face. La ruta NPU Snapdragon Hexagon se menciona en la model card pero no se detalla en la información proporcionada.
- Latencia y throughput: no disponibles; la model card indica que no se han medido en placa y que el script de benchmark registra prefill/generate tokens por segundo y memoria pico con `RKLLM_LOG_LEVEL=1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EfficientStream-0.8B-RK3576 | 752 M | 2048 en demo RKLLM | MIT | Hugging Face (reponislam) | Conversión RKNN/RKLLM/GGUF para RK3576 |
| ahmedheakl/EfficientStream-0.8B | ~0,8 B | no disponible | no disponible en la información | Hugging Face | Modelo base original en PyTorch/safetensors |
| Qwen/Qwen3.5-0.8B | ~0,8 B | no disponible en la información | no disponible en la información | Hugging Face | Modelo base de Qwen3.5; arquitectura idéntica salvo MTP y precisión de dos tensores |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de rendimiento en placa RK3576 no están medidas; cualquier estimación de latencia o throughput es provisional hasta ejecutar el benchmark.
- El bucle de streaming de EfficientStream (chunks de 1 segundo, reutilización de KV-cache, tokens de estado) no está incluido en estos artefactos; las demos procesan una imagen y un prompt cada vez, por lo que no ofrecen comprensión de vídeo en streaming real.
- La demo de RKLLM requiere que `max_context_len` (2048 en el ejemplo) sea mayor que prompt + 196 tokens de imagen + `max_new_tokens`; prompts largos o muchas imágenes pueden exceder el contexto.
- El demo rellena la imagen a un cuadrado antes de pasarla al encoder, lo que puede afectar a imágenes con relaciones de aspecto extremas.
- Riesgo de alucinación inherente a modelos de 0,8 B parámetros; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe más allá del inglés observado en la demo.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que deben verificarse antes de producción.
- La ruta Snapdragon Hexagon NPU se menciona sin documentación detallada; no debe asumirse su funcionamiento.
- Requiere driver NPU ≥ 0.9.8 y RKLLM/RKNN v1.3.1; versiones distintas pueden romper la compatibilidad de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/reponislam/EfficientStream-0.8B-RK3576
- Modelo base: https://huggingface.co/ahmedheakl/EfficientStream-0.8B
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper EfficientStream: https://arxiv.org/abs/2612.17232
- Código oficial EfficientStream: https://github.com/ahmedheakl/EfficientStream
- Repositorio rknn-llm: https://github.com/airockchip/rknn-llm
