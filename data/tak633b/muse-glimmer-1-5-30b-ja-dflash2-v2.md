# tak633b/muse-glimmer-1.5-30b-ja-dflash2-v2

## Resumen

Muse-Glimmer-1.5-30B-JA-DFlash-2-v2 es un modelo borrador (*draft model*) de decodificacion especulativa de 5 capas y arquitectura DFlash-2, publicado por tak633b y especializado en japones y generacion de codigo. No es un modelo generativo autonomo: se usa como complemento en la decodificacion especulativa del modelo base `z-lab/Muse-Glimmer-1.5-30B-DFlash-2`, de 30B de parametros, y se integra directamente en Splash 1.9.1 mediante la opcion `--draft-model`.

Su relevancia radica en que la decodificacion especulativa verifica cada token propuesto contra el modelo objetivo, por lo que la aceleracion es matematicamente sin perdidas. El modelo esta alineado con el LoRA japones `tak633b/muse-glimmer-1.5-30b-ja-splash-lora` (Glimmer 1.5 v4) y, segun la model card, mejora las tasas de aceptacion en japones de forma significativa: `k1` pasa del 36,1% al 68,8% y `est_tau` de 1,69 a 2,38 tok/ciclo.

Se distribuye en formato MLX safetensors BF16 con 81 tensores exactos, con licencia Apache 2.0 y soporte de los idiomas japones e ingles. El repositorio ocupa 5,5 GB e incluye pesos de un modelo de 2.772.159.744 parametros segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2, borrador de decodificacion especulativa de 5 capas |
| Parametros totales | 2.772.159.744 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (81 tensores); el draft se ejecuta en BF16, con opcion de draft 4-bit en memoria en ForkMind v1.7 |
| Idiomas soportados | ja, en |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa basado en bloques DFlash-2 con 5 capas, empaquetado como 81 tensores BF16 y compatible de forma directa con la opcion `--draft-model` de Splash 1.9.1. Se alinea con el modelo objetivo `z-lab/Muse-Glimmer-1.5-30B-DFlash-2` y con el LoRA japones v4 (`27/30` en `hard_bench_30`).

Segun la model card, se optimizo sobre 216 trazas o trayectorias de japones y codigo. El proceso de decodificacion especulativa hace que el modelo objetivo verifique cada token generado, por lo que la aceleracion resultante es 100% sin perdidas. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

## Capacidades

- Aceleracion de decodificacion especulativa para el modelo objetivo Muse-Glimmer-1.5-30B, de forma sincronizada con su LoRA japones v4.
- Redaccion de explicaciones tecnicas en japones.
- Generacion de texto empresarial en japones.
- Codigo en Python con instrucciones en japones e ingles.
- Compatibilidad con Splash 1.9.1 y con ForkMind v1.7 (batched DFlash-2 y council multimodelo).
- Soporte de decodificacion concurrente en ForkMind: 4 streams SSE simultaneos con `bs=8` y rollback de KV de 2,8 ms.
- No es un modelo de chat autonomo: no dispone de pipeline, tool calling ni function calling definidos en la informacion disponible.

## Casos de uso

- Redaccion tecnica en japones acelerada: usar el borrador junto al modelo objetivo y su LoRA japones en Splash 1.9.1 para generar explicaciones tecnicas; la model card reporta un aumento del 18,2% en velocidad (`43,9` a `51,9 tok/s`) sin perdida de calidad.
- Documentacion empresarial en japones: generacion de textos de negocio con una mejora del 10,7% (`43,5` a `48,1 tok/s`) respecto al borrador oficial.
- Asistentes de codigo en japones: generacion de codigo Python con instrucciones en japones, con mejora del 6,5% (`104,7` a `111,5 tok/s`).
- Asistentes de codigo en ingles: generacion de codigo Python en ingles, con una mejora del 4,1% (`124,0` a `129,0 tok/s`).
- Despliegue en Apple Silicon: ejecucion local en Mac con chip Apple M5 Max mediante MLX y Splash 1.9.1.
- Inferencia concurrente con ForkMind v1.7: hasta 4 flujos SSE simultaneos con decodificacion agrupada (118,3 tok/s a `bs=8`) y un rollback de KV de 2,8 ms.
- Council multimodelo en ForkMind: combinacion `Glimmer ×3` junto a un juez `Neutrino-2` de 4,84 GB, con un resultado de 14/15 (93,3%) en Logic, Math y Python Exec, y 3,64 s por pregunta.
- Evaluacion de despliegues borde: perfilar latencia y throughput en Mac antes de mover cargas de trabajo de codigo o texto japones a entornos locales.

