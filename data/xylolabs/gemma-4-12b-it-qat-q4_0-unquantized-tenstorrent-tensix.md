# Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix` es un export cuantizado y empaquetado en tiles del modelo `google/gemma-4-12B-it-qat-q4_0-unquantized`, publicado por Xylolabs para ejecutarse de forma nativa sobre aceleradores Tenstorrent Tensix (Blackhole, Wormhole) mediante el runtime `tensix-runner` (v0.2.0 o superior) y `tt-metal/ttnn`.

El modelo conserva la arquitectura multimodal any-to-any del base (texto, vision y audio) y ofrece dos variantes de precision: una con los proyectores MLP gate/up en `bfloat4_b` y el resto en `bfloat8_b`/`bf16` (12,9 GB), y otra con atencion y MLP en `bfloat8_b` (15,7 GB). El paquete esta orientado a despliegue en hardware NPU propietario, no a GPU convencional.

Su relevancia radica en que demuestra inferencia cuantizada de bloque (`bfloat4_b`/`bfloat8_b`) en silicio Tensix con picos de hasta 4.541 tok/s en prefill y 69,97 tok/s en decodificacion con 4 chips en tensor paralelo, con niveles de fidelidad medidos (KL medio 0,0335 en la variante 4-bit y 0,00149 en la 8-bit frente al modelo original en `transformers`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (texto, vision, audio) heredada de Gemma 4 12B |
| Parametros totales | 12B (segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP gate/up) y `bfloat8_b` (atencion y MLP down); resto en `bf16` |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-gateup-packed/`, `bfp8-packed/`); descomprimible a `bf16` |
| Libreria | transformers (model card); ejecucion via tensix-runner / ttnn |
| Tamano del repo | 24,5 GB |
| Base model | google/gemma-4-12B-it-qat-q4_0-unquantized |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y el proceso de entrenamiento del Gemma 4 12B instruction-tuned con QAT (quantization-aware training) de Google, publicado como `gemma-4-12B-it-qat-q4_0-unquantized`. La model card no detalla numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO; esa informacion corresponde al modelo base de Google y no se reproduce aqui.

La intervencion tecnica de Xylolabs consiste en cuantizar los pesos a formato block floating point (`bfloat4_b` y `bfloat8_b`) sobre tiles Tensix y empaquetarlos para que `ttnn` los consuma sin reordenamientos en tiempo de ejecucion. Se ofrecen dos configuraciones:

- `bfp4-gateup-packed/`: MLP gate/up en `bfloat4_b`, atencion y MLP down en `bfloat8_b`, cabeza de salida y torres de vision y audio en `bf16`. KL medio 0,03348 y top-1 92,88 % sobre 8.048 posiciones de chat en ingles y coreano (WikiText-2 test y Wikipedia en coreano).
- `bfp8-packed/`: atencion y MLP en `bfloat8_b`, resto en `bf16`. KL medio 0,00149.

Ademas, se puede desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack` desde el repositorio `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto en ingles y coreano en modo chat/instrucciones.
- Pipeline `any-to-any`: el modelo base soporta entradas y salidas multimodales (texto, vision y audio), aunque la model card no detalla tareas concretas.
- Razonamiento y generacion de codigo heredados de Gemma 4 12B-it (no se documenta especificamente en la ficha).
- Ejecucion en aceleradores Tenstorrent Tensix mediante `tensix-runner` y `ttnn`.
- Soporte de tensor paralelo (TP2, TP4) para reducir latencia por token.
- Empaquetado en tiles compatibles con `tt-metal`, evitando overhead de conversiones en runtime.
- No se documentan en la model card capacidades de tool calling, uso de agentes ni modo de razonamiento extendido.

## Casos de uso

- Inferencia en servidor Tenstorrent Blackhole/Wormhole: despliegue en TT-QuietBox 2 con 1, 2 o 4 chips para servir un modelo multimodal 12B cuantizado con `tensix-runner`, aprovechando el soporte tensor-parallel nativo.
- Servicio de chat multilingue en ingles y coreano: el modelo esta validado sobre posiciones de chat en ambos idiomas, con fidelidad medida frente al base (top-1 92,88 % en la variante 4-bit).
- Prototipado en hardware NPU: equipos que quieren validar pipelines any-to-any (texto, vision, audio) sobre silicio Tensix sin depender de GPUs NVIDIA.
- Evaluacion comparativa de cuantizacion de bloque: el par 4-bit/8-bit permite medir el trade-off entre tamano (12,9 GB vs. 15,7 GB), fidelidad (KL 0,0335 vs. 0,00149) y throughput en la misma plataforma.
- Despliegues con restricciones energeticas: los datos del fabricante muestran 2,045 J/token con un solo chip en la variante 4-bit, util en entornos donde la eficiencia energetica es criterio principal.
- Prefill masivo para RAG o clasificacion: con 2.173 tok/s de prefill pp512 por chip y 4.541 tok/s en TP4, es adecuado para ingestas largas antes de una decodificacion corta.
- Base para fine-tuning o evaluacion tras descomprimir a `bf16` con `tensix_bfp.packed unpack`, permitiendo reutilizar el checkpoint en `transformers`.
- Investigacion reproducible sobre block floating point: los scripts y pesos permiten reproducir resultados de KL/top-1 frente a `transformers`.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode simple, kernels trazados, `ttnn 0.83.0`):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-gateup-packed/` | 1 | 2.173 | 38,85 | 36,67 | 81,6 | 2,045 |
| `bfp4-gateup-packed/` | 2 (TP2) | 3.101 | 57,60 | 54,45 | 142,3 | 2,290 |
| `bfp4-gateup-packed/` | 4 (TP4) | 4.541 | 69,97 | 67,28 | 245,7 | 3,128 |
| `bfp8-packed/` | 1 | 2.016 | 32,48 | 30,99 | 82,5 | 2,493 |
| `bfp8-packed/` | 2 (TP2) | 3.243 | 52,05 | 49,76 | 140,7 | 2,534 |
| `bfp8-packed/` | 4 (TP4) | 3.897 | 63,21 | 61,42 | 247,7 | 3,513 |

Fidelidad frente al modelo original en `transformers` sobre 8.048 posiciones de chat (WikiText-2 test y Wikipedia en coreano):

| Variante | KL medio | Top-1 (%) | Aciertos por 32 posiciones |
|---|---:|---:|---|
| `bfp4-gateup-packed/` | 0,03348 | 92,88 | 30+2/32 en 1 chip; 31+1/32 en TP2/TP4 |
| `bfp8-packed/` | 0,00149 | no disponible | 32/32 en 1c, TP2 y TP4 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, Wormhole), no GPU NVIDIA/AMD.
- Tamano en disco: 12,915 GB (`bfp4-gateup-packed/`) y 15,747 GB (`bfp8-packed/`); repo completo 24,5 GB.
- Memoria del dispositivo: no se especifica por chip; los benchmarks validados utilizan 1, 2 o 4 chips en modo tensor-parallel.
- GPU consumer: no aplica como destino de ejecucion; solo es posible desempaquetando a `bf16` para `transformers`, requiriendo ~24 GB en bf16 (estimacion, no confirmada en la model card).
- Opciones de despliegue: `tensix-runner` v0.2.0+, `ttnn` 0.83.0, `tt-metal`, `tt-forge`; descompresion a `bf16` via `tensix_bfp`.
- Latencia y throughput: 38,85 tok/s en 1 chip y 69,97 tok/s en TP4 con `bfp4-gateup-packed/`; 32,48 tok/s en 1 chip y 63,21 tok/s en TP4 con `bfp8-packed/` (tg128, batch 1).
- Energia: 2,045 J/token con 1 chip en 4-bit; 3,513 J/token con 4 chips en 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix (este) | 12B | no disponible | 38,85-69,97 tok/s (Blackhole p300c) | Apache 2.0 | Hugging Face, requiere tensix-runner |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | no disponible | Referencia (transformers) | Apache 2.0 (segun modelo base) | Hugging Face |
| Variante `bfp8-packed/` de este mismo repo | 12B | no disponible | 32,48-63,21 tok/s; KL 0,00149 | Apache 2.0 | Hugging Face |

