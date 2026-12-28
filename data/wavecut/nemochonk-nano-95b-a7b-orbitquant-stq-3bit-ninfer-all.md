# WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-3bit-NInfer-all

## Resumen

NemoChonk Nano 95B-A7B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Mistral AI, publicado en su version Preview bajo la licencia Mistral 5 Ecosystem Open Weight. Esta ficha corresponde a una cuantizacion de terceros realizada por WaveCut mediante su herramienta OrbitQuant con formato de pesos STQ (trellis-coded) a 3 bits de media, distribuida en un unico archivo `.ninfer` de 39,5 GB para el runtime NInfer-all.

El modelo base combina 95.000 millones de parametros totales con 7.000 millones activos por token, e incluye torre de vision y Multi-Token Prediction (MTP) para decodificacion especulativa. La cuantizacion reduce el peso del modelo de los 61,1 GB del formato de release (MXFP4) a 39,5 GB, permitiendo ejecutarlo en una GPU de 24 GB con los expertos en RAM del host (31,6 GiB) o en disco. La ficha tecnica es relevante para desarrolladores que necesitan evaluar si esta variante cuantizada es viable en su hardware frente a las alternativas GGUF de ISTA-DASLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con torre de vision y Multi-Token Prediction (MTP) |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | Hasta 65.536 tokens (configurado con `--max-context 65536`) |
| Tipos de cuantizacion | STQ 3 bits (expertos enrutados, 2-4 bits segun importancia; resto de matrices del modelo de texto a 5 bits); existe version 2,5 bits (KL 0,035) y 3 bits (KL 0,020) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License |
| Formato de pesos | `.ninfer` (formato propietario del runtime NInfer-all); archivo unico de 36,79 GiB (39,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts con 95B parametros totales y 7B activos, e incorpora una torre de vision para entrada de imagen y texto, ademas de Multi-Token Prediction (MTP) que habilita decodificacion especulativa. El modelo base fue desarrollado y entrenado por Mistral AI; esta ficha es una cuantizacion de terceros que no aporta datos sobre el entrenamiento original (tokens, composicion del dataset, RLHF/DPO).

La innovacion tecnica destacable de esta variante es el esquema de cuantizacion: STQ es el formato de pesos trellis-coded del proyecto sushi, aplicado por el cuantizador OrbitQuant de WaveCut. Los expertos enrutados se cuantizan a 3 bits de media (rango 2-4 bits segun importancia), partiendo de los pesos MXFP4 publicados por Mistral, mientras que el resto de matrices del modelo de texto se mantienen a 5 bits. La fidelidad medida frente al modelo de release es una divergencia KL de 0,020, mejor que las tres variantes GGUF de ISTA-DASLab medidas (IQ3_XXS con KL 0,052, IQ2_S con KL 0,072 e IQ2_XS con KL 0,114). Incluye MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento.
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`, torre de vision incluida).
- Decodificacion especulativa mediante Multi-Token Prediction (MTP).
- Razonamiento con esfuerzo configurable (`reasoning_effort` en la API, por ejemplo `low`).
- Ejecucion como servidor compatible con API OpenAI (`/v1/chat/completions`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE de 95B en una GPU de 24 GB: con `--expert-residency host` los expertos ocupan 31,6 GiB en RAM del host y los mas usados se mantienen en GPU, permitiendo ejecutar el modelo en tarjetas consumer de 24 GB.
- Servidor local compatible con OpenAI: el runtime expone `/v1/chat/completions`, de modo que se puede integrar como backend en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el codigo cliente.
- Analisis de imagenes y documentos: la torre de vision permite entrada `image-text-to-text` para tareas de descripcion, extraccion o preguntas sobre imagenes.
- Despliegue en contenedor Docker con GPU: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) permite levantar el servidor en entornos con GPU NVIDIA, util para pruebas reproducibles y CI.
- Contexto largo de hasta 65.536 tokens: adecuado para conversaciones multi-turno extensas, analisis de documentos largos o resumenes con mucho contexto.
- Prototipado con decodificacion especulativa: el MTP incluido permite reducir latencia en generacion autoregresiva, util en aplicaciones interactivas donde el tiempo de respuesta es critico.
- Evaluacion comparativa de cuantizaciones: la variante 3 bits (KL 0,020) frente a la 2,5 bits (KL 0,035) permite elegir el equilibrio tamano-fidelidad segun la RAM disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion (divergencia KL frente al modelo de release):

| Variante | Tamano relativo | KL frente al release |
|---|---|---|
| OrbitQuant STQ 3 bits (esta ficha) | 37,2 GB (modelo de texto) | 0,020 |
| OrbitQuant STQ 2,5 bits | 5,6 GB menos | 0,035 |
| ISTA-DASLab IQ3_XXS | 0,2 GB menos | 0,052 |
| ISTA-DASLab IQ2_S | 3,2 GB menos | 0,072 |
| ISTA-DASLab IQ2_XS | 6,1 GB menos | 0,114 |

## Requisitos de hardware

- VRAM: una GPU de 24 GB ejecuta el modelo con los expertos en RAM del host (`--expert-residency host`), donde ocupan 31,6 GiB. Una tarjeta de 48 GB deberia alojar todos los expertos, aunque el autor indica que no lo ha medido.
- RAM del host: al menos 31,6 GiB libres para la residencia de expertos; con menos RAM disponible se puede usar `--expert-residency disk`.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona tarjetas de 24 GB y 48 GB. La imagen Docker `cuda12.9` esta pensada para Pascal y Volta; `cuda13.4` para el resto.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con expertos en RAM del host.
- Opciones de despliegue: exclusivamente NInfer-all (version 2026-12-27.18 o posterior), en Linux o Windows, o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usa el formato propietario `.ninfer`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrbitQuant STQ 3 bits (esta ficha) | 95B totales / 7B activos | 65.536 | 0,020 | Mistral 5 Ecosystem Open Weight | Solo NInfer-all |
| OrbitQuant STQ 2,5 bits | 95B / 7B | no disponible | 0,035 | Mistral 5 Ecosystem Open Weight | Solo NInfer-all |
| ISTA-DASLab IQ3_XXS | 95B / 7B | no disponible | 0,052 | Mistral 5 Ecosystem Open Weight | GGUF |
| ISTA-DASLab IQ2_S | 95B / 7B | no disponible | 0,072 | Mistral 5 Ecosystem Open Weight | GGUF |
| ISTA-DASLab IQ2_XS | 95B / 7B | no disponible | 0,114 | Mistral 5 Ecosystem Open Weight | GGUF |

Las variantes GGUF de ISTA-DASLab son comparables en tamano (entre 0,2 y 6,1 GB menos que el modelo de texto de esta ficha) pero muestran una divergencia KL mayor frente al modelo de release. La ventaja de las GGUF es la compatibilidad con el ecosistema llama.cpp; la de esta variante es la fidelidad, a cambio de depender exclusivamente de NInfer-all.

## Limitaciones y advertencias

- Dependencia exclusiva del runtime NInfer-all: el formato `.ninfer` no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue a un proyecto mantenido por un unico autor.
- Requiere NInfer-all 2026-12-27.18 o posterior; versiones anteriores no cargaran el archivo.
- La licencia Mistral 5 Ecosystem Open Weight puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE.md del modelo base antes de usarlo en produccion.
- El modelo base es una version Preview de Mistral, por lo que su comportamiento puede cambiar en versiones estables.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- La cuantizacion a 3 bits introduce perdida de fidelidad (KL 0,020 frente al release); en tareas sensibles a precision puede ser preferible el formato MXFP4 original (61,1 GB).
- El rendimiento en una tarjeta de 48 GB con todos los expertos en GPU no ha sido medido por el autor.
- El proyecto depende de financiacion del autor; la model card indica que busca patrocinadores a largo plazo para costear las GPU de desarrollo, lo que es un riesgo de continuidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-3bit-NInfer-all
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 2,5 bits: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-NInfer-all
- Version MXFP4 en NInfer-all: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guia de Mistral 5 Nano en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html#orbitquant-stq
- Proyecto OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Proyecto sushi (formato STQ): https://github.com/beamivalice/sushi
- Contacto del autor: https://selit.ski/#contact
