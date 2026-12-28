# WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-NInfer-all

## Resumen

NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-NInfer-all es una cuantizacion de precision mixta del modelo multimodal Mistral NemoChonk Nano 95B-A7B Preview (Mistral 5 Nano), publicada por el usuario WaveCut. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 95 000 millones de parametros totales y 7 000 millones activos, que acepta texto e imagenes como entrada y que en este formato queda comprimido en un unico fichero de 33,9 GB frente a los 61,1 GB de la distribucion MXFP4 original.

La cuantizacion combina dos tecnicas: STQ, el formato de pesos con codificacion trellis del proyecto sushi, y OrbitQuant, el cuantizador desarrollado por el propio autor. Los expertos enrutados quedan en 2,5 bits por peso de media (entre 1,5 y 4 bits segun su importancia), mientras que las demas matrices del modelo de texto se mantienen a 5 bits. El modelo incorpora tambien la torre de vision y MTP, y esta pensado para ejecutarse exclusivamente con el runtime NInfer-all, con soporte de decodificacion especulativa.

Su relevancia ahora es practica: permite ejecutar un MoE de 95B activando solo 7B en una GPU de 24 GB manteniendo el grueso de los expertos en RAM del sistema (26,4 GiB en lugar de 44,6), con una divergencia KL de 0,035 respecto a la release original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, con MTP para decodificacion especulativa |
| Parametros totales | 95B (serie 95B-A7B) |
| Parametros activos | 7B |
| Longitud de contexto | hasta 65 536 tokens (parametro `--max-context 65536` en el ejemplo de ejecucion) |
| Tipos de cuantizacion | STQ trellis-coded + OrbitQuant en precision mixta: 2,5 bits medios en expertos enrutados (1,5 a 4 bits) y 5 bits en el resto de matrices del modelo de texto |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license ("other") |
| Formato de pesos | `.ninfer` (fichero unico propietario de NInfer-all, 31,54 GiB para texto + vision + MTP; 33,9 GB de repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Mixture-of-Experts multimodal de Mistral: 95B de parametros totales con 7B activos por token, torre de vision para entrada image-text-to-text y cabeza MTP (multi-token prediction) que habilita decodificacion especulativa. Sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, el autor aplica cuantizacion posentrenamiento con calibracion que parte de los valores MXFP4 que Mistral publico para los expertos.

La innovacion tecnica principal de esta version es la cuantizacion mixta con asignacion de bits por importancia: los expertos enrutados reciben entre 1,5 y 4 bits por peso (2,5 de media) y el resto de matrices del modelo de texto se mantienen a 5 bits, lo que reduce el modelo de texto a 31,5 GB. El autor reporta una divergencia KL de 0,035 frente a la release, inferior a las de tres GGUF de ISTA-DASLab medidos: IQ3_XXS (0,052, 5,4 GB mas), IQ2_S (0,072, 2,5 GB mas) e IQ2_XS (0,114, 0,5 GB menos). No se aportan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con control de esfuerzo de razonamiento (`reasoning_effort`, por ejemplo "low").
- Procesamiento de imagenes: pipeline `image-text-to-text` con torre de vision activada mediante `--vision`.
- Mixture-of-Experts con 7B parametros activos, lo que mantiene el coste por token de un modelo de 7B pese al tamano de 95B.
- Decodificacion especulativa mediante MTP, orientada a mejorar el throughput en el runtime NInfer-all.
- Servidor compatible con la API `/v1/chat/completions` de estilo OpenAI.
- Soporte de contexto largo de hasta 65 536 tokens.
- Capacidades multilingues: no disponible (no se detallan idiomas soportados).

## Casos de uso

- Inferencia local en equipos con GPU de consumo: una tarjeta de 24 GB ejecuta el modelo con `--expert-residency host`, manteniendo 26,4 GiB de expertos en RAM y colocando en GPU los expertos mas usados, lo que permite probar un MoE de 95B sin hardware de datacenter.
- Asistentes con vision en local: el pipeline image-text-to-text y la torre de vision permiten describir imagenes, extraer informacion de capturas o documentos escaneados sin enviar datos a servicios externos.
- Atencion al cliente multi-turno con contexto largo: la ventana de 65 536 tokens admite conversaciones extensas o documentos adjuntos sin truncado agresivo.
- Sustitucion de endpoints OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores existentes cambiando solo la URL base.
- Evaluacion de cuantizacion mixta en investigacion: con KL de 0,035 frente a la release, sirve como referencia para comparar STQ/OrbitQuant con GGUF IQ2/IQ3 en un pipeline experimental.
- Prototipado de aplicaciones con presupuesto de memoria limitado: el autor indica que con menos RAM libre se puede usar `--expert-residency disk`, permitiendo ejecucion incluso con memoria de sistema reducida a costa de latencia.
- Despliegue en contenedor: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) facilita entornos reproducibles con `docker run --gpus all`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento de calidad es la divergencia KL respecto a la release original y su comparacion con cuantizaciones GGUF de ISTA-DASLab:

