# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix es un paquete de pesos cuantizados de `mistralai/Mistral-7B-Instruct-v0.3` publicado por Xylolabs, preparado especificamente para ejecutarse en aceleradores NPU de Tenstorrent (Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn`. No es un modelo nuevo: hereda la arquitectura transformer densa de 7.000 millones de parametros de Mistral 7B Instruct v0.3 y su ventana de contexto, pero redistribuye los pesos en formatos de bloque en coma flotante (BFP4 y BFP8) optimizados para las unidades Tensix.

La relevancia de este repositorio es de despliegue, no de investigacion: permite ejecutar un modelo de 7B sobre hardware no-GPU con requisitos de memoria muy reducidos (4,466 GB en BFP4 y 7,956 GB en BFP8, frente a los ~14-15 GB en BF16). Incluye datos de rendimiento medidos en Blackhole p300c y una perdida KL frente al modelo base para cuantificar la degradacion.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y mantiene la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Mistral 7B Instruct v0.3) |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); resto de capas en `bf16` |
| Idiomas soportados | no disponible en la ficha del repo; los benchmarks KL cubren ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`), despaquetables a BF16 |
| Tamano del repo | 11,9 GB totales (BFP4: 4,466 GB; BFP8: 7,956 GB) |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (NPU Tensix) |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral 7B Instruct v0.3, un transformer decoder-only denso con atencion por ventanas deslizantes y atencion completa alternadas, entrenado originalmente por Mistral AI con datos de instruccion y ajuste conversacional. Xylolabs no ha reentrenado el modelo: aplica una cuantizacion de tipo GPTQ en formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) sobre las capas de atencion y MLP, dejando el resto de tensores en `bf16`. El formato BFP agrupa valores en bloques con un exponente compartido, lo que encaja con la aritmetica matricial de las unidades Tensix.

La calidad de la cuantizacion se documenta con la perdida KL respecto al modelo en BF16, medida sobre 16.288 posiciones en texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat: 0,03221 para BFP4 y 0,00070 para BFP8. El repositorio incluye un `BENCHMARKS.md` con detalles adicionales y comparaciones, y las modificaciones respecto al modelo base se registran en `NOTICE`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que corresponden al modelo base y no se detallan aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat de Mistral Instruct v0.3.
- Razonamiento, codigo y matematicas inherentes al modelo base de 7B (capacidades no revalidas en la informacion del repo).
- Ejecucion en NPU Tenstorrent mediante `tensix-runner`, con decodificacion trazada (traced decode) y sin MTP.
- Soporte de paralelismo de tensor (TP2 y TP4) en Blackhole para escalar throughput entre 1, 2 y 4 chips.
- Despaquetado a BF16 mediante `tensix-bfp-gptq` para inspeccion o reutilizacion fuera del NPU.
- Tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base, no documentado en este repo).
- Multilingue: no disponible; los unicos idiomas mencionados son ingles y coreano en la evaluacion KL.

## Casos de uso

- Inferencia de bajo consumo en NPU Tenstorrent: el paquete BFP4 de 4,466 GB permite servir Mistral 7B en una Blackhole p300c con 82 W de consumo y 0,995 J/token en configuracion de 1 chip, util para entornos con presupuesto energetico estricto.
- Despliegue en servidores con Wormhole o Blackhole sin GPU: `tensix-runner` ejecuta el modelo directamente sobre `tt-metal`/`ttnn`, evitando la dependencia de CUDA y de GPUs de datacenter.
- Escalado horizontal con TP2/TP4: en Blackhole de 2 chips se alcanzan 125,54 tok/s en generacion (tg128) frente a 72,07 tok/s en 1 chip, adecuado para aumentar throughput en inferencia por lotes.
- Prototipado de cuantizacion BFP: el repo permite comparar BFP4 (KL 0,03221) y BFP8 (KL 0,00070) sobre el mismo modelo y hardware, util para investigar el compromiso entre memoria y fidelidad.
- Evaluacion de hardware Tenstorrent: los datos de pp512, tg128, d4096 y J/token sirven como referencia reproducible para comparar configuraciones de chips y kernels.
- Investigacion de despliegue de LLM en aceleradores especializados: el flujo de descarga con `hf download`, ejecucion con `tensix-runner` y despaquetado a BF16 documenta un pipeline completo de puesta en marcha.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP):

| Folder | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.276,13 | 72,07 | 69,33 | 82,47 | 82,0 | 0,995 |
| `bfp4-packed/` | 2 | 5.706,69 | 125,54 | 108,36 | 133,62 | 149,3 | 1,118 |
| `bfp4-packed/` | 4 | 8.029,99 | 124,11 | 119,51 | 126,84 | 208,0 | 1,640 |
| `bfp8-packed/` | 1 | 2.160,43 | 43,47 | 38,73 | 53,81 | 86,3 | 1,605 |
| `bfp8-packed/` | 2 | 5.006,02 | 90,87 | 81,31 | 94,42 | 149,6 | 1,584 |
| `bfp8-packed/` | 4 | 7.260,29 | 107,32 | 96,91 | 113,42 | 245,5 | 2,165 |

Fidelidad de cuantizacion (KL medio sobre 16.288 posiciones, ingles y coreano):

| Folder | Formato | Tamano empaquetado (GB) | Mean KL |
|---|---|---:|---:|
| `bfp4-packed/` | Attn y MLP `bfloat4_b`; resto `bf16` | 4,466 | 0,03221 |
| `bfp8-packed/` | Attn y MLP `bfloat8_b`; resto `bf16` | 7,956 | 0,00070 |

La coincidencia con `transformers` en decodificacion greedy de 32 tokens es de 31+1/32 en 1 chip BFP4 y de 32/32 en 2 chips BFP4 y en todas las configuraciones BFP8. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (no GPU NVIDIA/AMD).
- Memoria de pesos: 4,466 GB en BFP4 y 7,956 GB en BFP8 (empaquetados), frente a ~14-15 GB en BF16.
- Configuraciones medidas: Blackhole p300c de 1, 2 y 4 chips (TT-QuietBox 2), con TP2 y TP4.
- Consumo: 82,0 W (BFP4, 1 chip) hasta 245,5 W (BFP8, 4 chips) segun la tabla.
- Eficiencia energetica: 0,995 J/token en BFP4 a 1 chip; 2,165 J/token en BFP8 a 4 chips.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga via `hf download`; despaquetado a BF16 con `tensix-bfp-gptq`.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para estos pesos empaquetados; requieren despaquetado previo a BF16 y no estan documentados en la informacion proporcionada.
- Latencia y throughput: ver tabla de benchmarks; el mejor throughput de generacion medido es 125,54 tok/s con 2 chips en BFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix (BFP4) | 7B | no disponible | BFP4 empaquetado, NPU Tenstorrent | Apache 2.0 | Hugging Face (49 descargas) |
| Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix (BFP8) | 7B | no disponible | BFP8 empaquetado, NPU Tenstorrent | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7B | no disponible en esta ficha | BF16 safetensors, GPU/CPU | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF/AWQ/GPTQ de Mistral 7B v0.3 | 7B | no disponible en esta ficha | GGUF, AWQ, GPTQ, GPU/CPU | Apache 2.0 | Hugging Face, Ollama, llama.cpp |

La diferencia clave frente a las alternativas es el hardware: este paquete solo es directamente ejecutable en NPU Tenstorrent, mientras que el modelo base y sus cuantizaciones GGUF/AWQ/GPTQ estan orientados a GPU y CPU. La fidelidad BFP8 (KL 0,00070) es muy cercana al modelo en BF16, y BFP4 reduce el tamano a 4,466 GB con una degradacion medible (KL 0,03221). No se dispone de datos comparativos de rendimiento frente a GPU en la informacion proporcionada.

## Limitaciones y advertencias

- Especifico de hardware: los pesos empaquetados solo se ejecutan en NPU Tenstorrent con `tensix-runner` y `tensix-kernels`; no son directamente utilizables en GPU, CPU ni en frameworks estandar como vLLM o llama.cpp sin despaquetar a BF16.
- Perdida de calidad en BFP4: la KL de 0,03221 frente a 0,00070 en BFP8 implica una degradacion apreciable; para tareas sensibles a la fidelidad conviene BFP8.
- Contexto e idiomas no documentados en el repo: la longitud de contexto y la lista de idiomas soportados no aparecen en la informacion proporcionada y deben consultarse en la ficha del modelo base.
- Riesgo de alucinacion y sesgos: inherentes al modelo base Mistral 7B Instruct v0.3; no se documentan evaluaciones de sesgo ni de seguridad en este repositorio.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Adopcion muy baja: 49 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento comunitario amplio.
- Licencia Apache 2.0: permite uso comercial, pero las modificaciones deben reflejarse en `NOTICE` y conservar el aviso de licencia.
- Dependencia de versiones concretas: los benchmarks se midieron con commits especificos de `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0; otras versiones pueden cambiar el rendimiento y la coincidencia con `transformers`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion y despaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
