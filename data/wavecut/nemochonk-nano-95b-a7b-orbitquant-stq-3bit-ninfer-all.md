# WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-3bit-NInfer-all

## Resumen

NemoChonk Nano 95B-A7B OrbitQuant STQ 3bit NInfer-all es una cuantizacion de 3 bits del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano), publicada por WaveCut el 27 de diciembre de 2026. Se trata de un modelo MoE de 95.000 millones de parametros totales con aproximadamente 7.000 millones de parametros activos, capaz de procesar texto e imagenes, empaquetado en un unico fichero de 39,5 GB en el formato propietario `.ninfer`.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE multimodal de 95B en una GPU de 24 GB manteniendo los expertos en RAM del sistema (31,6 GiB en lugar de 44,6 GiB), frente a los 61,1 GB del formato de la release original. El autor reporta una divergencia KL de 0,020 respecto al modelo base, inferior a la de las cuantizaciones GGUF de ISTA-DASLab comparadas (IQ3_XXS: 0,052; IQ2_S: 0,072; IQ2_XS: 0,114).

El modelo solo funciona con el runtime NInfer-all (build 2026-12-27.18 o posterior), en Linux o Windows, o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (con `cuda12.9` para arquitecturas Pascal y Volta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base mistralai/NemoChonk-Nano-95B-A7B-Preview) con soporte de MTP |
| Parametros totales | 95B |
| Parametros activos | Aproximadamente 7B (denominacion A7B) |
| Longitud de contexto | Hasta 65536 tokens (segun el ejemplo de lanzamiento con `--max-context 65536`) |
| Tipos de cuantizacion | OrbitQuant STQ mixed-precision: 3 bits promedio en expertos enrutados (2 a 4 bits segun importancia) y 5 bits en el resto de matrices del modelo de texto |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en el repo) |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all; fichero unico de 36,79 GiB / 39,5 GB en el repo) |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture of Experts de 95B parametros totales con unos 7B activos por token, derivado del checkpoint Mistral 5 Nano (NemoChonk Nano 95B-A7B Preview). Incluye torre de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) que el autor describe como soporte de decodificacion especulativa.

La cuantizacion es el aporte principal de WaveCut: OrbitQuant es su cuantizador y STQ es el formato de pesos con codificacion trellis del proyecto sushi. Los expertos enrutados se almacenan a 3 bits promedio (rango 2-4 bits asignado por importancia), mientras que las matrices restantes del modelo de texto mantienen 5 bits. Como Mistral publico los expertos unicamente en MXFP4, la calibracion parte de esos valores. El autor reporta que el modelo de texto ocupa 37,2 GB y que la version de 2,5 bits es 5,6 GB mas pequena pero menos precisa (KL 0,035 frente a 0,020).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base se entreno con RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modelos tipo Mistral 5 Nano, con parametro `reasoning_effort` configurable (por ejemplo, `"low"` en la API de chat).
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el flag `--vision` del servidor.
- Decodificacion especulativa gracias a la cabeza MTP incluida en el fichero.
- Servidor compatible con `/v1/chat/completions` en formato OpenAI, lo que facilita la integracion en clientes existentes.
- Ejecucion con expertos en RAM del sistema (`--expert-residency host`) o en disco (`disk`), lo que permite desplegar el modelo con limitaciones de VRAM.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en una estacion de trabajo con GPU de 24 GB: el modelo lee imagenes y texto con `--vision`, y los expertos enrutados (31,6 GiB) residen en RAM mientras la GPU mantiene en memoria los mas usados, permitiendo procesar documentos con capturas e ilustraciones sin hardware de datacenter.
- Analisis de documentos escaneados con componentes visuales: para aplicaciones de extraccion de informacion donde el texto y las imagenes deben entenderse conjuntamente, aprovechando la torre de vision y el contexto de hasta 65536 tokens.
- Investigacion sobre cuantizacion extrema de MoE: el fichero sirve como referencia reproducible (KL 0,020 respecto al base) para comparar tecnicas de cuantizacion a 3 bits en modelos MoE de 95B, frente a las variantes GGUF de IQ3_XXS, IQ2_S e IQ2_XS.
- Evaluacion de decodificacion especulativa con MTP: el fichero incluye la cabeza MTP y NInfer-all la expone, lo que permite medir el impacto en throughput de la prediccion multi-token en un MoE de gran tamano.
- Prototipado de agentes con API OpenAI-compatible: el servidor expone `http://127.0.0.1:8080/v1/chat/completions` y admite `reasoning_effort`, de modo que se pueden conectar clientes existentes para flujos de razonamiento multipaso sin reescribir el codigo de integracion.
- Inferencia en entornos con presupuesto de VRAM ajustado y RAM amplia: con `--expert-residency host`, el modelo cabe en una tarjeta de 24 GB, y con `--expert-residency disk` se degrada a almacenamiento para equipos con menos memoria.
- Despliegue reproducible en contenedor: la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal/Volta) permite ejecutar el modelo en Linux o Windows con un unico comando y volumenes persistentes.

## Benchmarks y rendimiento

