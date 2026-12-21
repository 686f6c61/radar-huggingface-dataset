# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4` es una exportación cuantizada del modelo base `google/gemma-4-E2B` preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole) mediante el runtime `tensix-runner`. No es un modelo entrenado desde cero, sino una conversión del checkpoint original de Google a formatos de bloque flotante propietarios del stack de Tenstorrent (`bfloat4_b` y `bfloat8_b`), empaquetados en tiles para que las operaciones matriciales encajen directamente en el formato nativo del NPU.

El repositorio ofrece dos variantes: `bfp4-packed/`, que cuantiza las capas MLP a `bfloat4_b` y mantiene la atención en `bfloat8_b`, y `bfp8-packed/`, que cuantiza atención y MLP a `bfloat8_b`. La primera reduce el tamaño a 8,585 GB con una divergencia media de KL de 0,03708 frente al BF16 de referencia; la segunda ocupa 9,364 GB con una KL de 0,00151, mucho más fiel al original. El pipeline declarado es `any-to-any` y la licencia del artefacto es Apache 2.0.

Su relevancia es acotada pero concreta: permite ejecutar un modelo Gemma 4 de la familia E2B sobre hardware Tenstorrent con decodificación trazada, alcanzando entre 85 y 102 tokens/s en generación en chips Blackhole p300c, con consumos de 48 a 186 W según el número de chips. Es un artefacto de nicho para quien ya tiene hardware Tensix y quiere inferencia local de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E2B` (no se detalla en la informacion disponible) |
| Parametros totales | No disponible (el recuento del repo no esta verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los benchmarks cubren hasta 4.096 tokens de prompt) |
| Tipos de cuantizacion | `bfloat4_b` (MLP en `bfp4-packed`), `bfloat8_b` (atencion en ambas variantes, MLP en `bfp8-packed`), `bf16` para el resto; formato block floating point empaquetado en tiles Tensix |
| Idiomas soportados | No disponible (la evaluacion de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una cuantizacion post-entrenamiento del checkpoint `google/gemma-4-E2B`. La transformacion convierte los pesos a formatos de bloque flotante (`bfloat4_b`, `bfloat8_b`) y los reempaqueta en tiles compatibles con el formato nativo de Tensix, de modo que el NPU pueda consumirlos sin reordenaciones en tiempo de ejecucion. El proceso se implementa en el repositorio `tensix-bfp-gptq`, que tambien permite desempaquetar de vuelta a `bf16` con `python -m tensix_bfp.packed unpack`.

La cuantizacion se valida midiendo la divergencia KL frente al modelo en BF16 sobre 8.176 posiciones de texto plano en ingles (WikiText-2 test) y coreano (Wikipedia en coreano). La variante `bfp8-packed` obtiene una KL de 0,00151, practicamente indistinguible del original; `bfp4-packed` sube a 0,03708, un degradado perceptible pero contenido. Ademas, todas las filas de benchmark coinciden con `transformers` en 32 de 32 tokens greedy, con un PCC minimo por capa de 0,999972, lo que indica que la conversion preserva la numerica del modelo base de forma muy estricta.

## Capacidades

- Generacion de texto autoregresiva, con decodificacion trazada (`traced`) sobre el runtime `tensix-runner` (version `e4361257` o superior).
- Capacidades derivadas del modelo base `google/gemma-4-E2B`, cuyo pipeline declarado es `any-to-any`; el detalle concreto de modalidades no esta documentado en la informacion disponible.
- Ejecucion en configuraciones de 1, 2 y 4 chips con paralelismo tensorial (`TP2`, `TP4`) sobre topologia `FABRIC_1D_RING`.
- Soporte de kernels optimizados (`--kernels`) que mejoran el throughput de generacion frente al runtime stock.
- Procesamiento de prompts largos: los benchmarks reportan `pp512` y generacion con contexto de 4.096 tokens (`tg128 d4096`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking, vision ni audio especificas de este artefacto.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent: el caso principal. Un equipo con un Blackhole p300c o un TT-QuietBox 2 puede servir el modelo con `tensix-runner run gemma-4-E2B-Tenstorrent-Tensix/bfp4-packed "<prompt>"` sin depender de GPU NVIDIA ni de servicios en la nube.
- Despliegue de bajo consumo energetico: la variante `bfp4-packed` en 1 chip consume 48,6 a 60,8 W y 0,566 a 1,08 J/token, lo que la hace adecuada para entornos con restricciones termicas o de presupuesto electrico.
- Evaluacion de cuantizacion en produccion: investigadores que comparan el impacto de `bfloat4_b` frente a `bfloat8_b` pueden usar las dos carpetas del repo con la misma carga y medir KL y perplejidad sin reentrenar nada.
- Servicio de generacion con contexto medio (hasta 4.096 tokens): el rendimiento en `tg128 d4096` (88,40 tok/s en `bfp4-packed` con 1 chip) es practicamente identico al de contexto corto (`tg128 d0`, 86,74 tok/s), por lo que es viable para tareas de resumen o extraccion sobre documentos de varias paginas.
- Escalado horizontal con TP2: en 2 chips la variante `bfp4-packed` sube a 98,48 tok/s en `tg128 d0` con 99,6 W, un punto intermedio razonable entre latencia y consumo para servir varias peticiones concurrentes.
- Integracion en pipelines de evaluacion de modelos: al coincidir 32/32 tokens greedy con `transformers`, el artefacto sirve como referencia de ejecucion en hardware Tensix para validar kernels o cambios de runtime (`ttnn 0.83.0`).
- Prototipado de aplicaciones any-to-any: al declararse el pipeline como `any-to-any`, el modelo base puede emplearse en tareas multimodales, aunque las capacidades concretas de este export no estan documentadas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificacion simple, trazada, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`, `fc5416c`) | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed/` | 2c TP2 traced (`--kernels`, `61c7a31`) | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed/` | 4c TP4 traced (`--kernels`, `61c7a31`) | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed/` | 1c traced (`--kernels`, `fc5416c`) | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed/` | 2c TP2 traced (`--kernels`, `61c7a31`) | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed/` | 4c TP4 traced (`--kernels`, `61c7a31`) | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |
| `bfp4-packed/` | 1c traced (stock, `5fd3503`) | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 |
| `bfp8-packed/` | 1c traced (stock, `5fd3503`) | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 |

Fidelidad frente a BF16:

| Carpeta | Formato | Tamano (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 8,585 | 0,03708 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 9,364 | 0,00151 |

La KL se calcula sobre 8.176 posiciones de texto plano en ingles (WikiText-2 test) y coreano (Wikipedia en coreano). No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, en concreto chips Blackhole p300c (los benchmarks se midieron en un TT-QuietBox 2). No esta documentado el soporte en Wormhole en la informacion disponible.
- VRAM: no aplica; el modelo se ejecuta en la memoria del NPU Tensix, no en GPU. El tamano de los pesos empaquetados es de 8,585 GB (`bfp4-packed`) y 9,364 GB (`bfp8-packed`).
- Configuraciones validadas: 1 chip, 2 chips con TP2 y 4 chips con TP4 sobre `FABRIC_1D_RING`.
- Consumo: 48,6 a 60,8 W en 1 chip; 99,6 a 105,1 W en 2 chips; 174,1 a 186,0 W en 4 chips.
- Eficiencia energetica: 0,556 a 1,573 J/token segun variante y numero de chips.
- Software: `tensix-runner` en commit `e4361257` o superior, `ttnn 0.83.0`, y el paquete `tensix-bfp-gptq` para desempaquetar a `bf16`.
- No cabe en GPU de consumo: el formato de pesos son tiles Tensix, no tensores estandar; para GPU habria que usar el checkpoint original `google/gemma-4-E2B` en otro formato.
- Opciones de despliegue: `tensix-runner` (unica via documentada). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks. Destaca que la generacion con kernels optimizados casi duplica el throughput de generacion respecto al runtime stock (86,74 frente a 45,1 tok/s en `bfp4-packed` con 1 chip), a costa de reducir `pp512` de 8.024 a 3.572 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4` (`bfp4-packed`) | No disponible (base E2B) | No disponible | 86,74 tok/s tg128 en 1 Blackhole p300c; KL 0,03708 vs BF16 | Apache 2.0 | Hugging Face, 58 descargas |
| `Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4` (`bfp8-packed`) | No disponible (base E2B) | No disponible | 85,16 tok/s tg128 en 1 Blackhole p300c; KL 0,00151 vs BF16 | Apache 2.0 | Hugging Face |
| `google/gemma-4-E2B` (original) | No disponible | No disponible | No disponible en esta informacion | No disponible en esta informacion | Hugging Face |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria ejecutados sobre Tensix, ni de resultados de benchmarks estandar del modelo base.

