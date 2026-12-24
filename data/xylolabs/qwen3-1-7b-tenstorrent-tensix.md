# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix es una version cuantizada del modelo Qwen/Qwen3-1.7B, desarrollada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent de arquitectura Tensix (Blackhole y Wormhole). El modelo mantiene la arquitectura original de Qwen3-1.7B (transformer causal denso de 1.700 millones de parametros, 1.400 millones sin embeddings, 28 capas, atencion GQA con 16 cabezas Q y 8 KV y contexto de 32.768 tokens) pero los pesos se reorganizan en bloques BFP (block-floating-point) propietarios de Tenstorrent: `bfloat4_b` y `bfloat8_b`.

La relevancia de esta ficha radica en que demuestra la viabilidad de cuantizacion a 4 y 8 bits en el formato nativo `bfloat4_b`/`bfloat8_b` de los tiles Tensix, empaquetados para cargarse directamente con `tensix-runner`. Se ofrecen dos variantes: `bfp4-packed`, con una KL media a BF16 de 0,04263 sobre 16.240 posiciones en ingles y coreano, y `bfp8-packed`, con una KL de 0,0016. El repo ocupa 3,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con cuantizacion BFP Tensix |
| Parametros totales | 1.700 millones (1.400 millones sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` (MLP gate/up) + `bfloat8_b` (atencion y MLP down) en `bfp4-packed`; `bfloat8_b` en atencion y MLP en `bfp8-packed`; resto en BF16 |
| Idiomas soportados | no disponible en la ficha (el modelo base Qwen3 declara soporte de mas de 100 idiomas) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo deriva del Qwen3-1.7B original de Alibaba, un transformer decoder-only denso con 28 capas, cabezas de atencion agrupadas (GQA) 16 Q / 8 KV y ventana de contexto de 32.768 tokens. Qwen3 soporta de forma nativa el cambio entre modo pensamiento y modo directo dentro del mismo modelo, con etiquetas think manejadas por la plantilla de chat, y se entreno con pretraining y post-training (alineamiento de instrucciones). La cuantizacion de Xylolabs transforma los tensores en bloques BFP conforme a las restricciones de los tiles Tensix, sin reentrenar el modelo: es una cuantizacion post-entrenamiento.

Cada carpeta contiene los pesos almacenados como tiles Tensix empaquetados. La variante `bfp4-packed` (2,402 GB) cuantiza gate y up del MLP a `bfloat4_b` y atencion/MLP down a `bfloat8_b`, con una divergencia KL media a BF16 de 0,04263. La variante `bfp8-packed` (2,758 GB) cuantiza atencion y MLP a `bfloat8_b` con KL media de 0,0016. Los benchmarks del autor muestran que la decodificacion greedy coincide con Transformers en 32/32 casos para las configuraciones 2 chips, 4 chips y `bfp4` en 1 chip, y 31+1/32 en `bfp8` de 1 chip, con PCC minimo por capa de 0,999947.

## Capacidades

- Generacion de texto con razonamiento y modo directo seleccionables mediante etiquetas think.
- Razonamiento matematico, generacion de codigo y logica.
- Function calling y tool calling en ambos modos (pensamiento y directo).
- Capacidades de agente y razonamiento multi-paso.
- Multilingue (mas de 100 idiomas declarados por Qwen3; sin validacion especifica en esta version cuantizada).
- Alta eficiencia en aceleradores Tenstorrent Blackhole y Wormhole mediante `tensix-runner`.
- Sin capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente en produccion sobre hardware Tenstorrent: con 32.768 tokens de contexto, el modelo admite conversaciones multi-turno largas y su modo directo reduce latencia, mientras que el modo pensamiento se reserva para consultas complejas.
- Generacion de codigo asistida en entornos con aceleradores Blackhole: tool calling y 32.768 tokens permiten incorporar contexto de repositorio y ejecutar pipelines de agente.
- Inferencia de bajo consumo energetico en edge: la variante `bfp4-packed` en un solo chip Blackhole consume 68,3 W a 178 tok/s de decode y 0,346 J/tok, adecuada para despliegues con presupuesto energetico restringido.
- Asistentes multilingues de soporte interno: el modelo base Qwen3 declara mas de 100 idiomas y esta variante mantiene calidad equivalente a BF16 en greedy decoding.
- Razonamiento matematico y analisis en back-office: activando el modo pensamiento, el modelo resuelve problemas encadenados sin depender de GPU convencionales.
- Experimentacion en investigacion de cuantizacion: las comparativas KL frente a BF16 y las dos variantes (`bfp4` y `bfp8`) permiten estudiar el impacto de la precision sobre tareas de generacion y traduccion.
- Bancos de pruebas de hardware Tenstorrent: las metricas de pp/tg y potencia del modelo sirven como referencia reproducible de rendimiento en TT-QuietBox 2.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, relojes de serie, batch 1, decode trazado, MTP desactivado, ttnn 0.83.0, tensix-runner de diciembre de 2026, FABRIC_1D_RING):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed` | 1 | 10.049,47 | 178,04 | 140,94 | 197,30 | 68,3 | 0,346 |
| `bfp4-packed` | 2 | 10.015,56 | 230,64 | 187,95 | 254,79 | 110,5 | 0,433 |
| `bfp4-packed` | 4 | 7.752,57 | 206,49 | 170,13 | 223,03 | 184,7 | 0,828 |
| `bfp8-packed` | 1 | 6.411,89 | 158,44 | 131,13 | 172,67 | 69,6 | 0,403 |
| `bfp8-packed` | 2 | 10.051,21 | 217,54 | 177,83 | 237,90 | 119,7 | 0,503 |
| `bfp8-packed` | 4 | 9.880,00 | 192,74 | 166,15 | 227,79 | 194,1 | 0,852 |

Calidad de cuantizacion frente a BF16:

| Variante | KL media | Posiciones evaluadas |
|---|---:|---:|
| `bfp4-packed` | 0,04263 | 16.240 (ingles y coreano) |
| `bfp8-packed` | 0,0016 | no disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: no aplica VRAM; el modelo se ejecuta sobre aceleradores Tenstorrent con memoria propia. Tamanos empaquetados: 2,402 GB (`bfp4-packed`) y 2,758 GB (`bfp8-packed`).
- GPU recomendadas: no aplica; soporte previsto para Tenstorrent Blackhole (p300c, TT-QuietBox 2) y en general la arquitectura Tensix.
- Consumer GPU: no soportado mediante esta distribucion; para GPUs convencionales usese el Qwen3-1.7B original.
- Opciones de despliegue: `tensix-runner` v0.2.0 o posterior; despaquetado a BF16 con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq` para inspeccion o reutilizacion.
- Latencia y throughput: segun la tabla anterior; el mejor decode sostenido se obtiene con `bfp4-packed` en 2 chips (254,79 tok/s, 110,5 W), y la mejor eficiencia energetica con `bfp4-packed` en 1 chip (0,346 J/tok).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Consumo (1 chip) | Observaciones |
|---|---|---:|---|---|---|---|
| Xylolabs Qwen3-1.7B Tensix `bfp4` | 1,7B | 32.768 | Tiles Tensix `bfloat4_b`/`bfloat8_b` | Apache 2.0 | 68,3 W, 178 tok/s decode | Variante mas compacta (2,4 GB) |
| Xylolabs Qwen3-1.7B Tensix `bfp8` | 1,7B | 32.768 | Tiles Tensix `bfloat8_b` | Apache 2.0 | 69,6 W, 158 tok/s decode | KL mucho menor (0,0016) |
| Qwen/Qwen3-1.7B original | 1,7B | 32.768 | safetensors BF16 | Apache 2.0 | no aplica | Base no cuantizada, requiere GPUs convencionales o CPU |

## Limitaciones y advertencias

- La cuantizacion `bfp4_b` introduce divergencia respecto a BF16 (KL de 0,04263 frente a 0,0016 de `bfp8`), lo que puede degradar tareas sensibles a precision.
- La evaluacion de calidad solo cubre 16.240 posiciones en ingles y coreano; no hay validacion sobre otros idiomas ni sobre tareas de codigo o matematicas.
- El modelo solo se ha validado en tenstorrent Blackhole p300c con versiones concretas de ttnn y tensix-runner; otras combinaciones de hardware o software pueden no replicar los resultados.
- Proyecto independiente de la comunidad: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; comprobar el archivo `NOTICE` para cambios respecto al upstream antes de su uso comercial.
- Riesgo de alucinacion heredado del modelo base; no se han publicado evaluaciones de seguridad o alineamiento en esta version cuantizada.
- Si se desea usar en GPUs convencionales, es necesario recurrir al modelo base Qwen/Qwen3-1.7B o realizar el despaquetado a BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-1.7b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper asociado (tags): arxiv:2505.09388
- Chat de referencia: https://chat.qwen.ai/
