# Xylolabs/DaisyRose-27B-Tenstorrent-Tensix

## Resumen
DaisyRose-27B-Tenstorrent-Tensix es una cuantizacion de los pesos del modelo base RadixArk/DaisyRose-27B (27.000 millones de parametros) preparada por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: es una conversion de pesos a formato empaquetado de tiles Tensix con cuantizacion de bloque en punto flotante (BFP4). El problema que resuelve es la falta de soporte optimizado para modelos invariantes de gran tamano en el hardware Tensix de Tenstorrent, permitiendo que un modelo de 27B corra completamente en NPU sin GPU NVIDIA.

Tecnicamente destaca por el esquema de cuantizacion asimetrico por tipo de capa: las capas MLP usan `bfloat4_b`, las de atencion `bfloat8_b` y las normas y embeddings se mantienen en `bf16`. El resultado empaquetado ocupa 22,452 GB y preserva una fidelidad medida de KL media de 0,03091 frente a la referencia BF16 y un top-1 del 92,92% en la evaluacion que reporta el autor.

Es relevante ahora por su despliegue en Blackhole: en un TT-QuietBox 2 de 4 chips alcanza 2.094,71 tok/s en prefill (pp512) y 45,60 tok/s en decode (tg128) con batch 1, consumiendo 271 W en total, con una politica de decodificacion trazada sencilla. El repositorio se publico el 3 de diciembre de 2026 y se actualizo el 22 de diciembre de 2026, sin descargas ni likes acumulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de RadixArk/DaisyRose-27B (no se detalla en la ficha) |
| Parametros totales | 27.000 millones (nombre del modelo, 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 empaquetado: MLP `bfloat4_b`, atencion `bfloat8_b`, normas y embeddings `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (misma que el modelo base) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), empaquetado en safetensors |

## Arquitectura y entrenamiento
El artefacto no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento; solo indica que RadixArk/DaisyRose-27B se cuantiza para Tenstorrent. La innovacion tecnica reside en el pipeline de cuantizacion de Xylolabs, denominado tensix-bfp-gptq, que produce tiles empaquetados en block floating point (BFP) con precision diferenciada por componente: `bfloat4_b` para las MLP, `bfloat8_b` para la atencion y `bf16` para normas y embeddings. Este esquema busca minimizar la perdida de fidelidad de las capas mas sensibles sin penalizar el tamano total.

El autor reporta una KL media frente a BF16 de 0,03091 y un top-1 del 92,92% en la comparacion de la carpeta `bfp4-packed/`, ademas de que la decodificacion greedy-32 coincide con transformers (`32/32`) y la correlacion por capa (PCC) es de al menos 0,999989 en configuraciones de 1, 2 y 4 chips. No consta informacion sobre datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto autoregresiva en hojas de texto; el pipeline publicado es `text-generation`.
- Ejecucion en GPUs Tensix de Tenstorrent Wormhole y Blackhole mediante el runtime tensix-runner.
- Decodificacion greedy verificada frente a transformers con coincidencia 32/32 en una prueba de referencia.
- Soporte de inferencia con batch 1 (los rendimientos publicados son todos con batch 1).
- No hay evidencia publicada de tool calling, agentes, vision, audio, modo de razonamiento ni etiquetas think; no se han documentado en la informacion disponible.
- Multilingue: no disponible; los idiomas no figuran en el repositorio.

## Casos de uso
- Servicio de generacion de texto experimental en cluster Tensix: desplegar el modelo en un TT-QuietBox 2 con 4 Blackhole para servir respuestas interactivas a 45 tok/s de decode y ~2.100 tok/s de prefill en batch 1, aprovechando el consumo de 271 W del conjunto.
- Investigacion en cuantizacion de bloque: usar el artefacto y su pipeline tensix-bfp-gptq como referencia reproducible para medir KL y top-1 frente a BF16 y validar otros modelos de 27B en Tensix.
- Evaluacion de aceleradores alternativos: comparar frente a GPUs NVIDIA el rendimiento energico (4,4 a 5,6 J/tok segun numero de chips) en un escenario real de inferencia de 27B.
- Prototipado de prototipos en laboratorios sin GPU NVIDIA: un equipo de investigacion con hardware Tenstorrent puede correr un modelo de 27B completamente en local con 18 a 48 tok/s de decode segun chips, sin depender de CUDA.
- Validacion de compatibilidad de decodificacion especulativa (MTP) o traced decode: la ficha documenta el estado actual ("MTP off", "plain traced decode") y sirve de linea base para medir mejoras al activar estas optimizaciones.
- Reproduccion de benchmarks de model zoos: seguir la guia publica de Model Zoo para verificar los numeros de pp512, tg128 y d4096 en hardware propio antes de adopciones en produccion.

## Benchmarks y rendimiento

Fidelidad de cuantizacion publicada:

| Carpeta | Formatos | Tamano (GB) | KL media a BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | MLP `bfloat4_b`, atencion `bfloat8_b`, normas y embeddings `bf16` | 22,452 | 0,03091 | 92,92 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, batch 1, traced decode sencillo, MTP off):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 973,32 | 18,08 | 17,47 | 18,88 | 83,7 | 4,431 |
| 2 | 1.427,17 | 28,51 | 28,07 | 29,81 | 141,9 | 4,761 |
| 4 | 2.094,71 | 45,60 | 44,95 | 48,43 | 271,0 | 5,596 |

Notas de medicion del autor: tarjeta Blackhole p300c con limite de 180 W, batch 1, decodificacion trazada sencilla sin MTP, usando tensix-runner (fuente de 2026-12-15 para 1 chip y 2026-12-17 para 2 y 4 chips) y tensix-kernels de 2026-12-14 sobre TT-NN 0.83.0. La coincidencia greedy-32 frente a transformers es de 32/32 y la PCC por capa es de al menos 0,999989 en todas las configuraciones.

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/tamano de memoria: 22,452 GB para la carpeta `bfp4-packed/` completos, lo que cabe en el espacio de un chip Blackhole p300c segun las mediciones con 1 chip.
- GPU/NPU recomendadas: Tenstorrent Blackhole (p300c, 180 W) y Wormhole; el autor cita TT-QuietBox 2 como plataforma de referencia. No se menciona soporte en GPU NVIDIA/AMD.
- Consumer GPU: no aplica directamente; el artefacto esta en formato empaquetado para tiles Tensix y no es ejecutable con llama.cpp, vLLM u Ollama sin desempacar a BF16 con tensix-bfp-gptq.
- Opciones de despliegue: tensix-runner (para ejecutar los tiles empaquetados), tensix-bfp-gptq (para desemperar a BF16) y la guia del Model Zoo de Xylolabs. No se documentan vLLM, TGI, llama.cpp ni Ollama para esta distribucion.
- Latencia y throughput: con 1 chip, 18,08 tok/s de decode y 973 tok/s de prefill; con 4 chips, 45,60 tok/s de decode y 2.094,71 tok/s de prefill. Energia de 4,4 a 5,6 J/tok segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento referencial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-Tenstorrent-Tensix | 27B | no disponible | 45,60 tok/s decode en 4 Blackhole; KL 0,03091 a BF16 | Apache 2.0 | Hugging Face, repo publico, 0 descargas |
| RadixArk/DaisyRose-27B (modelo base) | 27B | no disponible | no disponible | Apache 2.0 (segun el modelo cuantizado) | Hugging Face |
| Cuantizaciones BFP de otros modelos en Tenstorrent | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada mas alla del modelo base.

## Limitaciones y advertencias
- Requiere hardware Tenstorrent Tensix; no es ejecutable en GPU NVIDIA/AMD ni en CPU con los runtimes habituales sin desempacar a BF16.
- El artefacto esta empaquetado en tiles Tensix; el uso fuera de tensix-runner exige pasos extra de conversion a BF16.
- Los rendimientos publicados son con batch 1 y decodificacion trazada sencilla; el throughput en produccion con batch mayor no esta documentado.
- Fidelidad: aunque la KL media es baja (0,03091), hay una perdida top-1 del 7,08% frente a BF16, relevante en tareas sensibles a la precision.
- Sesgos y alucinaciones: no documentados; dependen del modelo base y del dataset desconocido de entrenamiento.
- Idiomas: no disponibles; no hay confirmacion de soporte multilingue.
- Longitud de contexto: no disponible; no se puede planificar atencion de ventana larga sin verificar con el modelo base.
- Licencia Apache 2.0 con limitaciones de marca: el proyecto se declara independiente y no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los benchmarks se midieron con versiones concretas (TT-NN 0.83.0, fuentes de tensix-runner y tensix-kernels con fechas concretas); cambios de version pueden alterar resultados.
- Repositorio sin traccion publica (0 descargas, 0 likes) en la fecha de consulta; la validacion comunitaria es nula.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/daisyrose-27b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repo de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks (BENCHMARKS.md): https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
