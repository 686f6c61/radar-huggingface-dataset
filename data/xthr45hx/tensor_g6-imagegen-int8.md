# xThr45hx/Tensor_G6-ImageGen-int8

## Resumen

Tensor_G6-ImageGen-int8 es una compilación cuantizada a int8 de Qwen-Image-2.1-Turbo, un diffusion transformer de 7.568.405.504 parámetros (aproximadamente 7B) de un solo flujo, derivado de Qwen Image y con un esquema de muestreo turbo de 8 pasos. El modelo base es propiedad de Qwen (Alibaba), y esta variante ha sido preparada por el usuario xThr45hx para ejecutarse en la NPU del SoC Google Tensor G6, presente en la familia Pixel 11 (Pixel 11, 11 Pro, 11 Pro XL y Fold).

El objetivo es la generación de texto a imagen completamente en dispositivo (on-device) en un teléfono móvil: el modelo produce imágenes de 512×512 píxeles en aproximadamente 39-42 segundos, ejecutando los 32 bloques del transformer, las proyecciones de entrada y salida y el decodificador VAE sobre la NPU, mientras que el codificador de texto Qwen3-VL-8B se ejecuta una vez por prompt en la CPU mediante llama.cpp con un GGUF Q4_0 incluido en el repositorio.

Su relevancia radica en demostrar que un modelo de difusión de 7B puede caber y ejecutarse con latencia interactiva en hardware móvil de gama alta, empleando cuantización a8w8 con SmoothQuant y ecualización de salida para controlar los valores atípicos de activación, y compilando los bloques con el compilador AOT de Google Tensor. La licencia Qwen Research restringe el uso a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) de un solo flujo, 32 bloques conjuntos de atención texto-imagen |
| Parametros totales | 7.568.405.504 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1152 tokens de máscara aditiva: 128 slots de texto + 1024 tokens de imagen; prompts de hasta 128 tokens |
| Tipos de cuantizacion | int8 (a8w8 estático en los 7 FC de cada bloque); codificador de texto en GGUF Q4_0 (también Q6_K y Q8_0 evaluados) |
| Idiomas soportados | no disponible (el modelo base es multimodal texto-imagen; la model card no detalla idiomas) |
| Licencia | Qwen Research License (other / qwen-research), solo uso no comercial de investigación y evaluación |
| Formato de pesos | Programas compilados para NPU (`program.dgc0`, ~212 MB por bloque) + GGUF Q4_0 en 5 shards para el codificador de texto |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer de un solo flujo con 32 bloques conjuntos que procesan simultáneamente 128 slots de texto y 1024 tokens de imagen mediante una máscara aditiva de tamaño [1152, 1152] construida en el host. El decodificador VAE transforma un latente [64, 32, 32] en una imagen RGBA de 512×512. El muestreo emplea un calendario turbo de 8 pasos con vectores de modulación por paso (`mod_img.f32`, `mod_txt.f32`) y sigmas precalculados. El codificador de texto es la parte textual de Qwen3-VL-8B, sin LM head, ya que la embedding se toma de la salida de la última capa.

La innovación técnica principal está en la cuantización: los bloques usan a8w8 (activaciones y pesos int8 estáticos) en los 7 FC de cada bloque. Dado que el DiT presenta valores atípicos masivos de activación (un a8w8 simple producía un 55 % de error relativo en un bloque y SmoothQuant solo llevaba a 32 bloques a un coseno de velocidad de 0,57), la solución combina SmoothQuant con α = 0,65 en cada entrada FC y ecualización de salida en las proyecciones `to_out` de atención y `out` del MLP, plegada en los vectores de puerta tanh. El resultado es un coseno de 0,993 en simulación CPU de los 32 bloques y 0,996 en NPU. Los bloques se compilaron con el compilador AOT de Google Tensor (SDK beta 2.3) y cada bloque tarda 78 ms en int8 (frente a 115 ms en FP16). No se dispone de información sobre el dataset de entrenamiento ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto a imagen (text-to-image) con resolución de 512×512 píxeles.
- Muestreo turbo de 8 pasos, optimizado para baja latencia en dispositivo.
- Ejecución híbrida NPU/CPU: bloques del transformer, proyecciones y VAE en la NPU; codificador de texto en CPU (llama.cpp) o alternativamente en NPU con el backend G6.
- Soporte de prompts de hasta 128 tokens con la misma máscara aditiva [1152, 1152].
- Renderizado por lotes de múltiples semillas con una sola carga de bloques (`qwen_gen --count N`, ~25 s por imagen adicional).
- Gestión de memoria adaptativa: mantiene residentes tantos bloques como quepan y transmite el resto mediante un hilo cargador (funciona en teléfonos de 12 GB, más lento).
- Modo de espera del codificador de texto (`--wait-te`) para solapar la codificación con el registro de bloques.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión de entrada más allá de la codificación textual del prompt.