## Benchmarks y rendimiento

| Carga de trabajo | DFlash-2 INT4 oficial | ja-dflash2-v2 (este modelo) | Mejora sin perdidas |
|---|---:|---:|---:|
| Explicacion tecnica en japones | 43,9 tok/s | 51,9 tok/s | +18,2% (+8,0 tok/s) |
| Texto empresarial en japones | 43,5 tok/s | 48,1 tok/s | +10,7% (+4,6 tok/s) |
| Codigo Python con japones | 104,7 tok/s | 111,5 tok/s | +6,5% (+6,8 tok/s) |
| Codigo Python en ingles | 124,0 tok/s | 129,0 tok/s | +4,1% (+5,0 tok/s) |

Aceptacion offline del borrador (validacion, `block_size=16`):

| Tarea | k1 | est_tau |
|---|---:|---:|
| Japones | 68,8% (oficial: 36,1%) | 2,38 tok/ciclo (oficial: 1,69) |
| Codigo | 94,4% | 10,11 tok/ciclo (oficial: 8,25) |

Resultados con ForkMind v1.7 en Apple Silicon:

| Escenario | Resultado |
|---|---:|
| Decodificacion de codigo en modo solo | 166-263 tok/s |
| DFlash-2 agrupado a 4 vias | 118,3 tok/s (bs=8, rollback KV de 2,8 ms) |
| Council Glimmer ×3 + Neutrino-2 | 14/15 (93,3%) en Logic, Math y Python Exec; 3,64 s por pregunta; 1,73× mas rapido que la nube |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 5,5 GB en MLX safetensors BF16.
- GPU recomendadas: no disponible. La model card solo documenta ejecucion en Apple Silicon (Apple M5 Max).
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: Splash 1.9.1 (`splash serve`), ForkMind v1.7 y ejecucion mediante MLX.
- Latencia y throughput estimados: 51,9 tok/s en explicacion tecnica japonesa, 48,1 tok/s en texto empresarial, 111,5 tok/s en codigo japon, 129,0 tok/s en codigo ingles; y 166-263 tok/s en ForkMind solo, con 118,3 tok/s en batched DFlash-2.
- Configuracion de ejemplo: `--language-only`, `--kv-format q4_gs32_zpf16` y draft 4-bit en memoria en ForkMind.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---:|---|---|---|
| `tak633b/muse-glimmer-1.5-30b-ja-dflash2-v2` | Borrador DFlash-2 de 5 capas | 2,77B | no disponible | Hasta +18,2% en japones | Apache 2.0 |
| `z-lab/Muse-Glimmer-1.5-30B-DFlash-2` | Borrador oficial | no disponible | no disponible | Base de comparacion (k1 japones 36,1%) | no disponible |
| `tak633b/muse-glimmer-1.5-30b-ja-splash-lora` | LoRA del modelo objetivo | no disponible | no disponible | 27/30 en `hard_bench_30` | no disponible |
| `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` | Modelo objetivo cuantizado | 30B (familia) | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros borradores comparables (por ejemplo, de la familia EAGLE o Medusa) en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo funciona integrado con el modelo objetivo Muse-Glimmer-1.5-30B y, segun la model card, esta alineado con un LoRA japones concreto (v4).
- La aceleracion es sin perdidas solo bajo speculative decoding: la calidad final depende integramente del modelo objetivo y de su LoRA.
- Contexto maximo no documentado, lo que impide fijar garantias de rendimiento en prompts muy largos.
- Solo cubre japones e ingles; no hay validacion para otros idiomas.
- La model card no reporta sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El repositorio ocupa 5,5 GB, lo que implica requisitos de memoria y almacenamiento no triviales para ejecucion local en Apple Silicon.
- Las cifras de rendimiento proceden de una unica configuracion de hardware (Apple M5 Max) y de versiones concretas de Splash 1.9.1 y ForkMind v1.7; la extrapolacion a otras plataformas no esta verificada.
- No se documenta soporte para GPU CUDA, vLLM, TGI ni llama.cpp en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos y LoRA del modelo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tak633b/muse-glimmer-1.5-30b-ja-dflash2-v2
- Modelo base: https://huggingface.co/z-lab/Muse-Glimmer-1.5-30B-DFlash-2
- LoRA japones v4: https://huggingface.co/tak633b/muse-glimmer-1.5-30b-ja-splash-lora
- Adaptador Engram complementario: https://huggingface.co/tak633b/forkmind-qwen4-ple-engram-glimmer15
- Repositorio ForkMind: https://github.com/tak633b/forkmind
- Modelo objetivo cuantizado MLX 4-bit: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
