# Xylolabs/Qwen2.5-14B-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Tensix-BFP8 es una cuantización de los pesos del modelo base Qwen/Qwen2.5-14B, empaquetada en formato de tiles Tensix con precisión block-floating-point (BFP) para su ejecución en NPUs de Tenstorrent (Wormhole y Blackhole). El modelo lo desarrolla Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y se distribuye bajo la misma licencia Apache 2.0 del modelo base.

La relevancia de esta ficha radica en que no es un modelo de chat ni un fine-tuning: es el modelo base preentrenado de Qwen2.5-14B (completado de texto) cuyos pesos han sido reformateados y cuantizados para el stack de software de Tenstorrent (tt-metal, tt-nn, tt-forge). El repositorio ofrece dos carpetas de precisión: `bfp4-packed/` (13.764 GB empaquetados, con MLP gate/up en `bfloat4_b` y atención/MLP down en `bfloat8_b`) y `bfp8-packed/` (17.161 GB empaquetados, con atención y MLP en `bfloat8_b` y el resto en `bf16`). El repo completo ocupa 27.8 GB en Hugging Face.

El interés técnico está en la cuantización BFP con GPTQ y en las métricas publicadas de calidad (KL frente a BF16) y rendimiento energético en Blackhole: el `bfp8-packed` alcanza 2.144 tok/s en prefill pp512 y 24,17 tok/s en decodificación tg128 con una sola chip, con una divergencia KL media de 0,00178 frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-14B); pesos empaquetados como tiles Tensix para NPU |
| Parametros totales | 14B (modelo base Qwen2.5-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b`, `bfloat8_b` y `bf16`; cuantización GPTQ; carpetas `bfp4-packed/` y `bfp8-packed/` |
| Idiomas soportados | Inglés (`en`); la model card menciona evaluación KL también sobre Wikipedia en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (safetensors); desempaquetable a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen2.5-14B, un transformer decoder-only de 14.000 millones de parámetros desarrollado por Alibaba Qwen. Xylolabs no ha reentrenado el modelo: la model card indica explícitamente que se trata del modelo base preentrenado (text completion), cuantizado con GPTQ y empaquetado en tiles Tensix con una precisión por carpeta.

La innovación técnica reside en la cuantización block-floating-point: en `bfp4-packed/` las capas MLP gate y up usan `bfloat4_b`, mientras que atención y MLP down usan `bfloat8_b` y el resto queda en `bf16`; en `bfp8-packed/` atención y MLP se cuantizan a `bfloat8_b`. La calidad se mide como divergencia KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,08835 para BFP4 y 0,00178 para BFP8. No se documentan detalles del dataset de entrenamiento original ni del proceso de cuantización (calibración, número de muestras, etc.) en la información disponible.

## Capacidades

- Generación de texto y completado de texto (modelo base, no instruct).
- Razonamiento, código y matemáticas en la medida en que lo soporta el modelo base Qwen2.5-14B, sin ajuste de instrucciones.
- Capacidades multilingües limitadas: la model card declara únicamente inglés (`en`), aunque se evalúa KL en coreano.
- Ejecución nativa en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y kernels `tensix-kernels` sobre TT-NN 0.83.0.
- Conversión reversible a BF16 mediante la herramienta `tensix-bfp-gptq` (subcomando `unpack`).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento en la información disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole (TT-QuietBox 2): el modelo está empaquetado para ejecutarse directamente en NPUs Tensix con `tensix-runner`, lo que permite desplegar un LLM de 14B en una sola chip con 70-75 W de consumo.
- Evaluación de cuantización BFP: investigadores pueden comparar `bfp4-packed` y `bfp8-packed` midiendo divergencia KL frente a BF16 sobre WikiText-2 y otros corpus, usando las métricas ya publicadas como referencia.
- Prototipado de completado de texto en entornos con restricciones energéticas: con 2,669 J/tok en BFP4 y 2,913 J/tok en BFP8 en Blackhole, es adecuado para escenarios donde el presupuesto de energía por token es crítico.
- Investigación en formatos block-floating-point: el repositorio sirve como caso de estudio reproducible de GPTQ con `bfloat4_b`/`bfloat8_b` y empaquetado en tiles Tensix.
- Benchmarking de kernels y compiladores (tt-metal, tt-nn, tt-forge): el modelo permite validar la corrección numérica de kernels comparando la salida greedy-32 con transformers (coincidencia 32/32, PCC por capa >= 0,999977).
- Base para fine-tuning o destilación posterior: al ser un modelo base con licencia Apache 2.0, puede desempaquetarse a BF16 y reutilizarse como punto de partida en pipelines de ajuste.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, límite de placa 180 W, batch 1, decodificación trazada sin MTP, `tensix-runner` ce67aea, `tensix-kernels` 02d7470, TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.151,12 | 27,59 | 26,11 | 28,23 | 75,4 | 2,669 |
| `bfp8-packed/` | 1 | 2.144,01 | 24,17 | 22,57 | 24,22 | 70,5 | 2,913 |

Calidad de cuantización (KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate/up `bfloat4_b`; atención y MLP down `bfloat8_b`; resto `bf16` | 13,764 | 0,08835 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 17,161 | 0,00178 |

Corrección numérica: la salida greedy-32 coincide con transformers (32/32) y el PCC por capa es >= 0,999977.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las cifras de rendimiento publicadas corresponden a Blackhole p300c (TT-QuietBox 2) con una sola chip.
- Tamaño de pesos empaquetados: 13,764 GB (`bfp4-packed`) y 17,161 GB (`bfp8-packed`); el repo completo en Hugging Face ocupa 27,8 GB.
- Consumo medido: 75,4 W con BFP4 y 70,5 W con BFP8 en Blackhole p300c con límite de placa de 180 W.
- No se proporcionan requisitos de VRAM para GPU convencionales; el formato Tensix no es directamente ejecutable en CUDA sin desempaquetar a BF16.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; conversión a BF16 con `tensix-bfp-gptq` para su uso posterior en otros runtimes.
- Latencia y throughput: 2.151 tok/s (pp512) y 27,59 tok/s (tg128) en BFP4; 2.144 tok/s (pp512) y 24,17 tok/s (tg128) en BFP8, con batch 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tensix-BFP8 | 14B | No disponible | Tiles Tensix BFP4/BFP8 para NPU Tenstorrent | Apache 2.0 | Cuantización de Qwen2.5-14B; KL 0,00178 (BFP8) |
| Qwen/Qwen2.5-14B (base) | 14B | No disponible en la información proporcionada | BF16, GPU/servidores | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| Otras cuantizaciones de Qwen2.5-14B (GPTQ, AWQ, GGUF) | 14B | No disponible | GPU / CPU, formatos estándar | Apache 2.0 | No se han incluido datos comparativos en la información disponible |

No se dispone de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no un modelo instruct: no sigue instrucciones de forma fiable sin ajuste adicional.
- El idioma declarado es únicamente inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La cuantización BFP4 introduce una divergencia KL de 0,08835 frente a BF16, notablemente mayor que la de BFP8 (0,00178); para tareas sensibles a la precisión conviene usar `bfp8-packed`.
- El formato de pesos está acoplado al stack de Tenstorrent (tt-metal, tt-nn, tt-forge); no es directamente compatible con vLLM, llama.cpp u Ollama sin desempaquetar a BF16.
- Las métricas de rendimiento publicadas corresponden a una configuración concreta (Blackhole p300c, batch 1, decodificación trazada sin MTP, versiones específicas de `tensix-runner` y `tensix-kernels`); no son extrapolables a otras configuraciones.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de sesgo o seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse (el autor indica que se anotan en `NOTICE`).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face)
