# SkootrAI/SenseNova-Loop-9B-premix

## Resumen

SenseNova-Loop-9B-premix es una cuantización mixta NVFP4 no oficial del modelo multimodal sensenova/SenseNova-Loop-9B, empaquetada por Skootr en el formato propietario de pesos `.2sw` para su motor de inferencia 2stroke. No se trata de un checkpoint GGUF, Safetensors ni MLX: el fichero solo se puede ejecutar con el motor 2stroke, lo que limita su portabilidad pero permite aprovechar optimizaciones específicas como la decodificación especulativa con la cabeza MTP incluida.

El modelo base, desarrollado por SenseTime, es un modelo de 9.000 millones de parámetros con arquitectura híbrida (atención lineal GDN y componentes mHC) y capacidad de visión, empaquetado aquí con las capas lineales del LM en 4 bits NVFP4 (W4A16) mientras embeddings, `lm_head`, torre de visión y drafter se mantienen en BF16/FP32. El build ocupa 9,40 GB y contiene 1.472 tensores verificados por SHA-256.

Es relevante para quienes ya operan el motor 2stroke en hardware AMD (R9700 o Strix Halo) y buscan un modelo multimodal de ~9B con decodificación especulativa nativa y contexto de imagen/vídeo multi-frame, a costa de renunciar a los formatos y ecosistemas de despliegue convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal GDN y componentes mHC (modelo base SenseNova-Loop-9B); cuantización mixta NVFP4 |
| Parametros totales | 9B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 en 200 matrices lineales del LM (escalas E4M3 per-16 min-MSE); BF16/FP32 en embeddings, `lm_head`, mHC/GDN a/b, torre de visión y drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.2sw` (exclusivo del motor 2stroke); no es GGUF, Safetensors ni MLX |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura híbrida que combina atención lineal del tipo GDN con bloques mHC, orientada a reducir el coste de atención en contextos largos. Esta build no reentrena el modelo: aplica una cuantización post-entrenamiento mixta en la que 200 matrices lineales del LM pasan a NVFP4 con escalas E4M3 calculadas por bloques de 16 con criterio min-MSE (SNR medido de 21,71 dB), mientras los componentes sensibles a precisión (embeddings, `lm_head`, parámetros `a`/`b` de mHC y GDN, torre de visión y drafter) se conservan en BF16 o FP32.

El paquete incluye además una cabeza MTP (multi-token prediction) de una capa en BF16 que actúa como drafter para decodificación especulativa nativa, empaquetada dentro del propio fichero `.2sw`. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general (modelo de lenguaje de 9B).
- Comprensión de imagen y vídeo multi-frame gracias a la torre de visión incluida en BF16.
- Pipeline `image-text-to-text`: entrada multimodal con salida textual.
- Decodificación especulativa mediante cabeza MTP de 1 capa (hasta 8 tokens de borrador configurables).
- Generación de código y salida estructurada (el autor destaca mejoras de velocidad en generación de código y estructurada con `--spec`).
- Servidor compatible con la API de OpenAI (`/v1`) a través de `2stroke serve`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estación de trabajo AMD: servir el modelo con `2stroke serve` en una Radeon AI PRO R9700 (32 GB) para consultas image-text-to-text con ~1.900 tok/s de prefill y ~43-47 tok/s de decodificación, adecuado para prototipado interactivo.
- Generación de código asistida con baja latencia: activar `--spec` para aprovechar la cabeza MTP y obtener 46-52 tok/s en generación de código Python iterativo, útil en editores o CLIs que requieran respuestas rápidas.
- Análisis de vídeo multi-frame: la torre de visión en BF16 permite procesar secuencias de fotogramas para tareas de descripción, resumen o QA sobre vídeo corto.
- Despliegue en hardware integrado: en AMD Strix Halo (memoria unificada) el modelo rinde ~19-24 tok/s de decodificación, lo que lo hace viable para asistentes de escritorio o portátiles sin GPU discreta.
- Backend compatible con OpenAI para herramientas existentes: cualquier cliente que hable con `/v1` puede apuntar a `http://127.0.0.1:8080/v1` con `"model": "sensenova-loop-9b"`, facilitando migraciones sin cambiar código de aplicación.
- Evaluación de cuantizaciones NVFP4: sirve como referencia práctica para medir la calidad de W4A16 con escalas E4M3 en un modelo de 9B frente al checkpoint original en BF16.
- Chat multimodal integrado: la UI web incluida en `2stroke serve` permite probar interacciones imagen+texto sin desarrollar frontend propio.

