# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo multimodal Qwen/Qwen3.5-2B de Alibaba, empaquetada especificamente para aceleradores Tenstorrent Blackhole (arquitectura Tensix) mediante el formato de bloque `bfloat4_b` (BFP4). No es un modelo nuevo: es una redistribucion de pesos optimizada para ejecutarse en hardware de Tenstorrent con el runtime `tensix-runner` y la libreria `ttnn`.

El interes practico reside en que logra una cuantizacion de 4 bits en bloque con una divergencia media de solo 0,0577 KL respecto al modelo original en BF16, manteniendo una fidelidad muy alta (PCC >= 0,999892 en las capas 0, 12 y 23 y coincidencia de decodificacion greedy en 32/32 tokens frente a Transformers). Con 1, 2 o 4 chips Blackhole p300c alcanza entre 158 y 276 tok/s en decodificacion y hasta 7.868 tok/s en prefill (pp512), con un consumo de 59 a 187 W.

El repo ocupa 2,6 GB y contiene los tensores empaquetados como tiles Tensix. El pipeline declarado es image-text-to-text, lo que indica que el modelo base soporta entrada de imagen y texto. Es relevante para despliegues on-premise sobre hardware Tenstorrent y para investigacion en cuantizacion de bloque de precision mixta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5-2B (no se detalla en la informacion proporcionada; la card menciona DeltaNet, atencion y MLP) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en bloque) para DeltaNet, atencion y MLP; tensores restantes en BF16/FP32 |
| Idiomas soportados | Ingles y coreano (segun metadata de la card) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Tensix tiles empaquetados (`bfp4-packed/`), con opcion de desempaquetado a BF16 con `tensix_bfp.packed unpack`; safetensors en el repo |

## Arquitectura y entrenamiento

No hay informacion detallada de entrenamiento en la ficha proporcionada: Xylolabs solo publica el proceso de cuantizacion, no preentrenamiento del modelo base Qwen3.5-2B. La arquitectura corresponde a la del base (transformer de Qwen 3.5), con lo que la card denomina "DeltaNet", capas de atencion y MLP, sin mas especificacion.

El trabajo tecnico principal es un metodo GPTQ con cuantizacion de bloque `bfloat4_b` sobre hardware Tensix. Las capas DeltaNet, atencion y MLP se cuantizan a 4 bits en bloque, mientras que el resto de tensores permanece en BF16/FP32. Los pesos se almacenan como tiles Tensix para evitar reempaquetado en tiempo de ejecucion. La card reporta una divergencia media de 0,0577 KL frente a BF16 y coincide con Transformers en decodificacion greedy para 32/32 tokens en configuraciones de 1, 2 y 4 chips. No se documentan detalles de RLHF, DPO ni dataset de entrenamiento.

## Capacidades

- Generacion de texto conversacional a partir de entrada de texto e imagen (pipeline image-text-to-text).
- Inferencia sobre aceleradores Tenstorrent Blackhole mediante `tensix-runner` y `ttnn`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-2B (no se detallan benchmarks en la informacion disponible).
- Soporte multilingue limitado a ingles y coreano segun la metadata de la card.
- Pesos cuantizados con opcion de desempaquetado a BF16 para inspeccion o ejecucion en otro runtime.
- Compatibilidad integrada con oTensix bajo el nombre corto `qwen3.5:2b`.
- Coincidencia exacta en decodificacion greedy con Transformers verificada en 32 tokens (1c, 2c, 4c), indicando fidelidad suficiente para evaluacion reproducible.

## Casos de uso

- Despliegue on-premise sobre Tenstorrent Blackhole: cargar el modelo con `tensix-runner` en 1 o 2 chips p300c para inferencia local sin GPU NVIDIA, con 158-283 tok/s de decodificacion sostenida.
- Servicio de chat multimodal para equipos que requieran entrada de imagen y texto: el base Qwen3.5-2B soporta image-text-to-text, y el formato BFP4 reduce el footprint a 2,6 GB empaquetados.
- Evaluacion de cuantizacion GPTQ en bloque: investigar la relacion precision-presupuesto energetico (0,0577 KL frente a BF16 con 0,323 J/tok en 1 chip) en el diseno de futuras cuantizaciones.
- Integracion en pipelines de CI/CD para validar modelos: la coincidencia exacta de tokens greedy frente a Transformers permite comprobar regresiones de forma automatizada.
- Prototipos de agentes y tool calling heredados de Qwen 3.5, en entornos donde no se dispone de GPUs CUDA.
- Inferencia multimodal en entornos de bajo consumo: 59,3 W con un único chip para cargas por debajo de los 200 tok/s.
- Benchmark comparativo de hardware Tensix: los datos de pp512 (5.417 tok/s en 1 chip, 7.868 tok/s en 2) sirven para dimensionar despliegues multi-chip.

