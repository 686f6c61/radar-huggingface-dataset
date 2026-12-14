# Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tensix-BFP8 es una cuantizacion del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, adaptada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La desarrolla Xylolabs, que aplica un esquema de block floating point (BFP) sobre las capas de atencion y MLP, manteniendo el resto de pesos en bf16 y almacenando los tensores como tiles nativos de Tensix (formato `bfloat8_b`). El objetivo no es servir el modelo en GPU convencional, sino desplegarlo sobre aceleradores Tenstorrent con un formato que el hardware procesa de forma nativa.

El modelo hereda la arquitectura y el comportamiento del Mistral-7B-Instruct-v0.3 original: un transformer decoder denso de aproximadamente 7.000 millones de parametros con ventana de contexto de 32.768 tokens, capacidad de tool calling y licencia Apache 2.0. La contribucion de Xylolabs es exclusivamente de cuantizacion y empaquetado, no de entrenamiento: los pesos cuantizados se obtienen con su pipeline `tensix-bfp-gptq` y se sirven mediante `tensix-runner`.

Es relevante para quienes trabajan con hardware Tenstorrent y necesitan un checkpoint de Mistral listo para ejecutar en TT-QuietBox u otras placas Blackhole/Wormhole. En el repositorio conviven dos carpetas: BFP8 (atencion y MLP en bfloat8_b, resto en bf16, 7,956 GB) y BFP4 (bfloat4_b, 4,466 GB). La ficha se centra en BFP8, pero se documentan ambas por compartir repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (Mistral-7B-Instruct-v0.3), pesos cuantizados en block floating point sobre tiles Tensix |
| Parametros totales | Aproximadamente 7.000 millones (heredados del modelo base; no verificado en esta ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (del modelo base Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) en atencion y MLP con resto en bf16; BFP4 (`bfloat4_b`) en atencion y MLP con resto en bf16 |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base soporta principalmente ingles y varios idiomas europeos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes (`tensix_pack.json`, `quant4.json`) en carpetas `bfp8-packed/` y `bfp4-packed/`; desembalable a bf16 para Transformers |
| Tamano empaquetado | BFP8: 7,956 GB; BFP4: 4,466 GB |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (NPU Tensix) |
| Runtime | tensix-runner (version e4361257 o posterior) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.3: un transformer decoder denso con atencion por ventana deslizante, RoPE y capas MLP SwiGLU, afinado para instrucciones y con soporte de tool calling. Xylolabs no reentrena el modelo; aplica cuantizacion post-entrenamiento con su herramienta `tensix-bfp-gptq`, que convierte las matrices de atencion y MLP a formatos block floating point (`bfloat8_b` o `bfloat4_b`) y almacena los pesos como tiles Tensix en lugar de safetensors convencionales.

La innovacion tecnica esta en el empaquetado para NPU: los pesos se guardan directamente en el layout de tiles que consume TT-NN, evitando conversion en tiempo de carga. La model card reporta la fidelidad de la cuantizacion mediante KL divergence frente a bf16, medida sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. Para BFP8 la KL media es 0,00070; para BFP4, 0,03221, con un limite de referencia de 1,5 veces la KL del esquema Q4_K_M. No se documentan detalles de dataset de entrenamiento porque no hay entrenamiento adicional mas alla de la calibracion de cuantizacion.

## Capacidades

- Generacion de texto e instrucciones en ingles (y parcialmente otros idiomas del modelo base), con plantilla de chat compatible con Mistral Instruct.
- Razonamiento de multiples pasos y respuesta a instrucciones complejas, heredado del afinado instructivo de Mistral.
- Tool calling y function calling, soportado por el modelo base v0.3.
- Generacion de codigo y tareas de matematicas basicas e intermedias.
- Ejecucion en NPU Tenstorrent Blackhole y Wormhole con precision numerica verificada: 32 tokens greedy identicos a transformers sobre los mismos pesos y PCC de al menos 0,99998 en las capas 0, 16 y 31.
- Desembalado a bf16 para su uso en Transformers mediante `tensix_bfp.packed`, lo que permite reutilizar el checkpoint fuera de la NPU.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Inferencia en TT-QuietBox 2 y placas Blackhole: el checkpoint BFP8 ofrece 4.714 tok/s de prefill (pp512) y 30,9 tok/s de decode (tg128) en una sola chip a 63,2 W, lo que lo hace adecuado para servir Mistral en entornos con restricciones de consumo energetico.
- Despliegue en laboratorios de investigacion con hardware Tenstorrent: permite validar modelos de referencia Mistral sin depender de GPU NVIDIA, usando `tensix-runner` como runtime.
- Evaluacion de tecnicas de cuantizacion BFP: la KL media reportada (0,00070 en BFP8, 0,03221 en BFP4) sirve como punto de comparacion para experimentos con block floating point frente a GPTQ, AWQ o Q4_K_M.
- Atencion al cliente y asistentes conversacionales: con 32.768 tokens de contexto, el modelo puede mantener conversaciones multi-turno largas y procesar documentos extensos, siempre que el backend sea una NPU Tensix.
- Generacion de codigo en pipelines internos: el soporte de tool calling del modelo base permite integrarlo en flujos de asistencia a programadores, con la salvedad de que el runtime objetivo es Tenstorrent.
- Prototipado de agentes con function calling: el modelo puede encadenar llamadas a herramientas en entornos de investigacion sobre hardware Tenstorrent, aprovechando el bajo consumo del acelerador.
- Benchmarking de hardware: el par prefill/decode y el consumo en vatios permiten comparar placas Blackhole frente a alternativas, usando este checkpoint como carga de trabajo estandar.
- Recuperacion de un checkpoint bf16: desembalar `bfp8-packed/` a bf16 permite reutilizar los pesos en Transformers o en pipelines de evaluacion convencionales.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, una chip de placa p300c, batch 1, decode trazado sin MTP, relojes de fabrica, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0):

