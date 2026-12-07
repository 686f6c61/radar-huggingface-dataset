# yujiepan/inkling2-loop-tiny-random

## Resumen

`yujiepan/inkling2-loop-tiny-random` es un modelo diminuto de inicialización aleatoria derivado de `thinkingmachines/Inkling-2-Mini`, publicado por el usuario yujiepan con fines exclusivos de prueba y depuración de infraestructura de inferencia. No es un modelo entrenado ni utilizable en producción: sus pesos son aleatorios y su único propósito es reproducir la topología del modelo original (arquitectura de bucle con mezcla de expertos, torre de visión y decodificación especulativa MTP) a una escala manejable de 94,9 millones de parámetros totales.

El interés técnico del checkpoint reside en que replica fielmente la geometría del modelo fuente: 12 capas de decodificador organizadas en 6 bloques de atención residual, un núcleo de bucle con 3 pasadas y 24 visitas de capa, ciclo de atención de 5 ventanas deslizantes más 1 atención global, 96 expertos enrutados con 8 activos por token, y precisión mixta NVFP4/MXFP8 en los expertos. Esta fidelidad estructural permite validar kernels, planificadores de memoria y particionado de tensor/expertos en SGLang sin necesidad de cargar los 20,16 GB del modelo completo.

El modelo se distribuye en dos ficheros safetensors (153,8 MB y 6,7 MB) con un total de 0,2 GB de repositorio, e incluye capas MTP (multi-token prediction) con 3 capas, tamaño de bloque 8 y rango de Markov 8. La model card documenta explícitamente su uso mediante SGLang con una revisión concreta del repositorio y una configuración de ejemplo verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y núcleo de bucle (looped core), atención híbrida SWA/global, torre de visión y capas MTP |
| Parametros totales | 94.976.276 |
| Parametros activos | 8 expertos enrutados por token sobre 96 totales (dato de parametros activos exactos no disponible) |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--context-length 2048`) |
| Tipos de cuantizacion | Pesos en BF16, F32, F8_E4M3 y U8 empaquetados; expertos en NVFP4 y MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, `mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una versión reducida del Inkling-2-Mini con inicialización aleatoria; no ha sido entrenado. La topología consta de 12 capas de decodificador agrupadas en 6 bloques de atención residual, con un núcleo de bucle que ejecuta entre 6 y 11 capas por pasada y 3 pasadas por token, totalizando 24 visitas de capa. El ciclo de atención alterna 5 capas de ventana deslizante (SWA) con 1 capa de atención global, completando dos ciclos en el modelo diminuto.

La mezcla de expertos emplea 96 expertos enrutados con 8 activos por token, distribuidos en dos regiones de precisión: 10 capas con expertos NVFP4 y 2 capas con expertos MXFP8. El ancho oculto es 128 y el ancho de experto también 128 (frente a 2.304 y 1.152 del modelo fuente), con 8 cabezas de consulta, 4 cabezas KV y dimensión de cabeza 128. La torre de visión tiene ancho 32 y 4 capas (frente a 1.024 y 23 en el original). El vocabulario es de 201.024 tokens con embeddings no atados.

Incluye capas MTP (3 capas, tamaño de bloque 8, rango de Markov 8) con puntos de extracción de características en las capas 5, 11, 23 y 24, destinadas a decodificación especulativa. El checkpoint contiene 62,03 M elementos BF16, 9,75 K F32, 12,39 M F8_E4M3 y 23,89 M U8, incluyendo pesos y escalas empaquetados.

## Capacidades

- Generación de texto conversacional mediante endpoint compatible con OpenAI (estructura `messages`), aunque con pesos aleatorios la salida no es coherente.
- Procesamiento de imagen y texto (`image-text-to-text`): acepta partes de contenido `image_url` con URL `data:` en base64.
- Soporte de tool calling mediante el parser `inkling2` configurado en SGLang.
- Soporte de razonamiento con el parser `inkling` (etiquetas think).
- Validación de decodificación especulativa MTP con 3 capas y bloque de 8.
- Prueba de particionado tensor-paralelo y expert-paralelo (`--tp 2 --ep 2` en el ejemplo).
- Capacidades multilingües: no disponible.
- Visión: torre de 4 capas con ancho 32, suficiente para validar el pipeline multimodal, no para tareas reales.

## Casos de uso

