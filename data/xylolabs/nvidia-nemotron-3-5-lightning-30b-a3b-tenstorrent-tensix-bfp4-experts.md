# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts

## Resumen

Se trata de una cuantizacion comunitaria de NVIDIA-Nemotron-3.5-Lightning-30B-A3B, un modelo de lenguaje de arquitectura hibrida (attention + Mamba-2) con mezcla de expertos, publicada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal/ttnn. El modelo base es la variante BF16 de NVIDIA; esta publicacion empaqueta los pesos como *tiles* Tensix en formato de punto flotante por bloques (BFP4/BFP8) dentro del directorio `bfp4-packed/`.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion hardware-especifico para NPUs de Tenstorrent, un ecosistema alternativo a GPU que hasta ahora tenia soporte limitado para modelos MoE de gran tamano. El repositorio ocupa 19,6 GB empaquetados y declara una divergencia media (KL) de 0,0325 frente al modelo BF16 original sobre 8.188 posiciones.

La publicacion esta orientada a desarrolladores con acceso a hardware Tenstorrent (por ejemplo, TT-QuietBox 2 con chips Blackhole p300c) y no a inferencia convencional en GPU: los pesos no estan en safetensors estandar listos para `transformers`, sino en el formato empaquetado de Tensix, y requieren las herramientas `tensix-runner` y `tensix-kernels`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y Mamba-2, mezcla de expertos (MoE); pesos cuantizados en formato bloque flotante (BFP) para Tensix |
| Parametros totales | 30B (segun el nombre del modelo; no verificado en la ficha) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, Mamba-2 y experto compartido), `bf16`/`fp32` para el resto |
| Idiomas soportados | Ingles, espanol, frances, aleman, italiano, japones |
| Licencia | OpenMDW-1.1 (pesos); scripts auxiliares bajo Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`); no safetensors estandar de `transformers` |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3.5-Lightning-30B-A3B combina capas de atencion con capas Mamba-2 en una arquitectura hibrida y utiliza mezcla de expertos con aproximadamente 3B de parametros activos sobre 30B totales, segun la nomenclatura. Xylolabs ha realizado una cuantizacion post-entrenamiento especifica para Tensix: los expertos enrutados se almacenan en `bfloat4_b`, mientras que las capas de atencion, Mamba-2 y el experto compartido se mantienen en `bfloat8_b`, y el resto en `bf16`/`fp32`.

No se proporcionan detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO. La cuantizacion se evalua mediante divergencia KL frente al modelo BF16: 0,0325 sobre 8.188 posiciones en la ultima revision (0,0328 en la revision anterior del 30 de diciembre de 2026, que relleno 8.260 columnas de expertos almacenadas a cero). La verificacion de correccion greedy-32 muestra coincidencia con `transformers` en `31+1/32` con 1 chip y `30+2/32` con TP2 y TP4, con un PCC minimo por capa de 0,999979.

## Capacidades

- Generacion de texto en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Nemotron; no se detallan en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los seis idiomas declarados.
- Capacidades especiales (modo razonamiento, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal, ttnn y tt-forge.
- Soporte de tracing y decodificacion con `tensix-runner` (MTP desactivado en las mediciones publicadas).

## Casos de uso

- Inferencia en hardware Tenstorrent: el modelo esta disenado para ejecutarse en chips Wormhole o Blackhole mediante `tensix-runner` y `tensix-kernels`, permitiendo desplegar un MoE de 30B en NPUs alternativas a GPU.
- Servicio multilingue en produccion: los seis idiomas declarados cubren mercados europeos y japones con un unico modelo, reduciendo el numero de despliegues.
- Evaluacion de cuantizacion BFP4 para investigacion: los pesos empaquetados y las metricas de KL publicadas permiten estudiar el impacto de la cuantizacion a 4 bits en expertos de un MoE.
- Benchmarking de hardware: la tabla de rendimiento en Blackhole p300c (pp512, tg128, d4096) sirve para comparar configuraciones de 1, 2 y 4 chips y planificar escalado.
- Prototipado en TT-QuietBox 2: con hasta 144 tok/s en estado estacionario con 4 chips, es viable para entornos de desarrollo y pruebas de concepto.
- Extraccion y analisis de pesos: el script `tensix-bfp` permite desempaquetar a BF16 y comparar activaciones frente al modelo original, util para auditoria de cuantizacion.
- Integracion en oTensix: el atajo `nemotron3.5-lightning:30b` permite desplegar el modelo dentro de ese ecosistema de agentes.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP), batch 1, decode con tracing simple (MTP desactivado), `tensix-runner` de 2026-12-15 a 2026-12-18 y `tensix-kernels` de 2026-12-14 a 2026-12-17 sobre TT-NN 0.83.0:

| Directorio | Chips | pp512 | tg128 | d4096 | Estacionario | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| `bfp4-packed/` | 2 | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| `bfp4-packed/` | 4 | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

Cuantizacion:

| Directorio | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | BFP4 expertos, BFP8 atencion/Mamba-2/compartido, BF16/FP32 resto | 19,554 | 0,0325 |

Correccion greedy-32 frente a `transformers`: `31+1/32` con 1 chip, `30+2/32` con TP2 y TP4; PCC minimo por capa de 0,999979. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible; el modelo se ejecuta en chips Tenstorrent Tensix, no en GPU.
- Hardware recomendado: Tenstorrent Blackhole p300c (180 W TDP) y Wheatwormhole; probado en TT-QuietBox 2 con 1, 2 y 4 chips.
- GPU consumer compatible: no disponible, el formato es exclusivo de Tensix.
- Opciones de despliegue: `tensix-runner` (clonado en rama v0.4.0 de `tensix-kernels`), paquete `tensix-bfp` para desempaquetar a BF16 y `oTensix` (nombre corto `nemotron3.5-lightning:30b`).
- Latencia y throughput: ver tabla de benchmarks; el estado estacionario va de 97,74 tok/s (1 chip) a 144,01 tok/s (4 chips), con un coste energetico de 0,690 a 1,388 J/tok.
- La primera ejecucion compila los kernels y tarda mas que las siguientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales, 3B activos (segun nombre) | No disponible | OpenMDW-1.1 | Hugging Face, pesos BF16 |
| Esta cuantizacion (Xylolabs BFP4 Tensix) | 30B totales, 3B activos (segun nombre) | No disponible | OpenMDW-1.1 | Hugging Face, tiles Tensix empaquetados |
| Alternativas de 30B MoE | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente al modelo base BF16, del cual esta ficha es una cuantizacion post-entrenamiento con una divergencia KL media de 0,0325 y una reduccion del tamano a 19,554 GB empaquetados.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al modelo BF16 (KL media de 0,0325), con perdida de coincidencia greedy-32 en 1 de 32 casos con 1 chip y 2 de 32 en TP2/TP4.
- No se han publicado resultados de benchmarks estandar, por lo que el rendimiento en tareas de razonamiento, codigo o matematicas no esta cuantificado en la informacion disponible.
- El formato es exclusivo de Tenstorrent Tensix; no es directamente usable en `transformers` estándar ni en GPU sin desempaquetar a BF16.
- La ejecucion requiere compilacion inicial de kernels, lo que aumenta la latencia de arranque.
- La licencia OpenMDW-1.1 puede imponer condiciones adicionales al uso comercial; deben revisarse los archivos `LICENSE` y `NOTICE` del repositorio.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicho fabricante.
- La medicion de rendimiento usa MTP desactivado, lo que puede infravalorar el throughput real en otras configuraciones.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks del autor: `BENCHMARKS.md` en el repositorio de Hugging Face