| Modelo | KL frente a release | Tamano relativo |
|---|---|---|
| Este modelo (OrbitQuant STQ 2.5bit) | 0,035 | 31,5 GB (texto) |
| GGUF IQ3_XXS | 0,052 | 5,4 GB mas |
| GGUF IQ2_S | 0,072 | 2,5 GB mas |
| GGUF IQ2_XS | 0,114 | 0,5 GB menos |

## Requisitos de hardware

- VRAM minima practica: una GPU de 24 GB ejecuta el modelo con `--expert-residency host`, dejando 26,4 GiB de expertos en RAM del sistema y los mas usados en GPU.
- GPU de 48 GB: el autor indica que deberia alojar todos los expertos sin opcion de residencia en host, aunque aclara que no lo ha medido.
- RAM del sistema: al menos 26,4 GiB libres para `--expert-residency host`; con menos, usar `--expert-residency disk`.
- GPU compatibles: CUDA; la imagen Docker ofrece variante `cuda12.9` para Pascal y Volta, y `cuda13.4` para el resto.
- Opciones de despliegue: exclusivamente NInfer-all (binario Linux/Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all`), con servidor HTTP compatible con `/v1/chat/completions`. No hay soporte mencionado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa por MTP esta habilitada en la arquitectura, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia |
|---|---|---|---|---|
| Este modelo (OrbitQuant STQ 2.5bit) | 95B totales / 7B activos | 65 536 | `.ninfer` / NInfer-all | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (MXFP4) | 95B / 7B activos | no disponible | MXFP4, 61,1 GB | mistral-5-ecosystem-open-weight-license |
| GGUF IQ3_XXS (ISTA-DASLab) | 95B / 7B activos | no disponible | GGUF, 5,4 GB mas que este | no disponible |
| GGUF IQ2_S (ISTA-DASLab) | 95B / 7B activos | no disponible | GGUF, 2,5 GB mas que este | no disponible |
| GGUF IQ2_XS (ISTA-DASLab) | 95B / 7B activos | no disponible | GGUF, 0,5 GB menos que este | no disponible |

## Limitaciones y advertencias

- Dependencia total del runtime NInfer-all: la model card indica explicitamente "Runs only on NInfer-all"; no funciona en vLLM, llama.cpp Oligo Ollama ni TGI sin reconversion.
- Requiere una version de NInfer-all posterior a 2026-12-27.17 o compilar la rama master; la imagen Docker debe corresponder a esa version.
- Licencia `other` (mistral-5-ecosystem-open-weight-license): uso comercial sujeto a los terminos de dicha licencia, no disponible en detalle en la informacion proporcionada.
- Al ser una cuantizacion a 2,5 bits en expertos, hay perdida de fidelidad (KL 0,035 frente a la release); no es el modelo original en precision original.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos en la informacion disponible.
- No se listan idiomas soportados; las capacidades multilingues no estan verificadas.
- El modelo base es una version "Preview", con possible cambios en la release final.
- El autor advierte que no ha medido la configuracion sin `--expert-residency host` en tarjeta de 48 GB.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha; ecosistema de adopcion reducido.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-NInfer-all)
- [Peso `.ninfer` (31,54 GiB)](https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-NInfer-all/blob/main/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-ninferall-v4.ninfer)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Version MXFP4 de referencia en NInfer-all](https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all)
- [Runtime NInfer-all (GitHub)](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Guia de Mistral 5 Nano en NInfer-all](https://iamwavecut.github.io/ninfer-all/docs/mistral5.html#orbitquant-stq)
- [Cuantizador OrbitQuant](https://github.com/iamwavecut/OrbitQuant)
- [Proyecto sushi (formato STQ)](https://github.com/beamivalice/sushi)
- [Contacto del autor](https://selit.ski/#contact)
