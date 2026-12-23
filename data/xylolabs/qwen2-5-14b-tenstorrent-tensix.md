# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix es una version cuantizada de Qwen/Qwen2.5-14B, publicada por Xylolabs, empaquetada en tiles Tensix y optimizada para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo mantiene la arquitectura original de Qwen2.5-14B (transformer denso de 14.000 millones de parametros) pero los pesos se reorganizan y cuantizan en formatos block-floating-point propietarios (`bfloat4_b` y `bfloat8_b`) para ejecutarse mediante el stack `tt-metal`/`ttnn` y el runner `tensix-runner`.

La relevancia de esta publicacion radica en que ofrece una via practica para desplegar un LLM de 14B en hardware no-GPU con consumo energetico contenido: la model card reporta hasta 46 tok/s sostenidos en 4 chips Blackhole con 219 W y 4,7 J/token. Se distribuye en dos variantes empaquetadas (BFP4 y BFP8) con fidelidad documentada frente a BF16 mediante KL divergence, lo que permite elegir el compromiso entre tamano y precision.

El modelo es un modelo base de completado de texto (no instruct), con licencia Apache 2.0 heredada de Qwen2.5, y esta orientado a desarrolladores que trabajan con el ecosistema Tenstorrent o que quieren evaluar inferencia de LLMs en NPUs de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-14B) |
| Parametros totales | 14.000 millones (modelo base Qwen2.5-14B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` (dos variantes: BFP4 y BFP8) |
| Idiomas soportados | Ingles (segun tag `language: [en]`; el modelo base Qwen2.5 es multilingue, pero esta ficha declara solo ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en safetensors (`bfp4-packed/`, `bfp8-packed/`) |

Datos adicionales de las variantes:

| Variante | Precision | Tamano empaquetado (GB) | Mean KL a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | MLP gate/up `bfloat4_b`; attention y MLP down `bfloat8_b`; resto `bf16` | 13,764 | 0,08835 |
| Xylolabs BFP8 (`bfp8-packed/`) | Attention y MLP `bfloat8_b`; resto `bf16` | 17,161 | 0,00178 |

La KL se calcula sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. Tamano total del repositorio: 27,8 GB.

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen2.5-14B de Alibaba, un transformer denso de 14.000 millones de parametros. Xylolabs no reentrena el modelo: aplica un proceso de cuantizacion block-floating-point orientado a Tensix (el formato `bfloat4_b`/`bfloat8_b` agrupa bloques de pesos con un exponente compartido), y reempaqueta los tensores en tiles nativos del NPU. La model card menciona `tensix-bfp-gptq` como herramienta de cuantizacion y desempaquetado, lo que sugiere una variante de GPTQ adaptada a BFP.

No se proporcionan datos sobre el dataset de entrenamiento original de Qwen2.5-14B (numero de tokens, composicion, RLHF/DPO) en la informacion disponible; esos detalles corresponden a la model card del modelo base. La innovacion tecnica destacable de esta publicacion es el formato de tiles Tensix con una precision por carpeta y la verificacion de fidelidad frente a BF16 (KL de 0,00178 en BFP8 y 0,08835 en BFP4), ademas de la coincidencia greedy-32 con `transformers` (32/32) en 1, 2 y 4 chips, con PCC minimo por capa >= 0,999977.

## Capacidades

- Generacion de texto y completado de texto (modelo base, no instruct; no esta ajustado para seguir instrucciones).
- Razonamiento y conocimiento general heredados de Qwen2.5-14B.
- Generacion de codigo y matematicas (capacidades del modelo base; no se documentan benchmarks en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base Qwen2.5 lo soporta en su variante instruct, pero esta es la version base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la ficha declara solo ingles; el modelo base Qwen2.5 es multilingue, pero no se garantiza en esta cuantizacion.
- Capacidades especiales: ejecucion en NPUs Tenstorrent (Wormhole, Blackhole) mediante `tt-metal`/`ttnn`/`tt-forge`; dos niveles de precision (BFP4/BFP8); decodificacion trazada simple (MTP desactivado en los benchmarks).

## Casos de uso

- Inferencia de LLM en NPUs Tenstorrent: el modelo esta empaquetado en tiles Tensix y se ejecuta con `tensix-runner` sobre Wormhole o Blackhole; es adecuado para equipos que quieren servir un 14B sin GPU, con consumo de 70-225 W segun numero de chips.
- Despliegue en entornos con restricciones energeticas: con 2,669 J/token en 1 chip Blackhole (BFP4) y 4,739 J/token en 4 chips, encaja en escenarios donde el coste energetico por token es un criterio de seleccion.
- Evaluacion de cuantizacion BFP4 frente a BFP8: la model card ofrece KL divergence y metricas de rendimiento para ambas variantes, lo que permite decidir el compromiso precision/tamano (13,764 GB frente a 17,161 GB) en un pipeline de experimentacion.
- Completado de texto en aplicaciones de generacion asistida: al ser un modelo base, se usa para autocompletado, continuacion de documentos o generacion de texto sin instrucciones, integrado via API o CLI del runner.
- Prototipado de pipelines de inferencia en hardware abierto: util para investigadores que comparan throughput de decode (27,59 tok/s en 1 chip, 43,27 tok/s en 4 chips en BFP4) frente a GPUs en tareas de generacion de texto.
- Fine-tuning o adaptacion posterior: el modelo se puede desempaquetar a BF16 con `tensix-bfp-gptq` y reutilizar como punto de partida en flujos de ajuste, aunque el objetivo principal de la publicacion es la inferencia en Tensix.
- Benchmarking de stacks `tt-metal`/`ttnn`: sirve como caso de prueba reproducible (greedy-32 coincide 32/32 con `transformers`) para validar versiones del stack y configuraciones TP2/TP4.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decode trazado simple (MTP off), TT-NN 0.83.0, limite de placa p300c de 180 W:

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.151,12 | 27,59 | 26,11 | 28,23 | 75,4 | 2,669 |
| `bfp4-packed/` | 2 | 824,14 | 36,73 | 33,38 | 37,55 | 122,2 | 3,255 |
| `bfp4-packed/` | 4 | 4.324,86 | 43,27 | 39,12 | 46,23 | 219,1 | 4,739 |
| `bfp8-packed/` | 1 | 2.144,01 | 24,17 | 22,57 | 24,22 | 70,5 | 2,913 |
| `bfp8-packed/` | 2 | 819,49 | 32,93 | 30,16 | 33,65 | 127,3 | 3,783 |
| `bfp8-packed/` | 4 | 3.697,36 | 42,02 | 37,83 | 42,92 | 225,4 | 5,252 |

Fidelidad frente a BF16: KL media de 0,08835 (BFP4) y 0,00178 (BFP8) sobre 8.184 posiciones; greedy-32 coincide 32/32 con `transformers` en 1, 2 y 4 chips, con PCC minimo por capa >= 0,999977.

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (no GPU). Los benchmarks se realizaron en Blackhole p300c (limite de placa 180 W) en configuraciones de 1, 2 y 4 chips.
- VRAM estimada: no aplica (no es GPU); el peso empaquetado es de 13,764 GB (BFP4) y 17,161 GB (BFP8) por instancia, distribuido entre chips en TP2/TP4.
- GPUs recomendadas: no disponible; el modelo esta empaquetado en tiles Tensix y no se documenta ejecucion en GPU.
- Cabe en GPU consumer: no disponible; el formato de pesos es especifico de Tensix, aunque se puede desempaquetar a BF16 con `tensix-bfp-gptq` para su uso en otros entornos.
- Opciones de despliegue: `tensix-runner` (CLI) sobre `tt-metal`/`ttnn`; descarga selectiva por carpeta con `hf download --include "bfp8-packed/*"`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en 1 chip Blackhole, decode de 24,17-27,59 tok/s (tg128) y prefill de ~2.144-2.151 tok/s (pp512); en 4 chips, decode de 42,02-43,27 tok/s y prefill de 3.697-4.325 tok/s.
- Consumo: 70,5-75,4 W en 1 chip, 122,2-127,3 W en 2 chips y 219,1-225,4 W en 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Tenstorrent-Tensix (BFP4/BFP8) | 14B | no disponible | 24-46 tok/s decode en Blackhole (1-4 chips); KL 0,00178-0,08835 a BF16 | Apache 2.0 | Hugging Face (44 descargas, 0 likes) |
| Qwen/Qwen2.5-14B (BF16 original) | 14B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-14B (GPTQ/AWQ/GGUF) | 14B | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |

La comparativa se limita a la relacion con el modelo base y con cuantizaciones genericas, ya que la informacion proporcionada no incluye benchmarks de modelos rivales. La model card menciona un archivo `BENCHMARKS.md` con "rivals", pero su contenido no esta disponible en esta ficha.

## Limitaciones y advertencias

- Es un modelo base (no instruct): no sigue instrucciones de forma fiable; para tareas conversacionales o de agentes requiere ajuste o el uso de la variante instruct de Qwen2.5.
- La ficha declara solo ingles; el multilingueismo del modelo base Qwen2.5 no esta garantizado tras la cuantizacion (la KL se midio tambien en Wikipedia en coreano, pero no se documenta calidad por idioma).
- La cuantizacion BFP4 introduce una degradacion medible (KL 0,08835 frente a 0,00178 en BFP8); para tareas sensibles a la precision conviene BFP8.
- Riesgo de alucinacion: inherente a los LLM de 14B; no se documentan mitigaciones especificas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe mantener el aviso de licencia y las modificaciones anotadas en `NOTICE`; se requiere citar Qwen2.5.
- Dependencia de hardware y stack: el modelo solo se ejecuta en NPUs Tenstorrent con `tt-metal`/`ttnn` y `tensix-runner`; no hay soporte documentado para GPU ni para frameworks estandar.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Los benchmarks se realizaron con MTP desactivado y batch 1; el rendimiento en produccion con batching o MTP puede diferir y no esta documentado.
- Repositorio con muy poca adopcion (44 descargas, 0 likes) y creado en noviembre de 2026; no hay evidencia de mantenimiento a largo plazo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face (contenido no disponible en esta ficha)
