# yujiepan/ling-3.2-flash-tiny-random

## Resumen

`yujiepan/ling-3.2-flash-tiny-random` es un checkpoint de juguete (tiny) generado a partir de `inclusionAI/Ling-3.2-flash`, un modelo multimodal de tipo image-text-to-text con arquitectura MoE híbrida KDA/MLA y torre de visión. El autor, yujiepan, lo publica con inicialización aleatoria y sin entrenamiento, con el único propósito de servir como banco de pruebas para depuración e integración de infraestructura de inferencia (en concreto SGLang) sobre la arquitectura `bailing_moe_v3_vl`.

No es un modelo utilizable para tareas reales: sus pesos son aleatorios y no ha visto datos de entrenamiento. Su interés es técnico, ya que reproduce fielmente la topología del modelo original (capas MoE, atención híbrida con KDA y MLA, cabecera MTP, torre de visión y precisión FP8 por bloques) pero con dimensiones reducidas, de modo que cabe en un único fichero de 141 MB y puede servirse con TP=4 en hardware modesto.

El checkpoint declara 100.275.616 parámetros reales según safetensors, aunque la model card describe la estructura interna con anchos ocultos de 128, 16 expertos enrutados con top-k 8 y 16 capas de decodificador, por lo que el recuento efectivo de parámetros del modelo base es sustancialmente mayor. La licencia y los idiomas no están declarados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida KDA/MLA (`bailing_moe_v3_vl`), transformer con torre de visión |
| Parámetros totales | 100.275.616 (checkpoint tiny; el modelo base Ling-3.2-flash es de escala mucho mayor) |
| Parámetros activos | no disponible (top-k 8 sobre 16 expertos enrutados en el tiny) |
| Longitud de contexto | 2.048 tokens en la receta de ejemplo SGLang (valor de prueba, no el máximo del modelo base) |
| Tipos de cuantización | FP8 E4M3 con bloques 128x128 y carve-outs BF16/F32; el checkpoint se sirve en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 141,2 MB); requiere `--trust-remote-code` en SGLang |

## Arquitectura y entrenamiento

El modelo replica la arquitectura `bailing_moe_v3_vl` del Ling-3.2-flash original: un decoder híbrido que combina capas de atención KDA (Kimi Delta Attention) y MLA (Multi-head Latent Attention) agrupadas en ciclos, con 4 capas densas previas al bloque MoE. En el tiny hay 16 capas de decoder organizadas en dos ciclos de 8 capas KDA-MLA, 16 expertos enrutados con top-k 8, anchos oculto/denso/experto de 128/512/512, 8 cabezas de atención con rango LoRA de KV de 512 y de Q de 128, y una capa MTP (multi-token prediction). La torre de visión tiene 4 capas de profundidad y ancho oculto 32 (frente a 27/1152 del modelo fuente). El vocabulario es de 157.184 tokens con embeddings no atados.

El checkpoint se almacena en FP8 E4M3 con bloques de 128x128 y carve-outs en BF16/F32 para las partes sensibles, igual que el modelo fuente. No hay entrenamiento: los pesos están inicializados aleatoriamente, por lo que no existen datos de preentrenamiento, RLHF, DPO ni ajuste de instrucciones asociados a este repositorio. La innovación relevante es la fidelidad estructural: reproduce la topología completa (MoE, atención híbrida, MTP, visión, FP8 por bloques) en un tamaño que permite validar kernels, particionado tensorial y rutas multimodales sin necesidad de GPUs de 141 GB.

## Capacidades

- Generación de texto: técnicamente soportada por la arquitectura, pero sin valor funcional al tener pesos aleatorios.
- Procesamiento image-text-to-text: pipeline declarado; acepta imágenes vía `image_url` en formato base64 o URL.
- Procesamiento de vídeo: soportado a través del lector nativo o decord (`FORCE_BAILINGNATIVE_VIDEO_READER=decord`).
- Tool calling y function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible; el modelo no ha sido entrenado.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- MTP (multi-token prediction): capa presente, útil para validar decodificación especulativa en infraestructura.

## Casos de uso

