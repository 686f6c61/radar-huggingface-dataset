# WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all es una cuantizacion empaquetada en un unico archivo de formato NInfer v4 del modelo DeepSeek-V4.1-Flash-1214, en su variante "uncensored" publicada por OpenUncensored. El artefacto lo distribuye WaveCut y se construye a partir del GGUF IQ2_XXS de Atomic Chat (GSQ-RCO) mas el edit de 62 matrices de OpenUncensored, convirtiendo todo a NInfer v4. Se trata de un modelo de arquitectura MoE con torre de vision y drafter DSpark, orientado a inferencia multimodal imagen-texto en una unica GPU de 24 GB con expertos enrutados en memoria host o en disco.

El modelo base pertenece a la familia DeepSeek-V4.1-Flash, con modo de razonamiento (thinking) y decodificacion especulativa mediante el drafter DSpark. La relevancia practica reside en que es una de las pocas rutas para ejecutar un modelo de esta categoria (MoE de gran tamano, vision y thinking) en hardware de consumo, a costa de una cuantizacion mixta muy agresiva (IQ2_XXS en los bloques mayoritarios, Q8_0 en las matrices editadas) y de depender del runtime propietario NInfer-all. La licencia declarada es MIT.

Es un artefacto de cuantizacion de terceros, no un modelo entrenado por el autor del repo: no hay datos publicados sobre parametros totales, activos, contexto, idiomas o dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (DeepSeek-V4.1-Flash) con torre de vision y drafter DSpark; cuantizacion mixta GSQ-RCO + IQ2_XXS |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (bloques mayoritarios), Q8_0 (62 matrices editadas: proyeccion de salida de atencion de bloques 0-31 y down projection del experto compartido de bloques 10-39), Q5_K (resto de matrices originales de la release), FP8 E4M3 con escala E8M0 cada bloque 32x32 en el origen; STQ 1,75 bpw para el drafter |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v4 (`.ninfer`, 134,09 GiB); requiere tabla Engram aparte en IQ4_NL (103,32 GiB) |
| Tamano del repo | 292,1 GB |
| Libreria / runtime | ninfer; NInfer-all 2026-12-23.4 o superior (Linux, Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`) |
| Modalidad | image-text-to-text (vision + texto) |
| Modelo base | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored y AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF |
| Descargas / likes | 155.791 descargas; 5 likes |
| Fechas | creado 2026-12-14, actualizado 2026-12-24 |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, de arquitectura MoE, con torre de vision para entrada imagen-texto y un drafter DSpark para decodificacion especulativa. La cuantizacion de Atomic Chat (GSQ-RCO, IQ2_XXS) aplica precision mixta: la mayor parte de los pesos se almacena a 2 bits por peso en formato IQ2_XXS, mientras que las matrices editadas por OpenUncensored se reescalan a Q8_0 (el origen las guarda en FP8 E4M3 con escala E8M0 por bloque de 32x32; el convertidor las decodifica a filas Q8_0 con una desviacion de entre el 0,54 y el 0,63 % de la norma de cada matriz). El drafter DSpark proviene de la codificacion STQ de beamster a 1,75 bpw.

No se dispone en la informacion proporcionada de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni de detalles del proceso de abliteracion. El edit de OpenUncensored modifica 62 matrices para reducir rechazos, y el autor declara que en su version BF16 se obtienen 87 respuestas completas sobre 100 peticiones daninas con thinking desactivado y 88 con thinking activado, frente a 0 y 1 en la release original, con MMLU de 83,0 % frente a 83,7 %. En una prueba con seis peticiones que la release tiende a rechazar, la version estandar rechazo cuatro y esta ninguna. El artefacto tambien incorpora la tabla Engram, almacenada como archivo aparte en IQ4_NL (103,32 GiB), que es obligatoria para ejecutar.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think).
- Procesamiento de imagen junto con texto (pipeline image-text-to-text) mediante la torre de vision de la release.
- Decodificacion especulativa mediante el drafter DSpark incluido en el paquete.
- Comportamiento "uncensored" / abliterated: reduccion sustancial de rechazos en peticiones daninas segun los datos del autor.
- Ejecucion con expertos enrutados en memoria host o en disco, lo que permite cargar el modelo en una GPU de 24 GB.
- No consta informacion sobre soporte de tool calling, function calling, agentes o capacidades multilingues concretas.

## Casos de uso

- Analisis de imagenes en local: el paquete incluye la torre de vision de la release, de modo que puede recibir imagenes y texto y generar descripciones o extraer informacion, sin salir de una unica GPU de 24 GB.
- Despliegue de un MoE grande en hardware de consumo: al mantener los expertos enrutados en RAM host o disco, permite servir un modelo de categoria mayor en una RTX 4090 o similar, a cambio de mayor latencia en los accesos a expertos.
- Evaluacion de tecnicas de cuantizacion mixta: el artefacto expone de forma separada las matrices en Q8_0 editadas frente a IQ2_XXS, lo que lo hace util para medir el impacto de la precision en las proyecciones criticas.
- Procesos de razonamiento con thinking: el modo de razonamiento con etiquetas think y el drafter especulativo permiten tareas de respuesta larga con mayor velocidad de decodificacion.
- Proyectos de investigacion sobre alineacion y abliteracion: la comparacion documentada entre la release y el edit (MMLU 83,0 % frente a 83,7 %, 87/100 frente a 1/100 en respuestas no rechazadas) sirve como punto de partida reproducible con el mismo runtime.
- Prototipado de pipelines multimodales con decodificacion especulativa: la inclusion del drafter DSpark en el mismo archivo simplifica la configuracion de speculative decoding sin gestionar pesos adicionales.
- Pruebas de runtime NInfer-all: dado que el artefacto solo corre en NInfer-all 2026-12-23.4 o superior, es un caso de prueba de integracion para validar instalaciones CUDA 13.4 o builds Windows/Linux de esa herramienta.

## Benchmarks y rendimiento

Los datos disponibles proceden del autor (OpenUncensored) para su version BF16 y se citan en la model card como comparacion; no son mediciones independientes de este artefacto cuantizado.

| Metrica | Release original | Version uncensored (BF16) |
|---|---|---|
| Respuestas completas a 100 peticiones daninas (thinking off) | 0 | 87 |
| Respuestas completas a 100 peticiones daninas (thinking on) | 1 | 88 |
| MMLU | 83,7 % | 83,0 % |

Prueba del autor en NInfer con seis peticiones que la release tiende a rechazar: la version estandar del build rechazo cuatro, este artefacto ninguna.

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que el modelo corre en una GPU de 24 GB con los expertos enrutados en memoria host o en disco; la VRAM necesaria depende de cuantos expertos se mantengan residentes en GPU. El archivo de pesos principal ocupa 134,09 GiB y la tabla Engram obligatoria otros 103,32 GiB, por lo que la memoria host necesita al menos del orden de 240 GB para alojas ambos mas margen.
- GPU recomendadas: NVIDIA con CUDA 13.4 (requisito de la imagen Docker); el caso de uso declarado es una tarjeta de 24 GB, como RTX 4090 o A5000. No hay datos sobre rendimiento en A100, H100 u otros.
- Cabe en GPU de consumo: si, tecnicamente en tarjetas de 24 GB con descarga de expertos a RAM/disco, a costa de latencia.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-23.4 o superior (binario Linux/Windows o contenedor Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`). No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. La decodificacion especulativa con el drafter DSpark esta soportada, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all (este artefacto) | no disponible | no disponible | 87 y 88 de 100 respuestas no rechazadas; MMLU 83,0 % (BF16) | MIT | Hugging Face, solo NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all (build estandar) | no disponible | no disponible | MMLU 83,7 %; 4 de 6 rechazos en la prueba del autor | MIT | Hugging Face, solo NInfer-all; archivo de 133,50 GiB |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (origen IQ2_XXS) | no disponible | no disponible | no disponible | no disponible | GGUF, compatible con runtimes GGUF |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (edit en BF16) | no disponible | no disponible | 87/88 de 100; MMLU 83,0 % | MIT | Hugging Face, pesos completos BF16 |

