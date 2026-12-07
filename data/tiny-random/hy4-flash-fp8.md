# tiny-random/hy4-flash-fp8

## Resumen

`tiny-random/hy4-flash-fp8` es un checkpoint diminuto inicializado de forma aleatoria, derivado de `tencent/Hy4-flash-FP8`, publicado por el usuario `tiny-random` con fines exclusivos de prueba y depuración. No es un modelo entrenado ni utilizable en producción: su función es servir como banco de pruebas reproducible para validar la carga, el parseo y la ejecución de la arquitectura Hy4-flash en su variante FP8 nativa, sin necesidad de descargar los 287 GB del checkpoint original.

El modelo replica la topología del modelo base (transformer híbrido con atención indexada, sliding window attention, Latent-MoE y memoria Engram) pero con dimensiones reducidas: 10 capas en lugar de 42, anchura oculta de 128 en lugar de 3.072, y 8 expertos enrutados en lugar de 512. El resultado son 46.038.154 parámetros totales en un único archivo `model.safetensors` de 87 MB.

Su relevancia es operativa: Hy4-flash no tiene implementación en Transformers y sus expertos FP8 nativos no son cargables por esa librería, por lo que este repositorio se valida únicamente con SGLang (PR #51672). Para desarrolladores que necesiten integrar o depurar el soporte de Hy4-flash en sus propios pipelines, este checkpoint permite iterar rápido sobre la lógica de carga sin incurrir en costes de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (HYV4-Flash FP8): atención indexada + sliding window attention (SWA), MLP denso + Latent-MoE, memoria Engram, draft DFly2 |
| Parametros totales | 46.038.154 |
| Parametros activos | 8 expertos enrutados de 8 totales, top-k 8, 1 compartido (configuración tiny; el modelo base usa 512 expertos, top-k 16) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de SGLang usa `--context-length 4096`; la ventana SWA es de 512) |
| Tipos de cuantizacion | FP8 nativo E4M3 con escala de bloque 128x128 y `scale_inv` en BF16 en expertos, `o_proj`, `linear_gate`, `q_b_proj` y MLP+atención de DFly; embeddings, ViT, indexers, Latent-MoE y Engram permanecen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (un único archivo `model.safetensors`, 87 MB) |

## Arquitectura y entrenamiento

El checkpoint reproduce la arquitectura HYV4-Flash del modelo base con un factor de reducción drástico. La columna vertebral consta de 10 capas con una cadencia de atención de 2 capas indexadas más 2 bloques de (3 SWA + 1 indexada), frente a las 42 capas del original. El MLP se compone de 1 capa densa y 9 capas Latent-MoE; cada experto tiene anchura intermedia y latente de 128. La anchura oculta es de 128 (frente a 3.072 del base), elegida porque la GEMM FP8 con escala de bloque exige que la dimensión de reducción K sea múltiplo de 128, y `hidden` es la K de `linear_gate`.

La atención usa 8 cabezas Q con dimensiones no-RoPE/RoPE/V de 32/64/32, y rangos LoRA Q/KV de 128/512. Incorpora memoria Engram de 2 capas, 2 órdenes y 8 cabezas por orden, un indexador comprimido con recuerdo grueso de etapa 2 y ratio 4, y un draft DFly2 con 5 capas densas MLA más fusión y corrección oculta. El vocabulario es de 120.832 filas con embeddings no atados, que dominan el tamaño del repo (~62 MB a hidden 128).

