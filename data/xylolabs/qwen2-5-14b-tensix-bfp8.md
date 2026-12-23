# Xylolabs/Qwen2.5-14B-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Tensix-BFP8 es una cuantizacion del modelo base Qwen/Qwen2.5-14B empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo conserva la arquitectura transformer densa del Qwen2.5-14B original, pero sus pesos se almacenan como tiles Tensix empaquetados con precisiones de bloque (block floating point, `bfloat8_b` y `bfloat4_b`), lo que permite ejecutar inferencia directamente sobre hardware Tenstorrent mediante el runtime `tt-metal`/`ttnn` y la herramienta `tensix-runner`.

La relevancia de esta ficha radica en que no es un modelo nuevo en capacidades, sino un artefacto de despliegue: ofrece una via para correr un modelo de 14B parametros en aceleradores Tenstorrent con un consumo de 70-225 W segun el numero de chips, con una degradacion medida frente a BF16 de KL media de 0,00178 en la variante BFP8 y 0,08835 en BFP4. La cuantizacion BFP8 empaqueta 17,161 GB y la BFP4 13,764 GB, frente a los 27,8 GB del repositorio completo.

Es un modelo preentrenado base (text completion), no un modelo instruct, y la model card declara unicamente ingles como idioma soportado. Su publico objetivo son desarrolladores que integran inferencia LLM en hardware Tenstorrent, no usuarios que buscan un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-14B), pesos empaquetados como tiles Tensix con block floating point |
| Parametros totales | 14B (heredados de Qwen/Qwen2.5-14B; recuento del repo sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat8_b` y `bfloat4_b` (block floating point), con capas residuales en `bf16`; carpetas `bfp4-packed/` y `bfp8-packed/` |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B, un transformer denso de 14B parametros desarrollado por Alibaba Qwen y publicado bajo licencia Apache 2.0. Xylolabs no reentrena el modelo: toma los pesos del modelo base y los transforma mediante un proceso de cuantizacion GPTQ orientado a block floating point (repositorio `tensix-bfp-gptq`), empaquetandolos en tiles Tensix con una precision por carpeta. En la variante BFP8, las capas de atencion y MLP usan `bfloat8_b` y el resto queda en `bf16`; en la variante BFP4, las proyecciones gate/up del MLP pasan a `bfloat4_b`, la atencion y la proyeccion down del MLP a `bfloat8_b`, y el resto permanece en `bf16`.

La innovacion tecnica principal es el formato de empaquetado y el runtime: los pesos se consumen directamente por las NPU Tensix a traves de `tt-metal`/`ttnn` y `tt-forge`, con un runner propio (`tensix-runner`) que soporta ejecucion en 1, 2 y 4 chips con tensor parallelism (`FABRIC_1D_RING`). La validacion reportada incluye coincidencia greedy-32 de 32/32 con `transformers` en 1, 2 y 4 chips, y un PCC minimo por capa de 0,999977. La fidelidad de la cuantizacion se mide como KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,00178 para BFP8 y 0,08835 para BFP4.

## Capacidades

- Generacion de texto y text completion en modo base (no instruct): el modelo no esta ajustado para seguir instrucciones conversacionales.
- Razonamiento y conocimiento general heredados de Qwen2.5-14B, condicionados por la cuantizacion aplicada.
- Generacion de codigo y matematicas como capacidades del modelo base, sin garantia de rendimiento especifica tras la cuantizacion.
- Soporte multilingue limitado: la model card declara solo ingles, aunque el modelo base Qwen2.5 es multilingue y la evaluacion KL incluye Wikipedia en coreano.
- Ejecucion en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `ttnn`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent en produccion: desplegar un LLM de 14B en Blackhole p300c con 1-4 chips y un presupuesto de 70-225 W, usando `tensix-runner` como runtime y las carpetas `bfp8-packed/` o `bfp4-packed/` segun el compromiso precision/energia.
- Generacion de texto por lotes en entornos con restriccion energetica: la variante BFP8 consume 2,913 J/token en 1 chip y la BFP4 2,669 J/token, lo que la hace adecuada para cargas de completion offline donde el coste por token importa.
- Evaluacion y benchmarking de hardware Tenstorrent: el modelo sirve como carga de referencia reproducible (pp512, tg128, d4096) para medir throughput y latencia de un cluster Blackhole o Wormhole.
- Prototipado de pipelines de text completion: al ser un modelo base, encaja en tareas de continuacion de texto, autocompletado de documentos o generacion de borradores donde no se requiere seguimiento de instrucciones.
- Investigacion sobre cuantizacion block floating point: comparar BFP4 frente a BFP8 en terminos de KL media (0,08835 frente a 0,00178) y de throughput (46,23 frente a 42,92 tok/s en 4 chips) para estudiar el compromiso precision/rendimiento.
- Despliegue en entornos air-gapped o de borde: el empaquetado en tiles Tensix elimina la dependencia de runtimes GPU y permite ejecutar el modelo en un chasis TT-QuietBox 2 sin aceleradores NVIDIA.
- Fine-tuning posterior: desempaquetar a BF16 con `tensix-bfp-gptq` y reentrenar o adaptar el modelo base antes de volver a cuantizar.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 1 | 2.151,12 | 27,59 | 26,11 | 28,23 | 75,4 | 2,669 |
| `bfp4-packed/` | 2 | 824,14 | 36,73 | 33,38 | 37,55 | 122,2 | 3,255 |
| `bfp4-packed/` | 4 | 4.324,86 | 43,27 | 39,12 | 46,23 | 219,1 | 4,739 |
| `bfp8-packed/` | 1 | 2.144,01 | 24,17 | 22,57 | 24,22 | 70,5 | 2,913 |
| `bfp8-packed/` | 2 | 819,49 | 32,93 | 30,16 | 33,65 | 127,3 | 3,783 |
| `bfp8-packed/` | 4 | 3.697,36 | 42,02 | 37,83 | 42,92 | 225,4 | 5,252 |

Fidelidad de la cuantizacion (KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Tamano empaquetado (GB) | KL media vs BF16 |
| --- | ---: | ---: |
| `bfp4-packed/` | 13,764 | 0,08835 |
| `bfp8-packed/` | 17,161 | 0,00178 |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en memoria de las NPU Tensix. El repositorio completo ocupa 27,8 GB; la carpeta `bfp8-packed/` empaquetada 17,161 GB y la `bfp4-packed/` 13,764 GB.
- GPU recomendadas: ninguna; el artefacto esta empaquetado para NPU Tenstorrent Wormhole y Blackhole. No es directamente ejecutable en A100, H100 ni RTX 4090 sin desempaquetar a BF16.
- Cabe en consumer GPU: no en su formato empaquetado. Tras desempaquetar a BF16 (unos 28 GB de pesos) requeriria al menos 24-32 GB de VRAM para inferencia en precision completa, o cuantizacion adicional a formatos GGUF no incluidos en este repositorio.
- Opciones de despliegue: `tensix-runner` sobre `tt-metal`/`ttnn` 0.83.0; soporta 1, 2 y 4 chips con tensor parallelism (`FABRIC_1D_RING`). Desempaquetado a BF16 mediante `tensix-bfp-gptq`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en 1 chip Blackhole, decodificacion de 24,17-27,59 tok/s y prefill de aproximadamente 2.144-2.151 tok/s; en 4 chips, decodificacion de 42,02-43,27 tok/s y prefill de 3.697-4.325 tok/s. El escalado de prefill de 2 a 4 chips es no lineal (cae a 819-824 tok/s con 2 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
| --- | ---: | --- | --- | --- | --- |
| Xylolabs/Qwen2.5-14B-Tensix-BFP8 | 14B | No disponible | Tiles Tensix BFP8/BFP4 | Apache 2.0 | Hugging Face, 44 descargas |
| Qwen/Qwen2.5-14B (base) | 14B | 128K (segun documentacion de Qwen2.5) | safetensors BF16 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-14B-Instruct | 14B | 128K (segun documentacion de Qwen2.5) | safetensors BF16 | Apache 2.0 | Hugging Face, ampliamente usado |

Frente al modelo base, esta version sacrifica precision (KL media de 0,00178 en BFP8) a cambio de un formato ejecutable en NPU Tenstorrent y de un tamano empaquetado menor (17,161 GB frente a 27,8 GB del repo completo). Frente a la variante Instruct, carece de ajuste por instrucciones, por lo que no es intercambiable en casos de uso conversacionales.

## Limitaciones y advertencias

- Es un modelo base (text completion): no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- La model card declara solo ingles como idioma soportado, pese a que el modelo base Qwen2.5 es multilingue; el rendimiento en otros idiomas tras la cuantizacion no esta documentado.
- La cuantizacion BFP4 introduce una degradacion notable (KL media de 0,08835 frente a 0,00178 en BFP8); para tareas sensibles a la fidelidad conviene usar BFP8.
- Riesgo de alucinacion inherente a un modelo de 14B sin ajuste instructivo ni mecanismos de verificacion.
- Restriccion de hardware: los pesos solo son consumibles por NPU Tensix mediante `tensix-runner`; fuera de ese ecosistema hay que desempaquetar a BF16, lo que elimina la ventaja de tamano y requiere hardware con suficiente memoria.
- La longitud de contexto no se especifica en la informacion disponible; no debe asumirse la ventana de 128K del Qwen2.5 original sin verificacion.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Las cifras de rendimiento corresponden a una configuracion concreta (TT-NN 0.83.0, batch 1, decodificacion trazada sin MTP); no son extrapolables a otras versiones de software o cargas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