| Metrica | BFP8 (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 4.714 |
| Primer token con prompt de 512 tokens (ms) | 108,6 |
| Decode tg128 (tok/s) | 30,9 |
| Decode a profundidad 4096 (tok/s) | 29,7 |
| Consumo en decode (W) | 63,2 |

Fidelidad de cuantizacion (KL media frente a bf16 sobre 16.288 posiciones de ingles y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP8 | Atencion y MLP `bfloat8_b`, resto bf16 | 7,956 | 0,00070 |
| Xylolabs BFP4 | Atencion y MLP `bfloat4_b`, resto bf16 | 4,466 | 0,03221 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. No esta pensado para GPU NVIDIA, AMD ni CPU.
- Placa de referencia: TT-QuietBox 2 con una chip Blackhole de placa p300c.
- Tamano en disco: 7,956 GB para BFP8 y 4,466 GB para BFP4 (carpetas empaquetadas).
- VRAM: no aplica; el modelo se ejecuta en memoria de la NPU Tensix, no en VRAM de GPU.
- Despliegue: `tensix-runner` (version e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0. Tambien es posible desembalar a bf16 con `tensix_bfp.packed` y ejecutar en Transformers, en cuyo caso se aplican los requisitos habituales de Mistral-7B en bf16 (aproximadamente 14-15 GB de VRAM).
- Latencia: primer token en 108,6 ms con prompt de 512 tokens en Blackhole.
- Throughput: 4.714 tok/s de prefill y 30,9 tok/s de decode en la configuracion descrita.
- Consumo: 63,2 W en decode en Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 Tensix BFP8 (este) | ~7.000 M | 32.768 | Tensix tile BFP8, NPU Tenstorrent | Apache 2.0 | Hugging Face, 116 descargas |
| Mistral-7B-Instruct-v0.3 (original) | ~7.000 M | 32.768 | safetensors bf16, GPU/CPU | Apache 2.0 | Hugging Face, ampliamente extendido |
| Mistral-7B-Instruct-v0.3 cuantizado GGUF (Q4_K_M, Q5_K_M, etc.) | ~7.000 M | 32.768 | GGUF, llama.cpp en CPU/GPU | Apache 2.0 | Multiples repos en Hugging Face |
| Mistral-7B-Instruct-v0.3 AWQ / GPTQ | ~7.000 M | 32.768 | safetensors cuantizado, GPU | Apache 2.0 | Multiples repos en Hugging Face |

La diferencia clave frente a las alternativas es el backend: este checkpoint solo es directamente utilizable en NPU Tenstorrent, mientras que las versiones GGUF, AWQ y GPTQ estan pensadas para llama.cpp, vLLM o TGI sobre GPU/CPU. En calidad de cuantizacion, la KL media de BFP8 (0,00070) es muy baja, pero no se dispone de comparaciones directas con AWQ o GPTQ en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta empaquetado para NPU Tenstorrent; no se puede cargar directamente con `transformers`, vLLM, llama.cpp ni Ollama sin desembalarlo antes a bf16.
- Requiere `tensix-runner` e4361257 o posterior, TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; versiones distintas pueden no cargar las carpetas empaquetadas.
- Los benchmarks de rendimiento se limitan a una unica configuracion (una chip Blackhole, batch 1, decode sin MTP); no hay datos para Wormhole ni para configuraciones multi-chip.
- No se han publicado resultados de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que la fidelidad se evalua solo mediante KL divergence.
- La KL se midio sobre 16.288 posiciones de ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- El modelo hereda los sesgos y el riesgo de alucinacion del Mistral-7B-Instruct-v0.3 original; no se documentan mitigaciones adicionales.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue efectivo depende de la disponibilidad de hardware Tenstorrent y de la madurez de su stack de software.
- El repositorio cambio de nombre y estructura varias veces entre noviembre y diciembre de 2026 (fusion de BFP4 y BFP8, eliminacion de las carpetas sin empaquetar); conviene fijar una revision concreta en produccion.
- La cifra de descargas (116) y el numero de likes (0) indican una adopcion muy limitada; la comunidad y el soporte son reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8/blob/main/BENCHMARKS.md
- Version de tensix-runner usada en benchmarks: https://github.com/XylolabsInc/tensix-runner/tree/580d2730a6b212a8a3a657db86a418c176660030
