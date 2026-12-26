# WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S-NInfer-all

## Resumen

Muse Glimmer 1.5 30B es un modelo denso de 30.000 millones de parametros desarrollado por Meta que processa texto, imagenes y video (pipeline image-text-to-text). Esta ficha corresponde a la conversion a formato NInfer v4 realizada por WaveCut sobre la cuantizacion GSQ-RCO IQ2_S de ISTA-DASLab, que reduce los pesos de texto a una media de 2,75 bits por peso y los empaqueta en un unico archivo de 14,37 GiB junto con la torre de vision de Meta y el borrador DFlash2.

El interes de esta publicacion es de despliegue: permite servir el modelo multimodal completo en tarjetas consumer de 12 GB (32.768 tokens de contexto con borradores en Linux) o de 16 GB (131.072 tokens con imagenes y borradores) mediante pesos de precision mixta y decodificacion especulativa. No es un modelo nuevo, sino un artefacto de inferencia optimizado para el runtime NInfer-all (2026-12-23.1 o posterior).

La relevancia actual radica en que demuestra que un modelo multimodal denso de 30B puede ejecutarse en GPU de gama media con perdida de calidad controlada: el NLL medio sobre 2.013 tokens de texto es 1,9457 frente a 1,9242 de la variante IQ3_XXS. El repositorio acumula 114 descargas desde su creacion el 23 de diciembre de 2026, con 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y video) con torre de vision y borrador DFlash2 para decodificacion especulativa |
| Parametros totales | 30B (modelo base Muse Glimmer 1.5 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 131.072 tokens en 16 GB con imagenes y borradores; 32.768 tokens con borradores y 65.536 sin ellos en 12 GB |
| Tipos de cuantizacion | GSQ-RCO IQ2_S, precision mixta con media de 2,75 bits por peso en los pesos de texto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v4 (14,37 GiB), conversion desde GGUF (IQ2_S de ISTA-DASLab) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con capacidad multimodal (procesa texto, imagenes y video) y una torre de vision independiente de Meta. Esta release no introduce cambios arquitectonicos propios: es una conversion de pesos de precision mixta a formato NInfer v4 a partir del GGUF IQ2_S de ISTA-DASLab, manteniendo los pesos originales y anadiendo la torre de vision y el borrador DFlash2 para decodificacion especulativa en un solo archivo. La cuantizacion GSQ-RCO con cuantizacion IQ2_S reduce los pesos de texto a 2,75 bits por peso, con 8,48 GiB de pesos de texto en GPU mas 2,5 GiB de memoria host para la tabla de tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ni sobre detalles de atencion o innovaciones de entrenamiento. Los enlaces a los papers (arXiv:2604.18556 y arXiv:2605.00649) aparecen etiquetados pero no se incluye su contenido en la informacion disponible.

## Capacidades

- Generacion de texto, razonamiento y codigo: segun datos de ISTA-DASLab en llama.cpp con esfuerzo de razonamiento `xhigh`, el modelo obtiene AIME25 98,96, GPQA-Diamond 87,21 y LiveCodeBench v6 90,29.
- Comprension multimodal: entrada de texto, imagenes y video (pipeline image-text-to-text).
- Decodificacion especulativa: incluye el borrador DFlash2 en el mismo archivo, activando y desactivando borradores segun el presupuesto de memoria.
- Contexto largo: hasta 131.072 tokens segun el artefacto y la GPU.
- Modulo LoRA conmutable: compatible con el adaptador OpenUncensored (7,79 MB en GGUF) mediante `--lora`, activable por peticion.
- Ejecucion en CUDA: unicamente sobre el runtime NInfer-all, con builds para Linux, Windows y la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal en tarjeta de 12 GB: servir un modelo de 30B con vision en GPUs consumer de gama media usando la variante IQ2_S, que a 2,75 bits por peso deja margen para 32.768 tokens de contexto con borradores en Linux.
- Analisis de imagenes y video en entornos con pocos recursos: al incluir la torre de vision en el mismo archivo, se puede procesar contenido visual de forma local sin cargar tarjetas de 24 GB o superiores.
- Atencion al cliente con contexto largo: el soporte de hasta 65.536 o 131.072 tokens permite mantener conversaciones multi-turno extensas con documentos o historiales largos.
- Generacion y revision de codigo asistida: los resultados declarados en LiveCodeBench v6 (90,29 en el GGUF fuente) lo hacen utilizable para completado y revision de codigo, integrable en flujos de desarrollo.
- Razonamiento matematico intensivo: el modo de razonamiento `xhigh` y los datos de AIME25 (98,96) lo hacen apto para tareas de matematicas complejas en entornos locales.
- Evaluacion de calidad de cuantizaciones: el repositorio expone comparativas IQ2_XS, IQ2_S e IQ3_XXS con NLL y throughput, util para seleccionar artefacto segun el presupuesto de memoria.
- Personalizacion con LoRA por peticion: el adaptador OpenUncensored conmutable por peticion permite alternar configuraciones de estilo o alineacion sin recargar el modelo base.

## Benchmarks y rendimiento

Resultados del GGUF fuente medidos por ISTA-DASLab en llama.cpp con esfuerzo de razonamiento `xhigh` (no repetidos en NInfer):

| Benchmark | IQ2_S (fuente GGUF) | BF16 (referencia) |
|---|---|---|
| AIME25 | 98,96 | 100,00 |
| GPQA-Diamond | 87,21 | 90,74 |
| LiveCodeBench v6 | 90,29 | 91,05 |

Metricas propias del artefacto NInfer IQ2_S frente a las otras variantes publicadas por WaveCut:

| Metrica | IQ2_XS | IQ2_S | IQ3_XXS |
|---|---|---|---|
| Bits por peso (media) | 2,50 | 2,75 | 3,00 |
| Tamano de archivo | 13,61 GiB | 14,37 GiB | 15,13 GiB |
| Pesos de texto en GPU | 7,72 GiB | 8,48 GiB | 9,24 GiB |
| NLL medio (2.013 tokens, menor es mejor) | 2,1163 | 1,9457 | 1,9242 |
| RTX 4090, 4.066 tokens (decode, con borradores) | 87,2 / 178,2 tok/s | 81,0 / 173,8 tok/s | 75,3 / 139,6 tok/s |
| RTX 4090, 63.994 tokens (decode, con borradores) | 81,1 / 119,7 tok/s | 83,6 / 139,3 tok/s | 70,8 / 108,8 tok/s |

## Requisitos de hardware

- Pesos de texto en GPU: 8,48 GiB para IQ2_S, mas 2,5 GiB de memoria host para la tabla de tokens.
- Tarjeta minima: 12 GB en Linux headless, con 32.768 tokens de contexto y borradores; 16 GB permite 131.072 tokens con imagenes y borradores.
- GPU probada: RTX 4090 (24 GB) como referencia de throughput.
- Compatibilidad CUDA: builds cuda13.4 y cuda12.9 (esta ultima para Pascal y Volta).
- Runtime obligatorio: NInfer-all 2026-12-23.1 o posterior; imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`.
- Throughput en RTX 4090 con IQ2_S: 81,0 tob/s sin borradores y 173,8 tok/s con borradores a 4.066 tokens; 83,6 y 139,3 tok/s a 63.994 tokens.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este artefacto; el modelo advierte que solo funciona en NInfer-all.
- Las metricas de throughput y longitud de contexto se indican para Linux headless.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S (esta release, NInfer-all) | 30B denso | 32.768 con borradores en 12 GB; 131.072 en 16 GB | `.ninfer` v4, 2,75 bits/peso | Apache-2.0 | Hugging Face, solo NInfer-all |
| Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS (NInfer-all) | 30B denso | 65.536 con borradores en 12 GB | `.ninfer` v4, 2,50 bits/peso | Apache-2.0 | Hugging Face, solo NInfer-all |
| Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS (NInfer-all) | 30B denso | 131.072 con imagenes y borradores en 16 GB | `.ninfer` v4, 3,00 bits/peso | Apache-2.0 | Hugging Face, solo NInfer-all |
| Muse-Glimmer-1.5-30B-NVFP4 (NInfer-all) | 30B denso | No disponible | NVFP4 | Apache-2.0 | Hugging Face, solo NInfer-all; recomendado en 24 GB |

## Limitaciones y advertencias

- Artefacto ligado a un runtime concreto: solo funciona en NInfer-all 2026-12-23.1 o posterior; no hay versiones para llama.cpp, vLLM, Ollama ni TGI.
- Perdida de calidad por cuantizacion: el NLL medio (1,9457) es peor que el de IQ3_XXS (1,9242), y la cuantizacion IQ2_S reduce los pesos a 2,75 bits de media, con riesgo de degradacion en tareas sensibles.
- Los benchmarks de AIME25, GPQA-Diamond y LiveCodeBench corresponden al GGUF fuente en llama.cpp y no han sido repetidos en NInfer; no deben tomarse como rendimiento verificado del artefacto.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Riesgo de alucinacion inherente a modelos de este tamano y cuantizacion; no hay datos publicados sobre sesgos.
- Requisitos de sistema: las cifras de contexto para 12 GB y 16 GB estan medidas en Linux headless; el comportamiento en Windows o con interfaz grafica puede diferir.
- El autor del runtime solicita patrocinio para mantener las alquileres de GPU, lo que puede afectar la continuidad de los builds; la release depende de la imagen Docker y de los binarios de NInfer-all.
- El modelo incluye un adaptador LoRA OpenUncensored conmutable por peticion: es responsabilidad del operador controlar que configuracion se aplica en produccion.
- Uso comercial permitido por licencia Apache-2.0, sin restricciones adicionales indicadas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S-NInfer-all
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Variante IQ2_XS: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS-NInfer-all
- Variante IQ3_XXS: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all
- Adaptador OpenUncensored LoRA: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all
- Runtime NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release concreta 2026-12-23.1: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-23.1
- Guia de Muse Glimmer en NInfer: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#gsq-rco-iq2_xs-and-iq2_s
- Papers referenciados: arXiv:2604.18556 y arXiv:2605.00649