## Benchmarks y rendimiento

El autor publica métricas de inferencia (no de calidad) medidas con `2stroke serve`, `temperature=0`, KV cache `turbo4` de 4 bits y 56 capas densas virtuales por token:

| Hardware | pp512 (tok/s) | pp2048 (tok/s) | Decode sin MTP (tok/s) | Decode con `--spec` (tok/s) |
|---|---:|---:|---:|---:|
| AMD Radeon AI PRO R9700 (gfx1201, 32 GB) | 1.894 | 1.845 | 43,1-46,8 | 46,4-52,3 |
| AMD Strix Halo iGPU (gfx1151, unificada) | 889 | 861 | 19,4-21,1 | 20,8-24,5 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero `.2sw` ocupa 9,40 GB; se necesita margen adicional para KV cache (configurable en 4 bits con `turbo4`) y buffers de activación, por lo que 12-16 GB de VRAM o memoria unificada es un mínimo razonable.
- GPU verificadas por el autor: AMD Radeon AI PRO R9700 (32 GB, gfx1201) y AMD Strix Halo iGPU (gfx1151, memoria unificada).
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el motor 2stroke y el formato `.2sw` son específicos y la información solo documenta hardware AMD.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con ≥12 GB, aunque no hay validación oficial fuera de las dos plataformas AMD citadas.
- Opciones de despliegue: exclusivamente el motor 2stroke (`2stroke serve`, `2stroke chat`, `2stroke pull`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; prefill ~1.894 tok/s y decode ~43-52 tok/s en R9700; ~889 tok/s y ~19-24 tok/s en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-premix (esta build) | 9B | no disponible | `.2sw` (2stroke) | Apache 2.0 | Hugging Face, solo motor 2stroke |
| sensenova/SenseNova-Loop-9B (original) | 9B | no disponible | Safetensors (BF16) | Apache 2.0 | Hugging Face |
| Alternativas cuantizadas GGUF de ~9B | 9B | variable | GGUF | variable | Amplia (llama.cpp, Ollama) |

La comparación con modelos de la misma categoría (p. ej. Qwen2.5-VL-7B, Llama-3.1-8B) no está disponible en la información proporcionada; no se han publicado métricas de calidad que permitan un contraste riguroso.

## Limitaciones y advertencias

- Cuantización no oficial: no está avalada por SenseTime; la calidad puede diferir del checkpoint original en BF16.
- Formato propietario `.2sw`: solo funciona con el motor 2stroke, lo que impide usar vLLM, llama.cpp, Ollama, TGI u otras herramientas estándar.
- Soporte de hardware limitado: solo se han validado plataformas AMD (R9700 y Strix Halo); no hay datos para NVIDIA ni Apple Silicon.
- Sin benchmarks de calidad publicados: no se puede verificar la degradación introducida por NVFP4 (SNR de 21,71 dB es una métrica de reconstrucción de pesos, no de rendimiento de tareas).
- Idiomas y contexto no documentados: se desconoce la ventana de contexto efectiva y la cobertura lingüística.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones de fidelidad.
- Sesgos: no disponible información específica sobre sesgos del modelo base o de la cuantización.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base conserva su propia licencia (Apache 2.0) y el autor declara no estar afiliado a SenseTime.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy incipiente, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SkootrAI/SenseNova-Loop-9B-premix
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Motor 2stroke: https://github.com/SkootrAI/2stroke
- Skootr: https://skootr.ai
- Script de instalación: https://skootr.ai/2stroke.sh