Nota: no se han encontrado en la informacion disponible otros modelos comparables publicados para Tensix en el mismo rango de tamano.

## Limitaciones y advertencias

- Solo validado para ejecucion en Tensix/ttnn; no es un checkpoint generico para vLLM, llama.cpp, Ollama o TGI.
- Idiomas soportados limitados explicitamente a ingles y coreano.
- La cuantizacion a `bfloat4_b` en MLP gate/up introduce degradacion medible (KL 0,03348 y top-1 92,88 % frente al base), lo que puede ser inaceptable en tareas sensibles a fidelidad.
- Longitud de contexto no disponible en la ficha: cualquier planificacion de cargas con contexto largo debe validarse en el modelo base.
- Sesgos y riesgo de alucinacion no documentados en la ficha; se heredan del Gemma 4 12B-it de Google.
- El proyecto se declara independiente, no afiliado a Tenstorrent Inc.; el soporte y los kernels dependen de `tensix-runner` y `tensix-bfp-gptq` mantenidos por Xylolabs.
- Las cifras de rendimiento estan ligadas a una configuracion concreta (Blackhole p300c, `ttnn 0.83.0`, kernels trazados, batch 1) y no son extrapolables sin revalidar.
- Verificar `NOTICE` y `LICENSE` antes de redistribuir, ya que se documentan cambios respecto al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Runner de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-qat-q4_0-unquantized-tenstorrent-tensix/
