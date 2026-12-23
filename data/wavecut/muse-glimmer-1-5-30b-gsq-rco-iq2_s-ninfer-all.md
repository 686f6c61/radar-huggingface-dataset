# WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S-NInfer-all

## Resumen

Muse Glimmer 1.5 30B es un modelo denso de 30.000 millones de parametros desarrollado por Meta que procesa texto, imagenes y video. Esta ficha corresponde a una conversion de terceros (WaveCut) del build cuantizado GSQ-RCO IQ2_S de ISTA-DASLab, empaquetada en el formato propietario NInfer v4 junto con la torre de vision de Meta y el drafter DFlash2 para decodificacion especulativa.

El artefacto aplica cuantizacion de precision mixta a una media de 2,75 bits por peso, lo que reduce los pesos de texto a 8,48 GiB en GPU y permite ejecutar el modelo completo en tarjetas de 12 GB con 32.768 tokens de contexto (65.536 sin borradores) en Linux. Es relevante para desarrolladores que quieren desplegar un modelo multimodal de 30B en hardware de consumo, aunque requiere obligatoriamente el runtime NInfer-all y no es compatible con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision + video), con drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 30.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens con borradores y 65.536 sin ellos en GPU de 12 GB; 131.072 tokens con imagenes y borradores en GPU de 16 GB (variante IQ3_XXS) |
| Tipos de cuantizacion | IQ2_S con precision mixta GSQ-RCO, media de 2,75 bits por peso; el repo incluye tambien variantes IQ2_XS (2,50 bits) e IQ3_XXS (3,00 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v4 (`.ninfer`), 14,37 GiB; el GGUF de origen es `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con capacidad multimodal: lee texto, imagenes y video. La conversion de WaveCut integra en un unico archivo los pesos de texto cuantizados, la torre de vision de Meta (tomada de su release NVFP4) y el drafter DFlash2, un modelo auxiliar de decodificacion especulativa que acelera la generacion.

La cuantizacion GSQ-RCO de ISTA-DASLab emplea precision mixta con una media de 2,75 bits por peso. Segun las mediciones del autor, la perdida de calidad es moderada: la NLL media sobre 2.013 tokens de texto es 1,9457 para IQ2_S, frente a 1,9242 de IQ3_XXS y 2,1163 de IQ2_XS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con un modo de esfuerzo de razonamiento (`xhigh`) documentado en las evaluaciones del GGUF de origen.
- Comprension de imagenes y video (pipeline `image-text-to-text`).
- Generacion de codigo y resolucion de problemas matematicos, segun los benchmarks reportados.
- Decodificacion especulativa mediante el drafter DFlash2 incluido en el archivo.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en hardware de consumo: con 8,48 GiB de pesos en GPU cabe en una tarjeta de 12 GB, permitiendo desplegar un modelo de 30B que lee imagenes y texto en un equipo local.
- Analisis de documentos con imagenes: el soporte de imagen y un contexto de hasta 131.072 tokens (en configuraciones de 16 GB) permite procesar documentos extensos con figuras o capturas de pantalla.
- Generacion de codigo asistida: los resultados de LiveCodeBench v6 (90,29 en el GGUF de origen) lo hacen adecuado para autocompletado y resolucion de problemas de programacion en entornos con GPU limitada.
- Razonamiento matematico: AIME25 con 98,96 puntos en el GGUF de origen lo situa como opcion para tutoria o resolucion de problemas paso a paso.
- Procesamiento de video en local: la capacidad de leer video permite tareas de descripcion, resumen o extraccion de informacion en pipelines offline.
- Servicio de inferencia con contexto largo: la decodificacion especulativa mantiene velocidades de 83,6 tok/s con borradores en una RTX 4090 a 63.994 tokens de contexto, util para conversaciones multi-turno extensas.

## Benchmarks y rendimiento

Resultados medidos por ISTA-DASLab sobre el GGUF de origen en llama.cpp con esfuerzo de razonamiento `xhigh`, comparados con el modelo BF16:

| Benchmark | GSQ-RCO IQ2_S (GGUF) | BF16 |
|---|---|---|
| AIME25 | 98,96 | 100,00 |
| GPQA-Diamond | 87,21 | 90,74 |
| LiveCodeBench v6 | 90,29 | 91,05 |

Rendimiento de decodificacion en RTX 4090 (variante IQ2_S):

| Contexto | tok/s sin borradores | tok/s con borradores |
|---|---|---|
| 4.066 tokens | 81,0 | 173,8 |
| 63.994 tokens | 83,6 | 139,3 |

El autor advierte que estos benchmarks no se repitieron en NInfer; los pesos son los mismos.

## Requisitos de hardware

- VRAM: 8,48 GiB para los pesos de texto en GPU, mas 2,5 GiB de memoria de host para la tabla de tokens. El archivo completo ocupa 14,37 GiB en disco.
- GPU minima: 12 GB en Linux headless, con 32.768 tokens de contexto y borradores activados.
- GPU recomendadas: RTX 4090 (24 GB) para contexto largo; el autor recomienda el artefacto NVFP4 en tarjetas de 24 GB para conservar mas calidad.
- Despliegue: exclusivamente mediante NInfer-all 2026-12-23.1 o posterior (binarios para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Throughput: 81,0 tok/s sin borradores y 173,8 tok/s con borradores en RTX 4090 a 4.066 tokens de contexto.

## Comparativa con modelos similares

Comparativa entre las variantes del mismo modelo publicadas por WaveCut:

| Variante | Bits por peso | Tamano | VRAM de pesos de texto | NLL (menor es mejor) | tok/s en RTX 4090 (4.066 tokens, con borradores) |
|---|---|---|---|---|---|
| IQ2_XS | 2,50 | 13,61 GiB | 7,72 GiB | 2,1163 | 178,2 |
| IQ2_S (esta ficha) | 2,75 | 14,37 GiB | 8,48 GiB | 1,9457 | 173,8 |
| IQ3_XXS | 3,00 | 15,13 GiB | 9,24 GiB | 1,9242 | 139,6 |

No se dispone de datos de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime NInfer-all: el formato `.ninfer` no se puede cargar en otros motores de inferencia.
- La cuantizacion a 2,75 bits por peso introduce perdida de calidad respecto al BF16 (por ejemplo, GPQA-Diamond baja de 90,74 a 87,21).
- Los benchmarks reportados se midieron en llama.cpp sobre el GGUF de origen, no en NInfer; el rendimiento real en este runtime no esta verificado.
- El modelo base es de Meta y la licencia Apache 2.0 permite uso comercial, pero el runtime NInfer-all es un proyecto mantenido por un particular que busca patrocinadores; conviene evaluar su continuidad antes de usarlo en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion por parte de la comunidad.
- El autor indica que la ejecucion con 32.768 tokens y borradores en 12 GB requiere Linux headless.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S-NInfer-all
- Pesos de texto GGUF de origen: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Variante IQ2_XS: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS-NInfer-all
- Variante IQ3_XXS: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all
- Artefacto NVFP4 en NInfer-all: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Repositorio de NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-12-23.1: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-23.1
- Guia de Muse Glimmer en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#gsq-rco-iq2_xs-and-iq2_s
- Contacto del autor para patrocinio: https://selit.ski/#contact