## Casos de uso

- Generación de imágenes en dispositivo sin conexión: el modelo permite crear imágenes 512×512 directamente en un Pixel 11 sin enviar prompts a la nube, útil en aplicaciones de privacidad donde el contenido del prompt no debe salir del teléfono.
- Prototipado de interfaces de edición de imágenes: con ~39 s por imagen y ~25 s por semilla adicional, un desarrollador puede integrar generación iterativa en una app de diseño móvil para previsualizar variaciones de una escena.
- Evaluación de cuantización en hardware móvil: investigadores pueden comparar el coseno de velocidad (0,9957 en paso 0, 0,95-0,96 en los 8 pasos libres) frente a la referencia bf16 de diffusers para estudiar el impacto de a8w8 en difusión.
- Investigación sobre valores atípicos en DiT: el repositorio documenta la receta SmoothQuant + ecualización de salida, sirviendo como caso de estudio reproducible para cuantizar transformers de difusión con activaciones extremas.
- Demostración de inferencia en NPU con DarwinnApi2: el runner `qwen_gen` y `libnpu_g6` permiten a ingenieros de sistemas validar el uso directo del runtime de la NPU sin LiteRT.
- Generación de assets para aplicaciones móviles: iconos, fondos o ilustraciones de 512×512 generados localmente para apps que requieren contenido dinámico sin dependencia de servidores.
- Benchmarking térmico en móvil: la model card documenta que a estado térmico 2 de Android la NPU solo se ralentiza ~10 % (20,9 → 23,0 s/imagen) mientras la CPU del codificador se ralentiza 4-6× (2,9 → 17,7 s), lo que permite estudiar estrategias de reparto de carga NPU/CPU bajo estrés térmico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas propias de fidelidad y latencia:

| Metrica | Valor |
|---|---|
| Coseno de velocidad en paso 0 (prompt de calibración) | 0,9957 |
| Coseno de velocidad en paso 0 (prompt retenido) | 0,9898 |
| Coseno por paso con teacher forcing | 0,990-0,998 |
| Coseno del latente final tras 8 pasos libres | 0,95-0,96 |
| Coseno de los 32 bloques (simulación CPU) | 0,993 |
| Coseno de los 32 bloques (NPU) | 0,996 |
| Texto correcto (float / Q4_0 / Q6_K) | 11/12 · 12/12 · 11/12 |
| Conteo exacto de objetos (float / Q4_0 / Q6_K) | 8/12 · 9/12 · 11/12 |
| Otro contenido (float / Q4_0 / Q6_K) | 43/46 · 43/46 · 44/46 |
| Latencia extremo a extremo (Pixel 11 Pro XL, 16 GB) | 39 s en caliente / 42 s en frío |
| Tiempo por bloque (int8 / FP16) | 78 ms / 115 ms |

## Requisitos de hardware

