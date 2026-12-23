# Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4` es una cuantización empaquetada en formato block-floating-point (BFP) de `google/gemma-4-12B`, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y, presumiblemente, Wormhole). El repositorio ofrece dos variantes: `bfp4-packed/` con pesos de atención y MLP en `bfloat4_b` (10,297 GB empaquetados) y `bfp8-packed/` con esos mismos bloques en `bfloat8_b` (15,746 GB), dejando el resto de capas en BF16.

El objetivo es doble: reducir el peso en memoria del modelo base de 12B y habilitar su inferencia en hardware Tensix mediante el runtime `tensix-runner` y las pilas `tt-metal`/`ttnn`/`tt-forge`. La model card reporta una divergencia KL media de 0,07334 para la variante BFP4 y de 0,00201 para BFP8 sobre 8.184 posiciones de texto plano en inglés y coreano, además de coincidencia greedy 32/32 con Transformers.

Es relevante porque demuestra que la cuantización sub-byte con escalado por bloques puede llevarse a un acelerador no-GPU con decodificación trazada y multi-chip (hasta 4 chips en TT-QuietBox 2), manteniendo fidelidad numérica verificable frente a la implementación de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-12B`, no se detalla en la informacion proporcionada) |
| Parametros totales | 12B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block-floating-point) en atencion y MLP; resto de capas en BF16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | apache-2.0 (segun el modelo base `google/gemma-4-12B`) |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` y `bfp8-packed/`; desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base, solo su procedencia (`google/gemma-4-12B`) y el pipeline `any-to-any`, lo que indica que el modelo original admite entradas y salidas multimodales (texto e imagen, segun la mención a `--image` en la model card). La cuantización aplicada es de tipo block-floating-point: los tensores de atención y MLP se almacenan en `bfloat4_b` o `bfloat8_b` con escalado por bloques, mientras que el resto de pesos permanece en BF16. No se especifican detalles del algoritmo de calibración ni del proceso de cuantización más allá de la referencia al repositorio `tensix-bfp-gptq`.

La model card reporta métricas de fidelidad: KL media de 0,07334 (BFP4) y 0,00201 (BFP8) sobre 8.184 posiciones de texto plano en inglés y coreano, y coincidencia exacta de decodificación greedy 32/32 frente a Transformers en todas las filas medidas, con PCC mínimo por capa ≥ 0,999982. No se indica el número de tokens de entrenamiento ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base `google/gemma-4-12B`.
- Capacidad multimodal texto+imagen: la model card indica que `--image` funciona en Blackhole con `tensix-runner` v0.2.0 o superior.
- Decodificación trazada (traced text decode) optimizada para Tensix, con MTP desactivado en las mediciones.
- Ejecución multi-chip: hasta 4 chips en TT-QuietBox 2 con `FABRIC_1D_RING`.
- Soporte multilingüe parcial verificado en inglés y coreano en la evaluación KL.
- No se documentan tool calling, function calling, modo thinking ni soporte de audio en la información disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue del modelo sobre Blackhole `p300c` o TT-QuietBox 2 usando `tensix-runner`, aprovechando la cuantización BFP4/BFP8 para reducir el peso en memoria y el consumo energético (81,9 W con 1 chip en BFP4).
- Investigación en cuantización sub-byte: el par BFP4/BFP8 con métricas KL publicadas sirve como referencia para comparar metodologías de cuantización block-floating-point frente a GPTQ, AWQ o formatos INT4/INT8.
- Evaluación de fidelidad numérica: la coincidencia greedy 32/32 con Transformers permite usar el modelo como banco de pruebas para validar kernels de Tensix frente a implementaciones de referencia.
- Prototipado multimodal en hardware no-GPU: la ruta `--image` permite experimentar con entradas de imagen y texto en Blackhole sin depender de CUDA.
- Benchmarking energético: los datos de J/tok (1,687 con 1 chip BFP4; 3,569 con 4 chips BFP8) permiten comparar eficiencia energética por token en configuraciones de 1, 2 y 4 chips.
- Despliegue de bajo consumo en entornos edge o de laboratorio: con 10,297 GB empaquetados en BFP4 y 81,9 W de consumo, el modelo es viable en un único chip para cargas de batch 1.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP off, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.475,90 | 46,30 | 42,04 | 48,56 | 81,9 | 1,687 |
| `bfp4-packed/` | 2 | 3.402,06 | 69,77 | 65,35 | 75,61 | 145,0 | 1,917 |
| `bfp4-packed/` | 4 | 4.836,00 | 72,02 | 58,81 | 79,56 | 235,2 | 2,957 |
| `bfp8-packed/` | 1 | 1.764,55 | 31,26 | 30,39 | 32,80 | 82,1 | 2,504 |
| `bfp8-packed/` | 2 | 3.258,12 | 52,48 | 50,02 | 55,52 | 148,1 | 2,667 |
| `bfp8-packed/` | 4 | 3.748,29 | 62,18 | 60,67 | 70,58 | 251,9 | 3,569 |

