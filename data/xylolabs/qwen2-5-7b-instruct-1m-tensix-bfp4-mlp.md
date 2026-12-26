# Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP es una cuantizacion en punto flotante por bloques (BFP4/BFP8) de Qwen/Qwen2.5-7B-Instruct-1M, empaquetada en tiles 32x32 para aceleradores Tenstorrent Tensix. El objetivo es ejecutar un modelo de ~7.000 millones de parametros con contexto de hasta 1M de tokens sobre hardware de Tenstorrent (Blackhole, Wormhole), reduciendo el peso de las capas MLP a bfloat4_b y la atencion a bfloat8_b mientras el resto se mantiene en bf16.

La cuantizacion la realiza Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., mediante sus herramientas tensix-bfp-gptq (empaquetado) y tensix-runner (ejecucion). Segun la tabla del autor, el paquete BFP4 ocupa 6,269 GB y presenta un KL medio frente a BF16 de 0,03451, mientras la variante BFP8 ocupa 9,121 GB con un KL de 0,00154. Es relevante porque demuestra una ruta practica para servir un modelo instructivo de contexto largo sobre NPUs Tensix con ranuras de cuantizacion especificas del hardware, aunque con un impacto medible en calidad en la version BFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (heredada de Qwen2.5-7B-Instruct-1M); cuantizacion BFP con empaquetado en tiles 32x32 |
| Parametros totales | no disponible (el recuento del repo no esta verificado; el modelo base tiene ~7B segun su nombre comercial) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1M tokens (segun el modelo base Qwen2.5-7B-Instruct-1M; el runner debe soportar Dual-Chunk Attention) |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion en bfloat8_b en BFP4; atencion y MLP en bfloat8_b en BFP8; resto en bf16; empaquetado en tiles 32x32 (`tensix_pack.json`, `quant4.json`) |
| Idiomas soportados | ingles (etiqueta `en` de la model card; KL medido sobre WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base es el transformer decoder denso de Qwen2.5-7B-Instruct-1M, ajustado para instrucciones y con ventana de 1M tokens. Sobre esa arquitectura, Xylolabs aplica cuantizacion por bloques en punto flotante (block-floating-point) usando GPTQ: las capas MLP se almacenan en bfloat4_b y las de atencion en bfloat8_b en el paquete `bfp4-packed/`; en `bfp8-packed/` tanto atencion como MLP usan bfloat8_b. Los pesos se empaquetan en tiles 32x32 (descritos en `tensix_pack.json` y `quant4.json`) para que coincidan con la disposicion de matriculas del NPU Tensix, de modo que no requieren reordenamiento en tiempo de ejecucion.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO (eso pertenece a la model card del modelo base Qwen2.5-7B-Instruct-1M). La innovacion tecnica destacable es el esquema de cuantizacion especifico para Tenstorrent: BFP4 en MLP y BFP8 en atencion, con un KL medio frente a BF16 de 0,03451 en BFP4 (sobre 16.184 posiciones de ingles y coreano) y 0,00154 en BFP8. El ejecutor `tensix-runner` (v0.2.0 o posterior) implementa Dual-Chunk Attention, necesaria para manejar el contexto de 1M en bloques.

## Capacidades

- Generacion de texto instructiva y conversacion multi-turno, con ventana de hasta 1M tokens (sujeta a la implementacion de Dual-Chunk Attention del runner).
- Razonamiento y resolucion de tareas de proposito general, heredados del ajuste instructivo del modelo base.
- Capacidades multilingues limitadas a ingles en la etiqueta de la model card (aunque el checkpoint mide KL tambien sobre coreano).
- No hay evidencia en la informacion disponible de tool calling, function calling, modo thinking o vision en este checkpoint.
- Ejecucion específica en hardware Tenstorrent Tensix (Blackhole, Wormhole) mediante tensix-runner o ttnn/tt-metal, y desempaquetado a BF16 para inspeccion o reuso.

## Casos de uso

- Inferencia en NPUs Tenstorrent: servir el modelo en aceleradores Blackhole/Wormhole con `tensix-runner` para pruebas de concepto de despliegue que no pasan por GPU NVIDIA; el paquete BFP4 reduce el peso a 6,269 GB.
- Evaluacion comparativa de cuantizacion: usar los paquetes BFP4 y BFP8 para medir el impacto en calidad (KL medio 0,03451 frente a 0,00154) y elegir el balance precision/memoria adecuado.
- Backends de codigo sobre ttnn: integrar el modelo empaquetado en `tt-metal`/`ttnn` para prototipos de inferencia en C++ o Python dentro de un stack de Tenstorrent.
- Procesamiento de documentos largos (hasta 1M tokens): tareas de resumen o extraccion sobre corpus extensos cuando se ejecuta con el runner compatible con Dual-Chunk Attention.
- Investigacion en cuantizacion BFP: base para experimentos con bfloat4_b/bfloat8_b en canal MLP/atencion usando tensix-bfp-gptq.
- Punto de partida para fine-tuning o reempaquetado: desempaquetar a BF16 con tensix-bfp-gptq y reutilizar el modelo en otro formato (por ejemplo, safetensors estandar) para pipelines de transformativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad frente a BF16 (KL medio) y de velocidad en una Blackhole p300c:

| Paquete | Formato | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---:|---:|
| BFP4 (`bfp4-packed/`) | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,269 | 0,03451 |
| BFP8 (`bfp8-packed/`) | Atencion y MLP bfloat8_b; resto bf16 | 9,121 | 0,00154 |

KL medido sobre 16.184 posiciones de ingles y coreano (WikiText-2 test, Wikipedia en coreano).

| Paquete | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Energia placa | Energia por token |
|---|---:|---:|---:|---:|---:|---:|---:|
| BFP4 | 1 | 4.309,19 | 59,07 | 54,72 | 59,61 | 75,9 W | 1,273 J/tok |
| BFP4 | 2 | 7.087,96 | 77,72 | 70,91 | no disponible | no disponible | no disponible |

Metricas medidas en una Blackhole p300c (QuietBox 2), codigo de tensix-runner de 2026-12-21, decodificacion trazada de usuario unico, mediana de 3 ejecuciones, con coincidencia exacta 32/32 entre eager y traced en modo greedy.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, Wormhole) via tt-metal/ttnn y tensix-runner v0.2.0 o superior.
- Memoria en chip: el paquete BFP4 ocupa 6,269 GB y el BFP8 9,121 GB empaquetado; la capacidad necesaria de memoria Tensix (L1/DRAM del dispositivo) no se detalla en la informacion disponible.
- VRAM en GPU no aplicable: el empaquetado en tiles 32x32 no es directamente cargable en GPUs NVIDIA/AMD sin desempaquetar a BF16 con tensix-bfp-gptq. Tras desempaquetar a BF16, el modelo de ~7B requiere del orden de 14 GB en BF16 mas la memoria de KV cache para la ventana de contexto deseada, cifra no reportada por el autor.
- Opciones de despliegue: `tensix-runner` (recomendado por el autor) y empaquetado/desempaquetado con `tensix-bfp-gptq`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: pp512 de 4.309,19 tok/s en 1 chip y 7.087,96 tok/s en 2 chips; decodificacion tg128 de 59,07 tok/s (d0) y 54,72 tok/s (d4096) en 1 chip; 59,61 tok/s en tg512; 75,9 W de placa y 1,273 J/tok en 1 chip.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de otros checkpoints cuantizados para Tensix ni de versiones BFP de modelos comparables con los que establecer una tabla fiable.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce un KL medio de 0,03451 frente a BF16, sensiblemente superior al de BFP8 (0,00154); para tareas sensibles a precision puede degradar la calidad.
- La model card declara solo ingles en la etiqueta de idioma, pese a haber medido KL sobre coreano; el soporte multilingue real no esta validado.
- El modelo es un checkpoint empaquetado para Tensix: no se puede cargar con `transformers` pese a declarar la libreria, ni en GPUs convencionales sin desempaquetar antes.
- No hay evidence de soporte tool calling/agentes en este checkpoint ni de modo thinking; las capacidades provienen del base Qwen2.5-7B-Instruct-1M y no estan documentadas en la card.
- La ventana de 1M tokens requiere que el runtime implemente Dual-Chunk Attention y no se han reportado metricas de calidad a 1M en este paquete.
- Proyecto comunitario independiente: no hay soporte oficial de Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Importante: la card menciona la carpeta `bfp4-packed/` y el comando de descarga con el nombre `Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix`, que no coincide con el ID del repo (`Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP`); verificar rutas antes de automatizar descargas.
- Licencia Apache 2.0 heredada del base model, sin restricciones adicionales documentadas para uso comercial, pero revisar `NOTICE` por los cambios introducidos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-tenstorrent-tensix/
- Repositorio del ejecutor: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia del checkpoint en la card: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
