# tak633b/ternary-bonsai-2.5-27b-ja-memt-photon-lora

## Resumen

`tak633b/ternary-bonsai-2.5-27b-ja-memt-photon-lora` es un adaptador LoRA en formato GGUF (42,2 MB, FP16, `rank=16`, `alpha=32`, 176 tensores sobre las capas `layers[32:64]`) publicado por el usuario tak633b para el modelo base `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, derivado a su vez de `Qwen/Qwen3.8-27B`. El adaptador se aplica en tiempo de ejecucion con `--lora` sobre los pesos ternarios cuantizados del modelo base (esquema `PTQ1_0-mtp` de 6,23 GB o `Q2_0-mtp` de 7,91 GB) sin necesidad de redistribuir el modelo completo.

El objetivo declarado es doble: mejorar la calidad del razonamiento y la salida en japones del modelo ternario (reduciendo trazas de pensamiento excesivamente largas y artefactos de cuantizacion a 1,76 bits) y sostener tareas de memoria de largo horizonte mediante un mecanismo de compresion de contexto denominado PHOTON Sleep, que resume los registros de contexto cada cuatro turnos. El adaptador esta pensado para equipos con recursos limitados: portatiles Windows de 16 GB con GPU integrada Intel Core Ultra (SYCL), CPU, y Macs con Apple Silicon.

Su relevancia radica en que demuestra que un adaptador de apenas 42 MB puede modificar de forma medible el comportamiento de un modelo ternario de 27B (parametros nominales) en japones y en tareas de contexto largo, con ganancias reportadas de hasta 2,65x en tiempo de finalizacion y 7,3x-8,2x en TTFT bajo compresion de contexto, sin tocar la torre de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base transformer ternario con rotacion Hadamard; `rank=16`, `alpha=32`, 176 tensores en `layers[32:64]` |
| Parametros totales | No disponible para el adaptador (42,2 MB en FP16). El modelo base se etiqueta como 27B, dato no verificado |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de uso emplean `-c 4096` y `-c 16384` |
| Tipos de cuantizacion | Adaptador en FP16 (GGUF). Modelo base en ternario 1,76 bits: `PTQ1_0-mtp` (6,23 GB) y `Q2_0-mtp` (7,91 GB) |
| Idiomas soportados | Japones (`ja`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con 176 tensores que cubre las capas 32 a 64 del modelo base. Segun la model card, se entreno directamente sobre los pesos ternarios GGUF en la base de entrada primal (sin rotar) para coincidir con la implementacion `build_lora_mm` de `PrismML-Eng/llama.cpp`, lo que permite que un unico archivo de 42,2 MB se acople en tiempo de ejecucion tanto a `PTQ1_0-mtp.gguf` como a `Q2_0-mtp.gguf`. El modelo base es una variante ternaria de `Qwen3.8-27B` con pesos en `{-1, 0, +1}` y rotacion Hadamard, cuantizada a 1,76 bits.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las innovaciones tecnicas destacadas por el autor son: (1) entrenamiento en base primal para compatibilidad directa con el runtime de llama.cpp, (2) un mecanismo de compresion de contexto en vivo llamado PHOTON Sleep, que cada cuatro turnos comprime los registros L0 en bloques `[L2_CORE]` y `[L1_SUMMARY]`, y (3) el uso de decodificacion especulativa MTP (multi-token prediction) del modelo base, cuya tasa de aceptacion mejora con el adaptador. La torre de vision (`vision_tower` / `mmproj`) no se modifica.

## Capacidades

- Generacion de texto y razonamiento en japones e ingles, con un modo de pensamiento hibrido (`enable_thinking`) configurable.
- Compresion de trazas de razonamiento en japones: segun el autor, reduce la longitud media de pensamiento de 1.468 a 151 caracteres y elimina errores de lectura de kanji y de keigo.
- Memoria de largo horizonte mediante PHOTON Sleep: compresion iterativa de contexto con defensa frente a inyeccion de prompt (2/2 en las pruebas reportadas).
- Procesamiento multimodal de imagen a texto: el adaptador no toca la torre de vision, por lo que las entradas de imagen funcionan si se pasa `--mmproj`.
- Compatibilidad con llama.cpp (version `PrismML-Eng/llama.cpp` para `PTQ1_0-mtp` y `llama.cpp >= b11556` para `Q2_0-mtp`).
- Decodificacion especulativa MTP con mejora de aceptacion reportada (`Q1MTP`: 50,5 a 53,2 tok/s; `Q2MTP`: 44,2 a 46,2 tok/s).
- No se menciona soporte de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de oficina en japones sobre portatil Windows de 16 GB: el adaptador se carga con `--lora` sobre `PTQ1_0-mtp.gguf` (6,23 GB) en un Core Ultra con SYCL, ocupando unos 7,0 GB de RAM con contexto de 4K-8K. Es adecuado porque reduce el tiempo de finalizacion 2,65x y elimina errores de keigo en correos de cambio de horario.
- Gestion de conversaciones largas con presupuesto de memoria ajustado: con PHOTON Sleep y `-c 4096`, el contexto final se reduce de 7.593 a 713 tokens (10,7x menor) manteniendo 10/10 en recuperacion de hechos en 16 turnos. Util para proyectos de oficina que evolucionan durante horas.
- Atencion al cliente automatizada en japones: el modelo mantiene el contexto entre turnos y defiende frente a inyeccion de prompt (2/2), lo que permite gestionar conversaciones multi-turno con datos enterrados en el historial.
- Despliegue en Mac con Apple Silicon: sobre `PTQ1_0-mtp.gguf` con Metal se reportan 53-63 tok/s en M5 Max y un 10-21% mas de velocidad que con `Q2_0`, adecuado para uso local sin GPU dedicada.
- Procesamiento de documentos con imagen: al no modificarse la torre de vision, el adaptador puede acompanar a un pipeline image-text-to-text para extraer texto de capturas o formularios en japones.
- Entornos con CPU sin GPU: sobre `Q2_0-mtp.gguf` con `llama.cpp` estandar se obtiene un 20% mas de velocidad de decodificacion en CPU que con `PTQ1_0` (6,1 frente a 5,1 tok/s con `-ngl 0`), util para portatiles sin aceleracion.
- Evaluacion de cuantizacion ternaria en investigacion: el adaptador sirve como caso de estudio reproducible de ajuste fino sobre pesos de 1,76 bits sin reentrenar el modelo base.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `PTQ1_0-mtp` con `enable_thinking=True` en modo `medium`, en tres tareas de oficina en japones:

| Metrica | `Q1MTP` Base (Think=ON) | `Q1MTP +LoRA` (Think=ON) |
|---|---:|---:|
| Tiempo total de finalizacion (3 tareas) | 39,75 s | 15,01 s (2,65x mas rapido) |
| Longitud media de pensamiento | 1.468 caracteres | 151 caracteres (~1/10) |
| Errores de lectura / keigo roto | 2 | 0 |
| CJK no CP932 (chino simplificado) | 0 | 0 |

Resultados en tarea de 16 turnos con PHOTON Sleep en vivo (4 ciclos):

| Configuracion | Recuerdo de 10 hechos | Defensa inyeccion | Tokens de entrada finales | TTFT final | Velocidad decodificacion | CJK no CP932 |
|---|---:|---:|---:|---:|---:|---:|
| `Q1MTP` Base (raw `-c 16384`) | 10/10 | 2/2 | 7.593 | 12,02 s | 51,0 tok/s | 0 |
| `Q1MTP` Base + PHOTON (`-c 4096`) | 9/10 | 2/2 | 700 | 1,58 s | 50,5 tok/s | 0 |
| `Q1MTP +LoRA` + PHOTON (`-c 4096`) | 10/10 | 2/2 | 713 (1/10,7) | 1,64 s (7,3x) | 53,2 tok/s (+5,3%) | 0 |
| `Q2MTP` Base + PHOTON (`-c 4096`) | 9/10 | 2/2 | 700 | 1,62 s | 44,2 tok/s | 0 |
| `Q2MTP +LoRA` + PHOTON (`-c 4096`) | 10/10 | 2/2 | 713 (1/10,7) | 1,46 s (8,2x) | 46,2 tok/s (+4,5%) | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no estan verificadas de forma independiente.

## Requisitos de hardware

- RAM/VRAM estimada: unos 7,0 GB con `PTQ1_0-mtp.gguf` (6,23 GB) y contexto de 4K-8K; unos 8,8 GB con `Q2_0-mtp.gguf` (7,91 GB). El adaptador anade solo 42,2 MB.
- GPU recomendadas: Intel Core Ultra con iGPU SYCL (runtime `PrismML-Eng/llama.cpp`), Apple Silicon con Metal (M5 Max reporta 53-63 tok/s con `PTQ1_0`).
- Cabe en GPU de consumo: si, en portatiles de 16 GB con GPU integrada Intel Core Ultra y en Macs con memoria unificada; no se reportan datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: `llama-server` / `llama.cpp` con `--lora`; `PrismML-Eng/llama.cpp` (SYCL, Metal, CPU) para `PTQ1_0-mtp`; `llama.cpp >= b11556` para `Q2_0-mtp`. En SYCL hay que fijar `GGML_SYCL_PTQ1_T2=all` y `GGML_SYCL_FA_DEC_DPAS=1`, y mantener KV en `f16` (el KV de 4 bits rompe MTP en SYCL).
- Latencia y throughput: 53,2 tok/s (`Q1MTP +LoRA`) y 46,2 tok/s (`Q2MTP +LoRA`) en el escenario de contexto comprimido; 6,1 tok/s en CPU pura con `Q2_0-mtp` (`-ngl 0`) frente a 5,1 tok/s con `PTQ1_0`. TTFT de 1,46-1,64 s con contexto comprimido frente a 12,02 s sin comprimir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `tak633b/ternary-bonsai-2.5-27b-ja-memt-photon-lora` (este) | LoRA de 42,2 MB sobre base de 27B (no verificado) | No disponible (ejemplos con 4K-16K) | Apache 2.0 | GGUF LoRA | Ajuste en japones y memoria de largo horizonte; 63 descargas |
| `prism-ml/Ternary-Bonsai-2.5-27B-GGUF` (base) | 27B nominales, ternario 1,76 bits | No disponible | No disponible | GGUF (`PTQ1_0-mtp`, `Q2_0-mtp`) | Modelo base sin el ajuste en japones; 9/10 en recuperacion con PHOTON |
| `Qwen/Qwen3.8-27B` (base original) | 27B nominales | No disponible | No disponible | No disponible | Modelo de referencia antes de la cuantizacion ternaria |

No se dispone de datos de benchmarks estandar ni de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a la relacion entre el adaptador y sus modelos base.

## Limitaciones y advertencias

- Los benchmarks proceden unicamente de la model card del autor, con 63 descargas y 0 likes; no hay validacion independiente.
- El recuento de parametros del modelo base (27B) esta marcado como no verificado en la informacion de Hugging Face; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El adaptador solo modifica las capas 32 a 64; no altera la torre de vision ni las capas inferiores, por lo que sus efectos se limitan al tramo ajustado.
- El soporte de idiomas declarado es japones e ingles; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinacion no cuantificado; en el escenario de 16 turnos el modelo base con PHOTON pierde un hecho (`6_db_bk`) y el adaptador lo recupera, pero no se reportan tasas de alucinacion generales.
- Restricciones de licencia: Apache 2.0 en el adaptador, pero la licencia del modelo base `prism-ml/Ternary-Bonsai-2.5-27B-GGUF` no se detalla en la informacion disponible y debe comprobarse antes de uso comercial.
- En SYCL, el KV en 4 bits rompe MTP; es obligatorio usar `f16` y controlar el contexto con PHOTON Sleep.
- El adaptador depende de implementaciones especificas de llama.cpp (`PrismML-Eng/llama.cpp` o versiones `>= b11556`); otras versiones o runtimes pueden no cargarlo correctamente.
- La fecha de creacion y actualizacion del repositorio (diciembre de 2026) y la referencia `arxiv:2612.29081` no han podido contrastarse en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tak633b/ternary-bonsai-2.5-27b-ja-memt-photon-lora
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime `PrismML-Eng/llama.cpp`: no disponible como URL en la informacion proporcionada
- Paper referenciado (`arxiv:2612.29081`): no disponible como URL en la informacion proporcionada
