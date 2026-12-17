# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantificacion de los pesos de meta-llama/Llama-3.2-3B-Instruct realizada por Xylolabs para el acelerador Tensix de Tenstorrent. El modelo no introduce una arquitectura nueva: es el transformer Llama 3.2 de 3B parametros con los tensores de atencion y MLP convertidos a formatos de bloque en coma flotante propietarios de Tenstorrent (`bfloat4_b` y `bfloat8_b`), almacenados directamente como tiles Tensix en lugar de safetensors estandar.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 3B en hardware Tenstorrent (Blackhole, TT-QuietBox 2) con decodificacion trazada y kernels optimizados, alcanzando 155-221 tok/s en decodificacion segun numero de chips, con una perdida de fidelidad medida de 0.0442 KL medio respecto a BF16 en la variante BFP4. El repositorio incluye dos carpetas empaquetadas (`bfp4-packed/` de 2.383 GB y `bfp8-packed/` de 3.792 GB) y utilidades para desempaquetar los tiles a BF16 si se necesita portabilidad fuera del stack de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos cuantizados en tiles Tensix BFP |
| Parametros totales | 3B (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4, atencion y MLP) y `bfloat8_b` (BFP8, atencion y MLP); resto de tensores en BF16 |
| Idiomas soportados | en, ko |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 |
| Tamano del repositorio | 5.4 GB |
| Tamano empaquetado por variante | 2.383 GB (BFP4), 3.792 GB (BFP8) |
| Mean KL a BF16 | 0.0442 (BFP4), 0.0008 (BFP8) |
| Libreria | transformers (metadatos), ejecucion con tensix-runner |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, entrenado por Meta con un pipeline que incluye ajuste supervisado y preferencia (DPO) para la variante Instruct. Xylolabs no reentrena el modelo; aplica cuantificacion post-entrenamiento mediante GPTQ adaptado a los formatos de bloque de Tenstorrent (`tensix-bfp-gptq`), cuantizando atencion y MLP a `bfloat4_b` o `bfloat8_b` y manteniendo el resto de tensores en BF16.

El resultado se almacena como tiles Tensix empaquetados, lo que permite cargarlos directamente con `tensix-runner` sin conversion previa. La fidelidad se reporta como divergencia KL media frente a BF16: 0.0442 para BFP4 y 0.0008 para BFP8. En Blackhole, las capas 0, 14 y 27 alcanzan PCC >= 0.999962, y la decodificacion greedy coincide con Transformers en 31/32 posiciones (mas un empate) con BFP4 en 1 y 2 chips, y en 32/32 con BFP4 en 4 chips y con BFP8. El repositorio indica que la decodificacion es trazada (traced decode) con MTP desactivado.

## Capacidades

- Generacion de texto en ingles y coreano, heredadas del modelo base Llama-3.2-3B-Instruct.
- Razonamiento basico y respuesta a instrucciones, al ser la variante Instruct ajustada por Meta.
- Generacion de codigo y tareas de matematicas elementales, propias de un modelo de 3B.
- Soporte de conversaciones multi-turno mediante plantilla de chat de Llama 3.2 (no se detalla en la informacion proporcionada si esta ficha incluye la plantilla).
- Ejecucion optimizada en Tenstorrent Blackhole con kernels `tt-metal`/`ttnn` y decodificacion trazada.
- No se documentan en la informacion proporcionada capacidades de tool calling, agentes, vision ni audio para esta cuantificacion concreta.

## Casos de uso

