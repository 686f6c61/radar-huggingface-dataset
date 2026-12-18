# Xylolabs/gemma-4-26B-A4B-Tensix-BFP8

## Resumen

Xylolabs/gemma-4-26B-A4B-Tensix-BFP8 es un paquete de pesos cuantizados en formato block floating point (BFP8 y BFP4) de google/gemma-4-26B-A4B, preparado especificamente para aceleradores Tenstorrent (Wormhole y Blackhole, arquitectura Tensix). Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc. El objetivo es ejecutar un modelo multimodal de tipo image-text-to-text sobre NPUs Tensix usando el stack tt-metal / TT-NN y el runner tensix-runner, en lugar de GPUs convencionales.

El modelo base es un Gemma 4 con 26.000 millones de parametros totales y 4.000 millones activos (la nomenclatura A4B indica arquitectura Mixture-of-Experts con 4B activos). La cuantizacion de Xylolabs aplica `bfloat8_b` (o `bfloat4_b` en la variante BFP4) a las matrices de atencion, MLP y expertos enrutados, dejando el resto en `bf16`. El paquete BFP8 ocupa 30,168 GB empaquetado, con una divergencia media de KL de 0,00268 frente al modelo original, medida sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano.

Su relevancia es practica: permite desplegar un MoE multimodal de 26B en hardware Tenstorrent con un consumo medido de 62,4 W por chip en Blackhole p300c y 89,28 tokens/s de generacion en un solo chip, algo relevante para entornos de inferencia con restricciones energeticas o para quienes trabajan con el ecosistema tt-metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base google/gemma-4-26B-A4B); pesos empaquetados para Tenstorrent Tensix |
| Parametros totales | 26B (segun nombre del modelo base; no verificado) |
| Parametros activos | 4B (segun nomenclatura A4B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en atencion, MLP y expertos enrutados; resto en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (coincide con el modelo base; modificaciones en NOTICE) |
| Formato de pesos | Empaquetado propietario para Tensix (`bfp8-packed/`, `bfp4-packed/`), desempaquetable a safetensors BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B es un transformer Mixture-of-Experts con 26B de parametros totales y 4B activos por token, y soporte multimodal image-text-to-text. Xylolabs no entrena el modelo: realiza una cuantizacion post-entrenamiento (GPTQ con block floating point, segun el repositorio tensix-bfp-gptq) sobre las matrices de atencion, MLP y expertos enrutados, manteniendo el resto en `bf16`. El formato `bfloat8_b` / `bfloat4_b` es el formato de bloque nativo de los aceleradores Tensix, lo que permite ejecutar las operaciones directamente en el hardware sin conversion a punto flotante estandar.

La cuantizacion se evalua con divergencia KL sobre 8.184 posiciones de texto plano (WikiText-2 test y Wikipedia en coreano). El paquete BFP8 obtiene una KL media de 0,00268, mientras que BFP4 sube a 0,04541, lo que cuantifica el coste de precision de cada variante. No hay informacion disponible sobre los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones del entrenamiento original.

## Capacidades

- Generacion de texto y razonamiento con el modelo base Gemma 4 26B-A4B.
- Capacidad multimodal image-text-to-text (pipeline `image-text-to-text`); el runner tensix-runner soporta entrada de imagen y texto con `--image` en Blackhole a partir del commit `75a66da`.
- Ejecucion en aceleradores Tenstorrent Wormhole y Blackhole mediante tt-metal / TT-NN 0.83.0.
- Desempaquetado a BF16 para uso con transformers u otros runtimes.
- Soporte de tensor parallelism (TP2 y TP4) en Blackhole para repartir el modelo entre varios chips.
- No se documentan capacidades de tool calling, agentes, thinking mode ni audio en la informacion disponible.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: el modelo acepta imagen y texto y se ejecuta con tensix-runner sobre Blackhole p300c, util para prototipos de vision-lenguaje en entornos sin GPU NVIDIA.
- Despliegue con restricciones energeticas: con 62,4 W y 0,612 J/token en un solo chip Blackhole (BFP4), es adecuado para edge o centros de datos con presupuesto termico ajustado.
- Escalado multi-chip con tensor parallelism: TP2 y TP4 permiten servir el modelo repartido entre 2 o 4 chips, con throughput de generacion de 103,71 y 105,24 tokens/s respectivamente (BFP4, tg128).
- Evaluacion de cuantizacion: las dos variantes (BFP8 con KL 0,00268 y BFP4 con KL 0,04541) permiten comparar el compromiso precision/tamano en un MoE multimodal real.
- Investigacion en formatos block floating point: el paquete y las herramientas tensix-bfp-gptq sirven para estudiar la aplicacion de `bfloat8_b`/`bfloat4_b` a atencion, MLP y expertos enrutados.
- Integracion en pipelines de transformers: al poder desempaquetarse a BF16, el modelo puede usarse como referencia para validar la salida del runner Tensix (el autor reporta coincidencia greedy-32 de 32/32 con transformers y PCC por capa >= 0,999977).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada simple sin MTP, tensix-runner `ce67aea`, tensix-kernels `02d7470`, TT-NN 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| `bfp4-packed/` | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| `bfp4-packed/` | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |

Calidad de cuantizacion (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| BFP4 | 17,926 | 0,04541 |
| BFP8 | 30,168 | 0,00268 |

Fidelidad frente a transformers: coincidencia greedy-32 de 32/32 en 1 chip (PCC por capa >= 0,999979), 32/32 en TP2 (commit `fd4b99b`, PCC >= 0,999977) y 32/32 en TP4 (commit `cdf96e7`, PCC >= 0,999979). No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole (arquitectura Tensix). No esta pensado para GPUs NVIDIA/AMD ni para CPU.
- Tamano de pesos empaquetados: 30,168 GB en BFP8 y 17,926 GB en BFP4 (el repo completo ocupa 44,0 GB).
- Configuracion minima: 1 chip Blackhole p300c (limite de placa 180 W) con la variante BFP4.
- Escalado: TP2 y TP4 en Blackhole (TT-QuietBox 2) para mayor throughput; el consumo sube a 112,5 W (TP2) y 199,6 W (TP4).
- Despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; descarga con `hf download`; desempaquetado a BF16 con tensix-bfp-gptq (`python -m tensix_bfp.packed unpack`).
- Latencia y throughput: 89,28 tokens/s de generacion (tg128) en 1 chip con BFP4; 2.519,67 tokens/s de prefill (pp512) en 1 chip.
- No cabe en GPU consumer ni en CPU convencional en el formato empaquetado; solo es ejecutable tras desempaquetar a BF16 y con un runtime estandar, lo que requeriria hardware no documentado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tensix-BFP8 (este) | 26B totales / 4B activos (no verificado) | No disponible | Block floating point empaquetado para Tenstorrent Tensix | Apache 2.0 | Hugging Face, 172 descargas, 1 like |
| google/gemma-4-26B-A4B | 26B totales / 4B activos (no verificado) | No disponible | Pesos originales del modelo base | No disponible en la informacion | Hugging Face (modelo base) |
| Variante BFP4 de este mismo paquete | 26B totales / 4B activos (no verificado) | No disponible | `bfloat4_b`, 17,926 GB, KL 0,04541 | Apache 2.0 | Incluida en el mismo repo |

No se dispone de datos de otros modelos comparables de la misma categoria (MoE multimodal de ~26B) en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la variante BFP4 del propio paquete.

## Limitaciones y advertencias

- El modelo esta empaquetado exclusivamente para hardware Tenstorrent Tensix; no es ejecutable directamente en GPU o CPU sin desempaquetar a BF16 y usar otro runtime.
- La variante BFP4 introduce una divergencia notablemente mayor que BFP8 (KL 0,04541 frente a 0,00268); para tareas sensibles a la precision conviene usar BFP8.
- Los recuentos de parametros (26B totales, 4B activos) provienen de la nomenclatura del modelo base y no estan verificados en la informacion disponible.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base.
- La licencia Apache 2.0 coincide con la del modelo base, pero debe verificarse que el uso comercial cumpla tambien con los terminos de google/gemma-4-26B-A4B.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks de rendimiento corresponden a una configuracion concreta (Blackhole p300c, batch 1, decodificacion trazada simple sin MTP, versiones especificas de tensix-runner y tensix-kernels); los resultados pueden variar con otras versiones o configuraciones.
- La entrada de imagen en Blackhole requiere tensix-runner `75a66da` o superior; versiones anteriores solo soportan texto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (detalles de evaluacion): https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tensix-BFP8/blob/main/BENCHMARKS.md
