# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix es una version cuantizada del modelo base Qwen/Qwen2.5-14B, publicada por Xylolabs y empaquetada especificamente para los NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: se trata de los pesos del transformer denso de 14.000 millones de parametros de Qwen2.5 adaptados al formato de tiles Tensix con precisiones de bloque (block floating point), en dos variantes: BFP4 y BFP8.

El objetivo es permitir la ejecucion de un LLM de 14B en aceleradores Tensix con memoria limitada y bajo consumo, mediante pesos empaquetados que reducen el tamano del repositorio de 27,8 GB a 13,76 GB (BFP4) o 17,16 GB (BFP8). La model card reporta metricas de throughput y consumo en una Blackhole p300c, con una calidad medida como divergencia KL frente a BF16.

Es relevante para desarrolladores que trabajan con hardware de Tenstorrent y quieren desplegar modelos de Qwen2.5 en NPU sin pasar por GPUs convencionales, usando el stack tt-metal/ttnn y las herramientas tensix-runner y tensix-bfp-gptq. El modelo es de tipo pretrained base (text completion), no instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-14B), pesos empaquetados en tiles Tensix |
| Parametros totales | 14B (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` (dos carpetas: `bfp4-packed` y `bfp8-packed`) |
| Idiomas soportados | Ingles (`en` segun la model card); el modelo base Qwen2.5 es multilingue, pero la ficha declara solo `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del transformer denso de Qwen2.5-14B, sin modificaciones estructurales. Lo especifico de esta publicacion es el formato de pesos: cada tensor se empaqueta en tiles Tensix con precision de bloque. En la variante BFP4, las capas MLP gate/up usan `bfloat4_b`, mientras que la atencion y el MLP down usan `bfloat8_b`, y el resto se mantiene en `bf16`. En la variante BFP8, atencion y MLP usan `bfloat8_b` y el resto `bf16`.

No se proporcionan datos sobre el entrenamiento original de Qwen2.5-14B (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. La cuantizacion se realiza mediante el pipeline tensix-bfp-gptq de Xylolabs, y la model card reporta la divergencia KL frente a BF16 calculada sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,08835 para BFP4 y 0,00178 para BFP8. La correspondencia con transformers en decodificacion greedy-32 es de 32/32 con PCC por capa >= 0,999977.

## Capacidades

- Generacion de texto y completado de texto (modelo pretrained base, no instruct).
- Razonamiento, codigo y matematicas heredados del modelo base Qwen2.5-14B, aunque la model card no detalla capacidades especificas de esta version cuantizada.
- No se declara soporte de tool calling ni function calling en la informacion disponible.
- No se declara soporte de agentes ni multi-step reasoning en la informacion disponible.
- Capacidades multilingues: la ficha declara solo ingles; el modelo base Qwen2.5 soporta multiples idiomas, pero no se confirma en esta version.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante tt-metal, ttnn y tt-forge.
- Desempaquetado a BF16 mediante tensix-bfp-gptq para inspeccion o conversion.

## Casos de uso

- Inferencia en NPU Tenstorrent: despliegue de un LLM de 14B en Wormhole o Blackhole usando tensix-runner, aprovechando el empaquetado en tiles y las precisiones BFP4/BFP8 para reducir huella de memoria.
- Servidores de bajo consumo: la model card reporta 75,4 W y 2,669 J/token en Blackhole p300c con BFP4, lo que lo hace adecuado para entornos con restricciones energeticas.
- Completado de texto en aplicaciones de generacion: al ser un modelo base, encaja en tareas de autocompletado, generacion de parrafos y pipelines de texto donde no se requiere formato instruct.
- Evaluacion de cuantizacion en hardware Tensix: sirve como referencia para medir el impacto de BFP4 frente a BFP8 en calidad (KL 0,08835 frente a 0,00178) y en rendimiento.
- Prototipado de pipelines tt-forge/ttnn: util para desarrolladores que integran modelos Qwen2.5 en el stack de Tenstorrent y necesitan pesos ya empaquetados.
- Investigacion sobre block floating point: el repositorio permite comparar precisiones de bloque en un modelo de 14B con metricas reproducibles de KL y throughput.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificacion trazada simple (MTP desactivado), p300c con limite de placa de 180 W:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) | KL a BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.151,12 | 27,59 | 26,11 | 28,23 | 75,4 | 2,669 | 0,08835 |
| `bfp8-packed/` | 1 | 2.144,01 | 24,17 | 22,57 | 24,22 | 70,5 | 2,913 | 0,00178 |

La KL se calcula sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. La coincidencia greedy-32 con transformers es 32/32 y el PCC por capa es >= 0,999977. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), no GPU convencional.
- Tamano empaquetado: 13,764 GB para `bfp4-packed/` y 17,161 GB para `bfp8-packed/`; el repositorio completo ocupa 27,8 GB.
- VRAM equivalente: no aplica; la memoria requerida es la del NPU Tensix y depende del dispositivo (Wormhole o Blackhole).
- GPU recomendadas: no aplica; el modelo esta empaquetado para Tensix. Para ejecutar el modelo base en GPU habria que usar Qwen/Qwen2.5-14B original.
- Consumer GPU: no aplica en este formato; el modelo base de 14B en BF16 requiere aproximadamente 28 GB, por lo que no cabe en GPUs consumer de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; descarga con `hf download`; desempaquetado a BF16 con tensix-bfp-gptq.
- Latencia y throughput: segun la tabla de benchmarks en Blackhole p300c (prefill pp512 de 2.151,12 tok/s y decode tg128 de 27,59 tok/s en BFP4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Calidad reportada | Licencia |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Tenstorrent-Tensix (BFP4) | 14B | No disponible | Tiles Tensix BFP4, 13,764 GB | KL 0,08835 a BF16 | Apache 2.0 |
| Xylolabs Qwen2.5-14B-Tenstorrent-Tensix (BFP8) | 14B | No disponible | Tiles Tensix BFP8, 17,161 GB | KL 0,00178 a BF16 | Apache 2.0 |
| Qwen/Qwen2.5-14B (base) | 14B | No disponible en esta ficha | safetensors BF16 | Referencia BF16 | Apache 2.0 |

No se dispone de datos de otros modelos cuantizados para Tensix en la informacion proporcionada, por lo que no se incluyen comparativas adicionales.

## Limitaciones y advertencias

- Modelo pretrained base: no esta ajustado para instrucciones ni para chat; su uso directo en dialogos requiere prompts de completado o un ajuste posterior.
- La ficha declara solo ingles; el comportamiento multilingue del modelo base no esta verificado en esta version cuantizada.
- La cuantizacion BFP4 introduce una divergencia KL de 0,08835 frente a BF16, mayor que la de BFP8 (0,00178); para tareas sensibles a precision conviene usar BFP8.
- Dependencia estricta del hardware Tensix y del stack tt-metal/ttnn; no es portable a GPU sin desempaquetar a BF16.
- El modelo esta empaquetado para Tensix y las metricas de rendimiento corresponden a una configuracion concreta (Blackhole p300c, batch 1, MTP desactivado); otros entornos pueden variar.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; las modificaciones se documentan en `NOTICE`.
- No se han publicado datos de sesgos ni de riesgo de alucinacion especificos de esta version cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio): https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
