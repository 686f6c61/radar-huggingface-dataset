# Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP

## Resumen

`Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP` es una cuantizacion del modelo base `Qwen/Qwen2.5-7B-Instruct-1M` realizada por Xylolabs y empaquetada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura transformer densa de 7B parametros del original, pero sus pesos se almacenan en formato de bloque en coma flotante (block floating point) con tiles empaquetados de 32x32 (`tensix_pack.json`, `quant4.json`), de modo que puedan cargarse directamente con el runtime `tensix-runner` o desempaquetarse a BF16 mediante `tensix-bfp-gptq`.

La variante BFP4 aplica cuantizacion `bfloat4_b` a las capas MLP y `bfloat8_b` a la atencion, manteniendo el resto en bf16. Segun la model card, el paquete ocupa 6,269 GB y presenta una divergencia media de KL de 0,03451 frente al modelo BF16, medida sobre 16.184 posiciones de texto en ingles y coreano. La relevancia de esta ficha reside en que es un ejemplo de cuantizacion orientada a hardware no GPU, con metricas de rendimiento y consumo energetico medidas sobre un chip Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct-1M) |
| Parametros totales | 7B (modelo base); recuento exacto no disponible |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens (segun el nombre del modelo base) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion, resto bf16) y BFP8 (`bfloat8_b` en atencion y MLP, resto bf16) |
| Idiomas soportados | Ingles (etiqueta `en`); el modelo base Qwen2.5 soporta multiples idiomas, pero la model card solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix 32x32 (`tensix_pack.json`, `quant4.json`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint `Qwen/Qwen2.5-7B-Instruct-1M`, un transformer denso de 7.000 millones de parametros con ventana de contexto de 1M tokens. No se ha reentrenado: Xylolabs aplica cuantizacion de bloque en coma flotante (BFP) con tiles de 32x32 adaptados al formato nativo de las NPU Tensix, y empaqueta los pesos para su carga directa por `tensix-runner` (version 0.2.0 o superior, con Dual-Chunk Attention).

La innovacion tecnica principal es el esquema de cuantizacion asimetrico por capas: en la variante BFP4 las capas MLP usan `bfloat4_b` mientras que la atencion permanece en `bfloat8_b`, una eleccion que reduce el impacto en calidad de las proyecciones de atencion. La model card reporta una KL media frente a BF16 de 0,03451 para BFP4 y 0,00154 para BFP8, evaluada sobre 16.184 posiciones de WikiText-2 y Wikipedia en coreano. No se detallan datos de entrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 1M tokens (heredado del modelo base).
- Razonamiento, codigo y matematicas segun las capacidades del Qwen2.5-7B-Instruct-1M original.
- Soporte de conversacion multi-turno en formato instruct.
- Ejecucion en NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner`.
- Desempaquetado a BF16 para uso en otros entornos mediante `tensix-bfp-gptq`.
- Capacidades de tool calling y modo thinking: no disponibles en la informacion proporcionada para esta cuantizacion concreta.

## Casos de uso

- Inferencia en hardware Tenstorrent: el modelo esta empaquetado en tiles 32x32 para cargarse directamente en NPU Tensix con `tensix-runner`, lo que permite desplegar un LLM de 7B en un chip Blackhole p300c con 75,9 W de consumo.
- Procesamiento de documentos largos: la ventana de 1M tokens del modelo base permite resumir o consultar libros completos, expedientes o bases de codigo extensas en una sola pasada.
- Despliegue en entornos con restricciones energeticas: con 1,273 J/token medidos en BFP4 sobre Blackhole, es adecuado para servidores o dispositivos donde el consumo por token es un criterio de seleccion.
- Evaluacion de cuantizacion: la disponibilidad de metricas KL frente a BF16 y de dos variantes (BFP4 y BFP8) permite comparar el compromiso calidad/tamano en pipelines de investigacion.
- Generacion de codigo y asistencia tecnica en ingles: el modelo base Qwen2.5-7B-Instruct-1M rinde bien en tareas de programacion, y la cuantizacion BFP4 preserva la atencion en bfloat8_b para minimizar la degradacion.
- Prototipado de agentes conversacionales: el formato instruct y el contexto largo facilitan conversaciones multi-turno con historial extenso en entornos de desarrollo sobre Tensix.
- Benchmarking de kernels: el repositorio incluye mediciones de pp512 y tg128 que sirven como referencia para validar implementaciones de `tensix-kernels`.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (QuietBox 2, `tensix-runner` del 2026-12-21, decodificacion trazada de un solo usuario, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia | Energia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.309,19 | 59,07 | 54,72 | 59,61 | 75,9 W | 1,273 J/tok |
| `bfp4-packed/` | 2 | 7.087,96 | 77,72 | 70,91 | - | - | - |

Metricas de calidad (KL media frente a BF16 sobre 16.184 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, resto bf16 | 6,269 | 0,03451 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto bf16 | 9,121 | 0,00154 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 6,269 GB empaquetados en BFP4 y 9,121 GB en BFP8. El repositorio completo ocupa 13,2 GB.
- GPU recomendadas: no aplica directamente; los pesos estan empaquetados para NPU Tensix. Para uso en GPU seria necesario desempaquetar a BF16 con `tensix-bfp-gptq`.
- Hardware objetivo: NPU Tenstorrent Blackhole p300c (mediciones disponibles) y, segun las etiquetas, arquitectura Tensix en general (Wormhole incluido en las menciones de marca).
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior (Dual-Chunk Attention) para carga directa; `tensix-bfp-gptq` para desempaquetar a BF16. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 59,07 tok/s en tg128 con un chip y 77,72 tok/s con dos chips en BFP4; 4.309,19 tok/s en pp512 con un chip y 7.087,96 tok/s con dos. Consumo de 75,9 W y 1,273 J/token con un chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M Tensix BFP4 (este) | 7B | 1M | Tensix BFP4, 6,269 GB | Apache 2.0 | Hugging Face, 43 descargas |
| Xylolabs Qwen2.5-7B-Instruct-1M Tensix BFP8 | 7B | 1M | Tensix BFP8, 9,121 GB | Apache 2.0 | Misma familia, KL 0,00154 |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | BF16, GPU/CPU | Apache 2.0 | Hugging Face oficial |
| Qwen2.5-7B-Instruct (sin 1M) | 7B | 128K | BF16 | Apache 2.0 | Hugging Face oficial |

La comparativa con modelos de otros fabricantes en el mismo rango (por ejemplo, Llama 3.1 8B o Mistral 7B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,03451 frente a BF16, mayor que la de BFP8 (0,00154); en tareas sensibles a precision puede ser preferible BFP8.
- La model card declara unicamente ingles como idioma, aunque la evaluacion KL incluye texto en coreano; el soporte multilingue real de esta cuantizacion no esta verificado.
- Los pesos estan empaquetados en tiles Tensix 32x32 y no son cargables directamente por transformers, vLLM o llama.cpp sin desempaquetado previo.
- Requiere `tensix-runner` v0.2.0 o superior; versiones anteriores no soportan Dual-Chunk Attention.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; son los heredados del modelo base Qwen2.5-7B-Instruct-1M.
- Licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se documentan en `NOTICE` y deben revisarse.
- El recuento de parametros de la plataforma no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