- Pruebas de integración de SGLang: sirve para verificar que una revisión concreta del runtime (PR #51926) resuelve correctamente prefill y decode en grafos completos con arquitecturas de bucle y MoE, sin incurrir en los 20 GB del modelo fuente.
- Depuración de kernels NVFP4 y MXFP8: al replicar las dos regiones de precisión de expertos (10 capas NVFP4, 2 capas MXFP8), permite validar rutas de cuantización mixta en hardware SM90 con el suelo de Marlin para ancho oculto 128.
- Validación de particionado tensor/expert-parallel: con 96 expertos y 8 activos, se puede comprobar el reparto `--tp 2 --ep 2` y detectar desbalances o errores de comunicación colectiva.
- Pruebas de pipeline multimodal: la torre de visión de 4 capas y el endpoint `image-text-to-text` permiten verificar el flujo de imágenes en base64 de extremo a extremo en CI.
- Verificación de decodificación especulativa MTP: las 3 capas MTP con bloque 8 y rango de Markov 8 permiten probar la lógica de aceptación/rechazo de tokens sin coste computacional relevante.
- Smoke tests en CI/CD: con 0,2 GB de repositorio y 94,9 M parámetros, se puede cargar en cualquier runner con GPU modesta para detectar regresiones en el parser de tool calling o en el parser de razonamiento.
- Pruebas de planificación de memoria: el flag `--mem-fraction-static 0.2` y el contexto de 2.048 tokens permiten calibrar el planificador de KV cache en topologías de bucle con atención híbrida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo de inicialización aleatoria, cualquier métrica de calidad (MMLU, HumanEval, GSM8K) carecería de significado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 para los 94,9 M parámetros, más overhead de KV cache y activaciones; el ejemplo oficial usa `--mem-fraction-static 0.2`.
- GPU recomendadas: el ejemplo apunta a hardware SM90 (H100/H200) por el suelo de Marlin para ancho oculto 128 y por los kernels NVFP4; también puede ejecutarse en A100 y RTX 4090 para pruebas funcionales, aunque las rutas NVFP4 pueden no estar disponibles.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060 en adelante) e incluso en CPU para pruebas de carga.
- Opciones de despliegue: SGLang es la vía documentada y verificada (revisión `87d973030a5903c52b656e43bad37de15a4c9132`, instalación con `SGLANG_BUILD_RUST_EXTS=none`). Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están soportados por la topología de bucle y precisión mixta.
- Latencia y throughput: no disponibles; el ejemplo usa `--watchdog-timeout 1800` y decodificación plana sin DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Proposito |
|---|---|---|---|---|---|
| yujiepan/inkling2-loop-tiny-random | 94,9 M | no disponible (ejemplo 2.048) | MoE + bucle + visión + MTP | no disponible | Pruebas de infraestructura |
| thinkingmachines/Inkling-2-Mini | ~18,2 B (según recuento de tensores del checkpoint) | no disponible | MoE + bucle + visión + MTP | no disponible | Modelo real |
| Alternativas de prueba tipo "tiny-random" de otros autores | Variable | Variable | Variable | Variable | Pruebas de infraestructura |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: el modelo no produce texto, código ni respuestas coherentes; cualquier uso generativo es inválido.
- No es un modelo entrenado: no ha visto datos, no tiene RLHF ni DPO, y no dispone de capacidades reales de razonamiento, matemáticas o código.
- Licencia no disponible: no se puede asumir permiso de uso comercial; la licencia del modelo base (`thinkingmachines/Inkling-2-Mini`) tampoco se especifica en la información proporcionada.
- Idiomas no disponibles: no hay declaración de cobertura lingüística.
- Dependencia estricta de SGLang: la topología de bucle, la precisión mixta NVFP4/MXFP8 y las capas MTP no son compatibles con runtimes convencionales; requiere una revisión concreta del repositorio.
- El ejemplo oficial advierte de no usar flags de CUDA graph, ya que esa revisión resuelve prefill y decode a grafos completos.
- El ancho oculto 128 está fijado al suelo de Marlin en SM90; en otras arquitecturas el comportamiento de los kernels puede diferir.
- Riesgo de confusión: el nombre puede llevar a pensar que es un modelo funcional de Inkling-2-Mini; la model card indica explícitamente que es para testing y debugging.
- La model card indica que el repositorio fue generado por GPT-6.1-Sol, lo que conviene tener en cuenta al auditar la procedencia de los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujiepan/inkling2-loop-tiny-random
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Script de creación: `.meta/create_model.py` (dentro del repositorio)
- Estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno: `.meta/env.json` (dentro del repositorio)
- Repositorio SGLang: https://github.com/sgl-project/sglang
- Revisión SGLang usada: https://github.com/sgl-project/sglang/commit/87d973030a5903c52b656e43bad37de15a4c9132
- PR de SGLang referenciada: PR #51926 (no se dispone de URL directa en la información proporcionada)
