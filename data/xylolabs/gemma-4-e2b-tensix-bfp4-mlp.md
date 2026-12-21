# Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP

## Resumen

`Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP` es una exportación cuantizada del modelo multimodal `google/gemma-4-E2B`, publicada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent (Blackhole y Wormhole). No es un modelo nuevo: es una conversión de pesos a formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) con disposición de teselas (tile-packed) que permite ejecutar el modelo sobre hardware Tenstorrent mediante el runtime `tensix-runner`.

El repositorio ofrece dos variantes: `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`, 8,585 GB) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`, 9,364 GB). La variante BFP4 reduce el tamaño a costa de una divergencia media de KL de 0,03708 frente a BF16, mientras que BFP8 baja a 0,00151, medido sobre 8.176 posiciones de texto plano en inglés y coreano.

Su relevancia es de nicho pero concreta: demuestra que un modelo Gemma 4 de la familia E2B puede servirse en aceleradores Tenstorrent con decodificación trazada, alcanzando entre 82 y 102 tok/s de generación y hasta 5.229 tok/s de prefill en configuraciones de 1, 2 y 4 chips Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E2B`; exportación tile-packed para Tensix) |
| Parametros totales | no disponible (el recuento del Hub no está verificado; no se infiere tamaño de pesos a partir de él) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en bloque, más capas residuales en `bf16` |
| Idiomas soportados | no disponibles en la ficha; la evaluación de KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors tile-packed (Tensix tiles); desempaquetables a `bf16` |
| Tamano del repositorio | 10,6 GB (`bfp4-packed/`: 8,585 GB; `bfp8-packed/`: 9,364 GB) |
| Modelo base | `google/gemma-4-E2B` |
| Pipeline | any-to-any |
| Libreria | transformers |
| Runtime requerido | `tensix-runner` (commit `e4361257` o posterior) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-E2B`, un modelo multimodal de tipo any-to-any. La ficha no documenta el detalle de capas, número de parámetros ni datos de entrenamiento del modelo base, por lo que esos datos deben consultarse en la model card de Google. Lo que sí documenta esta exportación es el esquema de cuantización: cuantización en bloque de tipo *block floating point* con dos precisiones (`bfloat4_b` para las capas MLP en la variante BFP4 y `bfloat8_b` para atención y MLP en la variante BFP8), manteniendo el resto de tensores en `bf16`.

El empaquetado está adaptado a las teselas nativas de Tensix y se genera con la herramienta `tensix-bfp-gptq`, que también permite desempaquetar de vuelta a `bf16`. La inferencia se ejecuta con decodificación trazada (*traced*) en `ttnn 0.83.0`, con soporte de paralelismo tensorial TP2 y TP4 sobre topología `FABRIC_1D_RING`. La validación reportada indica coincidencia con `transformers` en 32 de 32 tokens greedy y un PCC mínimo por capa de 0,999972.

## Capacidades

- Generación de texto y pipeline any-to-any heredado del modelo base Gemma 4 E2B.
- Cuantización de precisión mixta: MLP en 4 bits de bloque y atención en 8 bits de bloque (variante BFP4), o ambos en 8 bits (variante BFP8).
- Ejecución en NPU Tenstorrent Tensix (Blackhole p300c, Wormhole) mediante `tensix-runner`.
- Escalado multi-chip con TP2 y TP4 sobre `FABRIC_1D_RING`.
- Decodificación trazada con kernels optimizados (`--kernels`) y modo stock.
- Desempaquetado a `bf16` para inspección o ejecución fuera de Tensix.
- Capacidades específicas del modelo base (tool calling, razonamiento, visión, etc.): no disponibles en esta ficha; deben verificarse en la model card de `google/gemma-4-E2B`.

## Casos de uso

- Servicio de inferencia en hardware Tenstorrent: despliegue de Gemma 4 E2B sobre Blackhole p300c con `tensix-runner`, aprovechando el modo trazado para obtener 86-102 tok/s de generación con un consumo de 48-186 W según el número de chips.
- Evaluación de cuantización en bloque: comparación directa entre BFP4 y BFP8 midiendo la divergencia KL frente a BF16 (0,03708 frente a 0,00151) para decidir el compromiso precisión/tamaño en producción.
- Prototipado en clústeres TT-QuietBox 2: uso de TP2 y TP4 para escalar el throughput de prefill hasta 4.726-5.229 tok/s en lotes de 512 tokens.
- Investigación en eficiencia energética: el repositorio publica J/token (0,556-1,573 J/tok), lo que permite estudios comparativos de consumo por token en aceleradores no-GPU.
- Validación de portabilidad de pesos: desempaquetado a `bf16` con `tensix_bfp.packed unpack` para verificar fidelidad numérica frente al modelo original antes de desplegar.
- Benchmarking de kernels: comparación entre kernels optimizados y stock (8.024 tok/s de prefill en stock frente a 3.572 tok/s con kernels en BFP4 1c) para ajustar el pipeline de compilación de `ttnn`.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decode plano, trazado, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c trazado (`--kernels`, `fc5416c`) | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed/` | 2c TP2 trazado (`--kernels`, `61c7a31`) | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed/` | 4c TP4 trazado (`--kernels`, `61c7a31`) | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed/` | 1c trazado (`--kernels`, `fc5416c`) | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed/` | 2c TP2 trazado (`--kernels`, `61c7a31`) | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed/` | 4c TP4 trazado (`--kernels`, `61c7a31`) | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |
| `bfp4-packed/` | 1c trazado (stock, `5fd3503`) | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 |
| `bfp8-packed/` | 1c trazado (stock, `5fd3503`) | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 |

