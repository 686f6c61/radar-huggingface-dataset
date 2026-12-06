# tiny-random/hy4

## Resumen

tiny-random/hy4 es un checkpoint de prueba de inicialización aleatoria derivado de tencent/Hy4, un modelo vision-lenguaje de tipo image-text-to-text. Lo publica la organización tiny-random con el propósito explícito de servir como banco de pruebas para depuración de infraestructura de inferencia y para validar la integración del modelo original en librerías como Transformers y SGLang. No es un modelo entrenado: sus pesos son aleatorios y su única utilidad es verificar que el pipeline (procesador, torre de visión, backbone de lenguaje, plantilla de chat y parsers) funciona de extremo a extremo.

El repo conserva la estructura arquitectónica del Hy4 original con dimensiones reducidas: 10 capas de backbone (1 densa y el resto MoE), anchura oculta de 8, 32 expertos enrutados con top-k 8 y un experto compartido, y una torre de visión de 4 capas con anchura 64. El total de parámetros reales según safetensors es de 10.043.750. La arquitectura de referencia es HYV4-VL, con atención MLA, conexiones hiper (iHC) de 4 flujos, indexador DSA con top-k 2.048 y un drafter DFly2 de 5 capas densas MLA presente en el checkpoint pero no ejecutado por la clase de Transformers.

Su relevancia es práctica para ingeniería: permite probar despliegues con SGLang y Transformers sin necesidad de reservar 1,55 TB de pesos BF16, y valida rutas de código que aún no están en versiones estables (la clase `hy_v4_vl` requiere una rama concreta de Transformers y el soporte SGLang vive en un PR no publicado). No debe confundirse con el modelo Hy4 real ni usarse para tareas de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HYV4-VL (vision-lenguaje, transformer con MLA, MoE e iHC) |
| Parametros totales | 10.043.750 |
| Parametros activos | no disponible (MoE con 32 expertos enrutados, top-k 8, 1 compartido) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo SGLang usa `--context-length 4096`) |
| Tipos de cuantizacion | no disponible (pesos en BF16 y algunos tensores en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 20,14 MB) |

## Arquitectura y entrenamiento

El modelo replica la topología de tencent/Hy4 a escala diminuta. El backbone consta de 10 capas: una densa y el resto con mezcla de expertos (MoE), con anchura oculta de 8 y anchura MLP densa de 128. El enrutamiento usa 32 expertos enrutados con top-k 8 y un experto compartido, con tamaño intermedio de experto de 128. La atención es MLA con 8 cabezas Q, dimensiones no-RoPE/RoPE/V de 32/64/32 y rangos LoRA Q/KV de 64/512. Incorpora un indexador DSA con 32 cabezas, dimensión 128 y top-k 2.048, con cadencia de capa completa en 0, 1 y luego cada 4 capas, además de 4 flujos de conexiones hiper (iHC) con pre-ramas con compuerta, gating MLA elementwise, sinks aprendidos y clamp SwiGLU de 10. La torre de visión tiene 4 capas, anchura 64 y anchura de salida 8. El vocabulario es de 120.832 filas con embeddings no atados. Las secciones M-RoPE son 12/10/10, igual que en el modelo fuente.

El checkpoint conserva el drafter DFly2 del modelo original (5 capas densas MLA con fusión y corrección oculta), aunque la clase `hy_v4_vl` de Transformers no lo ejecuta. La precisión del checkpoint es BF16, con FP32 en iHC, attention sinks y sesgo de corrección del router. No ha habido entrenamiento: los pesos son de inicialización aleatoria, no hay datos de entrenamiento, RLHF ni DPO asociados a este repo. La innovación técnica que permite validar es la atención Gated DSA con sinks aprendidos, que carece de kernel optimizado en Transformers y obliga a usar atención eager en ese backend.

## Capacidades

