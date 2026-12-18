# Xylolabs/AREX-2-Tensix-BFP4

## Resumen

AREX-2-Tensix-BFP4 es una cuantizacion de los pesos del modelo BAAI/AREX-2 (a su vez un fine-tune orientado a agentes de Qwen/Qwen3.8-27B) empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El proyecto, desarrollado por Xylolabs, aplica formatos de bloque de punto flotante (block floating point) propietarios de Tenstorrent: `bfloat4_b` y `bfloat8_b`, con el objetivo de reducir el peso de los pesos y aprovechar las unidades de calculo matricial de los chips Tensix.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue optimizado para hardware no convencional. El repositorio ocupa 47,0 GB e incluye dos variantes empaquetadas: BFP4 (18,572 GB, con atencion, DeltaNet y MLP en `bfloat4_b` y LM head en `bfloat8_b`) y BFP8 (31,927 GB, con atencion, DeltaNet y MLP en `bfloat8_b`). La cuantizacion BFP4 reporta una divergencia media de 0,03640 en KL frente a BF16 sobre 16.240 posiciones, mientras que BFP8 baja a 0,00082.

La arquitectura subyacente corresponde a un transformer hibrido con capas DeltaNet (lineal/estado-espacio) y atencion, aunque los detalles concretos de la arquitectura base no se detallan en la informacion disponible. El pipeline declarado es `image-text-to-text`, lo que indica capacidades multimodales de entrada imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet y atencion (segun el model card); detalles completos de la base no disponibles |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8), con pesos restantes en `bf16` |
| Idiomas soportados | No disponibles en la metadata; el evaluado de KL incluye WikiText-2 test y Wikipedia en coreano |
| Licencia | Apache 2.0 (coincide con la del modelo base; modificaciones anotadas en `NOTICE`) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es BAAI/AREX-2, descrito en el model card como un fine-tune orientado a agentes de Qwen/Qwen3.8-27B. La arquitectura combina capas de atencion con capas DeltaNet (mecanismo de atencion lineal con estado recurrente), lo que el model card confirma al indicar que la cuantizacion BFP4 aplica `bfloat4_b` a "Attention, DeltaNet & MLP". No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta ficha concreta es el proceso de cuantizacion y empaquetado: Xylolabs aplica GPTQ con formatos de bloque de punto flotante nativos de Tenstorrent (`bfloat4_b` y `bfloat8_b`), empaquetando los pesos en tiles Tensix para ejecucion directa sobre NPUs Wormhole y Blackhole. Se reporta una verificacion de coincidencia greedy-32 con transformers (32/32) y una PCC por capa >= 0,999972 en Blackhole, lo que indica que la cuantizacion preserva el comportamiento de decodificacion del modelo en BF16.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional (chat template).
- Entrada multimodal imagen + texto: el pipeline es `image-text-to-text` y el model card indica que las ejecuciones con `--image` funcionan en Blackhole con `tensix-runner` `75a66da` o superior.
- Capacidades de agente heredadas del fine-tune base BAAI/AREX-2 (orientado a agentes segun la descripcion del model card).
- Ejecucion en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `tensix-kernels`.
- Soporte de decodificacion greedy verificada contra transformers (coincidencia 32/32).
- No se documentan capacidades de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal es ejecutar AREX-2 sobre NPUs Wormhole o Blackhole (por ejemplo, TT-QuietBox 2) usando los tiles empaquetados, evitando la conversion manual de pesos y aprovechando los formatos BFP nativos del hardware.
- Inferencia de bajo consumo energetico: con BFP4 en Blackhole p300c se reportan 77,9 W y 3,529 J/token en un chip a batch 1, lo que lo hace adecuado para entornos con restricciones de energia o densidad termica.
- Escalado multi-chip con tensor parallelism: el model card reporta throughput de decodificacion de 21,45 tok/s (1 chip), 31,85 tok/s (2 chips) y 45,73 tok/s (4 chips) en tg128, util para servir cargas concurrentes en configuraciones TP2/TP4.
- Aplicaciones multimodal imagen-texto: al declararse pipeline `image-text-to-text` y soportarse `--image` en Blackhole, puede emplearse en tareas de descripcion de imagenes, VQA o extraccion de informacion de documentos escaneados.
- Evaluacion de cuantizacion en produccion: investigadores pueden comparar BFP4 (KL 0,03640) frente a BFP8 (KL 0,00082) para elegir el punto de equilibrio entre tamano (18,572 GB vs 31,927 GB) y fidelidad al modelo BF16.
- Prototipado de agentes en hardware alternativo: al heredar el fine-tune orientado a agentes de BAAI/AREX-2, sirve para experimentar con flujos agenticos sobre NPUs Tenstorrent antes de migrar a GPU.
- Benchmarking de kernels Tensix: el repositorio y las herramientas asociadas (`tensix-runner`, `tensix-kernels`) permiten validar kernels de decodificacion y prefill en Blackhole con trazado plano y MTP desactivado.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada plana con MTP desactivado):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.008,12 | 21,45 | 20,99 | 22,08 | 77,9 | 3,529 |
| `bfp4-packed/` | 2 | 1.599,82 | 31,85 | 31,36 | 33,58 | 143,4 | 4,270 |
| `bfp4-packed/` | 4 | 1.785,25 | 45,73 | 45,41 | 52,70 | 264,6 | 5,020 |