Calidad de cuantización (KL medio frente a BF16 sobre 8.176 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formatos | Tamano (GB) | KL medio vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` | 8,585 | 0,03708 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto `bf16` | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las tablas completas están en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c; la model card menciona también Wormhole como marca de Tenstorrent). No está pensado para GPU convencional en su forma empaquetada.
- VRAM/espacio de pesos: 8,585 GB para `bfp4-packed/` y 9,364 GB para `bfp8-packed/`; el repositorio completo ocupa 10,6 GB.
- Configuraciones medidas: 1 chip (1c), 2 chips con TP2 y 4 chips con TP4 (TT-QuietBox 2).
- Consumo: 48,6-60,8 W en 1 chip; 99,6-105,1 W en TP2; 174,1-186,0 W en TP4.
- Despliegue: `tensix-runner` (versión `e4361257` o superior), con `ttnn 0.83.0`; descarga vía `hf download` con `--include "bfp4-packed/*"`.
- Desempaquetado a `bf16`: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (86-102 tok/s en generación; 3.572-5.229 tok/s en prefill con kernels optimizados).
- No hay datos de ejecución en vLLM, llama.cpp, Ollama o TGI para esta exportación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP` | no disponible | no disponible | safetensors tile-packed BFP4/BFP8 | Apache 2.0 | Tenstorrent Tensix |
| `google/gemma-4-E2B` (base) | no disponible en esta ficha | no disponible en esta ficha | safetensors (BF16) | no disponible en esta ficha | GPU/CPU genéricas |
| `Xylolabs/gemma-4-E2B-Tensix-BFP8` (variante `bfp8-packed/`) | no disponible | no disponible | safetensors tile-packed BFP8 | Apache 2.0 | Tenstorrent Tensix |

La comparativa con alternativas de la misma categoría (otras cuantizaciones del mismo modelo base para GPU, como GGUF o AWQ) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,03708 frente a BF16, aproximadamente 24 veces mayor que la de BFP8 (0,00151); puede degradar tareas sensibles a precisión numérica.
- El modelo está empaquetado para teselas Tensix: no es directamente cargable en GPU sin desempaquetar a `bf16`.
- Requiere `tensix-runner` en un commit concreto (`e4361257` o posterior) y `ttnn 0.83.0`; versiones distintas pueden no ser compatibles.
- Los benchmarks reportados son de batch 1 y decodificación trazada; el rendimiento con lotes mayores o modos no trazados no está documentado.
- La evaluación de calidad se limita a 8.176 posiciones de inglés y coreano; no hay cobertura publicada de otros idiomas ni de tareas de razonamiento o código.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 aplica a esta exportación; deben verificarse aparte los términos del modelo base `google/gemma-4-E2B`.
- No se documentan sesgos, tasas de alucinación ni restricciones de uso comercial específicas más allá de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
