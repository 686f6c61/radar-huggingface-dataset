# robrrrrt/Muse-Glimmer-1.5-30B-oQ5e

## Resumen

Muse-Glimmer-1.5-30B-oQ5e es una cuantizacion mixta del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario robrrrrt en Hugging Face. El checkpoint se ha generado con oQ (oMLX v0.8.9), el cuantizador affine de precision mixta de la aplicacion oMLX para Apple Silicon, y emplea safetensors en formato MLX con una media efectiva de 5,700 bits por peso. El repositorio ocupa 19,9 GB y declara un total de 27,855B de pesos logicos, de los cuales 24,973B (89,654 %) estan almacenados en 5 bits con grupo de 64.

La relevancia de esta publicacion es acotada y operativa: no aporta un modelo nuevo, sino una variante de 5 bits optimizada para ejecutarse en Macs con chip Apple Silicon mediante MLX, manteniendo el contexto completo de 1024K del modelo original en configuraciones de 48 GB de RAM unificada o superior. La cuantizacion mixta reserva 6 y 8 bits para una pequena fraccion de tensores (5,513 % y 4,828 % del total), lo que reduce el impacto de la cuantizacion en capas sensibles.

El checkpoint es exclusivamente de texto, sin torre de vision ni audio, y no incluye el drafter de decodificacion especulativa ni cabeza MTP. La licencia es Apache 2.0, heredada del modelo fuente. La ficha no dispone de datos de evaluacion de calidad ni de benchmarks publicados por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base meta-models/Muse-Glimmer-1.5-30B; sin detalles de arquitectura en la informacion disponible) |
| Parametros totales | 27,855B de pesos logicos (segun desglose de cuantizacion del autor); el ID declara 30B y el recuento de parametros no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | 1024K (limite del modelo original) |
| Tipos de cuantizacion | Precision mixta affine con grupo de 64: 5 bits (89,654 %), 6 bits (5,513 %), 8 bits (4,828 %) y BF16 (0,005 %); media efectiva 5,700 bits/peso |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx), 19,848 GB / 18,485 GiB en disco |

## Arquitectura y entrenamiento

Esta publicacion no incorpora entrenamiento: es una cuantizacion del checkpoint meta-models/Muse-Glimmer-1.5-30B en bfloat16, revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa. El proceso se ejecuto con el cuantizador oQe (afine) de oMLX 0.8.9 (build 4515, sin parches) sobre un Apple M5 Max de 48 GB con MLX 0.32.5 y macOS 27.2.1. La matriz de importancia se calibro con 128 muestras de 512 tokens, transmitidas capa a capa directamente desde el checkpoint de precision completa, y el refinamiento oQe uso 240 muestras de 512 tokens.

La distribucion de bits se concentra en atencion, expertos compartidos y otras capas (17,327 GB, 87,3 % del almacenamiento), mientras que embeddings y cabeza de salida suman 2,522 GB (12,7 %). El autor no documenta la arquitectura interna del modelo base (transformer denso o MoE, datos de entrenamiento, tokens, uso de RLHF) en la informacion disponible. Tampoco se incluye cabeza MTP porque el checkpoint fuente no la tiene, y el drafter oficial meta-models/Muse-Glimmer-1.5-30B-assistant no forma parte del repositorio: oMLX 0.8.9 y 0.8.10.dev1 no pueden adjuntarlo a un checkpoint solo de texto, lo que requiere el PR jundot/omlx#7172, abierto y sin publicar.

## Capacidades

- Generacion de texto en modo conversacional (pipeline_tag: text-generation, tags conversational y text-generation).
- Razonamiento separado de la respuesta: en la prueba con oMLX, un prompt corto de codigo devolvio una funcion correcta con el razonamiento separado del resultado.
- Solo texto: no hay torre de vision ni de audio en este checkpoint.
- Tool calling y function calling: se verifico un ciclo completo de llamada, resultado de herramienta y respuesta final.
- Ejecucion local en Apple Silicon mediante la libreria MLX y el servidor de oMLX.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- No incluye decodificacion especulativa con el drafter oficial en las versiones actuales de oMLX.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de cerca de 28B de pesos logicos en un M5 Max de 48 GB a unos 26 tokens/s, sin GPU dedicada ni conexion a servicios externos, gracias al formato MLX y a la cuantizacion de 5,700 bits/peso.
- Asistentes conversacionales de contexto largo: con 48 GB de RAM se puede cargar el contexto completo de 1024K dentro de la guarda de memoria equilibrada de oMLX, lo que permite mantener sesiones muy extensas o analizar documentos largos en una sola ventana.
- Agentes con llamadas a herramientas: el checkpoint soporta ciclos de tool calling (llamada, resultado y respuesta final), por lo que es util para prototipos de agentes locales que consulten APIs o scripts del propio equipo.
- Generacion de codigo asistida en el escritorio: el autor verifico la devolucion de una funcion correcta con razonamiento visible; encaja en editores o terminales que consuman un endpoint local de oMLX.
- Evaluacion y comparacion de mecanismos de cuantizacion: util para investigadores que quieran medir el impacto de la precision mixta (5/6/8 bits) frente al checkpoint bfloat16 original en tareas concretas.
- Despliegue en servidores Mac con 64, 96 o 128 GB: con la guarda de memoria por defecto, oMLX sostiene el contexto de 1024K, adecuado para servir varias peticiones concurrentes de 128K-256K desde un equipo Apple Silicon.
- Pruebas de recall con contexto largo: la cubeta de 1024K hace viable experimentar con tareas de memoria a muy largo plazo, aunque el rendimiento de calidad en esa longitud no esta medido en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una prueba de carga y generacion en un Apple M5 Max (48 GB, macOS 27.2.1) con oMLX 0.8.9 build 4515, guarda de memoria equilibrada y batch 1:

