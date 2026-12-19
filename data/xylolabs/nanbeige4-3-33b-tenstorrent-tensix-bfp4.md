# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 es una cuantización en formato block floating point de 4 bits (`bfloat4_b`) del modelo base Nanbeige4.3-33B, publicada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo conserva la arquitectura y pesos del original, pero empaqueta las capas de atención y MLP en tiles Tensix con cuantización BFP4, dejando el resto en `bf16`, con un tamaño total de 22,1 GB en el repositorio.

El objetivo es habilitar la inferencia del modelo de 33B parámetros en hardware NPU de Tenstorrent con un presupuesto de memoria reducido y un consumo energético medido (91,1 W en un chip Blackhole p300c, 3,976 J/token). La cuantización mantiene una divergencia KL media de 0,0702 frente a BF16 sobre 16.220 posiciones de WikiText-2 y Wikipedia en coreano, y la coincidencia greedy-32 con transformers es de 30+2/32 en 1 chip y 4 chips.

El modelo está orientado a desarrolladores que despliegan LLMs en hardware Tenstorrent mediante el stack `tt-metal`/`ttnn` y las herramientas `tensix-runner` y `tensix-kernels` de Xylolabs, no a inferencia convencional en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama`), cuantizado en BFP4 |
| Parametros totales | 33B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point 4 bits (`bfloat4_b`) en atención y MLP; resto en `bf16` |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del Nanbeige4.3-33B original. Las capas de atención y MLP se convierten a `bfloat4_b` (block floating point de 4 bits) y se empaquetan como tiles Tensix para su ejecución nativa en NPUs Wormhole y Blackhole mediante `tt-metal`/`ttnn`. El resto de tensores permanece en `bf16`. No se ha realizado ningún reentrenamiento ni ajuste fino adicional: es una transformación de pesos con calibración GPTQ (según el nombre del repositorio `tensix-bfp-gptq`).

La evaluación de la cuantización se realizó sobre 16.220 posiciones de WikiText-2 test y Wikipedia en coreano, obteniendo una KL media de 0,0702 frente a BF16. La coincidencia greedy-32 con transformers es de 30+2/32 en 1 y 4 chips y 31+1/32 en 2 chips, con PCC por capa >= 0,999987. El modelo base Nanbeige4.3-33B no incluye detalles de entrenamiento en la información disponible.

## Capacidades

- Generación de texto en inglés y chino.
- Inferencia en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `tensix-kernels`.
- Ejecución multi-chip con tensor parallelism (TP2 y TP4) sobre TT-QuietBox 2.
- Desempaquetado a BF16 mediante `tensix-bfp-gptq` para inspección o conversión.
- Compatibilidad de tokenización y generación con transformers (verificada por coincidencia greedy-32).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia de LLM de 33B en NPUs Tenstorrent Blackhole: el modelo está empaquetado específicamente para `tt-metal`/`ttnn` y permite ejecutar el modelo en 1, 2 o 4 chips con throughput medido de 22,6 a 46,1 tok/s en decode, útil en entornos con NPUs Tenstorrent en lugar de GPU.
- Despliegue con restricciones energéticas: el consumo medido es de 91,1 W (1 chip) a 285,8 W (4 chips), con 3,976 a 5,918 J/token, adecuado para instalaciones con presupuesto de potencia limitado.
- Evaluación de cuantización BFP4: el modelo sirve como referencia para medir el impacto de `bfloat4_b` frente a BF16 (KL 0,0702) en tareas de generación en inglés y chino.
- Investigación en hardware abierto: permite estudiar el rendimiento de cargas de 33B en Wormhole/Blackhole con tensor parallelism TP2/TP4 y comparar prefill (627-711 tok/s en pp512) frente a decode.
- Generación de texto multilingüe inglés-chino en entornos Tenstorrent: el modelo soporta ambos idiomas y puede integrarse en pipelines de generación con `tensix-runner`.
- Conversión y validación de pesos: mediante `tensix-bfp-gptq unpack` se puede recuperar el modelo en BF16 para validar la fidelidad de la cuantización o reempaquetar para otros despliegues.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, 180 W por placa, batch 1, decode trazado sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 711,76 | 22,62 | 21,18 | 22,92 | 91,1 | 3,976 |
| 2 | 702,24 | 37,48 | 34,59 | 38,51 | 167,5 | 4,350 |
| 4 | 627,00 | 46,05 | 42,48 | 48,29 | 285,8 | 5,918 |

Fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,0702 |
| Posiciones evaluadas | 16.220 (WikiText-2 test + Wikipedia coreano) |
| Coincidencia greedy-32 (1 chip) | 30+2/32 |
| Coincidencia greedy-32 (2 chips) | 31+1/32 |
| Coincidencia greedy-32 (4 chips) | 30+2/32 |
| PCC por capa | >= 0,999987 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole); no está pensado para GPU convencional.
- Tamaño empaquetado: 22,1 GB en `bfp4-packed/` (repo completo).
- Configuraciones probadas: 1, 2 y 4 chips Blackhole p300c (TT-QuietBox 2) con TP1, TP2 y TP4.
- Consumo: 91,1 W (1 chip), 167,5 W (2 chips), 285,8 W (4 chips).
- Despliegue: `tensix-runner` (commits `ce67aea` y `f80b900`) con `tensix-kernels` (`02d7470`) sobre TT-NN 0.83.0.
- Desempaquetado a BF16: `tensix-bfp-gptq`.
- No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI; el formato empaquetado es específico de Tensix.
- VRAM en GPU: no disponible (el formato no es directamente consumible por GPUs sin desempaquetado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Formato |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 | 33B | no disponible | apache-2.0 | Tenstorrent Tensix | safetensors empaquetado BFP4 |
| Nanbeige4.3-33B (base) | 33B | no disponible | apache-2.0 | GPU/NPU genérica | BF16 |
| Otras cuantizaciones del base (GPTQ/AWQ/GGUF) | 33B | no disponible | apache-2.0 | GPU/CPU | no disponible en la información |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El formato empaquetado es específico de Tenstorrent Tensix; no es directamente utilizable en GPU sin desempaquetar a BF16.
- La cuantización BFP4 introduce una divergencia medible (KL 0,0702) y errores puntuales en generación greedy (30+2/32 en 1 y 4 chips), con posible degradación en tareas sensibles a precisión.
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no asumirlas en producción.
- La longitud de contexto no está disponible en la información proporcionada.
- El recuento de parámetros (33B) proviene del nombre del modelo base y no está verificado.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0 con modificaciones anotadas en `NOTICE`; revisar obligaciones de atribución en uso comercial.
- El repositorio tiene pocas descargas (117) y 0 likes, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