- VRAM/memoria: cada bloque registrado ocupa 215 MB (211,6 MB de copia del programa más buffers pequeños) y todos comparten un scratch de 126 MB; los 32 bloques ocupan aproximadamente 7 GB. Con menos memoria libre, `qwen_gen` mantiene residentes los bloques que quepan y transmite el resto (funciona en teléfonos de 12 GB, más lento).
- Hardware objetivo: NPU del Google Tensor G6 en Pixel 11, 11 Pro, 11 Pro XL y Fold, con 16 GB de RAM recomendados para mantener los 32 bloques residentes.
- GPU: no aplica; el modelo está compilado para la NPU del Tensor G6 y no se documenta ejecución en GPU de escritorio (A100, H100, RTX 4090, etc.).
- Despliegue: runner propio `qwen_gen` + `llama-qwen-te` desde el repositorio `pixel-tensor-npu` (`apps/imggen`), sobre `libnpu_g6` con DarwinnApi2 directo, sin LiteRT. El codificador de texto usa llama.cpp con GGUF Q4_0 en 5 shards, o el backend G6 NPU de `backends/ggml`.
- Latencia y throughput medidos en Pixel 11 Pro XL (16 GB): codificador de texto Q4_0 en CPU con 6 hilos (39 tokens) 3,3 s en caliente / 5,2 s de lectura + 3,7 s en frío; registro de 32 bloques 7-16 s (limitado por flash, ~1 GB/s); denoise 8 pasos × 32 bloques ~22 s (2,65-2,9 s/paso); decodificador VAE 1,9 s; extremo a extremo 39 s en caliente y 42 s en frío. Con el codificador en NPU, ~10-16 s desde una caché de tiles de 6,9 GB.
- Comportamiento térmico: a estado térmico 2 de Android, las etapas NPU se ralentizan ~10 % (bloques 20,9 → 23,0 s/imagen, VAE sin cambios) mientras el codificador de texto en CPU se ralentiza 4-6× (decodificación 2,9 → 17,7 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tensor_G6-ImageGen-int8 (este) | 7,57B | 128 tokens de prompt + 1024 de imagen | 512×512 | Qwen Research (no comercial) | Hugging Face, compilado para Tensor G6 |
| Qwen/Qwen-Image-2.1-Turbo (base) | ~7B (según la model card) | no disponible | no disponible | Qwen Research | Hugging Face |
| Qwen/Qwen-Image (original) | no disponible | no disponible | no disponible | Qwen Research | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer diferencias de calidad frente a los modelos base. La comparativa se limita a parámetros, licencia y formato de despliegue.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial para investigación y evaluación; no se permite uso comercial sin autorización.
- Restricción de hardware: los pesos están compilados para la NPU del Google Tensor G6 (Pixel 11); no son portables a GPU de escritorio ni a otros SoC sin recompilación.
- Deriva de fidelidad: tras 8 pasos libres el latente final alcanza un coseno de 0,95-0,96 frente a la referencia bf16, por lo que el resultado reproduce la escena y composición pero no es una copia píxel a píxel.
- Resolución fija de 512×512 y prompts limitados a 128 tokens; no se documenta soporte para resoluciones mayores ni para prompts más largos.
- Dependencia de la memoria: en dispositivos de 12 GB el streaming de bloques reduce el rendimiento; en 16 GB los 32 bloques caben pero compiten con otros procesos (la model card menciona que tras ejecutar un modelo de chat de 6 GB la latencia en frío sube a 42 s).
- Sensibilidad térmica del codificador de texto en CPU: bajo estrés térmico la decodificación del prompt se ralentiza 4-6×, lo que puede dominar la latencia total si no se usa el backend NPU.
- Riesgo de alucinación visual y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación; el modelo base es de Qwen y hereda sus sesgos no cuantificados en esta ficha.
- Idiomas soportados: no disponible; la model card no especifica cobertura multilingüe del prompt.
- Requiere ejecución como root y variables de entorno específicas (`G6_MPS`, `G6_WL_TPU`, `G6_WL_MEM`, `G6_MONO_READ`, `G6_DROP_FILE_CACHE`, `LD_LIBRARY_PATH`) para acceder a la NPU.
- El repositorio ocupa 12,0 GB, lo que puede ser un obstáculo para dispositivos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/Tensor_G6-ImageGen-int8
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Repositorio del runner y backend NPU: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Kernels NPU referenciados: https://huggingface.co/xThr45hx/Tensor_G6-NPU-kernels
- Licencia: archivo `LICENSE` y `NOTICE` dentro del repositorio de Hugging Face