No hay entrenamiento: los pesos están inicializados aleatoriamente. El repositorio se genera con el script `.meta/create_model.py` y el modelo card indica que ha sido producido por DeepSeek-V4.1-Flash. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO, porque no existe tal entrenamiento.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`): el modelo acepta mensajes con partes `image_url` y texto, y produce texto.
- Conversación multi-turno mediante la API de chat compatible con OpenAI.
- Procesamiento de imágenes y texto conjuntamente, con la misma estructura de entrada que el modelo base (texto e imagen).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un checkpoint aleatorio no exhibe capacidades reales de razonamiento.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio, visión avanzada): la arquitectura base incluye visión (ViT), pero el checkpoint tiny no ha sido entrenado y no demuestra ninguna capacidad funcional.

## Casos de uso

- Depuración del cargador de SGLang para Hy4-flash: permite validar el parseo de la configuración, la asignación de pesos FP8 con escala de bloque y la ejecución del grafo sin descargar los 287 GB del checkpoint real, reduciendo el ciclo de iteración a segundos.
- Pruebas de integración continua en pipelines de despliegue: al ocupar 87 MB, se puede incluir en contenedores de test para verificar que la versión de SGLang, CUDA y flashinfer del entorno arranca correctamente con la arquitectura Hy4.
- Validación de la API compatible con OpenAI: sirve para comprobar el contrato de mensajes con contenido multimodal (`image_url` + texto) y el formato de respuesta antes de conectar el modelo grande.
- Desarrollo de herramientas de inspección de checkpoints: útil para escribir scripts que recorran tensores, verifiquen la presencia de `scale_inv` en BF16 y comprueben las exclusiones de cuantización (embeddings, ViT, indexers, Latent-MoE, Engram en BF16).
- Reproducción de incidencias reportadas en el PR de SGLang: permite a los mantenedores reproducir bugs de carga o de kernel sin disponer de H20 ni de 287 GB de almacenamiento.
- Formación y documentación: sirve como ejemplo didáctico de la topología Hy4-flash (atención indexada, SWA, Latent-MoE, Engram, DFly2) para explicar la arquitectura con un modelo manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo es de inicialización aleatoria y no ha sido entrenado, por lo que cualquier métrica de calidad sería carente de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos (87 MB en safetensors, con mezcla de FP8 E4M3 y BF16); el consumo real vendrá dominado por el runtime de SGLang, las cachés KV y los buffers de flashinfer.
- GPU recomendadas: el ejemplo verificado usa `--tp 2` sobre una H20 con driver 535 y CUDA 13 (torch 2.14.1+cu130, flashinfer 0.7.4, `sgl-fa3`, `sgl-flash-mla`). No se especifican otras GPU validadas.
- Cabe en GPU de consumo: no hay confirmación en la información proporcionada; el tamaño de pesos lo permitiría, pero la pila requerida (CUDA 13, SGLang desde commit, kernels flashinfer) no está validada en GPU de consumo.
- Opciones de despliegue: SGLang (PR #51672, instalación desde `git+https://github.com/sgl-project/sglang.git@a0804a2f99719f5666ed2018e5d00a75645de6a8#subdirectory=python`). Transformers no puede cargar los expertos FP8 nativos y no existe modelo Hy4-flash publicado para esa librería. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Variables de entorno necesarias: `SGLANG_SKIP_SGL_KERNEL_VERSION_CHECK=1`; en H20 con driver 535, anteponer el `libcuda.so.1` extraído de `cuda-compat-13` a `LD_LIBRARY_PATH` y `LIBRARY_PATH`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (checkpoints tiny de prueba derivados de arquitecturas híbridas con FP8 nativo y soporte exclusivo en SGLang).

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: el modelo no produce salidas coherentes ni útiles; cualquier uso generativo carece de sentido.
- No es un modelo entrenado: no ha pasado por preentrenamiento, ajuste supervisado ni RLHF/DPO, por lo que no tiene capacidades de razonamiento, código, matemáticas ni visión funcionales.
- Licencia no disponible: no se puede asumir permiso de uso comercial; hay que consultar la licencia del modelo base `tencent/Hy4-flash-FP8` antes de cualquier uso derivado.
- Dependencia estricta de SGLang: no carga en Transformers y requiere una versión no publicada en wheel, con CUDA 13 y kernels específicos; la portabilidad es muy limitada.
- Configuración no representativa: `hidden_size` es 128 por una restricción del kernel FP8 (K % 128 == 0), no por diseño del modelo; los resultados de depuración no se extrapolan directamente al modelo completo.
- Idiomas no declarados: no hay información sobre cobertura lingüística.
- Riesgo de alucinación: irrelevante en la práctica porque la salida es ruido, pero conviene no confundir este checkpoint con el modelo Hy4-flash real.
- Tamaño de vocabulario desproporcionado: las matrices de tokens BF16 no atadas suponen ~62 MB de los 87 MB totales, lo que constituye una excepción declarada al objetivo de 30 MB del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tiny-random/hy4-flash-fp8
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- PR de SGLang con soporte FP8 nativo para Hy4-flash: https://github.com/sgl-project/sglang/pull/51672
- Commit de SGLang usado en el ejemplo: https://github.com/sgl-project/sglang.git@a0804a2f99719f5666ed2018e5d00a75645de6a8
- Cookbook de Hy4-flash en SGLang: https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4-flash
- Script de creación del repo: `.meta/create_model.py` (dentro del repositorio)
- Log de estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno de generación: `.meta/env.json` (dentro del repositorio)
