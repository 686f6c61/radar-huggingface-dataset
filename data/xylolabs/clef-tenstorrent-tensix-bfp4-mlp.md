# Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP

## Resumen

`Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP` es una cuantizacion de los pesos de `Cloudflare/clef`, un modelo de decision y clasificacion de texto, empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). La desarrolla Xylolabs, proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su proposito es ejecutar el modelo base sobre hardware Tensix usando formatos de coma flotante por bloques (BFP) nativos de la arquitectura.

El paquete aplica `bfloat4_b` a las capas MLP, `bfloat8_b` a atencion y DeltaNet, y mantiene el resto en `bf16`. El repositorio ocupa 23,4 GB en formato empaquetado y publica una divergencia media de KL de 0,00939 frente a BF16 en 44 registros (55 preguntas, de 152 a 16.384 tokens). La licencia es Apache 2.0, heredada del modelo base.

Su relevancia es practica: demuestra un flujo reproducible de cuantizacion post-entrenamiento (GPTQ sobre BFP) y despliegue en NPUs Tenstorrent, con metricas de rendimiento y consumo energetico por token. No es un modelo de proposito general nuevo, sino un artefacto de inferencia optimizado para una plataforma concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Cloudflare/clef; el paquete menciona capas MLP, atencion y DeltaNet) |
| Parametros totales | No disponible (el recuento de parametros de la ficha de HF no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como limite oficial; se evaluo con entradas de hasta 16.384 tokens |
| Tipos de cuantizacion | BFP4/BFP8 por bloques: MLP en `bfloat4_b`, atencion y DeltaNet en `bfloat8_b`, resto en `bf16` |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/`; desempaquetable a BF16 (safetensors) |

## Arquitectura y entrenamiento

El modelo base `Cloudflare/clef` no expone en la informacion disponible su arquitectura completa, numero de parametros ni detalles del entrenamiento. La model card del paquete cuantizado indica que la red incluye capas MLP, mecanismos de atencion y bloques DeltaNet, lo que sugiere una arquitectura hibrida con componentes de atencion lineal o estado recurrente, aunque no se confirma la composicion exacta.

La innovacion tecnica del artefacto es la cuantizacion en formato block floating point (BFP) especifico de Tensix, aplicada mediante GPTQ (el repositorio de herramientas se llama `tensix-bfp-gptq`). Las capas MLP se comprimen a 4 bits por bloque y las de atencion y DeltaNet a 8 bits, manteniendo el resto en BF16. El paquete ofrece un comando de desempaquetado a BF16 para verificacion o uso fuera de la NPU. No se documentan datos de entrenamiento,数据集, RLHF ni DPO en la informacion proporcionada.

## Capacidades

- Clasificacion de texto y toma de decisiones: la pipeline declarada es `text-classification` y los tags incluyen `decision-model` y `classification`.
- Evaluacion de opciones: las metricas de KL se calculan sobre distribuciones de opciones permitidas, lo que indica uso en tareas de seleccion entre alternativas.
- Generacion de texto: el comando de ejemplo de `tensix-runner` acepta una pregunta ("What is the capital of France?"), por lo que el modelo tambien responde a prompts generativos.
- Razonamiento de opcion multiple: la evaluacion cubre 55 preguntas con entradas de 152 a 16.384 tokens.
- Multilingue limitado: ingles y coreano.
- Ejecucion en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tt-metal` y `ttnn`.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de texto en produccion sobre NPU: el modelo puede clasificar documentos o consultas en ingles y coreano ejecutandose en Blackhole o Wormhole, con un consumo medido de 4,1 a 5,6 J/token segun numero de chips.
- Filtrado y enrutamiento de decisiones: al ser un `decision-model` evaluado sobre distribuciones de opciones, encaja en pipelines que eligen entre alternativas (categorias, etiquetas, respuestas cerradas) con baja huella energetica.
- Inferencia de baja latencia en edge con NPU: con 18,4 tok/s de decodificacion en un chip Blackhole p300c y 45,6 tok/s en cuatro chips, es viable para servicios locales con requisitos de potencia estrictos (77,6 W por chip).
- Evaluacion comparativa de cuantizacion: el paquete sirve como referencia reproducible para medir el impacto de BFP4/BFP8 frente a BF16 (KL media de 0,00939 y PCC por capa >= 0,999992).
- Despliegue en infraestructura Tenstorrent existente: equipos con TT-QuietBox 2 pueden ejecutar el modelo sin convertir pesos a formatos GPU, usando `tensix-runner`.
- Investigacion en cuantizacion post-entrenamiento: el flujo `tensix-bfp-gptq` permite reproducir el empaquetado y desempaquetado a BF16 para estudiar el efecto de BFP en capas concretas.
- Procesamiento de entradas largas: la evaluacion cubre hasta 16.384 tokens, adecuado para clasificacion de documentos extensos en los idiomas soportados.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

Calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| KL media a BF16 (44 registros, 55 preguntas, 152 a 16.384 tokens) | 0,00939 |
| Coincidencia greedy-32 frente a transformers | 32/32 |
| PCC por capa (1, 2 y 4 chips) | >= 0,999992 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica directamente; el modelo esta empaquetado para NPU Tensix. El repositorio ocupa 23,4 GB en `bfp4-packed/`; el tamano desempaquetado a BF16 no se indica.
- GPU recomendadas: no disponible; el destino son NPUs Tenstorrent Wormhole y Blackhole, no GPUs NVIDIA o AMD.
- Cabe en GPU consumer: no disponible; no se documenta ejecucion en GPU.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) sobre TT-NN 0.83.0 con `tensix-kernels`; desempaquetado a BF16 con `tensix-bfp-gptq` para otros entornos.
- Latencia y throughput: prefill de 972 a 2.095 tok/s y decodificacion de 18,4 a 45,6 tok/s segun 1, 2 o 4 chips Blackhole; energia de 4,1 a 5,6 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP | No disponible | Hasta 16.384 tokens evaluados | KL 0,00939 vs BF16; 18,4-45,6 tok/s decode en Blackhole | Apache 2.0 | Hugging Face, 61 descargas |
| Cloudflare/clef (base) | No disponible | No disponible | Referencia BF16 del paquete | Apache 2.0 | Hugging Face |
| Xylolabs/clef-Tenstorrent-Tensix | No disponible | No disponible | Paquete alternativo del mismo proyecto | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de la ficha de Hugging Face no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Solo soporta ingles y coreano; no se documenta cobertura de otros idiomas.
- La cuantizacion BFP4/BFP8 introduce una divergencia medible frente a BF16 (KL media 0,00939); en tareas sensibles a la calibracion de probabilidades conviene validar contra el modelo base.
- Requiere hardware Tenstorrent Tensix y el stack `tt-metal`/`ttnn`; no es ejecutable directamente en GPU sin desempaquetar a BF16.
- El proyecto es comunitario e independiente, sin afiliacion ni soporte de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en `NOTICE` y los scripts auxiliares se rigen por `CODE_LICENSE`.
- El modelo base es de clasificacion/decision; no debe asumirse como un asistente generativo de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramientas BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
