# Xylolabs/Qwen3.5-9B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-9B-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.5-9B (desarrollado por Alibaba Qwen) preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix. El repositorio publica los pesos en dos formatos de bloque en coma flotante propios del hardware Tensix: `bfloat4_b` (carpeta `bfp4-packed/`) y `bfloat8_b` (carpeta `bfp8-packed/`), almacenados como tiles Tensix en lugar de tensores estandar.

El objetivo es permitir la inferencia del modelo base de 9B de parametros en chips Tenstorrent (Blackhole, Wormhole) mediante el stack `tt-metal`/`ttnn` y la herramienta `tensix-runner`. Segun la model card, la cuantizacion a `bfloat4_b` reduce el tamano empaquetado a 9,374 GB con una divergencia media KL de 0,03473 frente a BF16, mientras que `bfloat8_b` ocupa 12,833 GB con KL de 0,00074.

Su relevancia es acotada pero especifica: no es un modelo nuevo ni un checkpoint para GPU convencional, sino un artefacto de despliegue para el ecosistema Tenstorrent, con mediciones de rendimiento reales sobre Blackhole p300c (hasta 124,11 tok/s de generacion en TP4 y 5.667 tok/s de prefill en TP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion, capas DeltaNet y MLP (segun la model card); cuantizacion por bloques Tensix |
| Parametros totales | 9B (heredados del modelo base Qwen/Qwen3.5-9B; no verificado en este repo) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8), block floating point en tiles Tensix; resto de tensores en BF16/FP32 |
| Idiomas soportados | no disponibles (la evaluacion KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); no GGUF ni safetensors estandar de PyTorch |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer de 9B de parametros que, segun la model card de esta cuantizacion, incluye bloques de atencion, capas DeltaNet y MLP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, ya que la ficha se centra exclusivamente en el proceso de cuantizacion.