Métricas de fidelidad de la cuantización:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Attn y MLP `bfloat4_b`; resto BF16 | 10,297 | 0,07334 |
| `bfp8-packed/` | Attn y MLP `bfloat8_b`; resto BF16 | 15,746 | 0,00201 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole `p300c` (TT-QuietBox 2) y, por las etiquetas `tt-metal`/`ttnn`/`tt-forge`, presumiblemente otros aceleradores Tensix; no se documenta soporte en GPU convencionales.
- Memoria: 10,297 GB empaquetados en `bfp4-packed/` y 15,746 GB en `bfp8-packed/`; el tamaño del repositorio completo es de 21,9 GB.
- Configuraciones medidas: 1, 2 y 4 chips, con `FABRIC_1D_RING` para las configuraciones multi-chip.
- Consumo: 81,9 W (1 chip BFP4), 145,0 W (2 chips BFP4), 235,2 W (4 chips BFP4), 82,1 W (1 chip BFP8), 148,1 W (2 chips BFP8), 251,9 W (4 chips BFP8).
- Despliegue: `tensix-runner` v0.2.0 o superior; descarga con `hf download`; desempaquetado a BF16 con `tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`).
- Latencia y throughput: pp512 entre 1.764,55 y 4.836,00 tokens/s; generación (tg128 d0) entre 31,26 y 72,02 tokens/s según carpeta y número de chips.
- Compatibilidad con GPU de consumo: no disponible; el formato empaquetado BFP requiere el runtime de Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4` | 12B (base) | no disponible | KL 0,07334 (BFP4) / 0,00201 (BFP8); hasta 72,02 tok/s en 4 chips | apache-2.0 | Hugging Face, 37 descargas, 1 like |
| `google/gemma-4-12B` | 12B | no disponible | referencia BF16 del modelo base | apache-2.0 | Hugging Face |
| Variantes cuantizadas GGUF/INT4 del mismo base | 12B | no disponible | no disponible | apache-2.0 (heredada) | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la propia cuantización, ya que no se han proporcionado datos de otras alternativas cuantizadas del mismo modelo ni de modelos de tamaño equivalente.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,07334, notablemente superior a la de BFP8 (0,00201); para tareas sensibles a la precisión numérica conviene usar `bfp8-packed/`.
- El repositorio está empaquetado para Tensix: no es directamente cargable en Transformers ni en runtimes GPU sin desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- Requiere `tensix-runner` v0.2.0 o superior; las mediciones se hicieron con `ttnn 0.83.0` y MTP desactivado, por lo que el rendimiento con otras versiones puede variar.
- La evaluación de fidelidad KL cubre solo inglés y coreano; no hay datos de otros idiomas.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 se declara según el modelo base; deben revisarse los cambios documentados en `NOTICE`.
- No se documentan sesgos conocidos, riesgo de alucinación ni restricciones adicionales de uso comercial más allá de la licencia del modelo base.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
