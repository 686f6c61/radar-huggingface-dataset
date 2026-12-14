# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo meta-llama/Llama-3.2-3B-Instruct de Meta, publicada por Xylolabs, orientada a la inferencia sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo emplea formatos de coma flotante por bloques (block floating point) propietarios de Xylolabs, en concreto bfloat4_b y bfloat8_b, aplicados a las capas de atencion y MLP, mientras que el resto de los pesos permanece en bf16.

El repositorio agrupa dos variantes empaquetadas como tiles de Tensix: `bfp4-packed/` (2,383 GB) y `bfp8-packed/` (3,792 GB), con una divergencia media en KL respecto a bf16 de 0,0442 y 0,0008 respectivamente. El modelo conserva las capacidades de generacion de texto e instrucciones del Llama-3.2-3B-Instruct original, pero su ejecucion esta ligada al runtime `tensix-runner` y a la libreria `tensix-bfp-gptq`, no al stack convencional de GPU.

Es relevante porque demuestra la viabilidad de cuantizacion sub-8 bits nativa para NPUs de Tenstorrent con perdida de calidad medible y controlada, y porque incluye datos de rendimiento reales sobre Blackhole (prefill de 9.472 tok/s y decode de 58,2 tok/s en batch 1). Su publico objetivo son desarrolladores que despliegan modelos en hardware Tenstorrent y necesitan cuantizaciones empaquetadas para TT-NN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2), cuantizado con block floating point (bfloat4_b / bfloat8_b) para Tensix NPU |
| Parametros totales | 3B (modelo base Llama-3.2-3B-Instruct); el recuento del repo no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b en atencion y MLP; resto en bf16; empaquetado como tiles de Tensix |
| Idiomas soportados | en, ko |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | Tiles de Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors en el repo; descomprimible a bf16 para Transformers |
| Tamano del repo | 5,4 GB |
| Variantes incluidas | `bfp4-packed/` (2,383 GB, KL medio 0,0442) y `bfp8-packed/` (3,792 GB, KL medio 0,0008) |
| Runtime requerido | tensix-runner e4361257 o posterior; TT-NN 0.83.0 |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros con atencion agrupada por consultas (GQA) y entrenamiento de instrucciones con RLHF/DPO segun la documentacion de Meta. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento con formatos de coma flotante por bloques (bfloat4_b y bfloat8_b) sobre las matrices de atencion y MLP, dejando el resto de los pesos en bf16.

La innovacion tecnica reside en el empaquetado de los pesos cuantizados como tiles nativos de Tensix (`tensix_pack.json`, `quant4.json`), de modo que el hardware TT-NN los consume directamente sin conversion en tiempo de carga. Los valores empaquetados son identicos a la rejilla desempaquetada salvo el signo del cero (-0.0 se carga como +0.0). El repositorio incluye utilidades (`tensix_bfp.packed`) para desempaquetar a un checkpoint bf16 utilizable en Transformers.

## Capacidades

- Generacion de texto e instrucciones en ingles y coreano, heredadas del Llama-3.2-3B-Instruct.
- Razonamiento de proposito general y respuesta a instrucciones conversacionales.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en la informacion proporcionada para esta cuantizacion).
- Ejecucion sobre NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Decodificacion greedy verificada: en dispositivo, 32 tokens greedy coinciden con Transformers sobre los mismos pesos (donde difieren, los dos logits superiores estan dentro de un paso de bfloat16).
- Coincidencia por capas: las capas 0, 14 y 27 alcanzan un PCC de al menos 0,99995 frente a bf16 en Blackhole.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada.

## Casos de uso