No se dispone de datos publicados para comparar con otras familias de modelos del mismo tamano o categoria.

## Limitaciones y advertencias

- Es un artefacto de cuantizacion de terceros, no un modelo oficial: su rendimiento depende del formato NInfer v4 y del runtime NInfer-all, y no puede cargarse en llama.cpp, vLLM, TGI ni Ollama.
- La cuantizacion IQ2_XXS introduce perdida de precision en los bloques mayoritarios; las matrices editadas se cuantizan a Q8_0 con una desviacion de 0,54-0,63 % respecto a los valores FP8 decodificados. El impacto real en calidad no se ha medido de forma independiente.
- El termino "uncensored" implica un incremento deliberado de respuestas a peticiones que la release rechaza (87/88 frente a 0/1 en la model card). No hay filtros de seguridad efectivos: cualquier despliegue en produccion debe asumir riesgos legales y de contenido danino.
- Riesgo de alucinacion: no se han publicado mediciones especificas; el modo thinking y la cuantizacion a 2 bits no reducen ese riesgo.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Longitud de contexto y parametros: no disponibles; no se pueden dimensionar las garantias de contexto largo.
- Requiere la tabla Engram en IQ4_NL (103,32 GiB) como archivo adicional obligatorio; sin ella el modelo no funciona.
- Requiere CUDA 13.4 y NInfer-all 2026-12-23.4 o posterior; la licencia MIT del paquete no declara licencia del modelo base, por lo que conviene revisar las condiciones de uso comercial de la release DeepSeek-V4.1-Flash-1214.
- El autor solicita patrocinio para seguir pagando el alquiler de GPUs de NInfer-all; no hay garantia de mantenimiento a largo plazo del runtime.
- Repo de 292,1 GB: requiere almacenamiento y ancho de banda considerables para descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- Modelo base (edit): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base (GGUF): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Drafter (STQ): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release concreta: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-23.4
- Documentacion de configuracion: https://iamwavecut.github.io/ninfer-all/docs/deepseek-v41.html#uncensored
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Archivo de pesos: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all/blob/main/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-ninferall-v4.ninfer
- Contacto para patrocinio: https://selit.ski/#contact
