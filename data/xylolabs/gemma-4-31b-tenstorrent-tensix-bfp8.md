# Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8` es una cuantizacion en formato block floating point (BFP) de `google/gemma-4-31B`, empaquetada en tiles nativos de Tensix para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y el artefacto esta pensado para el runtime `tensix-runner`, que consume directamente los pesos empaquetados con `bfloat8_b` y `bfloat4_b` en lugar de tensores BF16 convencionales.

El repositorio contiene dos variantes: `bfp8-packed/` (atencion y MLP en `bfloat8_b`, resto en `bf16`, 37,941 GB empaquetados y KL media de 0,00154 frente a BF16) y `bfp4-packed/` (MLP en `bfloat4_b`, atencion en `bfloat8_b`, 27,537 GB y KL media de 0,02813). La relevancia practica es que permite servir un modelo de 31B parametros sobre hardware Tenstorrent con decodificacion trazada por kernels, alcanzando 30,13 tok/s en tg128 con 4 chips Blackhole en la variante BFP8 y 40,57 tok/s en la variante BFP4.

El modelo base es multimodal (pipeline `image-text-to-text`), aunque las mediciones publicadas corresponden a la ruta de texto. La licencia declarada del artefacto es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base `google/gemma-4-31B`; cuantizacion en tiles Tensix BFP) |
| Parametros totales | 31B (segun el identificador del modelo base; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las pruebas usan `max_seq=4224`) |
| Tipos de cuantizacion | `bfloat8_b`, `bfloat4_b`, `bf16` (block floating point, tiles Tensix) |
| Idiomas soportados | No disponibles (la evaluacion KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino una transformacion de pesos de `google/gemma-4-31B`. La cuantizacion emplea block floating point con formato `bfloat8_b` para atencion y MLP en la variante BFP8, y `bfloat4_b` para el MLP en la variante BFP4, manteniendo el resto de tensores en `bf16`. Los pesos se reorganizan en tiles Tensix para que `tt-metal`/`ttnn` los consuma sin reempaquetado en tiempo de carga.

Las metricas de fidelidad publicadas son la divergencia KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 (test) y Wikipedia en coreano: 0,00154 para BFP8 y 0,02813 para BFP4. Tambien se reporta paridad de generacion greedy: 32/32 coincidencias con BFP8 en 2 y 4 chips, y 31+1/32 en BFP4. No se detallan datos de entrenamiento, composicion del dataset ni etapas de RLHF/DPO del modelo base en la informacion disponible. El modelo se distribuye como pretrained sin plantilla de chat.

## Capacidades

- Generacion de texto autoregresiva en la ruta de texto, con decodificacion trazada mediante kernels de Tensix.
- El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de imagen y texto heredado del modelo base; no se documentan detalles de la ruta de vision en el artefacto.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`, con paralelismo tensor (TP2, TP4).
- Empaquetado y desempaquetado de tiles a BF16 mediante `python -m tensix_bfp.packed unpack`.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de audio.

## Casos de uso

- Servicio de inferencia en hardware Tenstorrent: el artefacto permite desplegar un modelo de 31B en Wormhole o Blackhole sin conversion previa, usando `tensix-runner run ... --chips 2` y obteniendo 22,39 tok/s en tg128 con BFP8 en TP2.
- Evaluacion de fidelidad de cuantizacion: las metricas KL y la paridad greedy permiten comparar BFP8 frente a BFP4 en un pipeline de validacion antes de adoptar la variante de menor huella (27,537 GB frente a 37,941 GB).
- Despliegue con restriccion energetica: con 152,6 W y 6,559 J/token en BFP8 TP2, o 83,6 W y 4,585 J/token en BFP4 con un chip, encaja en escenarios de borde o centros de datos con presupuesto termico ajustado.
- Escalado por paralelismo tensor: la configuracion TP4 en BFP4 alcanza 1.444,11 tok/s en pp512 y 44,55 tok/s en tg512 sostenido, adecuada para prefill de prompts largos en lote.
- Investigacion sobre formatos block floating point: el par de artefactos sirve como referencia reproducible para estudiar el impacto de `bfloat4_b` y `bfloat8_b` en la calidad de salida.
- Integracion en pipelines de evaluacion comparativa: al incluir `BENCHMARKS.md` con KL sobre ingles y coreano, se puede usar como baseline en estudios de cuantizacion multilingue.
- Prototipado de inferencia multimodal: el pipeline `image-text-to-text` permite explorar la ruta de vision del modelo base, aunque no hay mediciones publicadas de esa ruta.

## Benchmarks y rendimiento

Mediciones en Blackhole `p300c` a 180 W TDP, decodificacion trazada con `--kernels`, batch 1, `max_seq=4224`, ruta de texto:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 696,48 | 17,27 | 16,22 | 18,23 | 83,6 | 4,585 | 32/32 greedy (0,999993) |
| `bfp4-packed/` | 2 (TP2) | 1.321,09 | 30,07 | 28,04 | 31,08 | 157,1 | 5,055 | 31+1/32 greedy (0,999991) |
| `bfp8-packed/` | 2 (TP2) | 679,21 | 22,39 | 21,36 | 23,27 | 152,6 | 6,559 | 32/32 greedy (0,999992) |
| `bfp4-packed/` | 4 (TP4) | 1.444,11 | 40,57 | 38,88 | 44,55 | 277,1 | 6,221 | 31+1/32 greedy (0,999991) |
| `bfp8-packed/` | 4 (TP4) | 741,92 | 30,13 | 28,30 | 34,78 | 278,9 | 8,019 | 31+1/32 greedy (0,999992) |

Fidelidad frente a BF16 (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 27,537 | 0,02813 |
| `bfp8-packed/` | 37,941 | 0,00154 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el artefacto esta disenado para NPUs Tenstorrent, no para GPU. El tamano empaquetado es de 37,941 GB (BFP8) y 27,537 GB (BFP4), y el repositorio completo ocupa 58,7 GB.
- GPU recomendadas: no disponibles; el runtime objetivo es `tensix-runner` sobre Wormhole y Blackhole.
- Cabe en consumer GPU: no disponible; no se documenta ruta CUDA. El desempaquetado a BF16 con `tensix_bfp.packed unpack` permitiria, en teoria, cargar pesos en BF16, pero no se especifican requisitos de memoria para ese caso.
- Opciones de despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`), con soporte de `--chips 1`, `2` (TP2) y `4` (TP4). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,27 tok/s (tg128, 1 chip BFP4), 22,39 tok/s (2 chips BFP8), 30,13 tok/s (4 chips BFP8), 40,57 tok/s (4 chips BFP4); prefill pp512 entre 679,21 y 1.444,11 tok/s segun configuracion.
- Consumo: entre 83,6 W (1 chip BFP4) y 278,9 W (4 chips BFP8), con 4,585 a 8,019 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8` | 31B | No disponible | Tiles Tensix BFP8/BFP4 para Wormhole y Blackhole | Apache 2.0 | Hugging Face, 37 descargas |
| `Xylolabs/gemma-4-31B-Tenstorrent-Tensix` (variante BFP4) | 31B | No disponible | Tiles Tensix BFP4, 27,537 GB | Apache 2.0 | Mismo repositorio, carpeta `bfp4-packed/` |
| `google/gemma-4-31B` (modelo base) | 31B | No disponible | Pesos originales del modelo base | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de benchmarks de tareas ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La variante BFP4 introduce una degradacion medible: KL media de 0,02813 frente a 0,00154 en BFP8, y paridad greedy de 31+1/32 en lugar de 32/32.
- El modelo se distribuye como pretrained sin plantilla de chat; para uso conversacional hay que aplicar el formato de prompt del modelo base por cuenta propia.
- Las mediciones publicadas cubren solo la ruta de texto; el rendimiento de la ruta de vision (pipeline `image-text-to-text`) no esta documentado.
- La evaluacion de fidelidad se limita a 8.184 posiciones en ingles y coreano; no hay cobertura de otros idiomas ni de dominios tecnicos.
- Dependencia fuerte de un runtime especifico (`tensix-runner`) y de hardware Tenstorrent; no hay soporte documentado para GPU NVIDIA o AMD.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- El recuento de parametros de 31B proviene del identificador y no ha sido verificado; no debe inferirse VRAM a partir de el.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan analisis especificos en la informacion disponible.
- La licencia Apache 2.0 se aplica al artefacto; conviene revisar las condiciones del modelo base `google/gemma-4-31B` antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-31b-tenstorrent-tensix/
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
