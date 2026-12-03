# yours-research/Pragma-1-2B-WGSL

## Resumen

Pragma-1-2B-WGSL es la cuantizacion 4-bit preempaquetada para WebGPU del modelo Pragma-1-2B, desarrollada por Yours Research. Su objetivo es habilitar inferencia en el cliente, sin servidor, directamente en navegadores y dispositivos moviles, con una huella de pesos inferior a 1 GiB. El modelo base cuenta con 1.54B parametros totales, un vocabulario compactado de 81.920 tokens y una arquitectura hibrida de 24 capas que combina Gated DeltaNet con atencion GQA.

La relevancia de esta release radica en su formato: los pesos se distribuyen en un layout WGSL Q4 (`q4_block32_min_max`) fragmentado en shards de como maximo 128 MiB, de modo que cada tensor cabe en los limites de `maxStorageBufferBindingSize` de WebGPU en moviles y escritorio sin necesidad de reempaquetado en tiempo de ejecucion. El repositorio incluye un `manifest.json` con checksums SHA-256 por fichero y por bloques de 16 MiB, pensado para descargas HTTP Range paralelas hacia OPFS.

El modelo esta orientado a pipelines de voz en tiempo real en navegador, asistentes embebidos y aplicaciones moviles donde no se puede depender de una API remota. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet + GQA, 24 capas, vocabulario compactado de 81.920 tokens |
| Parametros totales | 1.54B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado con contexto de 40.960 tokens en YBI-100 y NIAH hasta 32K) |
| Tipos de cuantizacion | Q4 (`q4_block32_min_max`) en layout WGSL; el modelo base se distribuye en bfloat16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards binarios propietarios (`slab*.part*.bin`) con `manifest.json`, no safetensors ni GGUF; tokenizer y config en JSON/Jinja |

## Arquitectura y entrenamiento

El modelo base Pragma-1-2B emplea una arquitectura hibrida de 24 capas que combina capas Gated DeltaNet (un mecanismo de estado recurrente con compuertas de decaimiento) con capas de atencion GQA. El vocabulario esta compactado a 81.920 tokens, lo que reduce el tamano de la tabla de embeddings y, por extension, la huella de memoria del modelo en dispositivos con recursos limitados. La tabla de embeddings esta atada (tied) a la capa de salida.

Esta release concreta no entrena un modelo nuevo: es una cuantizacion post-entrenamiento a 4 bits con granularidad de bloque de 32 elementos y escala min-max. Los pesos se reorganizan en tres slabs: dos de 428,97 MB para las capas del transformer y uno de 104,86 MB para la tabla de embeddings, mas un fichero auxiliar de 2,19 MB con parametros de normalizacion, estado y decaimiento de DeltaNet y sesgos. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Tool calling y function calling: el repositorio incluye `chat_template.jinja` y configuracion de herramientas; la adherencia a tool calling medida es del 100,0% tanto en Q4 como en BF16.
- Modo de razonamiento adaptativo (thinking mode), con retencion del 75,0% en Q4 frente al 100,0% en BF16.
- Recuperacion de informacion en contexto largo: NIAH al 100% tanto a 4K como a 32K.
- Razonamiento matematico basico y de nivel medio (GSM8K 56,0%, MATH-500 42,0% en Q4).
- Seguimiento de instrucciones estrictas (IFEval strict 64,1% en Q4).
- Inferencia en navegador via WebGPU y en dispositivos moviles, con carga en streaming desde OPFS.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Asistentes de voz en navegador: el modelo puede ejecutarse integramente en el cliente con WebGPU, lo que permite pipelines de voz en tiempo real sin enviar audio a un servidor y sin latencia de red adicional.
- Atencion al cliente embebida en aplicaciones moviles: con una huella de pesos inferior a 1 GiB y shards de 128 MiB, el modelo cabe en el almacenamiento de un telefono y puede cargarse bajo demanda desde OPFS.
- Herramientas de productividad offline: procesamiento de texto y generacion de respuestas en aplicaciones web progresivas que deben funcionar sin conexion.
- Agentes con tool calling en el navegador: la adherencia del 100% a tool calling permite construir agentes que invoquen APIs locales o funciones JavaScript del propio navegador.
- Extraccion y resumen de documentos en cliente: el soporte de NIAH hasta 32K permite procesar documentos largos sin salir del dispositivo, util en entornos con requisitos de privacidad.
- Demos y prototipos de IA generativa: el modelo sirve para validar productos de IA en navegador sin coste de infraestructura de servidor.
- Filtrado y clasificacion de contenido en el edge: al ejecutarse en el dispositivo, puede prefiltrar o clasificar entradas antes de enviarlas a un backend.

## Benchmarks y rendimiento

Resultados publicados en la model card. La suite YBI-100 consta de 2.128 casos con contexto de evaluacion de 40.960 tokens.

