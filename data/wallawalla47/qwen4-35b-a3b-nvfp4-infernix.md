# wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Infernix es un artefacto de inferencia empaquetado por el usuario independiente wallawalla47 para Infernix, un motor de inferencia en C++/CUDA. El modelo subyacente es Qwen4-35B-A3B, un modelo multimodal (image-text-to-text) de arquitectura Mixture of Experts (MoE) desarrollado por Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Sobre esa base, RadixArk publico una cuantizacion NVFP4 (formato de 4 bits de NVIDIA para Blackwell), y este repositorio la reempaqueta en un unico fichero binario propietario de Infernix.

El objetivo del artefacto es ejecutar el modelo completo en una sola GPU de consumo, concretamente una RTX 5090 (Blackwell, sm_120a, 32 GB), manteniendo todos los expertos enrutados residentes en VRAM. El paquete incluye el modelo de texto, el drafter MTP, el drafter DFlash2 de RadixArk para decodificacion especulativa, la torre de vision, una cabeza de propuesta para `--lm-head-draft` y copias en 2 bits de las cabezas. La conversion se declara bit-exacta respecto a los pesos de RadixArk para el modelo principal y la torre de vision.

Es relevante ahora porque demuestra la viabilidad de servir un MoE multimodal de 35B en hardware de consumo mediante cuantizacion de 4 bits, decodificacion especulativa y una tabla n-gram externa (PLE) leida desde NVMe. No obstante, es trabajo de aficionado, sin benchmarks publicados, con cero descargas y dependiente de una version concreta del motor compilada desde `main`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE, `Qwen4MoeForCausalLM`) con torre de vision y embeddings por capa (PLE) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos del modelo principal); cabezas en 2 bits; tabla n-gram en BF16 empaquetada a 12 bits o FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato binario propietario del motor Infernix); tabla n-gram en `.ngram` |
| Tamano del artefacto | 25.975.725.312 bytes (aprox. 26 GB) |
| Tamano de tabla n-gram BF16 P12 | 34.493.411.328 bytes (aprox. 34,5 GB) |
| Tamano de tabla n-gram FP8 | 20.480.462.848 bytes (aprox. 20,5 GB) |
| Filas de la tabla n-gram | 160.003.584 |
| VRAM de pesos | 20,8 GiB (21,4 GiB con DFlash2 y cabeza de propuesta) |
| RAM para tabla n-gram | 32,1 GiB (BF16 P12) o 19,1 GiB (FP8) |
| Hardware de referencia | NVIDIA RTX 5090 (Blackwell, sm_120a, 32 GB) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, es un transformer de tipo Mixture of Experts con 35B parametros totales y unos 3B activos por token, e incluye capacidades multimodales (pipeline image-text-to-text) mediante una torre de vision. Una caracteristica destacable es el uso de embeddings por capa (PLE, per-layer embeddings) que consultan una tabla n-gram de 160.003.584 filas, almacenada externamente y leida por el motor en bloques aleatorios de 4 KiB. El modelo incorpora ademas un drafter MTP (multi-token prediction) integrado en el checkpoint.

El artefacto de Infernix no reentrena ni modifica los pesos del modelo principal ni de la torre de vision: los toma de la cuantizacion NVFP4 de RadixArk sin cambios (conversion declarada bit-exacta). Solo los drafters, que no alteran la salida de una peticion individual, se recuantizan. La decodificacion especulativa combina el drafter MTP, el drafter DFlash2 y una cabeza de propuesta para `--lm-head-draft`, alcanzando tasas de aceptacion de 4,22 a 6,31 tokens por ronda segun el prompt. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni el proceso de alineacion (RLHF/DPO) de Qwen4-35B-A3B.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal image-text-to-text (torre de vision incluida en el artefacto).
- Razonamiento y resolucion de problemas (el autor cita pruebas con problemas de palabras y ecuaciones cuadraticas).
- Generacion de codigo (el autor cita pruebas con codigo Python).
- Decodificacion especulativa con multiples drafters (MTP, DFlash2 y cabeza de propuesta).
- Uso de embeddings por capa basados en tabla n-gram externa (PLE).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en una sola RTX 5090: el artefacto mantiene los 20,8 GiB de pesos en VRAM y deja el resto para la cache KV, lo que permite servir el modelo completo en hardware de consumo sin offloading de expertos.
- Asistentes conversacionales multimodales: la inclusion de la torre de vision permite procesar imagenes junto con texto en un pipeline image-text-to-text, adecuado para interfaces de chat que reciben capturas o fotografias.
- Generacion de codigo interactiva: el autor reporta 618-639 tok/s en decodificacion especulativa sobre un prompt de codigo Python, lo que lo hace util para autocompletado o generacion en un IDE local.
- Razonamiento matematico asistido: las pruebas del autor con problemas de palabras y ecuaciones cuadraticas alcanzan 846-853 tok/s con DFlash2, adecuado para tutoria o resolucion paso a paso en local.
- Despliegue con decodificacion especulativa de alto throughput: la combinacion de MTP, DFlash2 y cabeza de propuesta eleva la decodificacion de 213 tok/s en modo plano a 835-853 tok/s en el mejor caso, util para cargas de generacion larga.
- Experimentacion en investigacion de cuantizacion: al ser una conversion bit-exacta documentada con un informe por tensor (`conversion.json`), sirve para estudiar el impacto de NVFP4 y de las tablas n-gram en la perplejidad (4,7193 con BF16 P12 y 4,7195 con FP8).
- Servicio de inferencia en estaciones de trabajo con NVMe: el motor puede mantener la tabla n-gram en RAM (32,1 GiB en BF16 P12) o leerla desde disco con `--ngram-residency volume`, lo que permite ajustar el uso de memoria al hardware disponible.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones del autor en su RTX 5090 (2026-12-04), no benchmarks estandarizados.

