# Xylolabs/Ora-BF16-Tenstorrent-Tensix

## Resumen

Ora-BF16-Tenstorrent-Tensix es una distribución cuantizada y empaquetada del modelo Amazon-FAR/Ora-BF16, un modelo visión-lenguaje-acción (VLA) de 9.000 millones de parámetros orientado a robótica que razona en lenguaje natural y controla dos brazos robóticos a 30 Hz. La versión original está construida sobre Qwen3.5-9B y ha sido exportada en BF16 sin cuantizar por Amazon FAR; esta variante, publicada por Xylolabs, aplica cuantización en bloque de punto flotante (block-floating-point) y empaquetado en formatos de tile específicos para los aceleradores Tensix de Tenstorrent (tt-metal / ttnn).

El repositorio contiene dos configuraciones empaquetadas: `bfp4-packed` (8,941 GB, con capas de atención, DeltaNet y MLP en `bfloat4_b`, y `in_proj_a`/`in_proj_b` de DeltaNet en `bfloat8_b`) y `bfp8-packed` (12,397 GB, con atención, DeltaNet y MLP en `bfloat8_b`). Ambos checkpoints mantienen intactos los 333 tensores del codificador de visión, `embed_tokens`, `lm_head`, las capas de normalización y los ficheros del tokenizador de acciones de Ora, de modo que la política robótica conserva su comportamiento de referencia mientras se reduce el peso en memoria para hardware Tenstorrent.

La relevancia de esta ficha radica en que ofrece una vía de despliegue de un VLA de 9B en silicio Tenstorrent (Blackhole, Wormhole) con cuantización de precisión mixta y métricas de degradación publicadas (KL frente al modelo original y acuerdo Top-1), algo poco habitual en el ecosistema de modelos robóticos open source.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y DeltaNet (según la model card: atención, DeltaNet y MLP), con codificador de visión y tokenizador de acciones; base Qwen3.5-9B |
| Parámetros totales | 9B (según la model card del modelo base Ora-BF16) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Block-floating-point: `bfloat4_b` y `bfloat8_b` (tiles Tensix); el resto en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 estándar con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Ora-BF16 es un VLA de 9B parámetros derivado de Qwen3.5-9B, exportado en BF16 sin cuantizar por Amazon FAR. La arquitectura combina capas de atención con capas DeltaNet (un mecanismo de atención lineal/recurrente con proyecciones `in_proj_a` e `in_proj_b`) y bloques MLP, además de un codificador de visión (333 tensores, sin modificar en esta distribución) y un tokenizador específico de acciones que permite emitir comandos de control para dos brazos robóticos a 30 Hz. El pipeline declarado es `image-text-to-text`.

La variante de Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento en bloque de punto flotante y empaquetado en formatos de tile Tensix (`bfloat4_b`, `bfloat8_b`) mediante la herramienta `tensix-bfp-gptq`. En `bfp4-packed` se cuantizan atención, DeltaNet y MLP a `bfloat4_b`, salvo `in_proj_a`/`in_proj_b` de DeltaNet que quedan en `bfloat8_b`; en `bfp8-packed` atención, DeltaNet y MLP van en `bfloat8_b`. El resto de tensores (visión, embeddings, `lm_head`, normas) permanece en BF16/FP32. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; la model card del modelo base indica que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon".

## Capacidades

- Generación de texto y razonamiento en lenguaje natural como parte del bucle de control robótico ("reasons in words").
- Comprensión de imágenes mediante el codificador de visión (pipeline image-text-to-text).
- Control de dos brazos robóticos a 30 Hz mediante un tokenizador de acciones dedicado.
- Razonamiento multimodal imagen + texto para planificación de acciones.
- Capacidad de política VLA (visión-lenguaje-acción) para tareas de manipulación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el bucle de razonamiento en palabras y acción es parte del diseño VLA.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales: cuantización block-floating-point para tiles Tensix, con checkpoints empaquetados listos para tt-metal/ttnn.

## Casos de uso

- Control de robots de doble brazo en tiempo real: el modelo emite comandos de acción a 30 Hz mediante su tokenizador de acciones, lo que permite cerrar el bucle de control en tareas de manipulación con dos brazos.
- Manipulación guiada por lenguaje: un operador describe una tarea en lenguaje natural y el modelo combina la imagen de cámara con la instrucción para planificar y ejecutar la secuencia de acciones.
- Despliegue en hardware Tenstorrent (Blackhole/Wormhole): los checkpoints `bfp4-packed` (8,941 GB) y `bfp8-packed` (12,397 GB) están empaquetados en tiles Tensix y se ejecutan con `tensix-runner`, lo que permite inferencia en aceleradores Tensix sin GPU.
- Evaluación de precisión de cuantización en robótica: las métricas KL y Top-1 publicadas permiten elegir entre `bfp4` y `bfp8` según la tolerancia a degradación en la política de acción.
- Investigación en VLA open source: al estar bajo Apache 2.0 y con el modelo base disponible, sirve como referencia reproducible para estudiar cuantización de políticas robóticas.
- Integración en pipelines de robótica industrial: el modelo puede actuar como política de alto nivel que traduce observaciones visuales y objetivos en acciones de bajo nivel para controladores de brazos.
- Prototipado en simulación: el checkpoint BF16 desempaquetado (`tensix_bfp.packed unpack`) permite ejecutar la política de referencia en GPU o CPU para validar comportamientos antes de portar a Tensix.

