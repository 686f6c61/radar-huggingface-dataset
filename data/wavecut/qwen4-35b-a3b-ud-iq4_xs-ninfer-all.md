# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture of experts (MoE) de 35.000 millones de parametros totales con unos 3.000 millones activos por token, desarrollado por Qwen. Esta ficha corresponde a un artefacto derivado: la cuantizacion dinamica UD-IQ4_XS de Unsloth, reempaquetada por WaveCut en el formato propietario NInfer v3 para su fork NInfer-all. El modelo original combina 40 capas (30 Gated DeltaNet y 10 de atencion dispersa QSA), 256 expertos enrutados por capa (8 activos mas uno compartido), un tower de vision y un bloque MTP para decodificacion especulativa.

La relevancia de esta publicacion es practica: ofrece un GGUF de ~43 GB que cabe en una GPU de consumo de gama alta como la RTX 3090 (24 GB) mediante descarga parcial de expertos, con decodificacion especulativa integrada (MTP) y soporte de entrada imagen-texto. No obstante, el artefacto solo es compatible con NInfer-all, un fork no oficial; las builds estandar de NInfer lo rechazan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados + 1 compartido, tower de vision y bloque MTP |
| Parametros totales | 35B (A3B) |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (gate/up de expertos), Q4_K (down de expertos), Q5_K (QKV/gate de GDN, token table, matrices MTP), Q6_K (output head, proposal head), Q8_0 (expertos compartidos, proyecciones QSA, output GDN, hiperconexiones), BF16 (routers, indexer, tower de vision, controles GDN), FP32 (normas, A_log, dt_bias) |
| Idiomas soportados | no disponible (el corpus de ranking de la proposal head incluye 1.024 tokens frecuentes en ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3, libreria `ninfer`); tower de vision en `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B con 40 capas, de las cuales 30 son Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 son capas de atencion dispersa QSA (query sparse attention). Cada capa MoE dispone de 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido, lo que da unos 3B de parametros activos. Incorpora un hashed n-gram embedding, un tower de vision para entrada imagen-texto y un bloque MTP (multi-token prediction) con su proposal head para decodificacion especulativa.

Este artefacto concreto no reentrena el modelo: conserva los bloques ggml del GGUF de Unsloth byte a byte, salvo las matrices de hiperconexion (Q6_K/Q5_K en el GGUF) que se recuantizan a Q8_0, y los routers que pasan de F32 a BF16 (valor exacto). La proposal head retiene 131.072 filas del output head en sus bloques Q6_K, correspondientes a los tokens mas frecuentes del corpus de ranking del repositorio. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia (commit `e45bb952`), tomados de la revision `400b9113` del GGUF de Unsloth; el resto de pesos no cambio. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B activos.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el tower de vision incluido en el artefacto.
- Decodificacion especulativa nativa mediante el bloque MTP y su proposal head, que verifica los drafts contra el output head completo.
- Soporte de contexto largo mediante las 30 capas Gated DeltaNet, aunque la longitud exacta de contexto no esta disponible.
- Capacidades multilingues: no disponibles como lista oficial; el corpus de la proposal head incluye 1.024 tokens frecuentes en ruso.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto de 43,3 GB esta pensado para ejecutarse en una RTX 3090 (24 GB) con descarga parcial de expertos desde disco o RAM, gracias a que los expertos estan almacenados en orden expert-major (un experto es un rango contiguo de bytes).
- Asistentes multimodales de escritorio: al incluir el tower de vision en BF16 (0,9 GB) y el preprocesador de imagen y video, permite construir un asistente local que responde preguntas sobre imagenes sin depender de APIs externas.
- Generacion de texto con latencia reducida: el bloque MTP integrado permite decodificacion especulativa, util en entornos interactivos donde se quiere amortizar el coste de leer expertos desde disco.
- Experimentacion con arquitecturas hibridas: las 30 capas Gated DeltaNet y 10 QSA lo convierten en un banco de pruebas para investigar atencion lineal y dispersa en produccion.
- Servicio de chat multilingue con enfasis en ruso: la proposal head prioriza 1.024 tokens rusos frecuentes, lo que sugiere un sesgo hacia ese idioma en la generacion especulativa.
- Evaluacion de cuantizacion mixta: al mantener tipos ggml por tensor (IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16), sirve para estudiar el impacto de la precision mixta en calidad y velocidad frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 43,3 GB en disco; en una GPU de 24 GB (RTX 3090) solo cabe una fraccion de los expertos, por lo que se requiere descarga parcial desde disco o RAM. No se dispone de cifras exactas de VRAM en inferencia.
- GPU recomendadas: RTX 3090 (etiqueta explicita del autor); para carga completa, GPUs con 48 GB o mas (A6000, A100 80GB, H100) aunque no estan confirmadas en la informacion.
- Cabe en GPU de consumo: si, en RTX 3090 con descarga parcial de expertos; no cabe completa en GPUs de 24 GB o menos.
- Opciones de despliegue: exclusivamente NInfer-all (fork de WaveCut), desde sus releases en GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan el archivo. No hay soporte documentado para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Este artefacto (WaveCut NInfer v3) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, solo con NInfer-all |

La diferencia clave frente a las dos alternativas es el formato: el original y el GGUF de Unsloth son compatibles con ecosistemas estandar (transformers, llama.cpp), mientras que este artefacto requiere el fork NInfer-all y ofrece decodificacion especulativa MTP y tower de vision empaquetados. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona con NInfer-all (commit `e626020593` o posterior); las builds estandar de NInfer lo rechazan. No es desplegable en llama.cpp, vLLM, Ollama ni TGI.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni benchmarks; al ser una cuantizacion mixta agresiva (IQ4_XS en gate/up de expertos), puede degradar la precision frente al modelo original.
- Sesgo linguistico en la proposal head: prioriza 1.024 tokens rusos frecuentes, lo que puede sesgar la generacion especulativa hacia ese idioma.
- Actualizacion del bloque MTP: si se descargo el archivo antes del 7 de diciembre de 2026, contiene el bloque MTP antiguo y debe descargarse de nuevo; las caches de disco y perfiles de expertos previos no son reutilizables.
- Longitud de contexto e idiomas oficiales no disponibles: no se puede garantizar el comportamiento en contextos largos ni la cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto depende de un fork no oficial mantenido por un particular que solicita patrocinio para costear las GPU; el soporte a largo plazo no esta garantizado.
- Requisitos de disco y memoria: 43,3 GB de repo mas el coste de descarga parcial de expertos en GPUs de 24 GB, lo que implica latencia dependiente del almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de compatibilidad: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit de Qwen con el bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
