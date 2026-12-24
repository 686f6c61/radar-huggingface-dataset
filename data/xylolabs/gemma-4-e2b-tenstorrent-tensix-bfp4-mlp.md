# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

`Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP` es una exportación cuantizada del modelo `google/gemma-4-E2B` de Google, preparada por Xylolabs para ejecutarse en NPUs Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). No se trata de un modelo nuevo: es el mismo modelo base con los pesos reorganizados en mosaicos (tiles) propios de Tensix y cuantizados en bloque con formatos `bfloat4_b` y `bfloat8_b`.

La ficha del repositorio publica dos carpetas: `bfp4-packed/` (8,585 GB), con el bloque MLP en `bfloat4_b` y la atención en `bfloat8_b`, y `bfp8-packed/` (9,364 GB), con atención y MLP en `bfloat8_b`; el resto de pesos permanece en `bf16`. La diferencia de precisión se mide con KL medio frente a BF16 sobre 8.176 posiciones de texto en inglés y coreano: 0,03708 para `bfp4-packed` y 0,00151 para `bfp8-packed`.

Es relevante porque permite ejecutar un modelo generativo multimodal (`any-to-any`) sobre hardware no-GPU de Tenstorrent con un consumo medido de entre 48,6 W y 186 W según configuración, con hasta 5.229 tok/s en prefill (pp512) y alrededor de 98-102 tok/s en decodificación (tg128) usando 2 o 4 chips en paralelo (TP2/TP4). El repositorio ocupa 10,6 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base `google/gemma-4-E2B`; los pesos se empaquetan en tiles Tensix para NPU Tenstorrent (no se detalla el tipo de transformer en la informacion disponible) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y no se infiere del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los benchmarks incluyen una columna tg128 con decodificacion en d4096, pero no se documenta el contexto maximo del modelo) |
| Tipos de cuantizacion | Cuantizacion en bloque: `bfloat4_b` (MLP en `bfp4-packed`), `bfloat8_b` (atencion en `bfp4-packed`; atencion y MLP en `bfp8-packed`), resto en `bf16`; exportacion con GPTQ |
| Idiomas soportados | No disponible como lista formal; la evaluacion KL cubre texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/` y `bfp8-packed/`); descompresion a `bf16` con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El repositorio no ha entrenado un modelo desde cero: parte de `google/gemma-4-E2B` y aplica una cuantizacion de bloque entrenada con GPTQ adaptada a los tiles Tensix, con formato `bfloat4_b` y `bfloat8_b`. Los pesos se disponen en mosaicos que corresponden al formato nativo de los bloques Tensix para poder ejecutarse con `tensix-runner` (v0.2.0 o superior) y `ttnn 0.83.0` sobre la pila `tt-metal`/`tt-forge`.

La calibracion y evaluacion de la cuantizacion se ha realizado midiendo la divergencia KL respecto a BF16 sobre 8.176 posiciones de texto plano en ingles (WikiText-2 test) y coreano (Wikipedia en coreano). El resultado es una perdida de fidelidad muy baja en `bfp8-packed` (KL 0,00151) y moderada en `bfp4-packed` (KL 0,03708). Las pruebas de ejecucion verifican coincidencia con `transformers` en 32 de 32 tokens en modo greedy y un PCC minimo por capa de 0,999972. No se detalla en la informacion disponible composicion de datasets de entrenamiento, uso de RLHF/DPO ni innovaciones como decodificacion especulativa.

## Capacidades

- Ejecucion de inferencia del modelo base Gemma 4 E2B en NPUs Tenstorrent Tensix mediante `tensix-runner`.
- Pipeline declarado `any-to-any`, heredado del modelo base (no se detallan modalidades concretas en la model card).
- Generacion de texto en modo decodificacion normal (`plain decode`, batch 1, con grafo trazado).
- Procesamiento de prompts largos: prefill pp512 medido entre 3.572 y 8.024 tok/s en funcion de la variante y configuracion.
- Decodificacion con contexto amplio: tg128 d4096 practicamente sin caida respecto a d0 (ej. 88,40 frente a 86,74 tok/s en `bfp4-packed` 1c).
- Soporte de paralelismo tensorial TP2 y TP4 con topologia `FABRIC_1D_RING` en TT-QuietBox 2.
- Desempaquetado de pesos a `bf16` como ruta alternativa a la ejecucion empaquetada.
- No se documenta soporte explicito de tool calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Inferencia en servidores con aceleradores Tenstorrent: este es el proposito principal del repositorio; permite desplegar Gemma 4 E2B en Blackhole p300c o Wormhole sin GPUs NVIDIA o AMD, usando el runtime nativo `tensix-runner`.
- Sustitucion de GPU en equipos ya basados en Tenstorrent: si una organizacion tiene TT-QuietBox 2, puede correr el modelo con TP2 a unos 97-98 tok/s de decodificacion y un consumo de 99,6 W en `bfp4-packed`, con una huella energetica baja por token (0,833 J/tok).
- Prototipado rapido de pipelines de texto: el modo 1c (un solo chip) alcanza hasta 8.024 tok/s en prefill en `bfp4-packed` (stock) con 48,6 W, lo que facilita pruebas de latencia antes de desplegar en produccion.
- Evaluacion de cuantizacion en hardware real: como el repositorio publica tablas KL, prefill/decode, potencia y energia, sirve de referencia para experimentos de cuantizacion `bfloat4_b`/`bfloat8_b` y su impacto en calidad.
- Despliegue en ambientes con restricciones termicas o de energia: la variante 1c traza con 60,8 W en `bfp4-packed` es adecuada para equipos compactos donde no se puede instalar una GPU de 300-700 W.
- Flujos multilingues pequenos: la calibracion cubre ingles y coreano, por lo que puede usarse en aplicaciones orientadas a esos idiomas, siempre validando la calidad del modelo base subyacente.
- Pipeline de investigacion en RNA/compiladores de Tenstorrent: al integrarse con `tt-metal`, `ttnn` y `tt-forge`, es un punto de partida para experimentos de kernels sobre NPU.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificacion plana trazada, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c trazado (`--kernels`, snapshot 2026-12-15) | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed/` | 2c TP2 trazado (`--kernels`, snapshot 2026-12-18) | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed/` | 4c TP4 trazado (`--kernels`, snapshot 2026-12-18) | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed/` | 1c trazado (`--kernels`, snapshot 2026-12-15) | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed/` | 2c TP2 trazado (`--kernels`, snapshot 2026-12-18) | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed/` | 4c TP4 trazado (`--kernels`, snapshot 2026-12-18) | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |
| `bfp4-packed/` | 1c trazado (stock, snapshot 2026-12-12) | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 |
| `bfp8-packed/` | 1c trazado (stock, snapshot 2026-12-12) | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 |

