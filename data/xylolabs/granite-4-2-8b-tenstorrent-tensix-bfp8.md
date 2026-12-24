# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8

## Resumen
`granite-4.2-8b-Tenstorrent-Tensix-BFP8` es una version cuantizada de `ibm-granite/granite-4.2-8b` para aceleradores Tenstorrent Tensix (Blackhole, Wormhole). El primer nombre (`8b`) indica un modelo de 8.000 millones de parametros, y esta publicacion concreta redistribuye los pesos en formatos de bloque `bfloat8_b` y `bfloat4_b` listos para ejecutarse sobre el stack `tt-metal`/`ttnn`/`tt-forge`. El autor es el usuario `Xylolabs`, un proyecto comunitario independiente no afiliado a Tenstorrent Inc.

La publicacion resuelve el problema de ejecutar un modelo generativo de 8B en NPUs Tensix de forma reproducible: ofrece dos carpetas empaquetadas (`bfp4-packed` y `bfp8-packed`) con distintos compromisos de tamano y calidad numerica. Su relevancia es practica: permite sacar de una maquina Blackhole (por ejemplo, TT-QuietBox 2) lecturas de 28 a 34 tokens por segundo en decodificacion con 1 a 4 chips, y tareas de prefill a mas de 4.000 tokens por segundo, con documentacion de KL frente al modelo base y de energia por token.

