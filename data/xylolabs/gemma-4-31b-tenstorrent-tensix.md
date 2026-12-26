# Xylolabs/gemma-4-31B-Tenstorrent-Tensix

## Resumen

Gemma-4-31B-Tenstorrent-Tensix es una distribucion de pesos cuantizados de `google/gemma-4-31B` preparada por Xylolabs (proyecto comunitario independiente) para aceleradores NPU de Tenstorrent con arquitectura Tensix. No es un modelo nuevo: es el modelo multimodal `image-text-to-text` de Google, con sus pesos empaquetados en *tiles* Tensix y cuantizados con formatos de coma flotante por bloques propietarios (`bfloat8_b` y `bfloat4_b`), listos para ejecutarse con `tensix-runner` en chips Wormhole y Blackhole.

El repo ocupa 58,7 GB e incluye dos variantes empaquetadas: `bfp8-packed` (37,941 GB, atencion y MLP en `bfloat8_b`) y `bfp4-packed` (27,537 GB, MLP en `bfloat4_b` y atencion en `bfloat8_b`), con el resto de pesos en `bf16`. La ficha incluye metricas verificadas de calidad (KL frente a BF16 sobre 8.184 posiciones) y de rendimiento en Blackhole `p300c` a 180 W TDP.

Es relevante porque demuestra una ruta de inferencia sobre hardware no CUDA, con paridad greedy alta (31-32 de 32 tokens) frente al modelo BF16 y consumo de 83,6-277,1 W segun el numero de chips. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline `image-text-to-text`) de `google/gemma-4-31B`; pesos empaquetados en tiles Tensix (`tt-metal`, `ttnn`, `tt-forge`) |
| Parametros totales | 31B (segun el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la medicion `tg128 d4096` se realizo con `max_seq=4224` |
| Tipos de cuantizacion | `bfloat8_b` (atencion y MLP), `bfloat4_b` (MLP en la variante BFP4), `bf16` (resto); formatos de coma flotante por bloques (BFP) de Tensix |
| Idiomas soportados | no disponible (la evaluacion KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B`, un transformer multimodal con pipeline `image-text-to-text` del que la model card no detalla numero de tokens de entrenamiento, composicion del dataset ni el uso de RLHF o DPO. Xylolabs no reentrena el modelo: aplica cuantizacion por bloques (block floating point, con exponente compartido por bloque de tiles) y un empaquetado especifico de los tensores al layout de las unidades Tensix. Segun la model card, la variante BFP4 se obtuvo mediante GPTQ (el repositorio asociado es `XylolabsInc/tensix-bfp-gptq`), cuantizando MLP a `bfloat4_b` y atencion a `bfloat8_b`, mientras que BFP8 mantiene ambos bloques en `bfloat8_b` y deja el resto de pesos en `bf16`.

La fidelidad frente a la referencia BF16 se documenta como divergencia KL media sobre 8.184 posiciones de WikiText-2 (test) y Wikipedia en coreano: 0,00154 para BFP8 y 0,02813 para BFP4. En ejecucion greedy sobre 32 tokens, la paridad es de 32/32 tokens para BFP8 y 31+1/32 para BFP4, con valores de coincidencia de 0,999991-0,999993.

## Capacidades

- Generacion de texto autoregresiva sobre decodificacion trazada (`--kernels`) en hasta 4 chips con paralelismo de tensor (TP2/TP4).
- Procesamiento multimodal `image-text-to-text` (texto e imagen), heredado del modelo base.
- Cuantizacion de doble nivel seleccionable: BFP8 para maxima fidelidad y BFP4 para menor huella (27,5 GB frente a 37,9 GB).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Desempaquetado de tiles a BF16 para inspeccion o reutilizacion del checkpoint.
- Paridad numerica verificada frente a BF16 en el camino de texto.
- Soporte multilingue: no disponible de forma explicita; la evaluacion incluye ingles y coreano.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia sobre NPUs Tenstorrent sin depender de CUDA: es el uso principal declarado; el modelo se ejecuta con `tensix-runner` en Wormhole y Blackhole.
- Reduccion de huella de memoria en nodos de baja VRAM equivalente: el variante BFP4 ocupa 27,537 GB empaquetada y cabe en 1-2 chips, lo que permite servir un modelo de 31B en un TT-QuietBox 2.
- Evaluacion de viabilidad de cuantizacion BFP para produccion: las metricas KL (0,00154 en BFP8 y 0,02813 en BFP4) y la paridad greedy permiten comparar objetivamente el impacto de la cuantizacion antes de adoptarla.
- Benchmarking energético de NPUs: dispone de mediciones de potencia (83,6-278,9 W) y de energia por token (4,585-8,019 J/tok) para evaluar costes de operacion e incluir a Tenstorrent en comparativas de eficiencia.
- Prototipos de agentes con multimodalidad: al ser `image-text-to-text`, se puede usar para tareas de imagen y texto en entornos de investigación sobre hardware Tenstorrent; el camino de texto tiene pruebas de paridad, pero el de imagen no se documenta.
- Investigacion en paralelismo de tensor en NPUs: las configuraciones TP2 y TP4 con escala lineal de throughput (17,27 -> 30,07 -> 40,57 tok/s en `bfp4`) sirven para caracterizar pipelines multi-chip.
- Uso en entornos aislados con requisitos de licencia permisiva: Apache 2.0 permite modificar y redistribuir los pesos cuantizados bajo las mismas condiciones.

## Benchmarks y rendimiento

Rendimiento en Blackhole `p300c` a 180 W TDP, decodificacion trazada con `--kernels` (batch 1, decodificacion simple, `max_seq=4224`, camino de texto):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 696,48 | 17,27 | 16,22 | 18,23 | 83,6 | 4,585 | 32/32 greedy (0,999993) |
| `bfp4-packed/` | 2 (TP2) | 1.321,09 | 30,07 | 28,04 | 31,08 | 157,1 | 5,055 | 31+1/32 greedy (0,999991) |
| `bfp8-packed/` | 2 (TP2) | 679,21 | 22,39 | 21,36 | 23,27 | 152,6 | 6,559 | 32/32 greedy (0,999992) |
| `bfp4-packed/` | 4 (TP4) | 1.444,11 | 40,57 | 38,88 | 44,55 | 277,1 | 6,221 | 31+1/32 greedy (0,999991) |
| `bfp8-packed/` | 4 (TP4) | 741,92 | 30,13 | 28,30 | 34,78 | 278,9 | 8,019 | 31+1/32 greedy (0,999992) |

Calidad de cuantizacion (KL medio frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 27,537 | 0,02813 |
| Xylolabs BFP8 `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 37,941 | 0,00154 |

No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix de las familias Wormhole y Blackhole; no se documenta ejecucion en GPU NVIDIA o AMD.
- Configuraciones validadas: Blackhole `p300c` en 1, 2 y 4 chips (TP1/TP2/TP4). Para un solo chip la model card indica usar `bfp4-packed`.
- Huella de pesos empaquetados: 27,537 GB (BFP4) y 37,941 GB (BFP8); el repo completo ocupa 58,7 GB.
- Potencia medida: 83,6 W (1 chip, BFP4), 157,1 W (TP2, BFP4), 277,1 W (TP4, BFP4), 152,6 W (TP2, BFP8) y 278,9 W (TP4, BFP8), todos a 180 W TDP por chip.
- Throughput de decodificacion (batch 1): 17,27 tok/s (1 chip, BFP4), 30,07 tok/s (TP2, BFP4), 40,57 tok/s (TP4, BFP4) en d0; 16,22-38,88 tok/s con cache llenandose hasta 4096 tokens.
- Prefill: 696,48 tok/s (1 chip), 1.321,09 tok/s (TP2) y 1.444,11 tok/s (TP4) en `pp512` con BFP4.
- Eficiencia: 4,585 J/tok en un chip frente a 6,221 J/tok en cuatro; el escalado de energia por token empeora con mas chips.
- Despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`) y guia del Model Zoo de Xylolabs; soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Nota: la medicion de rendimiento corresponde solo al camino de texto; no se publican cifras para el camino de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B Tenstorrent Tensix (BFP4) | 31B | no disponible | Wormhole/Blackhole (1-4 chips) | Apache 2.0 | 27,537 GB empaquetados; KL 0,02813; 17,27-40,57 tok/s en decodificacion batch 1 |
| Xylolabs gemma-4-31B Tenstorrent Tensix (BFP8) | 31B | no disponible | Wormhole/Blackhole (2-4 chips) | Apache 2.0 | 37,941 GB empaquetados; KL 0,00154; mayor fidelidad, menor throughput |
| `google/gemma-4-31B` (original BF16) | 31B | no disponible | GPU/NPU no especificados | no disponible en esta informacion | Referencia de comparacion para las metricas KL y la paridad greedy |
| Otros modelos de 30-35B cuantizados para GPU | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

No se dispone de alternativas documentadas en la informacion proporcionada con prestaciones comparables en NPU Tensix.

## Limitaciones y advertencias

- El modelo no incluye plantilla de chat ("pretrained model without a chat template"): es necesario aplicar el formato del modelo base o construir uno propio.
- Cambio de semantica en la ejecucion: las mediciones se hicieron sobre decodificacion trazada con `--kernels`, por lo que el rendimiento en modo eager no esta documentado.
- La paridad greedy de BFP4 es 31+1/32 sobre 32 tokens, no 32/32; hay diff de un token en la evaluacion.
- La graduacion de la cuantizacion es agresiva: BFP4 reduce el tamano un ~27% frente a BFP8 pero multiplica por ~18 la KL (0,02813 frente a 0,00154).
- El contenido de la KM es limitado: solo 8.184 posiciones de ingles y coreano, sin evaluacion de sesgo, alucinacion ni tareas agente.
- No hay datos publicados de capacidades de vision, tool calling, agentes o razonamiento multi-paso en el checkpoint cuantizado.
- El camino de imagen no tiene cifras de rendimiento ni de paridad; solo el camino de texto esta medido.
- Dependencia de software: los pesos son especificos de tensix-runner/tt-metal/ttnn y no son portables directamente a otros runtimes sin desempaquetado a BF16.
- No hay afiliacion con Tenstorrent Inc. (declaracion de marcas del autor); un feedback negativo de la comunidad sobre soporte de largo plazo de las herramientas es una advertencia practica razonable dado que el repo tiene 25 descargas y 0 likes.
- La licencia Apache 2.0 se aplica a los cambios en este repo, pero las condiciones del modelo base `google/gemma-4-31B` no se detallan aqui: conviene verificar el terminos de uso de Gemma antes de uso comercial.
- El nombre del modelo indica 31B pero no se documenta la arquitectura exacta ni el contexto maximo real; no se debe asumir un valor sin comprobarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion (BFP GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del repo: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia del repo: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix/blob/main/LICENSE
- Nota de cambios: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix/blob/main/NOTICE