## Benchmarks y rendimiento

Datos de la card medidos en Tenstorrent Blackhole `p300c` (180 W TDP, batch 1, decode trazado, MTP off, `ttnn 0.83.0`):

| Configuracion | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sustained decode (tok/s) | Power (W) | Energy (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 chip p300c | 5.417,97 | 158,64 | 159,07 | 183,68 | 59,3 | 0,323 |
| 2 chips p300c | 7.868,39 | 186,36 | 182,89 | 208,11 | 105,1 | 0,505 |
| 4 chips p300c | 6,923,02 | 243,90 | 235,61 | 276,49 | 187,2 | 0,677 |

Fidelidad frente a BF16: divergencia media de 0,0577 KL; PCC >= 0,999892 en capas 0, 12 y 23; coincidencia de 32/32 tokens greedy. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM (o memoria de dispositivo Tensix) no disponible; el peso empaquetado total del repo es de 2,6 GB.
- Hardware soportado: Tenstorrent Blackhole p300c (TT-QuietBox 2), en configuraciones de 1, 2 y 4 chips.
- No hay soporte documentado para GPU NVIDIA, AMD ni Apple Silicon en la informacion proporcionada.
- Software requerido: `tensix-runner` (v0.4.0 o superior, probado con fuentes de 2026-12-15 a 2026-12-18), `tensix-kernels` branch v0.4.0 (fuentes de 2026-12-14 a 2026-12-17), `ttnn 0.83.0`. Tambien oTensix bajo el nombre `qwen3.5:2b`.
- La primera ejecucion compila los kernels y tarda mas (indicado en la card).
- Throughput medido en Blackhole: entre 158 y 276 tok/s en decodificacion y hasta 7.868 tok/s en prefill (2 chips).

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Hardware | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4 | Cuantizacion BFP4 de Qwen3.5-2B | Tensix tiles empaquetados | Apache 2.0 | Tenstorrent Blackhole | pp512 5.417-7.868 tok/s; tg 158-276 tok/s |
| Qwen/Qwen3.5-2B | Modelo base en BF16 (referencia) | Safetensors | Apache 2.0 | GPU/CPU generica | Referencia de KL (0,0577) y 32/32 tokens greedy |
| Alternativas BFP4 tipo FP8/INT4 para GPU | No disponible en la informacion proporcionada | - | - | - | - |

No se dispone de datos comparativos con cuantizaciones GGUF, AWQ ni GPTQ para GPU en la informacion disponible.

## Limitaciones y advertencias

- Solo ejecutable en hardware Tenstorrent Blackhole/Tensix con el stack `tensix-runner` + `ttnn`; no es portable a CUDA, ROCm ni Apple Silicon sin proceso de desempaquetado y re-cuantizacion.
- La cuantizacion BFP4 introduce una divergencia media de 0,0577 KL frente a BF16; tareas sensibles a precision (matematicas, codigo critico, respuestas largas) pueden degradar.
- Idiomas: la card declara solo ingles y coreano; no hay garantia en castellano ni en otros idiomas pese a que el base Qwen puede soportarlos.
- La model card no detalla la longitud de contexto ni el tamano exacto de parametros; hay que consultar Qwen/Qwen3.5-2B para esas cifras.
- El pipeline es image-text-to-text, pero no se documentan en la card detalles sobre la modalidad de imagen (resoluciones, tipos de entrada).
- Licencia Apache 2.0 heredada: uso comercial permitido, con obligacion de mantener avisos y NOTICE; cite al base Qwen/Qwen3.5-2B.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de dicha empresa.
- Riesgo de alucinacion heredado de un modelo base de 2B: no apto para tareas de alta responsabilidad sin validacion humana.
- La primera ejecucion compila kernels y puede fallar si las versiones de `ttnn`, `tensix-runner` y `tensix-kernels` no coinciden con las documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-2b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels (branch v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks detallados: BENCHMARKS.md dentro del repo de Hugging Face
