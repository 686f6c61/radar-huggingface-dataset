# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts

## Resumen

Esta ficha describe la variante cuantizada de NVIDIA-Nemotron-3.5-Lightning-30B-A3B preparada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Se trata de un modelo de generacion de texto de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del identificador, derivado del checkpoint BF16 oficial de NVIDIA.

El problema que resuelve es la ejecucion eficiente de un MoE grande sobre NPUs de Tenstorrent: los pesos se empaquetan como tiles Tensix en formato de bloque de coma flotante (BFP), con expertos enrutados en `bfloat4_b`, atencion, Mamba-2 y experto compartido en `bfloat8_b`, y el resto en `bf16`/`fp32`. El repositorio ocupa 19,6 GB y se distribuye bajo licencia OpenMDW-1.1.

Es relevante porque demuestra un flujo completo de cuantizacion BFP4 especifica para hardware no-GPU, con metricas de degradacion (KL media de 0,0328 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano) y datos de rendimiento en TT-QuietBox 2. No obstante, es un proyecto comunitario independiente, no afiliado a Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion y Mamba-2, segun la model card |
| Parametros totales | 30B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun la nomenclatura A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en expertos enrutados; `bfloat8_b` en atencion, Mamba-2 y experto compartido; `bf16`/`fp32` en el resto |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (scripts auxiliares bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de NVIDIA con 30B parametros totales y 3B activos, que combina capas de atencion con capas Mamba-2 y un experto compartido, segun se deduce de la descripcion de la cuantizacion. La variante de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento en bloques de coma flotante (BFP) mediante la herramienta `tensix-bfp-gptq`, empaquetando los pesos como tiles nativos de Tensix para Wormhole y Blackhole. Los tensores opcionales MTP (multi-token prediction) se excluyen, con `num_nextn_predict_layers = 0`.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion proporcionada. La innovacion tecnica destacable es la cuantizacion BFP4 selectiva por tipo de capa, que reduce el tamano empaquetado a 19,554 GB con una KL media de 0,0328 frente al BF16 de referencia, y la integracion con el stack `tt-metal`/`ttnn`/`tt-forge` de Tenstorrent.

## Capacidades

- Generacion de texto en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Razonamiento y generacion de codigo como modelo de lenguaje de proposito general (capacidades heredadas del modelo base; no se detallan benchmarks propios).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible; el pipeline declarado es solo `text-generation`.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y kernels `tensix-kernels`.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue del modelo en TT-QuietBox 2 (Blackhole) con 1, 2 o 4 chips, alcanzando hasta 144,01 tokens/s en regimen estable con 4 chips, lo que permite servir generacion de texto sin GPUs NVIDIA.
- Prototipado de bajo consumo energetico: con 67,4 W y 0,690 J/token en un solo chip Blackhole, es adecuado para entornos con restricciones termicas o de presupuesto electrico donde no se dispone de GPU.
- Evaluacion de cuantizacion BFP4: util como referencia para medir el impacto de `bfloat4_b`/`bfloat8_b` en MoE, con KL media de 0,0328 sobre 8.188 posiciones, antes de aplicar el mismo esquema a otros modelos.
- Generacion multilingue en produccion: cubre seis idiomas europeos y japones, adecuado para asistentes de texto en entornos con hardware Tenstorrent.
- Investigacion en hardware alternativo: permite comparar el rendimiento de MoE en Tensix frente a GPU usando los mismos pesos cuantizados y validando coherencia greedy-32 con transformers (31+1/32 en 1 chip, 30+2/32 en TP2 y TP4).
- Flujos de desarrollo con descompresion a BF16: la herramienta `tensix-bfp-gptq unpack` permite recuperar pesos BF16 para depuracion o para reempaquetar en otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad y rendimiento hardware:

| Metrica | Valor |
|---|---|
| KL media (BFP4 vs BF16) | 0,0328 sobre 8.188 posiciones (WikiText-2 test y Wikipedia en coreano) |
| Tamano empaquetado | 19,554 GB |
| Coherencia greedy-32 | 31+1/32 en 1 chip; 30+2/32 en TP2 y TP4; PCC minimo por capa >= 0,999979 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificacion trazada sin MTP):

| Chips | pp512 | tg128 | d4096 | Estable | W | J/tok |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| 2 | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| 4 | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta empaquetado para NPUs Tenstorrent Tensix, no para GPU. El tamano empaquetado es de 19,554 GB.
- GPU recomendadas: no disponible; el formato `bfp4-packed` no esta pensado para ejecucion en CUDA. La descompresion a BF16 permitiria usar el checkpoint base en GPU, pero no se aportan requisitos de VRAM en la informacion.
- Cabe en consumer GPU: no disponible para el formato empaquetado; el checkpoint BF16 de 30B no cabe en GPUs de consumo habituales, aunque no se confirma en la informacion.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0 en Wormhole y Blackhole; `tensix-bfp-gptq` para descomprimir a BF16. vLLM, llama.cpp, Ollama o TGI no estan soportados para el formato empaquetado segun la informacion disponible.
- Latencia y throughput: en Blackhole p300c con 1 chip, 97,74 tokens/s en regimen estable; con 2 chips, 116,21 tokens/s; con 4 chips, 144,01 tokens/s. Prefill (pp512) de 854,89 a 1.071,31 tokens/s segun numero de chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3.5-Lightning-30B-A3B Tensix BFP4 | 30B totales / 3B activos (sin verificar) | no disponible | safetensors Tensix BFP4 | OpenMDW-1.1 | Hugging Face, 82 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos (sin verificar) | no disponible | safetensors BF16 | OpenMDW-1.1 | Hugging Face (modelo base) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamano de 30B/3B se infiere del identificador y no debe usarse para estimar VRAM.
- La cuantizacion BFP4 introduce degradacion medible: KL media de 0,0328 frente al BF16, y la coincidencia greedy-32 no es total (31+1/32 en un chip, 30+2/32 en TP2 y TP4).
- El formato `bfp4-packed` solo es ejecutable en NPUs Tenstorrent con `tensix-runner` y `tensix-kernels`; requiere descompresion a BF16 para otros entornos.
- Los tensores MTP estan excluidos (`num_nextn_predict_layers = 0`), por lo que no se aprovecha la decodificacion especulativa multi-token del modelo base.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; los scripts auxiliares estan bajo Apache 2.0.
- No hay benchmarks de calidad publicados en la informacion disponible, por lo que no se puede evaluar el rendimiento en tareas de razonamiento, codigo o matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/BENCHMARKS.md (ruta referenciada en la model card)