| Metrica | BF16 P12 | FP8 |
|---|---|---|
| Perplejidad (BF16 KV) | 4,7193 | 4,7195 |
| Decodificacion plana (tok/s) | 213,0-213,7 | 212,8-213,8 |
| Decodificacion especulativa, problema de palabras (tok/s) | 846-851 | 835-853 |
| Decodificacion especulativa, codigo Python (tok/s) | 618 | 639-640 |
| Decodificacion especulativa, ecuacion cuadratica (tok/s) | 846 | 763 |
| Tokens aceptados por ronda (palabras / Python / cuadratica) | 6,31 / 4,22 / 6,08 | 6,31 / 4,37 / 5,43 |
| KL respecto a BF16 sin empaquetar | 0 | no disponible |

El autor compara con su variante Dense8: 272 tok/s en plano (28 % mas rapida) y 977-979 tok/s en el problema de palabras, con perplejidad 4,7177. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU: unicamente probada en NVIDIA RTX 5090 (Blackwell, sm_120a, 32 GB). Otras tarjetas no han sido testeadas.
- VRAM: 20,8 GiB para pesos con todos los expertos residentes; 21,4 GiB con DFlash2 y cabeza de propuesta. El resto aloja la cache KV. El comando `infernix-serve --plan plan.json` informa de lo que cabe en cada maquina.
- RAM: 32,1 GiB para la tabla BF16 P12 o 19,1 GiB para la FP8, mas la parte correspondiente de la cache de prefijos. Con menos RAM o `--ngram-residency volume` se leen filas desde disco.
- Disco: 26,0 GB para el artefacto mas 34,5 GB (BF16 P12) o 20,5 GB (FP8) de la tabla n-gram en un NVMe.
- Motor: Infernix compilado desde GitHub `main` en el commit `d592f0fab` o posterior. No hay release de Windows que lo ejecute; las builds antiguas lo rechazan al no conocer `Qwen4MoeForCausalLM`.
- Opciones de despliegue: exclusivamente Infernix a traves de su launcher (`infernix-serve`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 213 tok/s en decodificacion plana y hasta 835-853 tok/s con decodificacion especulativa en los prompts medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Infernix | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Solo motor Infernix, RTX 5090 |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face, amplio soporte |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face, ecosistema NVIDIA |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix | 35B totales / 3B activos | no disponible | NVFP4 con proyecciones densas en 8 bits | Apache 2.0 | Solo motor Infernix, RTX 5090 |

La variante Dense8 del mismo autor es un 28 % mas rapida en decodificacion plana (272 frente a 213 tok/s) con calidad equivalente (perplejidad 4,7177 frente a 4,7195) y ocupa 2,0 GB menos. No se dispone de datos de rendimiento de los modelos comparables en benchmarks estandarizados.

## Limitaciones y advertencias

- Trabajo de aficionado: el autor declara explicitamente que el artefacto, la receta de conversion, el motor y la mayor parte de la model card fueron generados con IA (Claude Opus 5.5) y que es probable que no este completo ni sea exacto.
- Cero descargas y cero likes en el momento de la consulta; sin validacion por parte de la comunidad.
- Dependencia fragil del motor: requiere Infernix compilado desde `main` en el commit `d592f0fab` o posterior; no hay release de Windows y las builds antiguas rechazan el artefacto.
- Un solo hardware validado (RTX 5090, sm_120a); no hay pruebas en A100, H100 ni otras GPU.
- Formato propietario `.infernix`: no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers, lo que limita la portabilidad.
- La tabla n-gram es un volumen separado de 34,5 GB (BF16 P12) o 20,5 GB (FP8) que debe residir en NVMe; sin ella el modelo no funciona correctamente.
- Sin benchmarks estandarizados publicados; las unicas metricas son perplejidad y tok/s en tres prompts concretos.
- Longitud de contexto e idiomas soportados no disponibles.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero aplicables al modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el artefacto depende de un motor sin release estable.
- Las mediciones de velocidad y calidad varian segun la tabla n-gram elegida (BF16 P12 frente a FP8), que produce texto greedy ligeramente distinto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Modelo base (cuantizacion NVFP4 de RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante Dense8 del mismo autor: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