- Despliegue en NPU Tenstorrent Blackhole (TT-QuietBox 2): el modelo esta empaquetado como tiles de Tensix y se ejecuta con `tensix-runner`, aprovechando el prefill de 9.472 tok/s y el decode de 58,2 tok/s en batch 1 para servir cargas de generacion de texto de baja latencia.
- Prototipado de cuantizacion sub-8 bits: investigadores que estudian block floating point pueden comparar bfp4 (KL 0,0442) frente a bfp8 (KL 0,0008) sobre el mismo modelo y medir el compromiso entre tamano (2,383 GB frente a 3,792 GB) y fidelidad.
- Evaluacion de hardware Wormhole y Blackhole: el modelo sirve como carga de referencia reproducible para medir throughput, potencia (65,2 W en decode bfp8) y latencia de primer token (54,0 ms con prompt de 512 tokens).
- Generacion de texto en ingles y coreano: el modelo conserva los idiomas del base (en, ko) y puede usarse para tareas de instrucciones en ambos idiomas una vez desempaquetado a bf16 o ejecutado en dispositivo.
- Integracion en pipelines de Transformers: mediante `tensix_bfp.packed unpack` se obtiene un checkpoint bf16 que carga en Transformers para validacion cruzada frente a la ejecucion en NPU.
- Investigacion sobre cuantizacion post-entrenamiento: el repositorio documenta KL medio, coincidencia greedy y PCC por capas, lo que permite reproducir y auditar el impacto de la cuantizacion en un modelo Llama 3.2 de 3B.
- Servicio de inferencia en entornos con restricciones de potencia: el consumo de 65,2 W en decode bfp8 sobre un chip Blackhole lo hace adecuado para despliegues donde el presupuesto energetico es critico.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de placa p300c, batch 1, decode trazado, relojes de fabrica, media de 3 ejecuciones con `tensix-runner` f46e7e1 sobre TT-NN 0.83.0:

| Metrica | Xylolabs BFP8 (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 9.472 |
| Primer token con prompt de 512 tokens (ms) | 54,0 |
| Decode tg128 (tok/s) | 58,2 |
| Decode a profundidad 4096 (tok/s) | 52,1 |
| Potencia en decode (W) | 65,2 |

Calidad de cuantizacion (divergencia media en KL respecto a bf16):

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4-packed/`) | 2,383 | 0,0442 |
| Xylolabs BFP8 (`bfp8-packed/`) | 3,792 | 0,0008 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las mediciones publicadas corresponden a un chip Blackhole de una placa p300c (TT-QuietBox 2).
- VRAM: no aplica en el sentido de GPU; el modelo reside en la memoria del NPU Tensix. Los tamanos empaquetados son 2,383 GB (bfp4) y 3,792 GB (bfp8).
- GPU consumer: no disponible; el modelo no esta preparado para ejecucion en GPU sin desempaquetar a bf16 y usar el stack de Transformers.
- Opciones de despliegue: `tensix-runner` (e4361257 o posterior) para ejecucion en dispositivo; `tensix_bfp.packed` de `tensix-bfp-gptq` para desempaquetar a bf16 y cargar en Transformers.
- Latencia y throughput: prefill de 9.472 tok/s y decode de 58,2 tok/s (bfp8, Blackhole, batch 1); primer token en 54,0 ms con prompt de 512 tokens; decode a profundidad 4096 de 52,1 tok/s.
- Consumo: 65,2 W en decode con bfp8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 | 3B | no disponible | bfloat4_b / bfloat8_b | llama3.2 | Tenstorrent Wormhole/Blackhole |
| meta-llama/Llama-3.2-3B-Instruct | 3B | no disponible en la informacion | bf16 | llama3.2 | GPU/CPU genericas |
| Xylolabs Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP8 (misma familia, variante bfp8) | 3B | no disponible | bfloat8_b | llama3.2 | Tenstorrent Wormhole/Blackhole |

No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones (por ejemplo, GPTQ o AWQ en GPU) en la informacion proporcionada.

## Limitaciones y advertencias

- La ejecucion esta ligada a `tensix-runner` (version e4361257 o posterior) y a TT-NN 0.83.0; no es un checkpoint directamente cargable en vLLM, llama.cpp, Ollama o TGI sin desempaquetar a bf16.
- La variante bfp4 introduce una divergencia media en KL de 0,0442 frente a bf16, notablemente superior a la de bfp8 (0,0008); para tareas sensibles a la precision conviene usar bfp8 o bf16.
- El modelo base hereda los sesgos y el riesgo de alucinacion de Llama-3.2-3B-Instruct; no se han publicado evaluaciones especificas de sesgo para esta cuantizacion.
- Idiomas soportados limitados a ingles y coreano segun la model card; no se garantiza un rendimiento adecuado en castellano.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); debe revisarse `LICENSE` y `USE_POLICY.md` antes de un despliegue en produccion.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de memoria a partir de el.
- Los datos de rendimiento publicados corresponden a un unico chip Blackhole con relojes de fabrica y batch 1; no se documentan mediciones en Wormhole ni en configuraciones multi-chip.
- Las carpetas desempaquetadas (`bfp4/`, `bfp8/`) se eliminaron el 2026-12-12; solo permanecen las empaquetadas como tiles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
