# yujiepan/hy4-tiny-random

## Resumen

`yujiepan/hy4-tiny-random` es un checkpoint de juguete (tiny) inicializado de forma aleatoria que reproduce la arquitectura de `tencent/Hy4`, un modelo multimodal de tipo image-text-to-text. No es un modelo entrenado: su proposito es servir como banco de pruebas para validar la implementacion de la clase `hy_v4_vl` en Transformers y el soporte de Hy4-VL en SGLang sin necesidad de descargar el checkpoint original de 1,55 TB.

El modelo conserva la estructura del Hy4 completo (backbone HYV4-VL con atencion MLA, mezcla de expertos, Hyper-Connections y torre de vision) pero con dimensiones reducidas: 10 capas en lugar de 78, anchura oculta de 8 en lugar de 6.144 y 32 expertos enrutados en lugar de 256. El resultado son 10.043.750 parametros en BF16, un unico fichero `model.safetensors` de 20,14 MB.

Es relevante para desarrolladores que quieran verificar pipelines de inferencia multimodal (texto, imagen y video) o integrar el soporte experimental de Hy4 en sus propios stacks, ya que permite ejecutar el flujo completo en hardware modesto. Al estar inicializado aleatoriamente, no produce salidas coherentes ni debe usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HYV4-VL (transformer multimodal con MLA, MoE e Hyper-Connections) |
| Parametros totales | 10.043.750 |
| Parametros activos | no disponible (MoE con top-k 8 sobre 32 expertos enrutados) |
| Longitud de contexto | no disponible (el ejemplo de SGLang usa `--context-length 4096`) |
| Tipos de cuantizacion | no disponible (pesos en BF16 y algunos tensores en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 20,14 MB) |

## Arquitectura y entrenamiento

El modelo replica la topologia de `tencent/Hy4`: un backbone de 10 capas con una capa densa y el resto MoE, 32 expertos enrutados con top-k 8 y 1 experto compartido, tamano intermedio de experto de 128 y anchura oculta de 8. La atencion es de tipo MLA (Multi-head Latent Attention) con 8 cabezas Q, dimensiones no-RoPE/RoPE/V de 32/64/32 y rangos LoRA Q/KV de 64/512. Incorpora un indexer con 32 cabezas, dimension 128 y top-k 2.048, con la misma cadencia de capas que el modelo original (completo en las capas 0 y 1, despues cada cuatro capas). Tambien mantiene las Hyper-Connections independientes con 4 flujos y puertas pre-rama, el gating MLA elementwise, los learned sinks y el clamp SwiGLU de 10.

La torre de vision tiene 4 capas, anchura 64 y anchura de salida 8 (frente a 40/1.536/6.144 del original), y se mantienen las secciones M-RoPE 12/10/10 del modelo fuente. El checkpoint incluye ademas el drafter DFly2 con 5 capas densas MLA, fusion y correccion oculta, aunque la clase `hy_v4_vl` de Transformers no lo ejecuta. No hay entrenamiento: todos los pesos se inicializan aleatoriamente, por lo que no existen datos de preentrenamiento, RLHF ni DPO asociados a este repositorio.

## Capacidades

- Generacion de texto multimodal: acepta entradas de texto, imagen y video en un mismo mensaje y produce logits y tokens de salida.
- Procesamiento de imagen: el procesador integra imagenes PIL a traves del chat template con `mm_token_type_ids`.
- Procesamiento de video: soporta frames como array NumPy o ficheros de video con metadatos (`VideoMetadata`).
- Tool calling y reasoning parser: el ejemplo de SGLang activa `--reasoning-parser auto` y `--tool-call-parser auto`, aunque al ser un modelo aleatorio no genera contenido valido.
- Compatibilidad con API OpenAI: el servidor SGLang expone `/v1/chat/completions` con partes `image_url` y `video_url`.
- Capacidades reales de razonamiento, codigo o matematicas: no disponibles, al no haber entrenamiento.

## Casos de uso