| Metrica | Valor |
|---|---|
| Tamano cargado | 18,46 GB |
| Velocidad de decodificacion | aproximadamente 26 tokens/s |
| Fichero en disco | 19,8 GB |
| Cache KV | aproximadamente 1,6 GiB por cada 128K tokens (fp16) |
| Contexto maximo por memoria del Mac | 36 GB: 164K (limite 2/3) o 382K (limite 75 %); 48 GB o mas: 1024K completo; 24 GB: no cabe |

## Requisitos de hardware

- Inferencia verificada en Apple Silicon: Mac con M5 Max de 48 GB de memoria unificada; tamano cargado de 18,46 GB.
- Memoria minima: 24 GB no es suficiente segun los calculos del autor; 36 GB permite entre 164K y 382K tokens de contexto segun el limite de GPU configurado; 48 GB o superior soporta los 1024K completos.
- Cache KV: aproximadamente 1,6 GiB por cada 128K tokens en fp16. El contexto se cuenta como total de tokens entre peticiones concurrentes (dos de 128K equivalen a una de 256K).
- Presupuesto de memoria de oMLX: RAM menos la reserva equilibrada (8 % de la RAM, entre 3 y 8 GB), limitado al 92 % del limite de GPU menos 0,5 GB; los pesos cuentan a 1,05 veces el tamano del fichero. Aumentar iogpu.wired_limit_mb amplia el margen.
- GPU dedicadas (CUDA, ROCm): no disponibles; los pesos safetensors en formato MLX no son directamente usables fuera del ecosistema MLX.
- Opciones de despliegue: oMLX 0.8.9 (build 4515) o posterior. El drafter oficial no se puede adjuntar en 0.8.9 ni 0.8.10.dev1.
- Latencia y throughput: unos 26 tokens/s de decodificacion en un M5 Max de 48 GB, batch 1, con la guarda de memoria equilibrada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye otros checkpoints cuantizados del mismo modelo base ni datos de rendimiento del checkpoint bfloat16 original que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robrrrrt/Muse-Glimmer-1.5-30B-oQ5e | 27,855B logicos, 5,700 bits/peso | 1024K | safetensors MLX | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| meta-models/Muse-Glimmer-1.5-30B | no disponible (bfloat16, origen) | 1024K | no disponible | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible (drafter) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion es mixta y no uniforme: aunque la media es de 5,700 bits/peso, las capas en 5 bits representan casi el 90 % del total y pueden degradar la calidad frente al checkpoint bfloat16, especialmente en contextos largos; no hay mediciones de calidad publicadas.
- El checkpoint es solo de texto: no incluye torre de vision ni de audio, a diferencia de otras variantes del modelo base que el autor menciona indirectamente.
- No incluye cabeza MTP (el checkpoint fuente no la tiene) ni el drafter oficial, por lo que la decodificacion especulativa no esta disponible con las versiones actuales de oMLX (0.8.9 y 0.8.10.dev1).
- Restriccion de plataforma: los pesos estan en formato MLX y no se pueden cargar directamente en vLLM, llama.cpp, TGI ni Ollama; el cambio de ecosistema exigiria reconvertir los pesos.
- Contexto efectivo limitado por la RAM: en Macs de 36 GB el maximo baja a 164K-382K tokens, muy por debajo de los 1024K nominales.
- No se declaran idiomas soportados; no hay evidencia publicada de calidad en castellano.
- Riesgo de alucinacion y sesgos: no disponibles; no hay evaluaciones publicadas del autor.
- El modelo base no tiene recuento de parametros verificado (los tags del repositorio lo advierten) y el uso de 30B en el ID frente a 27,855B logicos en el desglose de cuantizacion debe tratarse con cautela.
- Licencia Apache 2.0 heredada: permite uso comercial con atribucion, pero el autor no ha publicado evaluaciones de seguridad ni de robustez.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-28: es una publicacion reciente sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/robrrrrt/Muse-Glimmer-1.5-30B-oQ5e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio de oQ (oMLX): https://github.com/jundot/omlx
- PR pendiente para adjuntar el drafter: https://github.com/jundot/omlx/pull/7172
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
