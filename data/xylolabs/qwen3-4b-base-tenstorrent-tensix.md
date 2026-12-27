# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix es una version cuantizada de Qwen/Qwen3-4B-Base, optimizada para la arquitectura Tensix de Tenstorrent (placas Blackhole y Wormhole). El modelo conserva la arquitectura original de Qwen3-4B-Base (transformer causal denso de 4.000 millones de parametros, 36 capas, GQA con 32 cabezas de consulta y 8 de clave/valor, contexto de 32.768 tokens) pero los pesos de atencion y MLP se almacenan en tiles Tensix en formato block-floating-point `bfloat4_b` o `bfloat8_b`, mientras el resto de tensores permanece en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B en hardware de Tenstorrent con `tt-metal`/`ttnn`/`tt-forge` y el runner `tensix-runner`, sin depender de GPU NVIDIA. El repositorio ofrece dos carpetas empaquetadas: `bfp4-packed/` (3,607 GB) y `bfp8-packed/` (5,424 GB), con divergencia KL media frente a BF16 de 0,04765 y 0,00126 respectivamente, medida sobre 8.184 posiciones de texto plano en ingles y coreano.

La licencia es Apache 2.0, heredada del modelo base, y el proyecto se declara como iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), con qk layernorm y GQA |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` en tiles Tensix (block-floating-point); resto de tensores en BF16 |
| Idiomas soportados | No disponible en la ficha del modelo cuantizado (el modelo base Qwen3 se entreno con 119 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix_bfp.packed unpack` |
| Capas | 36 |
| Cabezas de atencion | 32 Q / 8 KV (GQA) |
| Tamano del repositorio | 7,5 GB |
| Revision del modelo base | Qwen/Qwen3-4B-Base (commit 906bfd4b) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-4B-Base, es un transformer causal denso de 36 capas con 4,0B de parametros totales (3,6B sin embeddings), atencion con query-key layernorm y GQA (32 cabezas de consulta, 8 de clave/valor), y ventana de contexto nativa de 32.768 tokens. Qwen lo entreno en un corpus de 36 billones de tokens en 119 idiomas con un esquema de preentrenamiento en tres fases: modelado de lenguaje general, mejora de razonamiento (STEM, codigo y logica) y extension de contexto hasta 32k. El ajuste de hiperparametros se guio por estudios de scaling law separados para modelos densos y MoE.

Sobre esa base, Xylolabs aplica cuantizacion a tiles Tensix en formato block-floating-point: las matrices de atencion y MLP se convierten a `bfloat4_b` o `bfloat8_b`, mientras que el resto de tensores permanece en BF16. Los pesos se almacenan como tiles empaquetados para su carga directa en hardware Tenstorrent, y pueden desempaquetarse a BF16 mediante la utilidad `python -m tensix_bfp.packed unpack` del repositorio `XylolabsInc/tensix-bfp-gptq`. La descodificacion greedy con `tensix-runner` sobre Blackhole coincide con Transformers en 32/32 posiciones con 1, 2 y 4 chips, con un PCC minimo por capa igual o superior a 0,999965.

## Capacidades

- Generacion de texto autoregresiva en modo base (preentrenamiento, sin ajuste de instrucciones).
- Razonamiento general y conocimiento del mundo adquiridos en la primera y segunda fase de preentrenamiento.
- Capacidades de codigo, STEM y razonamiento logico reforzadas en la segunda fase del modelo base.
- Comprension de contexto largo gracias a la ventana nativa de 32.768 tokens.
- Ejecucion en hardware Tenstorrent Tensix (Blackhole `p300c`, 1, 2 y 4 chips con `FABRIC_1D_RING`).
- Compatibilidad con decodificacion trazada (traced decode) en `tensix-runner`.
- Capacidad multilingue heredada del modelo base (119 idiomas en el preentrenamiento de Qwen3), aunque no hay validacion publicada en esta ficha.
- No soporta tool calling, function calling ni agentes de forma verificada en la informacion disponible, al tratarse de un checkpoint base sin post-entrenamiento de instrucciones.

