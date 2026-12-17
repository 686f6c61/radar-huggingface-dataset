# Xylolabs/clef-Tensix-BFP4-MLP

## Resumen

Clef-Tensix-BFP4-MLP es una version cuantizada de Cloudflare/clef, un modelo de decision y clasificacion de texto, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.

La particularidad del modelo es su esquema de cuantizacion por bloques: las capas MLP usan `bfloat4_b` (4 bits por bloque), las capas de atencion y DeltaNet usan `bfloat8_b` (8 bits por bloque) y el resto de pesos se mantienen en `bf16`. Los pesos se distribuyen como tiles Tensix empaquetados en `bfp4-packed/`, con un tamano de 23,371 GB. Segun la model card, la divergencia media KL frente a BF16 es de 0,00939 sobre 44 registros (55 preguntas, de 152 a 16.384 tokens).

Es relevante porque demuestra que un modelo de clasificacion de 23 GB puede ejecutarse en hardware NPU de bajo consumo (77,6 W en Blackhole p300c) manteniendo fidelidad numerica alta (PCC por capa >= 0,999994, coincidencia greedy 32/32 con transformers).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet y MLP; cuantizacion block-floating-point por tiles Tensix |
| Parametros totales | No disponible (el recuento no esta verificado; no inferir de tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los benchmarks cubren hasta 16.384 tokens) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en MLP, BFP8 (`bfloat8_b`) en atencion y DeltaNet, `bf16` en el resto |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), safetensors; desembalable a BF16 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef combina capas de atencion con capas DeltaNet, un mecanismo de atencion lineal recurrente, junto con bloques MLP. Sobre esa arquitectura, Xylolabs aplica un esquema de cuantizacion block-floating-point (BFP) disenado para los tiles Tensix: los pesos se agrupan en bloques con exponente compartido, lo que permite representar MLP en 4 bits (`bfloat4_b`) y atencion/DeltaNet en 8 bits (`bfloat8_b`) mientras el resto permanece en `bf16`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card solo documenta el proceso de cuantizacion post-entrenamiento y la verificacion numerica: coincidencia greedy 32/32 con la implementacion de referencia en transformers y correlacion PCC por capa >= 0,999994. El empaquetado y desempaquetado se realizan con las herramientas `tensix-bfp-gptq`.

## Capacidades

- Clasificacion de texto y toma de decisiones sobre opciones (decision-model): el modelo produce distribuciones sobre opciones permitidas, evaluadas mediante KL frente a BF16.
- Razonamiento de opcion multiple sobre contextos de hasta 16.384 tokens (segun los registros de benchmark).
- Generacion de texto en modo greedy (verificado 32/32 tokens frente a transformers).
- Soporte multilingue limitado a ingles y coreano.
- Ejecucion nativa en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0.
- Desembalado a BF16 para ejecucion en GPUs o CPUs convencionales con transformers.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion de documentos en ingles y coreano: el modelo puede asignar categorias o etiquetas a textos largos (hasta 16.384 tokens) usando la distribucion sobre opciones permitidas, aprovechando su ventana de contexto amplia para documentos completos sin trocear.
- Enrutamiento de consultas en pipelines de atencion al cliente: dado un conjunto de intenciones predefinidas, el modelo devuelve la distribucion de probabilidad sobre cada opcion, lo que permite umbralizar y derivar a un agente humano cuando la confianza es baja.
- Moderacion y filtrado de contenido: clasificacion binaria o multiclase de textos en produccion, con la ventaja de ejecutarse en NPU de 77,6 W en lugar de GPU, reduciendo coste energetico por token (4,116 J/tok en Blackhole).
- Evaluacion de calidad en pipelines de datos: puntuar y filtrar muestras de un corpus antes de entrenar otros modelos, con throughput de prefill de 972,41 tok/s (pp512) en un solo chip Blackhole.
- Despliegue en entornos edge o con restricciones de consumo: el consumo medido de 77,6 W en Blackhole p300c (limite de placa 180 W) lo hace adecuado para inferencia en servidores con presupuesto termico ajustado.
- Investigacion en cuantizacion de bajo bit: como referencia reproducible para estudiar el impacto de BFP4/BFP8 en capas MLP y DeltaNet, con metricas KL y PCC publicadas y codigo de empaquetado abierto.
- Clasificacion de tickets o formularios estructurados en coreano: el soporte de coreano permite aplicaciones de triaje en mercados coreanoparlantes sin modelos adicionales.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP, `tensix-runner` commit `ce67aea`, `tensix-kernels` commit `02d7470`, TT-NN 0.83.0):

| Metrica | Valor |
|---|---|
| Chips | 1 |
| Prefill pp512 (tok/s) | 972,41 |
| Decode tg128 (tok/s) | 18,39 |
| Decode d4096 (tok/s) | 18,03 |
| Decode sostenido tg (tok/s) | 18,86 |
| Potencia (W) | 77,6 |
| Energia (J/tok) | 4,116 |

Fidelidad frente a BF16:

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,00939 |
| Registros evaluados | 44 (55 preguntas, 152 a 16.384 tokens) |
| Coincidencia greedy | 32/32 con transformers |
| PCC por capa | >= 0,999994 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano de pesos empaquetado es de 23,371 GB; el desembalado a BF16 ocuparia aproximadamente el doble, pero no se proporciona una cifra oficial de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo esta orientado a NPU Tenstorrent Tensix (Wormhole, Blackhole), no a GPU.
- Cabe en consumer GPU: no disponible. Por el tamano de pesos (23 GB empaquetado), no cabria en GPUs de 16 GB o menos; en GPUs de 24 GB o mas el margen seria muy ajustado y no esta verificado.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0 para NPU Tenstorrent; desembalado a BF16 con `tensix-bfp-gptq` para ejecucion con transformers. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 972,41 tok/s en prefill pp512, 18,39 tok/s en decode tg128 y 18,86 tok/s sostenido en un chip Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-Tensix-BFP4-MLP | No disponible | No disponible (benchmarks hasta 16.384 tokens) | KL 0,00939 a BF16; 972,41 tok/s prefill en Blackhole | Apache 2.0 | Hugging Face (Xylolabs) |
| Cloudflare/clef (base, BF16) | No disponible | No disponible | Referencia de fidelidad (KL 0 frente a si mismo) | Apache 2.0 | Hugging Face (Cloudflare) |
| Clef-Tensix-BFP8 | No disponible | No disponible | No disponible | Apache 2.0 | No disponible en la informacion proporcionada |

La model card menciona "rivals" y remite a `BENCHMARKS.md`, pero no se incluyen en la informacion disponible los datos de esos modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo esta orientado a clasificacion y decision sobre opciones permitidas, por lo que el riesgo se concentra en la calibracion de la distribucion; la KL media de 0,00939 frente a BF16 indica deriva numerica pequena pero no nula.
- Limitaciones de contexto o idioma: solo ingles y coreano; el contexto maximo no esta declarado, aunque los benchmarks cubren hasta 16.384 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` con las modificaciones de Xylolabs y respetar `CODE_LICENSE` para los scripts auxiliares.
- Caveat importante: el recuento de parametros no esta verificado y no debe inferirse el tamano del modelo ni la VRAM a partir del tamano de pesos (23,4 GB).
- El modelo esta empaquetado para Tensix; ejecutarlo fuera de esa NPU requiere desembalar a BF16, lo que duplica aproximadamente el espacio en disco.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- La decodificacion medida usa modo trazado sin MTP; el rendimiento con otras configuraciones no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
