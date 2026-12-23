# Serkan007/SmolLM3-3B-LiteRT-LM

## Resumen

SmolLM3-3B-LiteRT-LM es una conversión del modelo SmolLM3-3B de HuggingFaceTB al formato `.litertlm` de LiteRT-LM, el runtime de inferencia on-device de Google (sucesor de TensorFlow Lite). El repositorio, publicado por el usuario Serkan007, empaqueta el modelo base en dos variantes cuantizadas: una en int4 por bloques (block 32) con embeddings en INT8 y otra en int8, ambas con una ventana de caché KV de 4096 tokens.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 3B parámetros con capacidades de razonamiento y contexto largo directamente en dispositivos móviles (Android) y ordenadores de sobremesa con GPU, sin depender de la nube. El modelo base SmolLM3-3B es un decoder totalmente abierto bajo licencia Apache-2.0, con GQA, un esquema de atención NoPE y entrenamiento multilingüe.

El repo ocupa 5,1 GB e incluye los ficheros `.litertlm` listos para el runtime LiteRT-LM, junto con mediciones de rendimiento en Galaxy S26, Pixel 8a y Mac Studio M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (SmolLM3), GQA, atencion NoPE |
| Parametros totales | 3B (modelo base SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (KV cache configurada en el bundle) |
| Tipos de cuantizacion | int4 blockwise (block 32) + OCTAV optimal-clipping, simetrica, embeddings INT8; int8 |
| Idiomas soportados | no disponible (el modelo base es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM3-3B, un decoder transformer de 3B parámetros con Grouped Query Attention (GQA) y un esquema de atención NoPE (No Positional Encoding) que alterna capas con y sin codificación posicional. El entrenamiento del modelo base incluye soporte multilingüe y entrenamiento con contexto largo, orientado a tareas de razonamiento en modelos pequeños.

La conversión a LiteRT-LM se realizó con `litert-torch` (anteriormente `ai-edge-torch`) y el flag `--apply_gpu_composites`, que reescribe el grafo para usar una operación `odml.cache_update` por capa para la caché KV y composites `odml.runtime_bmm` para los productos de atención. Se añadió una firma de prefill de 16 tokens que comparte los buffers de pesos con la firma existente. La cuantización int4 emplea bloques de 32 elementos con clipping óptimo OCTAV y embeddings en INT8.

## Capacidades

- Generación de texto y razonamiento en un modelo de 3B parámetros.
- Soporte de contexto largo (hasta 4096 tokens en la caché KV del bundle).
- Capacidades multilingües heredadas del modelo base SmolLM3-3B.
- Ejecución on-device en Android (LiteRT) y en macOS con GPU (Metal/WebGPU).
- Inferencia en CPU y GPU con delegación completa de operaciones (todas las ops delegadas en los dispositivos medidos).
- Chat template actualizado para aceptar el formato de content-parts de LiteRT-LM 0.18.
- No se documenta soporte explícito de tool calling, agentes o visión en la información disponible.

## Casos de uso

- Asistente de texto en Android: el bundle int4 (~2,0 GB) se ejecuta con LiteRT-LM en GPU de un Galaxy S26 a 24,4 tok/s de decode, adecuado para asistentes locales sin conexión.
- Chat web en navegador: la demo de LiteRT-LM carga `SmolLM3-3B.litertlm` (3,13 GB) y lo ejecuta con WebGPU, útil para demos y pruebas sin instalación.
- Razonamiento matemático en dispositivo: con 26/30 aciertos en GSM8K (greedy, hasta 2048 tokens) en el fichero int4, es viable para resolución de problemas aritméticos locales.
- Procesamiento de documentos largos en edge: la ventana de 4096 tokens permite resumir o responder preguntas sobre textos de varias páginas en un móvil o Raspberry Pi.
- Prototipado en Mac Studio: a 131,8 tok/s de decode en GPU con el fichero int4, sirve para desarrollo y evaluación local de aplicaciones antes de desplegar en móvil.
- Aplicaciones de privacidad: al ejecutarse íntegramente en el dispositivo, es apto para casos con datos sensibles que no deben salir del terminal.
- Inferencia en Raspberry Pi 5: el modelo base está soportado en este hardware según las mediciones del autor (aunque no se detallan cifras en la información disponible).

## Benchmarks y rendimiento

| Dispositivo | Runtime | Backend | Fichero | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | GPU | int4 | 24,4 | 382 | 2,72 s |
| Pixel 8a | LiteRT-LM 0.16.0 | GPU | int4 | 7,7 | 12 | 1,56 s |
| Mac Studio M4 Max | LiteRT-LM 0.17.1 | GPU | int4 | 131,8 | 1481 | 185 ms |
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | GPU | int8 | 16,0 | 452 | 2,33 s |
| Mac Studio M4 Max | LiteRT-LM 0.17.1 | GPU | int8 | 106,0 | 1641 | 168 ms |
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | CPU | int8 | 9,7 | 166 | 6,29 s |

Calidad: en 30 preguntas de GSM8K (greedy, hasta 2048 tokens), el fichero int4 acierta 26; el int8 acierta 7 de 8 preguntas de un conjunto de prueba y supera un prompt largo. Con activaciones fp16 por defecto en GPU Mac, el int4 acierta 7 de 8 respuestas finales y falla el prompt largo.

## Requisitos de hardware

- VRAM/RAM: el fichero int4 ocupa ~2,0 GB (2.004.633.520 bytes) y el int8 ~3,1 GB (3.125.204.208 bytes); el repo completo son 5,1 GB.
- GPU recomendadas: GPU integrada de Galaxy S26 y Pixel 8a (Android), GPU de Mac Studio M4 Max; en CPU funciona en Galaxy S26 y Raspberry Pi 5.
- Cabe en dispositivos móviles de gama alta y en Apple Silicon; no se documentan requisitos para GPU de escritorio NVIDIA.
- Despliegue: runtime LiteRT-LM (`litert_lm_main --model_path ... --backend gpu`), demo web con WebGPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (TTFT desde 168 ms en M4 Max GPU hasta 6,29 s en Galaxy S26 CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM3-3B-LiteRT-LM (este) | 3B | 4096 (KV cache) | Apache-2.0 | `.litertlm` | Cuantizado int4/int8 para on-device |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar |
| litert-community/SmolLM3-3B | 3B | no disponible | Apache-2.0 | `.litertlm` | Bundle oficial de LiteRT-LM citado en la model card |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- El fichero int4 falla el prompt largo en GPU Mac con activaciones fp16 por defecto (según el autor).
- La ventana de contexto está limitada a 4096 tokens por la configuración de la caché KV del bundle.
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base.
- Las mediciones de Raspberry Pi 5 y Pixel 8a corresponden a versiones anteriores de los ficheros y no se re-midieron tras la reescritura del grafo GPU.
- El repositorio tiene muy poca tracción (14 descargas, 0 likes) y es una conversión de terceros, no oficial.
- No se documenta soporte de tool calling, agentes ni visión.

## Enlaces

- Hugging Face: https://huggingface.co/Serkan007/SmolLM3-3B-LiteRT-LM
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/SmolLM3-3B
- Benchmark edge-compat (smollm3-3b): https://github.com/john-rocky/edge-compat/blob/main/cards/smollm3-3b/CARD.md
- Benchmark edge-compat (smollm3-3b-int8): https://github.com/john-rocky/edge-compat/blob/main/cards/smollm3-3b-int8/CARD.md
- Benchmark apple-silicon-llm-bench: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
