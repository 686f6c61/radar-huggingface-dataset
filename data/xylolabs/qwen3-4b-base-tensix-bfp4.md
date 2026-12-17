# Xylolabs/Qwen3-4B-Base-Tensix-BFP4

## Resumen

Qwen3-4B-Base-Tensix-BFP4 es una cuantizacion del modelo base Qwen3-4B-Base de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el formato de bloque de coma flotante `bfloat4_b` y `bfloat8_b`. El modelo conserva la arquitectura transformer causal densa del original, con 4.000 millones de parametros totales, 36 capas y una ventana de contexto de 32.768 tokens.

La relevancia de esta variante radica en que permite desplegar un LLM de 4B en hardware no-GPU con pesos empaquetados como tiles Tensix, reduciendo el peso en disco a 3,607 GB en `bfp4-packed` y 5,424 GB en `bfp8-packed`, con una degradacion medida en KL de 0,04765 y 0,00126 respectivamente frente a BF16. El modelo se publica bajo licencia Apache 2.0 y esta orientado a inferencia de generacion de texto en entornos Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con GQA (32 cabezas Q, 8 KV) y qk layernorm |
| Parametros totales | 4,0 B (3,6 B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` (atención y MLP) y `bfloat8_b` (atención y MLP); resto de tensores en BF16; empaquetado como tiles Tensix |
| Idiomas soportados | 119 idiomas segun el modelo base Qwen3; la evaluacion KL de esta variante cubre posiciones en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Base: transformer causal denso de 36 capas con atencion de consulta agrupada (GQA) de 32 cabezas de consulta y 8 de clave/valor, qk layernorm en todas las capas y ventana de contexto de 32.768 tokens. El preentrenamiento del base se realizo sobre 36 billones de tokens en 119 idiomas, con un pipeline en tres fases: modelado general del lenguaje, refuerzo de razonamiento (STEM, codigo, logica) y extension de contexto hasta 32k.

La variante Tensix-BFP4 aplica cuantizacion de bloque de coma flotante (block floating point) sobre las matrices de atencion y MLP, manteniendo el resto de tensores en BF16. Los pesos se almacenan como tiles Tensix empaquetados, lo que permite cargarlos directamente en `ttnn` y `tt-metal`. La fidelidad frente a BF16 se mide con divergencia KL sobre 8.184 posiciones de texto plano en ingles y coreano, y con coincidencia de decodificacion greedy (32/32 tokens) frente a Transformers en los dos formatos.

## Capacidades

- Generacion de texto autoregresiva en modo base (sin ajuste de instrucciones).
- Razonamiento, matematicas y generacion de codigo heredados del preentrenamiento de Qwen3.
- Capacidad multilingue amplia (119 idiomas en el modelo base).
- No incluye modo de razonamiento explicito ni etiquetas think, al tratarse de un modelo base.
- No dispone de vision, audio ni capacidades multimodales.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes o razonamiento multi-paso en la model card.
- Ejecucion optimizada en hardware Tenstorrent Blackhole/Wormhole mediante `tensix-runner` y `ttnn`.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el modelo esta empaquetado como tiles Tensix y se ejecuta con `tensix-runner` sobre Blackhole p300c, alcanzando 125,10 tok/s de decodificacion sostenida con `bfp4-packed` a 77,1 W.
- Servicio de generacion de texto en entornos de bajo consumo: el consumo medido de 0,616 J/token en `bfp4-packed` lo hace adecuado para despliegues con restricciones energeticas.
- Prototipado de pipelines de LLM sobre TT-QuietBox 2: permite validar prompts, longitudes de contexto (hasta 32k) y configuraciones de decodificacion directamente en hardware Tenstorrent.
- Evaluacion de cuantizacion de bloque de coma flotante: sirve como referencia para medir el impacto de `bfloat4_b` y `bfloat8_b` frente a BF16 en tareas de texto en ingles y coreano.
- Base para fine-tuning posterior: al mantener la licencia Apache 2.0 y pesos descomprimibles a BF16 con `tensix_bfp.packed unpack`, puede usarse como punto de partida para ajustes especificos.
- Experimentacion academica en inferencia de LLM en hardware no-GPU: el par `bfp4-packed`/`bfp8-packed` permite comparar precision y rendimiento en el mismo chip.
- Generacion de codigo y texto tecnico: hereda las capacidades del preentrenamiento de Qwen3-4B-Base, aunque sin instrucciones ajustadas.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.298,56 | 113,83 | 92,00 | 125,10 | 77,1 | 0,616 | 0,04765 |
| `bfp8-packed/` | 1 | 4.116,11 | 84,53 | 64,85 | 88,64 | 80,9 | 0,913 | 0,00126 |

La coincidencia PCC en las capas 0, 18 y 35 es >= 0,999988 (`bfp4-packed`) y >= 0,999979 (`bfp8-packed`), y la decodificacion greedy coincide con Transformers en 32/32 tokens en ambos formatos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecutarse en aceleradores Tenstorrent, no en GPU.
- GPU recomendadas: no aplica para ejecucion nativa; los pesos empaquetados como tiles Tensix no se cargan directamente en GPU sin desempaquetar a BF16 con `python -m tensix_bfp.packed unpack`.
- Tamanos en disco: 3,607 GB (`bfp4-packed`) y 5,424 GB (`bfp8-packed`); el repositorio completo ocupa 7,5 GB.
- Hardware objetivo: un chip Tenstorrent Blackhole `p300c` (TT-QuietBox 2) para las mediciones publicadas; se mencionan tambien Blackhole y Wormhole como plataformas Tensix.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) para cargar los tiles empaquetados; `tensix-bfp-gptq` para desempaquetar a BF16; `ttnn 0.83.0` como runtime.
- Latencia y throughput: 5.298,56 tok/s en pp512 y 125,10 tok/s de decodificacion sostenida con `bfp4-packed`; 4.116,11 tok/s en pp512 y 88,64 tok/s con `bfp8-packed`, en un unico chip Blackhole p300c.
- Consumo: 77,1 W (`bfp4-packed`) y 80,9 W (`bfp8-packed`) en las condiciones de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3-4B-Base-Tensix-BFP4 (`bfp4-packed`) | 4,0 B | 32.768 | Tiles Tensix `bfloat4_b`, Tenstorrent | Apache 2.0 | Hugging Face (99 descargas) |
| Qwen3-4B-Base-Tensix-BFP4 (`bfp8-packed`) | 4,0 B | 32.768 | Tiles Tensix `bfloat8_b`, Tenstorrent | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base (original) | 4,0 B | 32.768 | BF16, GPU/CPU | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4,0 B | 32.768 | BF16, GPU/CPU | Apache 2.0 | Hugging Face |

La diferencia principal frente al Qwen3-4B-Base original es el formato de pesos y el hardware objetivo: la variante Tensix-BFP4 reduce el peso en disco a 3,607 GB en `bfp4-packed` (frente a BF16 completo) a costa de una KL media de 0,04765, mientras que `bfp8-packed` mantiene una KL de 0,00126 con 5,424 GB. No se dispone de comparativas de rendimiento con otras variantes cuantizadas (GPTQ, AWQ, GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- La cuantizacion `bfloat4_b` introduce una divergencia KL de 0,04765 frente a BF16, mayor que la de `bfloat8_b` (0,00126); para tareas sensibles a la precision conviene usar `bfp8-packed` o descomprimir a BF16.
- Los pesos estan empaquetados como tiles Tensix y no son directamente utilizables en GPU o CPU sin el proceso de desempaquetado de `tensix-bfp-gptq`.
- La evaluacion de fidelidad KL solo cubre 8.184 posiciones en ingles y coreano; no hay datos publicados para el resto de los 119 idiomas del modelo base.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.
- Riesgo de alucinacion inherente a un modelo de 4B en modo base, sin datos especificos de esta variante.
- La model card indica que es un proyecto comunitario independiente no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribucion y el archivo NOTICE del repositorio.
- Requiere `transformers >= 4.51.0` para cargar el modelo base; con versiones anteriores aparece `KeyError: 'qwen3'`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tensix-BFP4/blob/main/BENCHMARKS.md