- Validación de despliegue SGLang: sirve para comprobar que la ruta `bailing_moe_v3_vl` arranca correctamente con `--trust-remote-code`, `--enable-multimodal` y TP=4 antes de mover el modelo completo a producción.
- Pruebas de integración de la ruta multimodal: permite verificar el pipeline image-text-to-text (procesador remoto, OpenCV, decord) con imágenes y vídeos de prueba sin consumir GPUs de gran memoria.
- Depuración de particionado tensorial: al mantener anchos de 128 y particiones TP de 128, se puede validar la lógica de sharding del cuantizador block-FP8 por token en un solo nodo.
- CI/CD de infraestructura de inferencia: como checkpoint de 141 MB, se descarga e inicializa rápido, lo que lo hace adecuado para tests automáticos de regresión en pipelines de despliegue.
- Desarrollo de clientes OpenAI-compatibles: el endpoint `/v1/chat/completions` con mensajes multimodales permite probar SDKs y wrappers sin coste de inferencia real.
- Validación de la capa MTP: útil para experimentar con decodificación especulativa y medir el comportamiento del bucle de aceptación de tokens antes de portarlo al modelo grande.
- Pruebas de carga y latencia de SGLang: con `--mem-fraction-static 0.2` y contexto 2.048, se puede estresar el servidor y medir throughput de peticiones sin depender de GPUs H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un checkpoint con inicialización aleatoria, cualquier métrica de calidad (MMLU, HumanEval, GSM8K, MMMU) sería meaningless y no se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el checkpoint pesa 141,2 MB en safetensors y se sirve en bfloat16 con `--mem-fraction-static 0.2`, por lo que cabe en GPUs de gama consumer con varios GB libres.
- GPU recomendadas: la receta del modelo fuente usa TP=8 en GPUs de 141 GB (H20-3e, H200) y en nodos Blackwell de 4 GPU, y TP=8 en H100/H800 de 80 GB. El tiny se ejecuta con TP=4.
- Cabe en GPU consumer: sí, con TP=4 o incluso menos, siempre que se ajuste `--mem-fraction-static` y el contexto a 2.048.
- Opciones de despliegue: SGLang (verificado por el autor); no se documentan vLLM, llama.cpp, Ollama ni TGI para esta arquitectura.
- Latencia y throughput estimados: no disponibles; al ser un modelo de test, las cifras no serían representativas del modelo base.
- Dependencias: `opencv-python-headless`, `decord`, FFmpeg con librerías compartidas para torchcodec, y `--trust-remote-code` obligatorio por el procesador remoto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Propósito |
|---|---|---|---|---|---|
| yujiepan/ling-3.2-flash-tiny-random | 100,3 M (tiny) | 2.048 (prueba) | no disponible | Hugging Face | Test y depuración de infraestructura |
| inclusionAI/Ling-3.2-flash | no disponible (escala grande) | no disponible | no disponible | Hugging Face | Modelo multimodal de producción |
| Otros checkpoints tiny de prueba (p. ej. variantes `tiny-random` de Llama, Qwen) | decenas a cientos de M | variable | generalmente igual que el base | Hugging Face | Validación de kernels y serving |

La comparativa con alternativas de la misma categoría (modelos multimodales MoE de producción) no está disponible en la información proporcionada, ya que no se aportan datos de parámetros, contexto ni rendimiento del modelo base ni de competidores directos.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no ha sido entrenado; sus salidas son ruido y no deben interpretarse como respuestas.
- No apto para producción: cualquier uso en aplicaciones reales produciría resultados sin sentido.
- Licencia no declarada: al no especificarse, no se puede asumir permiso para uso comercial; hay que consultar la licencia del modelo base `inclusionAI/Ling-3.2-flash`.
- Idiomas no declarados: no hay garantía de cobertura lingüística.
- Dependencia de código remoto: requiere `--trust-remote-code`, lo que implica ejecutar código del autor; revisar `.meta/create_model.py` antes de desplegar.
- Dependencias frágiles: el lector de vídeo nativo necesita torchcodec con FFmpeg; sin él hay que forzar decord con `FORCE_BAILINGNATIVE_VIDEO_READER=decord`.
- Contexto limitado en la receta: 2.048 tokens no reflejan la ventana real del modelo base.
- Riesgo de confusión: el nombre puede llevar a pensar que es una versión ligera funcional de Ling-3.2-flash; no lo es.
- Repositorio generado automáticamente (según la model card, por GPT-6.1-Sol): conviene verificar la integridad de los pesos antes de usarlo como referencia.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/ling-3.2-flash-tiny-random
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Script de creación: `.meta/create_model.py` (dentro del repositorio)
- Log de estructura: `.meta/model.log` (dentro del repositorio)
- Entorno de generación: `.meta/env.json` (dentro del repositorio)
- SGLang: no se proporciona URL en la información disponible
- Paper, blog o demo: no disponibles en la información proporcionada