## Casos de uso

- Inferencia on-device en placas Tenstorrent Blackhole: el modelo se carga directamente en tiles Tensix y se ejecuta con `tensix-runner` en 1, 2 o 4 chips, ofreciendo una alternativa sin dependencia de CUDA para implementaciones embebidas o de borde.
- Evaluacion de cuantizacion block-floating-point: los dos formatos (`bfp4-packed/` y `bfp8-packed/`) permiten medir el compromiso entre tamano en disco (3,607 GB frente a 5,424 GB) y degradacion (KL media de 0,04765 frente a 0,00126) sobre tareas de lenguaje.
- Prototipado de pipelines de generacion de texto en `tt-metal`/`ttnn`: el modelo sirve como punto de partida para validar grafos con `tt-forge` en un modelo de escala 4B ampliamente conocido.
- Generacion de texto en lote 1 con alto throughput energico: en Blackhole `p300c` (180 W TDP) a batch 1 y codificacion greedy, `bfp4-packed/` alcanza 113,83 tok/s en `tg128` con 77,1 W y 0,616 J/token en 1 chip.
- Ajuste fino o destilacion a partir de BF16 desempaquetado: mediante `tensix_bfp.packed unpack` se obtienen pesos BF16 equivalentes que pueden reutilizarse en flujos de `transformers` en el ecosistema Hugging Face.
- Investigacion sobre fidelidad numerica de la cuantizacion BFP: el KL reportado sobre 8.184 posiciones de ingly y coreano permite replicar estudios de robustez numerica con una referencia cuantificada.
- Servido en escenarios de baja latencia con contexto extendido: la metrica `d4096` (92,00 tok/s en `bfp4-packed` con 1 chip) muestra el comportamiento en ventanas de 4.096 tokens, util para resumen de documentos largos en hardware dedicado.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`), por carpeta y numero de chips:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.298,56 | 113,83 | 92,00 | 125,10 | 77,1 | 0,616 |
| `bfp4-packed/` | 2 | 8.107,77 | 154,94 | 129,04 | 170,69 | 128,9 | 0,755 |
| `bfp4-packed/` | 4 | 7.824,92 | 146,73 | 124,72 | 160,68 | 204,1 | 1,270 |
| `bfp8-packed/` | 1 | 4.116,11 | 84,53 | 64,85 | 88,64 | 80,9 | 0,913 |
| `bfp8-packed/` | 2 | 6.530,79 | 121,69 | 104,40 | 130,29 | 135,6 | 1,041 |
| `bfp8-packed/` | 4 | 7.692,98 | 131,67 | 113,68 | 143,78 | 225,5 | 1,568 |

Fidelidad frente a BF16 (KL media sobre 8.184 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 3,607 | 0,04765 |
| `bfp8-packed/` | 5,424 | 0,00126 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible para este checkpoint cuantizado.

## Requisitos de hardware

- VRAM no aplica: la ejecucion prevista es sobre ASIC Tensix de Tenstorrent (Blackhole `p300c`, placas Wormhole y TT-QuietBox 2).
- Configuracion minima validada: 1 chip Blackhole con `bfp4-packed/` (113,83 tok/s en `tg128`, 77,1 W).
- Configuracion recomendada para mayor rendimiento: 2 chips en `bfp4-packed/` (154,94 tok/s en `tg128`); 4 chips no mejora el rendimiento en batch 1 (146,73 tok/s) y consume mas energia (204,1 W, 1,270 J/tok).
- Tamano en disco: 3,607 GB para `bfp4-packed/` y 5,424 GB para `bfp8-packed/`; el repositorio completo ocupa 7,5 GB.
- Software necesario: `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0`, `tt-metal`/`tt-forge` y, opcionalmente, `tensix-bfp-gptq` para desempaquetar tiles a BF16.
- Codigo de acuerdo con Transformers: 32/32 posiciones identicas en decodificacion greedy con 1, 2 y 4 chips, PCC minimo por capa >= 0,999965.
- No es ejecutable en GPU NVIDIA ni en llama.cpp/Ollama/vLLM sin una reconversion previa, dado que los pesos estan almacenados como tiles Tensix.
- Latencia y throughput: ver la tabla de la seccion de benchmarks (`pp512`, `tg128`, `d4096` y regimen estable).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Hardware objetivo | Licencia |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix | 4,0B | 32.768 | Tensix BFP (`bfloat4_b`, `bfloat8_b`), safetensors empaquetados | Tenstorrent Tensix (Blackhole, Wormhole) | Apache 2.0 |
| Qwen/Qwen3-4B-Base | 4,0B | 32.768 | BF16 en safetensors | GPU/CPU con `transformers` | Apache 2.0 |
| Qwen/Qwen3-4B | 4,0B | 32.768 | BF16, GGUF, AWQ y otras en el ecosistema | GPU/CPU, llama.cpp, vLLM, Ollama | Apache 2.0 |
| Versiones GGUF de Qwen3-4B (p. ej. familias Q4_K_M) | 4,0B | 32.768 | GGUF entero de baja precision | CPU/GPU con llama.cpp | Apache 2.0 (heredada) |

El diferenciador del modelo de Xylolabs no es la calidad bruta, sino la compatibilidad con ASIC Tensix. El modelo base Qwen3-4B-Base es la referencia directa de fidelidad (KL media 0,00126 para `bfp8` y 0,04765 para `bfp4`). Los formatos GGUF y otras distribuciones cuantizadas de Qwen3-4B permiten comparar precision numerica, aunque operan en un ecosistema de hardware distinto.

## Limitaciones y advertencias

- Es un modelo base, no afinado con instrucciones: no sigue ordenes ni esta optimizado para conversacion o formato chat. Las respuestas pueden contener texto no deseado.
- La cuantizacion `bfloat4_b` introduce divergencia numerica (KL media de 0,04765 frente a BF16 sobre 8.184 posiciones); en tareas sensibles a precision conviene usar `bfp8-packed/` (KL 0,00126) o desempaquetar a BF16.
- Sesgos y alucinaciones: heredados del preentrenamiento de Qwen3; no hay evaluacion publicada en la informacion disponible para esta variante.
- Compatibilidad limitada al stack de Tenstorrent (`ttnn`, `tt-metal`, `tt-forge`, `tensix-runner`): no se puede cargar en `transformers` ni en `llama.cpp`/`vLLM` sin conversiones adicionales.
- El rendimiento escalando a 4 chips empeora el throughput en batch 1 (146,73 tok/s frente a 154,94 tok/s con 2 chips) y aumenta el consumo de 128,9 W a 204,1 W en `bfp4-packed/`.
- La cobertura de idiomas no esta documentada en la model card de esta variante; las mediciones de KL solo se han hecho sobre ingles y coreano.
- Licencia Apache 2.0 declarada por el modelo base, con cambios documentados en el archivo `NOTICE`; revisar el `NOTICE` antes de un uso comercial o redistribucion.
- Aviso legal del autor: proyecto comunitario independiente, sin afiliacion, patrocinio ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El proyecto es reciente (creado el 2026-11-12, actualizado el 2026-12-24) y con pocas descargas (21); no hay historial de uso en produccion documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Revision base especifica: https://huggingface.co/Qwen/Qwen3-4B-Base/blob/906bfd4b4dc7f14ee4320094d8b41684abff8539/README.md
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion de la Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-tenstorrent-tensix/
- Archivo `BENCHMARKS.md` referenciado en la model card (ruta relativa al repositorio de Hugging Face): https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio QwenLM/Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Referencia arXiv: https://arxiv.org/abs/2505.09388