- Generación de texto condicionada por imagen y vídeo: el pipeline `image-text-to-text` acepta entradas multimodales combinadas en un mismo mensaje.
- Procesamiento de vídeo: soporta frames como array NumPy o contenedor de vídeo (mp4) con metadatos de frames (`VideoMetadata`), con `do_sample_frames=False` en el ejemplo de Transformers.
- Procesamiento de imagen: entrada PIL o `image_url` (ruta local o base64 `data:` URI) en el servidor SGLang.
- Plantilla de chat conversacional con roles (`user`) y contenido multimodal por partes.
- Soporte de tool calling y reasoning parser en SGLang mediante `--tool-call-parser auto` y `--reasoning-parser auto` (flags de servidor, no capacidades entrenadas).
- Compatibilidad con la API OpenAI Chat Completions a través de SGLang (`/v1/chat/completions`).
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Validación de integración en Transformers: ejecutar el ejemplo verificado con `AutoModelForImageTextToText` y `AutoProcessor` para comprobar que la clase `hy_v4_vl` carga, procesa imagen y vídeo y genera tokens sin NaN en los logits.
- Pruebas de humo en SGLang: levantar `sglang serve` con `--tp 2` y `--context-length 4096` para verificar que el parser de razonamiento y el de tool calling arrancan correctamente antes de desplegar el Hy4 real.
- Depuración de pipelines multimodales: comprobar que `mm_token_type_ids` contiene tokens de imagen (1) y de vídeo (2) en una misma petición, útil para testear preprocesadores propios.
- CI/CD de infraestructura de inferencia: incluir este checkpoint en tests automáticos que validen actualizaciones de Transformers o SGLang sin consumir GPUs de gran memoria ni descargar 1,55 TB.
- Desarrollo de clientes OpenAI-compatibles: probar SDKs y wrappers contra un endpoint local que acepta `image_url` y `video_url` con respuestas deterministas en modo `do_sample=False`.
- Verificación de kernels y precisión: comparar atención eager frente a kernels optimizados (flashinfer, `sgl-fa3`, `sgl-flash-mla`) en un modelo pequeño para detectar divergencias numéricas antes de escalar.
- Formación y demos de arquitectura: inspeccionar la estructura MoE + MLA + iHC en un checkpoint de 20 MB para explicar el diseño sin necesidad de infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es de inicialización aleatoria y no está entrenado, por lo que cualquier métrica de calidad (MMLU, HumanEval, GSM8K, etc.) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 20,14 MB en safetensors; en BF16 con overhead de activaciones y procesador, cabe holgadamente en cualquier GPU con más de 1 GB de VRAM. El ejemplo SGLang usa `--tp 2`, lo que sugiere validación en 2 GPUs, pero no es un requisito de memoria.
- GPU recomendadas: cualquier GPU CUDA moderna sirve para pruebas; el ejemplo documenta un H20 con driver 535 y stack CUDA 13 (torch 2.14.1+cu130, flashinfer 0.7.4).
- Cabe en GPU de consumo: sí, en cualquier RTX con soporte CUDA (p. ej. RTX 3060 en adelante); también en CPU con Transformers en eager.
- Opciones de despliegue: Transformers (rama `439bba079891ecd766900e8ce80ee961b94ef132`, atención eager) y SGLang (PR #51672, `git+https://github.com/sgl-project/sglang.git@a0804a2f99719f5666ed2018e5d00a75645de6a8#subdirectory=python`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Al ser un modelo de 10 M de parámetros, la latencia estará dominada por el preprocesado de imagen/vídeo y el arranque del servidor, no por el cálculo.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (checkpoints tiny de prueba para modelos vision-lenguaje) en la información disponible.

## Limitaciones y advertencias

- Pesos de inicialización aleatoria: el modelo no ha sido entrenado y sus salidas no tienen significado; no debe usarse para inferencia real, evaluación de calidad ni producción.
- Licencia no disponible: al no declararse licencia, no hay garantía de uso comercial ni de redistribución; hay que remitirse al modelo base tencent/Hy4 para condiciones.
- Dependencia de código no estable: la clase `hy_v4_vl` no está en una versión publicada de Transformers y el soporte SGLang vive en un PR; las APIs pueden cambiar sin aviso.
- Sin kernel optimizado para Gated DSA con sinks aprendidos en Transformers: obliga a atención eager, con mayor consumo de memoria y menor velocidad que una implementación optimizada.
- El drafter DFly2 está presente en el checkpoint pero no se ejecuta desde Transformers, por lo que no se puede validar la decodificación especulativa con ese backend.
- Idiomas y sesgos: no disponible; al no haber entrenamiento, no hay sesgos aprendidos, pero tampoco cobertura lingüística verificable.
- Riesgo de alucinación: irrelevante en la práctica porque la salida es ruido; no usar como referencia de comportamiento del Hy4 real.
- El ejemplo SGLang requiere variables de entorno específicas (`SGLANG_SKIP_SGL_KERNEL_VERSION_CHECK=1`) y, en H20 con driver 535, anteponer `libcuda.so.1` de `cuda-compat-13` a `LD_LIBRARY_PATH` y `LIBRARY_PATH`.
- Tamaño del repo reportado como 0.0 GB en Hugging Face frente a 20,14 MB del safetensors: posible inconsistencia de metadatos a tener en cuenta al automatizar descargas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiny-random/hy4
- Modelo base: https://huggingface.co/tencent/Hy4
- Rama de Transformers requerida: https://github.com/huggingface/transformers/tree/439bba079891ecd766900e8ce80ee961b94ef132
- PR de SGLang con soporte Hy4-VL: https://github.com/sgl-project/sglang/pull/51672
- Commit de SGLang referenciado: https://github.com/sgl-project/sglang/commit/a0804a2f99719f5666ed2018e5d00a75645de6a8
- Cookbook de SGLang para Hy4: https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4
- Script de creación del repo: https://huggingface.co/tiny-random/hy4/blob/main/.meta/create_model.py
- Log de estructura del modelo: https://huggingface.co/tiny-random/hy4/blob/main/.meta/model.log
- Entorno de creación: https://huggingface.co/tiny-random/hy4/blob/main/.meta/env.json
