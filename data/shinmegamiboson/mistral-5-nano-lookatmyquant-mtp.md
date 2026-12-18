# shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp

## Resumen

Mistral-5-Nano-LookAtMyQuant-mtp es un repositorio complementario publicado por el usuario shinmegamiboson que contiene la cabeza de prediccion multi-token (MTP, multi-token prediction) nativa del modelo Mistral 5 Nano, derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview. No es un modelo completo, sino un drafter de decodificacion especulativa que propone tres tokens borrador por paso para que el modelo principal verifique las cuatro posiciones en una sola pasada.

El repositorio ofrece dos variantes de la cabeza MTP: una version Row Trellis (`mtp_rtr2`) de 0,88 GB y una version original (`mtp_stock`) de 1,80 GB. Esta pensado para acoplarse a los modelos cuantizados Mistral-5-Nano-LookAtMyQuant-38GB y Mistral-5-Nano-LookAtMyQuant-32GB, acelerando la decodificacion autoregresiva sin alterar la salida greedy.

Su relevancia practica es acotada pero concreta: mejora el throughput de decodificacion en un modelo MoE de gran tamano (95B parametros totales, 7B activos segun el nombre del base model) en hardware de consumo y servidor, mediante una tecnica de decodificacion especulativa empaquetada en un runtime propio (`lookatmyquant`). El repositorio ocupa 2,7 GB en total y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de prediccion multi-token (MTP) para decodificacion especulativa; el modelo base es un transformer MoE |
| Parametros totales | No disponible para la cabeza MTP; el modelo base se denomina 95B-A7B (95B totales, 7B activos) |
| Parametros activos | 7B (segun el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se mencionan builds cuantizados del modelo principal de 38 GB y 32 GB, y la cabeza MTP en versiones Row Trellis de 0,88 GB y original de 1,80 GB) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | No disponible explicitamente; el runtime `lookatmyquant` soporta MLX en Apple Silicon y CUDA en NVIDIA |

## Arquitectura y entrenamiento

El componente distribuido en este repositorio es la cabeza de prediccion multi-token (MTP) del modelo Mistral 5 Nano. La MTP es una tecnica de decodificacion especulativa en la que una cabeza auxiliar predice varios tokens futuros (aqui tres tokens borrador por paso) que el modelo principal verifica en una sola pasada, aceptando los que coincidan con su distribucion greedy y corrigiendo el resto. Esto reduce el numero de pasos de decodificacion necesarios por token generado.

Se ofrecen dos implementaciones de la cabeza: una version Row Trellis (`mtp_rtr2`) de 0,88 GB y una version original (`mtp_stock`) de 1,80 GB. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO. El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, corresponde a un MoE de 95B parametros totales y 7B activos, pero la model card de este repositorio no detalla su arquitectura interna ni su proceso de entrenamiento.

## Capacidades

- Decodificacion especulativa multi-token: propone tres tokens borrador por paso y permite verificar cuatro posiciones en una sola pasada.
- Compatibilidad con los modelos cuantizados Mistral-5-Nano-LookAtMyQuant-38GB y Mistral-5-Nano-LookAtMyQuant-32GB.
- Preservacion de la salida greedy: en las pruebas reportadas, el drafter de 0,88 GB iguala token a token la salida greedy del modelo de 32 GB.
- Ejecucion en Apple Silicon (MLX) y en GPU NVIDIA (CUDA), seleccionable mediante `--device cuda`.
- Integracion con el runtime `lookatmyquant` para generacion puntual (`lamq run`) y servidor local compatible con la API de OpenAI (`lamq serve`).
- Seleccion automatica del drafter con `--drafter auto`, que descarga la version Row Trellis de 0,88 GB.
- No se dispone de informacion sobre capacidades de tool calling, agentes, vision, audio, razonamiento extendido ni multilingues en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: en un Apple M5 Max con 128 GB de memoria unificada, el drafter de 0,88 GB eleva el throughput de decodificacion en un solo flujo del modelo de 32 GB de 59,41 a 61,53 tokens/s, manteniendo la salida greedy identica. Es util para asistentes interactivos en macOS con hardware de gama alta.
- Servicio local compatible con OpenAI: mediante `lamq serve --drafter auto --port 8080` se expone un endpoint local que aplicaciones cliente pueden consumir, aprovechando la decodificacion especulativa sin cambios en el codigo cliente.
- Despliegue en GPU NVIDIA de centro de datos: en B200 y H100 el drafter original (`mtp_stock`) ofrece mejoras moderadas en el modelo de 38 GB (de 40,47 a 43,55 tokens/s en B200) y resultados mixtos en el modelo de 32 GB, por lo que es adecuado cuando se prioriza el throughput en un solo flujo con expertos residentes en GPU.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio permite comparar directamente dos implementaciones de la misma cabeza MTP (Row Trellis frente a original) en distintos aceleradores, con datos de throughput publicados para B200, H100 y M5 Max.
- Integracion en pipelines de generacion de texto de baja latencia: al reducir el numero de pasos de decodificacion, el drafter es adecuado para tareas interactivas donde la latencia por token es critica.
- Pruebas de reproducibilidad de salida greedy: dado que el drafter iguala token a token la salida del modelo principal en la configuracion reportada, puede usarse para validar que la aceleracion no introduce deriva en la generacion.

