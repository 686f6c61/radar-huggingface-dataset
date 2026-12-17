# Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen/Qwen2.5-7B-Instruct empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-7B-Instruct original (7.000 millones de parametros aproximadamente) pero sustituye los pesos de las capas MLP por formato block-floating-point `bfloat4_b`, las capas de atencion por `bfloat8_b` y el resto por `bf16`, todo empaquetado en el layout nativo de las unidades Tensix.

La relevancia de esta variante radica en que permite ejecutar un modelo instructivo de 7B en hardware NPU de Tenstorrent con un consumo medido de 75,6 W y una tasa de decodificacion sostenida de 57,98 tok/s en un unico chip Blackhole p300c. El repositorio incluye dos carpetas (`bfp4-packed/` de 6,269 GB y `bfp8-packed/` de 9,121 GB) con precisiones distintas y metricas de divergencia KL frente a BF16.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., distribuida bajo licencia Apache 2.0, la misma del modelo base. La model card declara soporte de idioma en ingles, aunque las metricas KL se calcularon sobre texto en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos cuantizados en formato block-floating-point Tensix |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base Qwen2.5-7B-Instruct tiene aproximadamente 7.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BFP4: MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`. BFP8: atencion y MLP `bfloat8_b`, resto `bf16` |
| Idiomas soportados | Ingles (segun la model card); las metricas KL se evaluaron en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only con atencion por query agrupada y normalizacion RMSNorm, entrenado por Alibaba Qwen. Sobre esa base, Xylolabs aplica cuantizacion post-entrenamiento en formato block-floating-point (BFP) especifico para las unidades Tensix de Tenstorrent. En la variante BFP4, las capas MLP usan `bfloat4_b`, las capas de atencion usan `bfloat8_b` y el resto de los tensores permanecen en `bf16`. En la variante BFP8, tanto atencion como MLP usan `bfloat8_b` y el resto queda en `bf16`.

Los pesos se empaquetan en tiles Tensix en lugar de en el layout estandar de Hugging Face, de modo que el runtime `tensix-runner` puede cargarlos directamente en la NPU sin reordenamiento en tiempo de ejecucion. La model card reporta una divergencia media KL frente a BF16 de 0,0470 para BFP4 y 0,00158 para BFP8, medida sobre 16.104 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano). No se detalla el proceso de calibracion ni el dataset empleado para obtener los factores de escala del BFP.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo instructivo Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones conversacionales multi-turno.
- Generacion de codigo y resolucion de problemas matematicos (capacidades del modelo base).
- Salida determinista verificada: la decodificacion greedy-32 coincide con transformers en 31 de 32 tokens para BFP4 y 32 de 32 para BFP8.
- Ejecucion en NPU Tenstorrent Blackhole y Wormhole mediante `tensix-runner` y kernels `tensix-kernels`.
- Desempaquetado a BF16 para inspeccion o reutilizacion con la herramienta `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, modo thinking, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia de bajo consumo en borde: el modelo BFP4 se ejecuta en un unico chip Blackhole p300c con 75,6 W de consumo y 1,305 J/token, adecuado para despliegues donde la eficiencia energetica es critica.
- Asistentes conversacionales en ingles sobre hardware Tenstorrent: la decodificacion sostenida de 57,98 tok/s permite servir chatbots interactivos con latencia percibida baja en un chip.
- Evaluacion de cuantizacion BFP en pipelines de investigacion: las metricas KL frente a BF16 permiten comparar el impacto de BFP4 y BFP8 sobre la calidad del modelo antes de desplegarlo.
- Prototipado en TT-QuietBox 2: el prefill de 4.277,98 tok/s (BFP4) con contexto de 512 tokens facilita el procesamiento rapido de prompts largos en entornos de desarrollo.
- Generacion de codigo y tareas de razonamiento en entornos aislados: al ser una variante instructiva de Qwen2.5-7B, puede emplearse para asistencia de programacion en infraestructura Tenstorrent sin GPU.
- Desempaquetado y reutilizacion de pesos: el flujo `unpack` a BF16 permite auditar los pesos cuantizados o integrarlos en otros runtimes de transformers.
- Benchmarking de hardware NPU: los datos de throughput, potencia y energia por token sirven para comparar Blackhole frente a Wormhole y frente a GPU en tareas de LLM de 7B.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), un chip p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP, con `tensix-runner` `ce67aea`, `tensix-kernels` `02d7470` y TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |

Calidad frente a BF16 (KL media sobre 16.104 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 6,269 | 0,0470 |
| `bfp8-packed/` | 9,121 | 0,00158 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. No esta pensado para GPU convencional en su formato empaquetado.
- VRAM/espacio de dispositivo: 6,269 GB para `bfp4-packed/` y 9,121 GB para `bfp8-packed/` (tamanos empaquetados en disco, no equivalen a VRAM de GPU).
- Chip recomendado: Blackhole p300c (limite de placa 180 W); los datos de rendimiento se midieron en TT-QuietBox 2 con un chip.
- No aplica ejecucion directa en GPU consumer como RTX 4090 sin desempaquetar a BF16 y usar otro runtime.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0. Para inspeccion o reutilizacion, desempaquetado a BF16 con `tensix-bfp-gptq` y ejecucion posterior con transformers.
- Latencia y throughput: 57,98 tok/s sostenidos en BFP4 y 44,11 tok/s en BFP8; prefill pp512 de 4.277,98 tok/s en BFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-Tensix BFP4 | ~7B (no verificado) | No disponible | Tiles Tensix BFP4/BFP8 | NPU Tenstorrent | Apache 2.0 |
| Xylolabs Qwen2.5-7B-Instruct-Tensix BFP8 | ~7B (no verificado) | No disponible | Tiles Tensix BFP8/BF16 | NPU Tenstorrent | Apache 2.0 |
| Qwen/Qwen2.5-7B-Instruct (BF16 original) | ~7B | No disponible en esta ficha | safetensors BF16 | GPU/CPU | Apache 2.0 |
| Qwen2.5-7B-Instruct GGUF (cuantizaciones comunitarias) | ~7B | No disponible en esta ficha | GGUF | CPU/GPU consumer | Apache 2.0 |

La diferencia principal de la variante Tensix frente al modelo base y a las cuantizaciones GGUF es el formato de pesos especifico para NPU Tenstorrent y el empaquetado en tiles, que habilita ejecucion nativa en Blackhole y Wormhole con metricas de consumo y throughput medidas. No se dispone de datos de benchmarks de calidad para comparar frente a las alternativas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,0470 frente a BF16, notablemente mayor que la de BFP8 (0,00158); puede degradar tareas sensibles a precision como matematicas o codigo.
- La model card declara unicamente ingles como idioma, aunque las metricas KL incluyan coreano; el soporte multilingue en produccion no esta garantizado.
- Los pesos estan empaquetados en layout Tensix y no son directamente cargables por transformers sin el paso de desempaquetado a BF16.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en el fichero NOTICE incluido.
- No se documentan resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinacion en la informacion proporcionada.
- El rendimiento reportado corresponde a configuraciones concretas de software (`tensix-runner` `ce67aea`, `tensix-kernels` `02d7470`, TT-NN 0.83.0); otras versiones pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