| Benchmark | Pragma-1-2B (WGSL Q4) | Pragma-1-2B (BF16) |
|---|---:|---:|
| Tool-Calling Adherence | 100,0% | 100,0% |
| Adaptive Thinking Mode | 75,0% | 100,0% |
| NIAH 4K / 32K | 100% / 100% | 100% / 100% |
| GSM8K | 56,0% | 55,0% |
| MATH-500 | 42,0% | 52,0% |
| MMLU-Pro | 29,0% | 26,0% |
| IFEval (Strict) | 64,1% | 60,3% |
| YBI-100 (global) | 53,58 | 51,41 |

Comparativa YBI-100 frente a otros modelos:

| Modelo | Parametros | BF16 | WGSL Q4 | Retencion Q4 |
|---|---:|---:|---:|---:|
| Pragma-1-2B | 1,54B | 51,41 | 53,58 | 100,00% |
| openbmb/MiniCPM5-2B | 2,52B | 59,03 | 47,60 | 89,41% |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 52,19 | 46,23 | 93,23% |
| google/gemma-4-E2B-it | 5,12B (2,3B ef.) | 44,24 | 43,59 | 99,38% |
| Qwen/Qwen3.5-2B | 2,27B | 49,34 | 41,34 | 92,38% |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,17B | 41,10 | 38,27 | 96,21% |
| HuggingFaceTB/SmolLM3-3B | 3,08B | 38,37 | 32,47 | 94,08% |

## Requisitos de hardware

- VRAM/almacenamiento: 965,00 MB (920,30 MiB) de pesos mas auxiliares; el modelo completo ocupa aproximadamente 1,0 GB en disco.
- Limite de buffer: cada shard es de como maximo 128 MiB para cumplir con `maxStorageBufferBindingSize` de WebGPU en moviles y escritorio.
- GPU de escritorio: cualquier GPU con soporte WebGPU estable (Chrome/Edge en Windows, macOS con Metal, Linux con Vulkan) y al menos 1 GB de memoria de dispositivo disponible.
- GPU moviles: chips con WebGPU habilitado y al menos 1 GB de memoria de dispositivo; el formato esta disenado especificamente para este escenario.
- GPU de servidor: no es el objetivo de esta release; para inferencia en servidor conviene usar los pesos BF16 del modelo base en A100, H100 o RTX 4090 con vLLM o TGI.
- Opciones de despliegue: runtime WebGPU propio de Yours Research con carga desde OPFS; no se proporcionan pesos en GGUF ni safetensors en este repositorio, por lo que llama.cpp, Ollama y vLLM no son aplicables directamente a esta release.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | YBI-100 Q4 | Licencia | Formato navegador |
|---|---:|---|---:|---|---|
| Pragma-1-2B-WGSL | 1,54B | No disponible (evaluado hasta 32K) | 53,58 | Apache 2.0 | WGSL Q4 preempaquetado |
| Qwen3.5-2B | 2,27B | No disponible | 41,34 | No disponible en la informacion | Requiere conversion propia |
| MiniCPM5-2B | 2,52B | No disponible | 47,60 | No disponible en la informacion | Requiere conversion propia |
| SmolLM3-3B | 3,08B | No disponible | 32,47 | No disponible en la informacion | Requiere conversion propia |

La ventaja diferencial de Pragma-1-2B-WGSL no es solo el resultado absoluto en YBI-100, sino la retencion del 100% tras la cuantizacion Q4 y la disponibilidad de un layout listo para WebGPU con checksums y shards compatibles con moviles, algo que los modelos comparables no ofrecen de serie.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- El rendimiento en MMLU-Pro (29,0%) y MATH-500 (42,0%) es bajo en terminos absolutos: no es adecuado para tareas de razonamiento complejo o matematicas avanzadas.
- El modo de razonamiento adaptativo pierde 25 puntos tras la cuantizacion Q4 (75,0% frente a 100,0% en BF16), por lo que las tareas que dependan de thinking mode deben validarse con cuidado.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan mitigaciones especificas.
- El formato de pesos es propietario: no hay safetensors ni GGUF en este repositorio, lo que limita el uso con herramientas estandar. Para `transformers` hay que usar el modelo base BF16.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no estan documentados en la informacion disponible, por lo que conviene revisar la ficha del modelo base antes de desplegar en produccion.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- El numero de descargas (37) y likes (0) sugiere una release reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yours-research/Pragma-1-2B-WGSL
- Modelo base: https://huggingface.co/yours-research/Pragma-1-2B
- Version 4B WebGPU Q4: https://huggingface.co/yours-research/Pragma-1-4B-WGSL
- Demo en navegador: https://pragma.yours.sh
- Benchmarks YBI-100: https://pragma.yours.sh/benchmarks
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
