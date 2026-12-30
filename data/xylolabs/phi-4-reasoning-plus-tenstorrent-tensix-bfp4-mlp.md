# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion de los pesos de microsoft/Phi-4-reasoning-plus, un modelo de razonamiento y generacion de texto de 14.000 millones de parametros, publicada por Xylolabs (proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.). El paquete convierte el modelo en "tiles" Tensix empaquetados en formato block floating point (BFP4), pensados para ejecutarse en aceleradores Tenstorrent Tensix: Wormhole y Blackhole.

El problema que resuelve es la brecha entre un modelo de razonamiento de 14B en precision completa y el hardware de inferencia de bajo consumo: el bloque `bfp4-packed/` ocupa 11,04 GB y aplica `bfloat4_b` en las capas MLP, `bfloat8_b` en la atencion y mantiene `bf16` en el resto, con una divergencia media frente a BF16 de 0,02118 KL sobre 14.528 posiciones de referencia en ingles y coreano.

Es relevante ahora para desarrolladores e investigadores que despliegan modelos de razonamiento open source en infraestructura economica, aceleradores NPU o entornos sin GPU de gran VRAM, y que necesitan una ruta reproducible: `tensix-runner`, `tensix-kernels` y `tensix-bfp-gptq` permiten ejecutar, reconstruir a BF16 y compilar los kernels. El repositorio tiene 27 descargas y 0 likes en el momento de la consulta, con actualizacion el 2026-12-30.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-reasoning-plus) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre abreviado en oTensix es `phi4-reasoning-plus:14b`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP), `bfloat8_b` (atencion), `bf16` (resto); soporte de desempaquetado a BF16 |
| Idiomas soportados | Ingles (declarado en la card); la evaluacion de cuantizacion uso texto de referencia en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria transformers), tiles Tensix empaquetados en `bfp4-packed/`, desempaquetable a BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del transformer decoder-only de microsoft/Phi-4-reasoning-plus. La cuantizacion seguimiento de Xylolabs aplica block floating point especifico por bloque de capas: `bfloat4_b` para las matrices de las capas MLP, `bfloat8_b` para los bloques de atencion y `bf16` para el resto de parametros, con los resultados reorganizados como tiles Tensix. Los kernels de ejecucion se compilan aparte (`tensix-kernels`, rama v0.4.0) y la primera ejecucion tarda mas por la compilacion.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original uso RLHF o DPO. La tool de cuantizacion `tensix-bfp-gptq` permite desempaquetar el bloque empaquetado a BF16 y reproducir la comparativa numérica: el error KL medio frente a BF16 es de 0,02118 sobre 14.528 posiciones, y la correspondencia greedy-32 con transformers es 32/32 con PCC por capa >= 0,999993.

## Capacidades

- Generacion de texto en ingles con razonamiento explicito: el modelo base es de razonamiento, por lo que el paquete hereda capacidades de rasonamiento paso a paso con las etiquetas think del modelo original.
- Razonamiento multi-paso y cadenas de pensamiento (compatibles con los kernels de decodificacion en modo MTP apagado).
- Soporte de decodificacion autoregresiva con batch 1 en el runtime de Tensix; no se documenta soporte de batched serving ni tool calling en la informacion disponible.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole con un runtime dedicado (`tensix-runner`).
- Modo de traza (`--trace`) para inspeccion de la ejecucion.
- Desempaquetado a BF16 para comparacion o portabilidad.

## Casos de uso

- Razonamiento local en acelerador Tenstorrent: ejecutar `tensix-runner` sobre un Blackhole p300c o un TT-QuietBox 2 para responder consultas de razonamiento con un coste energético medido de 1,95 J/token en 1 chip.
- Laboratorio de cuantizacion: comparar el bloque BFP4 con BF16 mediante el error KL medio (0,02118) y PCC por capa (>= 0,999993) para validar politicas de cuantizacion en hardware no GPU.
- Investigacion en block floating point: usar el bloque empaquetado como caso de estudio reproducible de cuantizacion por bloques con `bfloat4_b`/`bfloat8_b` en un modelo de razonamiento de 14B.
- Prototipos de bajo consumo: escenarios de inferencia en un solo chip con 85,5 W de potencia y 41,10 tok/s en decodificacion son adecuados para nodos perimetrales o servidores reducidos.
- Evaluacion de integracion con ecosistema Tenstorrent: probar `tt-metal`, `ttnn` y `tensix-kernels` con un modelo de razonamiento real y trazas de rendimiento.
- Portabilidad a BF16: desempaquetar el bloque con `tensix-bfp-gptq` para usarlo en evaluaciones comparativas con transformers y verificar la fidelidad de la cuantizacion.
- Docencia y experimentacion desde oTensix: el modelo se invoca como `phi4-reasoning-plus:14b` en oTensix, útil para demostraciones de inferencia en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento medidos por el autor son de inferencia en hardware Tenstorrent:

| Hardware | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Blackhole p300c (TT-QuietBox 2) | 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| Blackhole p300c (TT-QuietBox 2) | 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| Blackhole p300c (TT-QuietBox 2) | 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Medido por el autor con Blackhole p300c (limite de placa 180 W), batch 1, decodificacion con traza y MTP apagado; fuentes del 2026-12-14 al 2026-12-16, TT-NN 0.83.0.

## Requisitos de hardware

- VRAM: no disponible (no es un despliegue en GPU; el bloque empaquetado ocupa 11,04 GB en disco).
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; datos de rendimiento solo para Blackhole p300c y TT-QuietBox 2 m.
- GPU consumer: no aplica; el runtime disponible es `tensix-runner`, no llama.cpp, vLLM ni Ollama.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` (rama v0.4.0) y oTensix (nombre corto `phi4-reasoning-plus:14b`); desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: prefill 2.360,40 tok/s y decodificacion 41,10 tok/s con 1 chip; proxima escalado a 68,55 tok/s con 2 chips y 79,44 tok/s con 4 chips.
- Consumo: 85,5 W con 1 chip y 263,4 W con 4 chips; energía por token entre 1,951 y 3,122 J.
- Carga inicial: la primera ejecucion compila kernels y tarda mas.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables con la misma categoria (cuantizaciones Tenstorrent de modelos de razonamiento); la card menciona "rivals" en BENCHMARKS.md, pero esos datos no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- El repositorio tiene 27 descargas y 0 likes en la fecha de consulta; el soporte de la comunidad es limitado.
- La cuantizacion introduce perdida medida de 0,02118 KL medio frente a BF16; no se detalla el impacto por tarea.
- El desempaquetado y la ejecucion requieren compilar kernels de `tensix-kernels`, con dependencia de versiones (v0.4.0) y de TT-NN 0.83.0.
- No hay soporte documentado de tool calling, agentes, vision ni audio.
- Idioma declarado: solo ingles; la evaluacion de cuantizacion incluyo texto de referencia en coreano, pero no se documenta capacidad multilingue.
- Licencia MIT con aviso NOTICE de modificaciones; se debe citar microsoft/Phi-4-reasoning-plus.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan sesgos ni tasa de alucinacion del modelo base en la informacion disponible.
- La decodificacion medida es con batch 1; no hay datos de servido concurrente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Modelo hermano en Tensix: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Logotipos: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Logotipos (modo oscuro): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup-dark.svg