- Validacion de la clase `hy_v4_vl` en Transformers: permite comprobar que el modelo carga, procesa entradas multimodales y genera tokens finitos sin descargar el checkpoint de 1,55 TB.
- Pruebas de integracion en SGLang: sirve para verificar el soporte de Hy4-VL en la PR #51672 antes de desplegar el modelo completo en produccion.
- Desarrollo de pipelines multimodales: util para construir y depurar el codigo de preprocesado de imagen y video (chat template, `VideoMetadata`, `mm_token_type_ids`) con un coste de computo minimo.
- CI/CD de librerias: al ocupar 20 MB, puede incluirse en suites de tests automatizados que validen regresiones en Transformers o SGLang.
- Pruebas de compatibilidad con la API OpenAI: permite validar clientes que envian mensajes con `image_url` y `video_url` contra un servidor SGLang local.
- Benchmarking de kernels: util para medir el rendimiento de atencion eager frente a kernels optimizados (FlashMLA, `sgl-fa3`) en una topologia Hy4 realista pero de baja escala.
- Formacion y tutoriales: sirve como ejemplo didactico de la arquitectura Hy4 sin requerir hardware de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al ser un modelo inicializado aleatoriamente, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) careceria de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (10,04 M de parametros); el checkpoint pesa 20,14 MB.
- GPU recomendadas: cualquier GPU con soporte CUDA y BF16; el ejemplo de SGLang se ha verificado en una H20 con driver 535 y stack CUDA 13 (torch 2.14.1+cu130, flashinfer 0.7.4, `sgl-fa3`, `sgl-flash-mla`).
- Cabe en GPU consumer: si, en cualquier GPU moderna (RTX 3060 o superior) e incluso en CPU para pruebas basicas.
- Opciones de despliegue: Transformers con `attn_implementation="eager"` (verificado), SGLang con la PR #51672 (verificado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser un modelo de juguete, las mediciones no serian representativas del Hy4 completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| `yujiepan/hy4-tiny-random` | 10,04 M | no disponible | no disponible | Test y depuracion de la arquitectura Hy4 |
| `tencent/Hy4` | 774,40 B (BF16) | no disponible | no disponible | Modelo multimodal de produccion |
| Otros tiny-random de Hugging Face | variable | variable | variable | Validacion de arquitecturas en CI |

La comparativa con alternativas de la misma categoria (modelos tiny de validacion) no esta disponible en la informacion proporcionada. El unico comparable directo es el propio `tencent/Hy4`, del que este repositorio es una version reducida estructuralmente equivalente.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: el modelo no genera texto coherente ni respuestas utiles; cualquier salida debe tratarse como ruido.
- No apto para produccion: no debe desplegarse en aplicaciones reales ni usarse para evaluar calidad.
- Licencia no especificada: al no indicarse licencia, no se garantiza el uso comercial; hay que consultar el repositorio original `tencent/Hy4`.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica.
- Dependencias experimentales: `hy_v4_vl` no esta en una version publicada de Transformers y el soporte de SGLang requiere instalar desde un commit concreto; pueden aparecer incompatibilidades.
- El drafter DFly2 incluido en el checkpoint no se ejecuta desde Transformers, por lo que las pruebas de decodificacion especulativa no cubren esa ruta.
- La atencion con Gated DSA y learned sinks no tiene kernel optimizado en Transformers; el ejemplo usa atencion eager, con el coste de rendimiento asociado.
- El contexto maximo no esta documentado; el ejemplo de SGLang fija 4096 tokens de forma arbitraria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yujiepan/hy4-tiny-random
- Modelo base: https://huggingface.co/tencent/Hy4
- Cookbook de Hy4 en SGLang: https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4
- PR de SGLang con soporte Hy4-VL: https://github.com/sgl-project/sglang/pull/51672
- Rama de Transformers con `hy_v4_vl`: https://github.com/huggingface/transformers/tree/439bba079891ecd766900e8ce80ee961b94ef132
- Script de creacion del modelo: https://huggingface.co/yujiepan/hy4-tiny-random/blob/main/.meta/create_model.py
- Log de estructura del modelo: https://huggingface.co/yujiepan/hy4-tiny-random/blob/main/.meta/model.log
- Entorno de creacion: https://huggingface.co/yujiepan/hy4-tiny-random/blob/main/.meta/env.json