## Benchmarks y rendimiento

La model card reporta throughput de decodificacion en un solo flujo (tokens/s) con un prompt de 22 tokens, usando CUDA Graph replay con diferencia exacta cero frente a la ejecucion directa y todos los expertos residentes en memoria de GPU:

| Modelo de texto | GPU NVIDIA | Sin drafter | Drafter original | Drafter Row Trellis |
|---|---:|---:|---:|---:|
| 38 GB | B200 | 40,47 | 43,55 | 34,53 |
| 38 GB | H100 | 40,45 | 40,11 | 35,47 |
| 32 GB | B200 | 40,67 | 40,99 | 36,87 |
| 32 GB | H100 | 40,26 | 37,05 | 36,78 |

En Apple M5 Max con 128 GB de memoria unificada, el drafter Row Trellis de 0,88 GB aumento el throughput del modelo de 32 GB de 59,41 a 61,53 tokens/s, igualando la salida greedy token a token.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria para la cabeza MTP: 0,88 GB en la version Row Trellis y 1,80 GB en la version original, adicionales a la memoria del modelo principal cuantizado (38 GB o 32 GB).
- GPU NVIDIA: se reportan mediciones en B200 y H100, con todos los expertos residentes en memoria de GPU. En B200 la mejora es mayor con el drafter original en el modelo de 38 GB (43,55 frente a 40,47 tokens/s).
- Apple Silicon: medido en Apple M5 Max con 128 GB de memoria unificada mediante MLX; el modelo de 32 GB mas el drafter de 0,88 GB cabe en esa configuracion.
- GPU de consumo: no se dispone de datos sobre ejecucion en GPUs de consumo como RTX 4090; la memoria total del modelo principal (32-38 GB cuantizado) mas el drafter excede la VRAM de la mayoria de tarjetas de consumo.
- Despliegue: runtime `lookatmyquant` (`pip install lookatmyquant` en Apple Silicon con MLX, o `pip install 'lookatmyquant[cuda]'` en NVIDIA con `--device cuda`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el efecto del drafter es positivo en M5 Max y en B200 con el modelo de 38 GB y el drafter original, y negativo en varias combinaciones con el drafter Row Trellis en GPU NVIDIA.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Este repositorio no es un modelo independiente sino una cabeza MTP complementaria, por lo que la comparacion natural es entre sus dos variantes:

| Variante | Tamano | Rendimiento M5 Max (32 GB) | Rendimiento B200 (38 GB) | Rendimiento H100 (38 GB) |
|---|---:|---:|---:|---:|
| Sin drafter | 0 GB | 59,41 tokens/s | 40,47 tokens/s | 40,45 tokens/s |
| Drafter original (`mtp_stock`) | 1,80 GB | No disponible | 43,55 tokens/s | 40,11 tokens/s |
| Drafter Row Trellis (`mtp_rtr2`) | 0,88 GB | 61,53 tokens/s | 34,53 tokens/s | 35,47 tokens/s |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere uno de los modelos principales Mistral-5-Nano-LookAtMyQuant-38GB o -32GB y el runtime `lookatmyquant`; no funciona de forma independiente.
- El drafter Row Trellis empeora el throughput en GPU NVIDIA en todas las combinaciones medidas (B200 y H100, modelos de 38 GB y 32 GB), por lo que su uso en CUDA debe evaluarse frente al drafter original o a la ejecucion sin drafter.
- El drafter original tambien empeora el throughput en H100 con el modelo de 38 GB (40,11 frente a 40,45 tokens/s) y en H100 con el modelo de 32 GB (37,05 frente a 40,26 tokens/s).
- Los datos de rendimiento provienen de mediciones del autor en hardware concreto (M5 Max, B200, H100) y con un prompt de 22 tokens; no hay garantia de que se reproduzcan en otras configuraciones.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; estas propiedades dependen del modelo base, cuya model card no se incluye aqui.
- La licencia es la Mistral 5 Ecosystem Open-Weight License, que no es una licencia open source estandar; deben revisarse sus terminos en LICENSE.md antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline definido, lo que indica que es un artefacto reciente y poco validado por la comunidad.
- La fecha de creacion indicada (2026-12-18) y la atribucion a Mistral en 2026 deben tratarse con cautela, ya que no se dispone de verificacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo complementario 38 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-38GB
- Modelo complementario 32 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Licencia: LICENSE.md en el repositorio (https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp/blob/main/LICENSE.md)