El autor publica unicamente metricas de divergencia KL frente al modelo base y no incluye resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Valor |
|---|---|
| KL respecto al modelo base (este fichero, 3 bits) | 0,020 |
| KL de la version 2.5 bits | 0,035 |
| KL de IQ3_XXS (0,2 GB menos) | 0,052 |
| KL de IQ2_S (3,2 GB menos) | 0,072 |
| KL de IQ2_XS (6,1 GB menos) | 0,114 |
| Tamano del modelo de texto | 37,2 GB |
| Tamano en formato de la release original | 61,1 GB |
| Memoria de expertos en RAM con residencia host | 31,6 GiB (frente a 44,6 GiB sin compresion adicional) |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que una GPU de 24 GB ejecuta el modelo con `--expert-residency host`, dejando aproximadamente 31,6 GiB de expertos en RAM del sistema. Con una tarjeta de 48 GB todos los expertos deberian caber en GPU, aunque el autor especifica que no lo ha medido.
- RAM del sistema: debe alojar unos 31,6 GiB de expertos en modo `host`; si no hay RAM libre suficiente, la opcion `--expert-residency disk` descarga expertos a disco a costa de latencia.
- GPU recomendadas: RTX de 24 GB (por ejemplo, una serie 3090 o 4090 en funcion del modelo concreto) como minimo practico segun el autor; tarjetas de 48 GB (A6000, A40, L40/L40S) para mantener todos los expertos en GPU. No se mencionan A100, H100 ni modelos concretos de RTX en la informacion disponible.
- Compatibilidad de CUDA: la imagen `cuda13.4` cubre las arquitecturas modernas y `cuda12.9` cubre Pascal y Volta.
- Opciones de despliegue: NInfer-all es el unico runtime soportado, con binarios para Linux y Windows o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: no disponibles, aunque la cabeza MTP y la decodificacion especulativa estan orientadas a reducir la latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y tamano | KL frente al base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B OrbitQuant STQ 3bit NInfer-all (este) | 95B totales / ~7B activos | `.ninfer`, 39,5 GB totales (texto 37,2 GB) | 0,020 | mistral-5-ecosystem-open-weight-license | NInfer-all |
| NemoChonk Nano 95B-A7B OrbitQuant STQ 2.5bit NInfer-all | 95B totales / ~7B activos | `.ninfer`, 5,6 GB menos | 0,035 | mistral-5-ecosystem-open-weight-license | NInfer-all |
| GGUF IQ3_XXS (ISTA-DASLab) | 95B totales / ~7B activos | GGUF, 0,2 GB menos | 0,052 | no disponible | llama.cpp y compatibles |
| GGUF IQ2_S (ISTA-DASLab) | 95B totales / ~7B activos | GGUF, 3,2 GB menos | 0,072 | no disponible | llama.cpp y compatibles |
| GGUF IQ2_XS (ISTA-DASLab) | 95B totales / ~7B activos | GGUF, 6,1 GB menos | 0,114 | no disponible | llama.cpp y compatibles |
| NemoChonk Nano 95B-A7B Preview MXFP4 NInfer-all (release) | 95B totales / ~7B activos | `.ninfer`, 61,1 GB | referencia | mistral-5-ecosystem-open-weight-license | NInfer-all |

## Limitaciones y advertencias

- El fichero solo funciona con NInfer-all 2026-12-27.18 o posterior. No es compatible con llama.cpp, vLLM, Ollama ni TGI, lo que restringe el ecosistema de herramientas y su portabilidad.
- La licencia es `mistral-5-ecosystem-open-weight-license`; antes de usarlo comercialmente debe revisarse el `LICENSE.md` incluido, no solo la etiqueta `other` de Hugging Face.
- La cuantizacion a 3 bits con expertos en 2-4 bits reduce la fidelidad frente al modelo original. Aunque la KL reportada (0,020) es baja, no se han publicado evaluaciones de tareas que confirmen el impacto en codigo, matematicas o multilingue.
- La calibracion parte de los expertos publicados por Mistral en MXFP4, por lo que la precision efectiva tiene doble origen: la cuantizacion original del proveedor y la re-cuantizacion de WaveCut.
- El modo `--expert-residency host` requiere 31,6 GiB de RAM libre; si el rendimiento del intercambio entre RAM y GPU se degrada, la latencia puede aumentar.
- El modo `--expert-residency disk` sacrifica latencia, y la ejecucion con todos los expertos en una tarjeta de 48 GB no ha sido medida por el autor.
- No se documentan sesgos conocidos del modelo base ni riesgo de alucinacion; al ser un modelo multimodal, la generacion sobre imagenes puede inventar contenido no presente en ellas, por lo que requiere validacion en produccion.
- La informacion de idiomas soportados y de soporte de tool calling no esta disponible en la ficha, por lo que no debe asumirse.
- El proyecto depende de un mantenimiento individual financiado por el autor, que busca patrocinadores; la continuidad de los binarios y de la imagen Docker no esta garantizada a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-3bit-NInfer-all
- Fichero de pesos: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-3bit-NInfer-all/blob/main/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-3bit-ninferall-v4.ninfer
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-27.18: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-27.18
- Guia de Mistral 5 Nano en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html#orbitquant-stq
- Cuantizador OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Proyecto sushi (formato STQ): https://github.com/beamivalice/sushi
- Version de 2,5 bits: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-NInfer-all
- Formato de la release en MXFP4: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
