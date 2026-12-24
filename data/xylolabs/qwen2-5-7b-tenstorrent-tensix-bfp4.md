# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4 es una cuantizacion de Qwen2.5-7B realizada por Xylolabs y empaquetada en tiles de Tensix para NPUs de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: parte de los pesos de Qwen/Qwen2.5-7B y aplica cuantizacion en bloque de punto flotante (block floating point) con formatos `bfloat4_b` y `bfloat8_b`, orientada a la ejecucion eficiente sobre la arquitectura Tensix mediante tt-metal, tt-NN y tt-forge.

El repositorio se distribuye en dos variantes: `bfp4-packed/` (MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16`, 6,269 GB empaquetados, KL media de 0,05152 frente a BF16) y `bfp8-packed/` (atencion y MLP en `bfloat8_b`, resto en `bf16`, 9,121 GB empaquetados, KL media de 0,00133). La variante BFP4 es la que da nombre al repositorio y reduce el peso a aproximadamente la mitad respecto a la variante BFP8.

El interes practico es la inferencia de un modelo de 7B sobre hardware de Tenstorrent con un consumo medido de 70,3 W (un solo chip Blackhole p300c) y 57,82 tok/s en decodificacion batch 1, con escalado a 4 chips hasta 98,56 tok/s. El repo tiene un uso muy bajo (28 descargas, 0 likes) y esta orientado a entornos experimentales de NPU, no a despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B); pesos empaquetados en tiles Tensix |
| Parametros totales | 7B (modelo base Qwen2.5-7B); recuento del repo sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b`, `bfloat8_b`, `bf16` (variantes `bfp4-packed` y `bfp8-packed`) |
| Idiomas soportados | Ingles (segun la model card; el calculo de KL usa WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B, un transformer decoder-only denso. Xylolabs no reentrena el modelo: cuantiza los pesos con su herramienta `tensix-bfp-gptq` y los empaqueta como tiles Tensix con una precision por carpeta. En la variante BFP4 las capas MLP usan `bfloat4_b`, la atencion usa `bfloat8_b` y el resto de tensores permanece en `bf16`; en la variante BFP8 tanto atencion como MLP usan `bfloat8_b` y el resto en `bf16`.

La calidad de la cuantizacion se mide con la divergencia KL frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,05152 para BFP4 y 0,00133 para BFP8. La model card reporta ademas que la decodificacion greedy de 32 tokens coincide con `transformers` (32/32 en 1 chip y TP4, 31+1/32 en TP2) y que la PCC minima por capa es superior a 0,999806. Los pesos se pueden desempaquetar a BF16 con `tensix_bfp.packed unpack`.

## Capacidades

- Generacion de texto en ingles con el comportamiento del modelo base Qwen2.5-7B.
- Razonamiento, codigo y matematicas heredados del modelo base (no se documentan evaluaciones especificas en la model card).
- Ejecucion nativa en NPUs Tensix (Wormhole, Blackhole) mediante `tensix-runner`, tt-metal, tt-NN y tt-forge.
- Soporte multi-chip con tensor parallelism (TP2 y TP4 con `FABRIC_1D_RING`).
- Decodificacion trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- Capacidades de tool calling y agentes: no documentadas en la informacion disponible para esta cuantizacion.
- Capacidades multilingues: la model card declara solo ingles, aunque el conjunto de evaluacion KL incluye Wikipedia en coreano.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole: desplegar Qwen2.5-7B sobre TT-QuietBox 2 con `tensix-runner` para obtener 57,82 tok/s en un chip o hasta 98,56 tok/s en cuatro chips, con 70,3 W de consumo por chip.
- Evaluacion de cuantizacion en hardware: comparar `bfp4-packed` (KL 0,05152) y `bfp8-packed` (KL 0,00133) sobre el mismo modelo base para decidir el compromiso calidad/tamano antes de pasar a produccion.
- Prototipado de pipelines de generacion de texto en entornos de investigacion con NPUs, usando la coincidencia greedy con `transformers` (32/32 tokens) como referencia de fidelidad.
- Escalado multi-chip: servir cargas de decodificacion con TP2 o TP4 cuando se necesita mas throughput que un solo chip, aceptando el aumento de energia por token (de 1,206 a 2,131 J/tok en BFP4).
- Integracion en flujos de trabajo con tt-forge y tt-metal para equipos que ya desarrollan sobre el stack de Tenstorrent.
- Analisis de eficiencia energetica: usar las cifras de W y J/tok publicadas para comparar el coste por token frente a alternativas en GPU.
- Conversion y desempaquetado a BF16 con `tensix-bfp-gptq` para inspeccionar o reutilizar los pesos cuantizados fuera del runtime Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp4-packed/` | 2 | 6.756,73 | 77,41 | 71,04 | 79,36 | 120,3 | 1,516 |
| `bfp4-packed/` | 4 | 9.194,18 | 98,56 | 87,61 | 100,76 | 214,7 | 2,131 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |
| `bfp8-packed/` | 2 | 6.195,61 | 59,71 | 57,11 | 64,23 | 133,3 | 2,076 |
| `bfp8-packed/` | 4 | 7.443,09 | 86,39 | 76,51 | 89,24 | 229,8 | 2,575 |

Calidad frente a BF16: KL media de 0,05152 (BFP4) y 0,00133 (BFP8) sobre 8.184 posiciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole). No se documenta ejecucion en GPU.
- VRAM: no disponible. El modelo esta empaquetado para memoria de Tensix, no para GPU; el tamano del repo es de 13,2 GB y los pesos empaquetados ocupan 6,269 GB (BFP4) y 9,121 GB (BFP8).
- GPU recomendadas: no aplica; el runtime es `tensix-runner` sobre tt-metal/tt-NN.
- Consumo medido: 70,3 W (BFP4, 1 chip), 120,3 W (2 chips), 214,7 W (4 chips); 74,2 W, 133,3 W y 229,8 W para BFP8.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) y el Model Zoo de Xylolabs; desempaquetado a BF16 con `tensix-bfp-gptq`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 de 4.296,26 tok/s y decode tg128 de 57,82 tok/s con un chip en BFP4; hasta 9.194,18 tok/s de prefill y 98,56 tok/s de decode con cuatro chips.
- Compatibilidad de version: TT-NN 0.83.0; las mediciones TP2/TP4 se hicieron con `FABRIC_1D_RING`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4 | 7B | No disponible | 57,82 tok/s decode (1 chip Blackhole) | Apache 2.0 | Hugging Face, 28 descargas |
| Qwen/Qwen2.5-7B (base) | 7B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |
| Xylolabs BFP8 (`bfp8-packed/`) | 7B | No disponible | 43,33 tok/s decode (1 chip), KL 0,00133 | Apache 2.0 | Incluido en el mismo repo |

La comparativa con alternativas de otros fabricantes de NPU o con cuantizaciones GGUF/AWQ de Qwen2.5-7B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos estan empaquetados en tiles Tensix y requieren `tensix-runner` y tt-metal/tt-NN; no son cargables directamente en GPUs ni en runtimes estandar como llama.cpp o vLLM.
- Perdida de calidad en BFP4: la KL media de 0,05152 frente a BF16 es aproximadamente 39 veces mayor que la de BFP8 (0,00133), lo que puede afectar a tareas sensibles a la precision.
- Idioma: la model card declara solo ingles; el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible y depende del modelo base.
- Licencia: Apache 2.0, con modificaciones anotadas en `NOTICE`; permisiva para uso comercial, pero las marcas de Tenstorrent no estan afiliadas ni patrocinan el proyecto.
- Madurez: 28 descargas y 0 likes; las mediciones se hicieron con versiones concretas de TT-NN y fechas especificas del codigo fuente, por lo que los resultados pueden variar con otras versiones.
- Riesgo de alucinacion: heredado del modelo base; no se documentan evaluaciones de fiabilidad en la model card.
- Escalado multi-chip: el consumo y la energia por token aumentan con el numero de chips (de 1,206 a 2,131 J/tok en BFP4), por lo que el escalado no es energeticamente lineal.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- Benchmarks detallados (BENCHMARKS.md): https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