La innovacion tecnica de este repositorio es el esquema de cuantizacion block floating point para Tensix: los tensores de atencion, DeltaNet y MLP se convierten a `bfloat4_b` o `bfloat8_b` y se almacenan como tiles nativos del acelerador, mientras que el resto de tensores permanecen en BF16/FP32. El pipeline se apoya en `tensix-bfp-gptq` (herramienta de cuantizacion GPTQ adaptada a BFP) y `tensix-runner` para la ejecucion. La evaluacion de fidelidad se realizo con divergencia KL sobre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-9B.
- Procesamiento image-text-to-text: el pipeline declarado es `image-text-to-text`, por lo que el modelo base admite entrada de imagenes junto con texto.
- Capacidades multilingues del modelo base (la evaluacion de cuantizacion cubre ingles y coreano; no se detalla la lista completa de idiomas).
- Ejecucion en aceleradores Tenstorrent Tensix mediante `ttnn`/`tt-metal`, con soporte de tensor parallelism (TP2 y TP4).
- Decodificacion greedy verificada: coincidencia 32/32 tokens con Transformers en 1, 2 y 4 chips.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: el caso principal es servir Qwen3.5-9B en un TT-QuietBox 2 o en configuraciones de 1, 2 o 4 chips, usando `tensix-runner` con los tiles BFP4 o BFP8 ya empaquetados. Es adecuado porque los pesos estan preformateados para el acelerador y se evita la conversion en tiempo de carga.
- Inferencia de bajo consumo energetico: con 74,3 W y 1,214 J/token en un chip Blackhole para `bfp4-packed/`, el modelo encaja en escenarios donde la eficiencia energetica por token es un requisito, como despliegues en el borde o centros de datos con restricciones de potencia.
- Servicio de chat multimodal en ingles y coreano: el pipeline image-text-to-text y la evaluacion KL sobre ambos idiomas lo hacen apto para asistentes que reciben imagenes y texto en esos idiomas, siempre que se valide la calidad tras la cuantizacion BFP4.
- Experimentacion con cuantizacion block floating point: investigadores que estudien el impacto de BFP4/BFP8 en modelos de 9B pueden usar las dos carpetas como referencia, comparando KL (0,03473 frente a 0,00074) y throughput (60,48 frente a 41,37 tok/s en un chip).
- Prototipado de tensor parallelism en Tensix: las mediciones con TP2 (83,41 tok/s en tg128 d=0) y TP4 (124,11 tok/s) permiten evaluar escalado multi-chip antes de pasar a modelos mayores.
- Evaluacion de fidelidad de decodificacion: el repositorio documenta coincidencia greedy 32/32 con Transformers, lo que sirve como test de regresion para pipelines de cuantizacion en hardware Tenstorrent.
- Integracion en pipelines de investigacion con `tensix-bfp-gptq`: la utilidad `python -m tensix_bfp.packed unpack` permite recuperar los pesos en BF16 para analisis offline o para reempaquetar con otras configuraciones.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre Tenstorrent Blackhole p300c (180 W TDP/chip, relojes de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| `bfp8-packed/` | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| `bfp4-packed/` | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| `bfp4-packed/` | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |

Fidelidad de la cuantizacion:

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 9,374 | 0,03473 |
| `bfp8-packed/` | 12,833 | 0,00074 |

La KL se calcula sobre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat. En 1 chip (`tensix-runner ce67aea`), las capas 0, 16 y 31 alcanzan PCC >= 0,999994 y la decodificacion greedy coincide con Transformers en 32/32 tokens para ambas carpetas. En TP4 (`c8ea506`), la version trazada coincide con eager en 32/32 tokens. En TP2 (`f80b900`), la decodificacion greedy coincide con Transformers en 32/32 tokens con PCC >= 0,999993. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea.

## Requisitos de hardware

- VRAM equivalente: no aplica en el sentido habitual; el modelo se ejecuta en memoria del acelerador Tensix. El tamano empaquetado es de 9,374 GB (`bfp4-packed/`) o 12,833 GB (`bfp8-packed/`).
- Hardware objetivo: Tenstorrent Blackhole p300c (mediciones publicadas); la model card menciona tambien Wormhole como marca del ecosistema, aunque no aporta mediciones sobre el.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4), con coincidencia greedy 32/32 frente a Transformers en las tres.
- GPU consumer: no soportado de forma nativa; los pesos estan en tiles Tensix y requieren `tensix-runner` o desempaquetado previo a BF16 con `tensix_bfp.packed unpack` para su uso en otro hardware.
- Opciones de despliegue: `tensix-runner` (version `ce67aea` o posterior) sobre `ttnn 0.83.0` y `tt-metal`; descarga con `hf download Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix --include "bfp4-packed/*"`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 de 3.038,46 tok/s en 1 chip y 5.667,33 tok/s en TP4 (`bfp4-packed/`); decode tg128 de 60,48 tok/s en 1 chip y 124,11 tok/s en TP4. Energia de 1,214 J/token en 1 chip con BFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tensix-BFP4 | 9B | no disponible | Tiles Tensix BFP4/BFP8 para Tenstorrent | Apache 2.0 | Hugging Face (95 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Safetensors BF16 para GPU/CPU | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF/AWQ de Qwen3.5-9B | 9B | no disponible | GGUF, AWQ, GPTQ para GPU consumer | Apache 2.0 (heredada) | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a formatos de cuantizacion habituales; no se dispone de datos de benchmarks de tarea para comparar rendimiento entre alternativas. La diferencia clave frente al modelo base es el formato de pesos y el hardware objetivo, no la arquitectura ni el tamano.

## Limitaciones y advertencias

- Los pesos estan en tiles Tensix propietarios: no se pueden cargar directamente con `transformers` estandar ni con servidores de inferencia para GPU sin desempaquetar a BF16.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03473 frente a BF16, muy superior a la de BFP8 (0,00074); en tareas sensibles a precision conviene validar BFP8 o el modelo base.
- La evaluacion de fidelidad cubre solo 16.312 posiciones en ingles y coreano; no hay datos de calidad en otros idiomas ni en tareas de razonamiento o codigo.
- No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no se puede cuantificar la perdida de calidad en tareas concretas.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 se hereda del modelo base; las modificaciones se documentan en `NOTICE`.
- El numero de descargas (95) y de likes (0) indica una adopcion muy limitada; no hay evidencia de uso en produccion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; si se necesitan esas capacidades hay que verificar el modelo base Qwen/Qwen3.5-9B.
- El recuento de parametros de 9B procede del nombre del modelo base y no esta verificado en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia: `LICENSE` y `NOTICE` dentro del repositorio de Hugging Face