- Inferencia de bajo consumo en Blackhole: desplegar el modelo en un chip `p300c` (180 W TDP) para tareas de generacion de texto con 155 tok/s en decodificacion y 77.5 W de consumo, util en entornos con restricciones energeticas.
- Escalado horizontal en TT-QuietBox 2: usar la variante de 2 chips para alcanzar 221 tok/s de decodificacion sostenida, adecuada para servir peticiones concurrentes de un asistente ligero.
- Prototipado en hardware Tenstorrent: validar pipelines de cuantizacion BFP4/BFP8 frente a BF16 usando la metrica KL y la coincidencia greedy reportadas, antes de portar modelos mayores.
- Generacion de texto en ingles y coreano: atender consultas y resumenes en esos dos idiomas con un modelo de 3B cuantizado a 4 bits de bloque, reduciendo el espacio de pesos a 2.383 GB.
- Desempaquetado a BF16 para portabilidad: convertir los tiles a BF16 con `python -m tensix_bfp.packed unpack` para ejecutar el modelo en stacks estandar cuando no hay hardware Tensix disponible.
- Evaluacion de fidelidad de cuantizacion: comparar BFP4 frente a BFP8 (KL 0.0442 vs 0.0008) en tareas de generacion para decidir el compromiso tamano-calidad en produccion.
- Fine-tuning o destilacion posteriores: partir de los pesos BF16 desempaquetados como base para ajustes especificos, aprovechando que la cuantizacion es reversible a BF16.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP off, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 6.999,07 | 155,03 | 122,79 | 157,14 | 77,5 | 0,493 |
| `bfp4-packed/` | 2 | 11.122,42 | 201,32 | 166,23 | 221,31 | 128,6 | 0,581 |
| `bfp4-packed/` | 4 | 11.668,09 | 185,38 | 157,89 | 202,56 | 197,6 | 0,976 |
| `bfp8-packed/` | 1 | 5.845,94 | 103,03 | 91,61 | 114,56 | 76,2 | 0,665 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible; solo se reportan metricas de fidelidad (KL medio a BF16 y PCC por capa) y de rendimiento en Blackhole.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (TT-QuietBox 2); el repositorio no documenta soporte para Wormhole ni para GPU convencionales.
- VRAM/espacio de pesos: 2.383 GB empaquetados en BFP4 y 3.792 GB en BFP8; el repositorio completo ocupa 5.4 GB.
- Consumo medido: 77.5 W (BFP4, 1 chip), 128.6 W (2 chips), 197.6 W (4 chips), 76.2 W (BFP8, 1 chip).
- Eficiencia energetica: 0.493 J/tok en BFP4 a 1 chip, frente a 0.665 J/tok en BFP8 a 1 chip.
- Escalado: 1 a 4 chips; el mejor rendimiento sostenido se obtiene con 2 chips en BFP4 (221.31 tok/s).
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) con `ttnn 0.83.0`; desempaquetado a BF16 mediante `tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI para estos tiles empaquetados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 (esta ficha) | 3B | no disponible | Tiles Tensix BFP4/BFP8, Blackhole | Llama 3.2 Community | Hugging Face, 98 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | no disponible en la informacion proporcionada | Safetensors BF16, GPU/CPU | Llama 3.2 Community | Hugging Face (oficial) |
| Otras cuantizaciones de Llama-3.2-3B (GPTQ/AWQ/GGUF) | 3B | no disponible | Safetensors/GGUF, GPU/CPU | Llama 3.2 Community | Hugging Face (comunidad) |

La diferencia clave frente al modelo base y a cuantizaciones estandar es el formato de destino: tiles Tensix BFP4/BFP8 pensados para `ttnn`/`tensix-runner`, con metricas de fidelidad y rendimiento especificas de Blackhole. No se dispone de comparativas de calidad (MMLU, HumanEval) en la informacion proporcionada para contrastar con otras cuantizaciones.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0.0442 frente a BF16, mayor que la de BFP8 (0.0008); en tareas sensibles a precision conviene evaluar BFP8 o BF16.
- La decodificacion greedy con BFP4 en 1 y 2 chips presenta 1 discrepancia y 1 empate frente a Transformers en 32 posiciones; no es identica bit a bit al modelo original.
- El formato de pesos es propietario de Tenstorrent (tiles Tensix empaquetados); fuera de `tensix-runner` es necesario desempaquetar a BF16.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Llama 3.2 Community impone la Acceptable Use Policy y condiciones de uso comercial; debe revisarse `LICENSE` y `USE_POLICY.md` antes de produccion.
- Los idiomas declarados son solo en y ko; el rendimiento en castellano no esta documentado en la informacion proporcionada.
- El recuento de parametros del repositorio no esta verificado; el tamano de 3B se hereda del modelo base.
- No se documentan capacidades de tool calling, agentes ni contexto extendido en esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Licencia y politica de uso: LICENSE y USE_POLICY.md (en el repositorio de Hugging Face)