## Benchmarks y rendimiento

La model card proporciona métricas de degradación de la cuantización frente al modelo original (KL y acuerdo Top-1), no benchmarks estándar tipo MMLU o HumanEval:

| Carpeta | Formatos | Tamaño de pesos | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Answers |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | Atención, DeltaNet (`in_proj_a`/`in_proj_b` en `bfloat8_b`) y MLP en `bfloat4_b`; resto BF16/FP32 | 8,941 GB | 0,055200 | 0,055810 | 0,043089 | 0,051366 | 89,31% | 5/7 |
| `bfp8-packed/` | Atención, DeltaNet y MLP en `bfloat8_b`; resto BF16/FP32 | 12,397 GB | 0,001355 | 0,001091 | 0,001244 | 0,001230 | 98,20% | 5/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra de VRAM; el tamaño de los pesos empaquetados es de 8,941 GB (`bfp4-packed`) y 12,397 GB (`bfp8-packed`), a los que hay que sumar activaciones y KV cache.
- GPU recomendadas: no disponible; el destino principal son aceleradores Tenstorrent Tensix (Blackhole, Wormhole), no GPU.
- Cabe en GPU consumer: no disponible; los checkpoints están empaquetados para tiles Tensix y requieren `tensix-runner` o desempaquetado previo a BF16 para ejecutarse en GPU.
- Opciones de despliegue: `tensix-runner` sobre tt-metal/ttnn para los checkpoints empaquetados; `tensix_bfp.packed unpack` para obtener un checkpoint BF16 estándar y ejecutarlo con runtimes convencionales (vLLM, llama.cpp, Ollama, TGI: no confirmado en la información disponible).
- Latencia y throughput estimados: no disponible; la model card del modelo base indica control a 30 Hz de dos brazos robóticos, pero no se detallan cifras de latencia por token ni throughput en Tensix.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-BF16-Tenstorrent-Tensix (`bfp4-packed`) | 9B | no disponible | Tensix `bfloat4_b`/`bfloat8_b` (8,941 GB) | Apache 2.0 | Hugging Face (Xylolabs) |
| Ora-BF16-Tenstorrent-Tensix (`bfp8-packed`) | 9B | no disponible | Tensix `bfloat8_b` (12,397 GB) | Apache 2.0 | Hugging Face (Xylolabs) |
| Amazon-FAR/Ora-BF16 (base) | 9B | no disponible | BF16 sin cuantizar | Apache 2.0 | Hugging Face (Amazon-FAR) |
| Xylolabs/Ora-BF16-GGUF | 9B | no disponible | GGUF | Apache 2.0 | Hugging Face (Xylolabs) |
| Xylolabs/Ora-BF16-NVFP4 | 9B | no disponible | NVFP4 | Apache 2.0 | Hugging Face (Xylolabs) |
| Xylolabs/Ora-BF16-MLX-8bit / 6bit / 4bit / 3bit | 9B | no disponible | MLX cuantizado | Apache 2.0 | Hugging Face (Xylolabs) |

No se dispone de datos de rendimiento comparativo frente a otros VLA (por ejemplo, modelos de robótica de otros fabricantes) en la información proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la información proporcionada.
- Riesgo de alucinación: no disponible explícitamente; al ser un modelo de lenguaje con salida de acciones, errores de razonamiento pueden traducirse en comandos de acción incorrectos en robótica.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados; no se puede asumir multilingüismo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc. y su uso está sujeto a las condiciones de la licencia y del NOTICE.
- Caveat de producción: los checkpoints están empaquetados en tiles Tensix y requieren `tensix-runner` o desempaquetado previo; no son directamente cargables por runtimes estándar de GPU. La cuantización `bfp4-packed` degrada notablemente la fidelidad (Mean KL 0,051366, Top-1 89,31%, 5/7 respuestas correctas) frente a `bfp8-packed` (Mean KL 0,001230, Top-1 98,20%), por lo que en robótica de precisión conviene validar el impacto en la política de acción.
- La model card del modelo base indica que el paper, el código de entrenamiento y la infraestructura de RL están pendientes de publicación, lo que limita la reproducibilidad del entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revisión upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Repositorio upstream: https://github.com/amazon-far/Ora
- README upstream: https://github.com/amazon-far/Ora#usage
- Web del proyecto: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Colección de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Herramienta de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante GGUF: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio)
- Precisión por tamaño: accuracy-by-size.csv (en el repositorio)
- Manifiesto: MANIFEST (en el repositorio)