## Limitaciones y advertencias

- El artefacto solo funciona sobre hardware Tenstorrent Tensix con `tensix-runner` `e4361257` o superior; no es portable a GPU, CPU ni a otros runtimes sin reconvertir los pesos.
- El formato de pesos son tiles Tensix empaquetados, no tensores estandar; para usarlo con `transformers` hay que desempaquetar a `bf16` con `tensix-bfp-gptq`.
- La variante `bfp4-packed` introduce una divergencia KL de 0,03708 frente a BF16, unas 24 veces mayor que `bfp8-packed` (0,00151); para tareas sensibles a la precision conviene usar la variante `bfp8`.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La evaluacion de fidelidad cubre solo ingles y coreano; el comportamiento en castellano u otros idiomas no esta documentado.
- No se documentan capacidades de tool calling, agentes, modo thinking, vision ni audio especificas de este export, pese a que el pipeline declarado sea `any-to-any`.
- El proyecto es una iniciativa comunitaria independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El modelo base es `google/gemma-4-E2B`; las condiciones de uso del modelo original deben verificarse por separado, ya que la licencia Apache 2.0 del repositorio aplica al artefacto de cuantizacion.
- Con 58 descargas y 0 likes en el momento de la consulta, el artefacto tiene muy poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` dentro del repositorio del modelo
- Licencia: `LICENSE` dentro del repositorio del modelo
- Cambios respecto al modelo base: `NOTICE` dentro del repositorio del modelo