Nota importante: los tags incluyen `safetensors` por la combinacion con `transformers`, pero el formato operativo de los pesos empaquetados es propietario de Tenstorrent (`bfloat8_b`, `bfloat4_b`) y no un GGUF ni un safetensors estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (heredada de `ibm-granite/granite-4.2-8b`) |
| Parametros totales | No disponible (el nombre `8b` apunta a 8.000 millones, dato sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` (bloque flotante de 8 bits) y `bfloat4_b` (bloque flotante de 4 bits) en atencion y MLP; resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados para Tenstorrent Tensix (`ttnn`/`tt-metal`); requiere `tensix-runner` v0.2.0+ y desempaquetado a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento
No se documenta en la model card la arquitectura interna (transformer denso, atencion, etc.) ni el entrenamiento del modelo base `ibm-granite/granite-4.2-8b`. Esta publicacion no reentrena: cuantiza el modelo base mediante una herramienta GPTQ/block-floating-point (`tensix-bfp-gptq`) que convierte las capas de atencion y MLP a formatos `bfloat8_b` o `bfloat4_b` de Tenstorrent, dejando el resto de capas en BF16.

La innovacion tecnica destacable es la adaptacion del bloque flotante al formato nativo de Tensix, con medicion de degradacion mediante divergencia KL. Con 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en prompt plano como con chat template, la variante `bfp8-packed` obtiene una KL media de 0,00487 y la `bfp4-packed` de 0,13995. En el caso BFP8 se reporta `min layer PCC` de 0,999865 y paridad greedily `30+2/32` en 4 chips.

## Capacidades
- Generacion de texto autoregresiva en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Inferencia en tensores de bloque mediante `ttnn`/`tt-metal`, con ejecucion en 1, 2 o 4 chips Blackhole `p300c`.
- Decodificacion en modo "plain traced decode" (llamada con `MTP off`); la model card menciona MTP pero no detalla su funcionamiento.
- Soporte de chat template (las metricas KL se miden tambien con chat template).
- Uso de `tensix-runner` como CLI (`tensix-runner run <carpeta> "<prompt>" --chips N`).
- No se documentan tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso
- Despliegue local en Blackhole/TT-QuietBox 2: ejecutar el modelo en 1-4 chips `p300c` con `tensix-runner` y obtener 28-34 tokens/s de decodificacion y 4.000-5.400 tokens/s de prefill, adecuado para prototipos en silicio Tenstorrent.
- Atencion al cliente en chip dedicado: con BFP8 y 4 chips se mantiene una decodificacion estable (34,31 tok/s a d=0, 31,75 tok/s a d=4096) y un consumo medido de 180,9 W, util para entornos con presupuesto termico limitado.
- Asistentes multilingues: el modelo base declara 12 idiomas, por lo que puede usarse en aplicaciones de chat para usuarios en espanol, aleman, frances, portugues, arabe, japones, coreano, chino, checo, italiano, neerlandes e ingles.
- Investigacion sobre cuantizacion en bloque: comparar BFP4 y BFP8 permite analizar el compromiso entre tamano (6,135 GB frente a 10,119 GB empaquetados) y calidad (KL 0,13995 frente a 0,00487).
- Inferencia con restricciones de memoria: la variante BFP4 en 1 chip ocupa 6,135 GB empaquetados, lo que reduce el pie de memoria frente a BFP8 y mantiene 31,80 tok/s en d=0.
- Evaluacion de eficiencia energetica: la model card facilita J/token (2,220 en BFP4 mono-chip frente a 5,307 en BFP8 con 4 chips), util para estudiar coste por token en despliegues de borde.
- Banco de pruebas de portabilidad: usar `tensix_bfp.packed unpack` para volver a BF16 y validar la fidelidad del pipeline frente al modelo base en pipelines de CI.

## Benchmarks y rendimiento
Rendimiento medido en Tenstorrent Blackhole `p300c` (batch 1, plain traced decode, MTP off, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) | KL media |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 1 | 4.176,00 | 31,80 | 29,20 | 30,27 | 67,1 | 2,220 | 0,13995 |
| `bfp8-packed/` | 1 | 4.348,24 | 28,00 | 26,38 | 27,92 | 69,7 | 2,497 | 0,00487 |
| `bfp8-packed/` | 2 | 5.411,88 | 30,92 | 28,82 | 30,63 | 101,4 | 3,309 | 0,00487 |
| `bfp8-packed/` | 4 | 5.357,07 | 34,31 | 31,75 | 34,09 | 180,9 | 5,307 | 0,00487 |

Las mediciones de `bfp4-packed` fijaron 125 W de TDP en 1 chip (32/32), y las de `bfp8-packed` 180 W en 4 chips (`FABRIC_1D_RING`). No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- Acelerador objetivo: Tenstorrent Blackhole `p300c`. La card cita tenstorrent/Tensix y wormhole en marcas, pero las medidas reportadas son de Blackhole.
- Plataformas recomendadas: TT-QuietBox 2 (4 x Blackhole) o estaciones con 1 chip Blackhole.
- VRAM: no disponible; el consumo de memoria se reporta en GB empaquetados (6,135 GB BFP4, 10,119 GB BFP8).
- No cabe en GPU consumer NVIDIA/AMD dentro del stack documentado: la ejecucion prevista es en NPU Tensix con `ttnn`.
- Opciones de despliegue: `tensix-runner` (v0.2.0+), `tt-metal`/`ttnn`/`tt-forge`; `transformers` aparece en librerias pero no hay instrucciones de uso en GPU en esta card.
- Descarga y ejecucion (extracto del README):

```bash
hf download Xylolabs/granite-4.2-8b-Tenstorrent-Tensix --include "bfp8-packed/*" --local-dir granite-4.2-8b-Tenstorrent-Tensix
tensix-runner run granite-4.2-8b-Tenstorrent-Tensix/bfp8-packed "What is the capital of France?" --chips 4
```

- Latencia y throughput: ver tabla de benchmarks (28-34 tok/s en decodificacion, 4.176-5.411 tok/s en prefill pp512).

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs granite-4.2-8b-BFP8 | bfloat8_b empaquetado | 10,119 GB | no disponible | Apache 2.0 | Blackhole/Wormhole |
| Xylolabs granite-4.2-8b-BFP4 | bfloat4_b empaquetado | 6,135 GB | no disponible | Apache 2.0 | Blackhole/Wormhole |
| ibm-granite/granite-4.2-8b | pesos BF16/FP16 (no documentado aqui) | no disponible | no disponible | Apache 2.0 | GPU/NPU via transformers |
| `granite-4.2-8b-Tenstorrent-Tensix` (variante sin sufijo) | mismo stack | no disponible | no disponible | no disponible | Blackhole |

La comparativa se limita a las variantes publicadas por el autor y al modelo base, ya que la ficha no aporta datos de modelos externos con cuantizacion Tensix.

## Limitaciones y advertencias
- No hay datos de sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base en la informacion disponible; deben heredarse de `ibm-granite/granite-4.2-8b`.
- Riesgo de alucinacion no cuantificado: la metrica publica es KL frente al modelo base (0,00487 BFP8 y 0,13995 BFP4), no una evaluacion de calidad generativa.
- La cuantizacion BFP4 con KL media de 0,13995 supone una degradacion numerica apreciable; para produccion se recomienda BFP8.
- Dependencia fuerte del stack propietario y de una version concreta: la card cifra la paridad con `tensix-runner` v0.2.0+ y `ttnn 0.83.0` en el source de 2026-12-19; cambios de version pueden alterar el rendimiento.
- El aviso de licencia Apache 2.0 se limita a las modificaciones (`NOTICE`); la licencia subyacente es la del modelo base.
- Advertencia de marcas: proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.
- Los pesos distribuidos no son un safetensors estandar ni un GGUF: no pueden cargarse en vLLM, llama.cpp u Ollama sin un desempaquetado previo a BF16.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-tenstorrent-tensix/
- Detalle de benchmarks: archivo `BENCHMARKS.md` del propio repositorio del modelo
- Licencia y aviso: archivos `LICENSE` y `NOTICE` del repositorio del modelo