Fidelidad frente a BF16:

| Carpeta | Tamano (GB) | KL medio a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 8,585 | 0,03708 |
| `bfp8-packed/` | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible; este repositorio no se despliega en GPU con VRAM, sino en NPUs Tenstorrent.
- Aceleradores soportados: chips Tenstorrent Tensix Blackhole p300c (y arquitectura Wormhole segun la nota de marcas), en configuracion de 1, 2 o 4 chips mediante TT-QuietBox 2.
- Memoria local necesaria: consistente con el tamano de las carpetas, 8,585 GB (`bfp4-packed`) o 9,364 GB (`bfp8-packed`), mas espacio de trabajo del runtime.
- Software: `tensix-runner` v0.2.0 o superior (repositorio de Xylolabs), `ttnn 0.83.0`, `tt-metal`, `tt-forge`; para desempaquetar, `tensix-bfp-gptq`.
- Opciones de despliegue: `tensix-runner run <carpeta> "<prompt>"`; tambien se ofrece en el Model Zoo de Xylolabs (`modelzoo.xylolabs.com`).
- Latencia y throughput: pp512 entre 3.572 y 8.024 tok/s segun modo y variante; tg128 entre 42,4 y 101,80 tok/s; consumo medido entre 48,6 W y 186 W; energia por token entre 0,556 y 1,573 J/tok.
- No cabe en GPU consumer (no es un formato GGUF ni safetensors estandar); para usarlo fuera de Tensix habria que desempaquetar a `bf16` y contar con hardware y recursos compatibles con el modelo base `gemma-4-E2B`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP` | No disponible | No disponible | 3.572-8.024 tok/s pp512; 42,4-101,80 tok/s tg128 en Blackhole p300c | Apache 2.0 | Hugging Face + Model Zoo Xylolabs |
| `google/gemma-4-E2B` (modelo base, sin cuantizar) | No disponible en esta busqueda | No disponible en esta busqueda | No disponible en esta busqueda | No disponible en esta busqueda | Hugging Face |
| `bfp8-packed/` del mismo repositorio | No disponible | No disponible | 5.122-7.747 tok/s pp512; 42,4-101,80 tok/s tg128; KL 0,00151 | Apache 2.0 | Mismo repo |
| Otras cuantizaciones GGUF/AWQ de Gemma 4 E2B | No disponible en esta busqueda | No disponible | No disponible | Depende del repositorio | No verificada en esta busqueda |

## Limitaciones y advertencias

- Dependencia fuerte de `tensix-runner` v0.2.0 o superior y `ttnn 0.83.0`: las cifras de rendimiento cambian entre snapshots del runtime (comparar, por ejemplo, las filas de stock del 2026-12-12 con las de `--kernels` del 2026-12-15).
- La cuantizacion `bfp4-packed` introduce una divergencia KL media de 0,03708 frente a BF16, 24 veces mayor que la de `bfp8-packed` (0,00151); en produccion hay que verificar calidad en dominios distintos a ingles/coreano.
- La calibracion KL cubre solo 8.176 posiciones de wiki en ingles y coreano: el comportamiento en otros idiomas, codigo o dominios tecnicos no esta documentado.
- Ejecucion batch 1 en las pruebas publicadas: no hay datos de throughput con batching ni en modo continuo (serving), lo que limita la planificacion de cargas concurrentes.
- La dedicacion a NPUs Tensix implica que no se puede ejecutar en GPUs convencionales sin desempaquetar a `bf16` y reconstruir un formato utilizable con `transformers`.
- El repositorio tiene 35 descargas y 0 likes en la fecha de consulta: es un proyecto comunitario joven; conviene auditar la version del runtime y la reproducibilidad de las cifras antes de confiar en produccion.
- Aunque la licencia es Apache 2.0, el modelo base puede estar sujeto a su propia licencia; en la informacion disponible no se detalla la licencia de `google/gemma-4-E2B`, por lo que debe revisarse el repositorio del modelo base antes de uso comercial.
- Los pesos no son equivalentes bit a bit a `transformers` en todos los casos; la unica garantia publicada es coincidencia en 32 de 32 tokens greedy y PCC minimo de 0,999972 por capa en las pruebas realizadas.
- No hay informacion sobre sesgos del modelo ni sobre alucinacion; al ser una derivacion de Gemma 4 E2B, hereda los sesgos del modelo base.
- Marcas Tenstorrent/Tensix/Blackhole/Wormhole pertenecen a Tenstorrent Inc.; el proyecto es independiente y no tiene respaldo oficial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Model Zoo (guia de ejecucion): https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Tabla completa de benchmarks: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia: `LICENSE` y `NOTICE` en el repositorio de Hugging Face