Metricas de fidelidad de cuantizacion (KL medio frente a BF16 sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, plantilla plana y de chat):

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | 18,572 | 0,03640 |
| Xylolabs BFP8 (`bfp8-packed/`) | 31,927 | 0,00082 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El model card remite a `BENCHMARKS.md` para detalles completos y comparativas con rivales, pero su contenido no esta incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para GPU; el artefacto esta disenado para NPUs Tensix (Wormhole, Blackhole) y no para CUDA. El tamano empaquetado es de 18,572 GB (BFP4) y 31,927 GB (BFP8); el repositorio completo ocupa 47,0 GB.
- GPU recomendadas: no aplica; el despliegue objetivo son aceleradores Tenstorrent Tensix (Wormhole y Blackhole).
- Cabe en consumer GPU: no disponible; no se documenta soporte para GPU de consumo.
- Opciones de despliegue: `tensix-runner` (repositorio de Xylolabs) con `tensix-kernels` sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en Blackhole p300c a batch 1, prefill pp512 de 1.008,12 tok/s y decodificacion tg128 de 21,45 tok/s con 1 chip; 1.599,82 tok/s y 31,85 tok/s con 2 chips; 1.785,25 tok/s y 45,73 tok/s con 4 chips. Energia de 3,529 J/tok (1 chip) a 5,020 J/tok (4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-Tensix-BFP4 | No disponible (base Qwen3.8-27B segun model card) | No disponible | KL 0,03640 a BF16; 21,45 tok/s decode en 1 chip Blackhole | Apache 2.0 | Hugging Face, 105 descargas |
| Xylolabs BFP8 (misma ficha, `bfp8-packed/`) | No disponible | No disponible | KL 0,00082 a BF16; 31,927 GB empaquetado | Apache 2.0 | Incluido en el mismo repo |
| BAAI/AREX-2 (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (referenciado) |
| Qwen/Qwen3.8-27B (base original) | No disponible | No disponible | No disponible | No disponible | Hugging Face (referenciado) |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion de cuantizacion y al modelo base referenciado.

## Limitaciones y advertencias

- El artefacto esta empaquetado para tiles Tensix y no es directamente cargable en transformers ni en runtimes CUDA; requiere `tensix-runner` o desempaquetado previo a BF16 con `tensix-bfp-gptq`.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,03640 frente a BF16, notablemente superior a la de BFP8 (0,00082); para tareas sensibles a fidelidad conviene evaluar BFP8.
- El recuento de parametros no esta verificado y no debe usarse para estimar tamano de pesos ni VRAM.
- No se documentan idiomas soportados ni longitud de contexto; el evaluado de KL solo cubre WikiText-2 test y Wikipedia en coreano.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento en tool calling o agentes mas alla de la herencia del fine-tune base.
- El model card declara que es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben anotarse en `NOTICE` y las condiciones de la licencia del modelo base deben verificarse por separado.
- Las cifras de rendimiento corresponden a configuraciones concretas (Blackhole p300c, batch 1, MTP desactivado, commits especificos de `tensix-runner` y `tensix-kernels`) y pueden no trasladarse a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tensix-BFP4
- Modelo base BAAI/AREX-2: https://huggingface.co/BAAI/AREX-2
- Modelo base original Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en el model card, no incluido en los datos): https://huggingface.co/Xylolabs/AREX-2-Tensix-BFP4/blob/main/BENCHMARKS.md
