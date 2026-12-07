# Olicorne/parakeet-tdt-0.6b-v3-redux-UltiMed-experimental-onnx

## Resumen

Parakeet TDT 0.6B v3 Redux UltiMed Experimental ONNX es un modelo de reconocimiento automático del habla (ASR) para frances, especializado en vocabulario medico, publicado por el desarrollador independiente Olicorne. No es un modelo entrenado de cero ni un fine-tune convencional: es un hibrido de aritmetica de pesos que combina el encoder ternario de `moondream/parakeet-redux` con el delta aprendido por el fine-tune medico UltiMed v2 sobre el modelo base `parakeet-tdt-0.6b-v3-ultra`. El objetivo es ofrecer la menor huella de descarga posible dentro de la familia, manteniendo parte de la mejora en terminologia medica.

La arquitectura subyacente es NeMo Conformer con decodificacion TDT (Token-and-Duration Transducer), con 0.6 mil millones de parametros y 24 capas de encoder. La innovacion del modelo redux es que todos los pesos del encoder son ternarios (-1, 0, +1) multiplicados por una escala por bloque de 128, lo que permite empaquetarlos sin perdida a 2 bits. Como el fine-tune UltiMed solo entreno las 4 ultimas capas del encoder, el delta es exactamente cero en las capas 0 a 19, de modo que el hibrido conserva el empaquetado ternario en esas capas y solo materializa pesos densos en las capas 20 a 23, empaquetadas a 8 bits (empaquetado mixto).

El resultado es un encoder de 185 MB comprimido con zstd (frente a 598 MB del UltiMed v2 int8 y 135 MB del redux puro) y un decoder int8 de 24 MB. Esta pensado exclusivamente para CPU y WASM, ya que el encoder de 2 bits provoca fallos de acceso a memoria en el proveedor CUDA de onnxruntime. La model card lo marca explicitamente como experimental y de uso solo en investigacion, no para despliegue clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decoder TDT (Token-and-Duration Transducer), 24 capas de encoder |
| Parametros totales | 0.6 mil millones (600 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio; preprocesador `nemo128.onnx`) |
| Tipos de cuantizacion | Encoder: 2 bits ternario sin perdida (bloque 128) en capas 0-19 y 8 bits (bloque 64) en capas 20-23 y proyeccion de subsampling; decoder: int8 (embeddings y LSTM) con MatMuls del joint en fp32, o fp32 completo para decodificacion por lotes |
| Idiomas soportados | Frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (MatMulNBits para el encoder), ficheros `.zst` precomprimidos; `vocab.txt`, `config.json`, `nemo128.onnx` en la raiz |

## Arquitectura y entrenamiento

El modelo es un hibrido de aritmetica de tareas construido con la receta `encoder = redux encoder + 1.0 * (UltiMed encoder - ultra encoder)` y `decoder = redux decoder + 1.0 * (UltiMed decoder - ultra decoder)`. Los tres modelos intervinientes (redux, UltiMed v2 y parakeet-ultra) comparten arquitectura, tokenizer y nombres de inicializadores, lo que hace posible la combinacion capa a capa. El fine-tune UltiMed v2 congela todas las capas del encoder salvo las 4 ultimas, de modo que el delta en las capas 0 a 19 es exactamente cero (verificado capa por capa) y esas capas permanecen con los pesos ternarios del redux, empaquetados sin perdida a 2 bits: 220 MatMuls a 2 bits y 45 a 8 bits.

No hay entrenamiento adicional en este artefacto: es una mezcla de pesos, no un fine-tune. La reconstruccion de 2026-11-22 toma el delta de UltiMed v2 en lugar de UltiMed v1, lo que reduce el WER medico entre 1.3 y 2.4 puntos y eleva el FLEURS fr de 6.30 % a 6.83 %. El delta de v2 es mayor y comprime peor, por lo que el encoder crece de 172 a 185 MB en zstd. El grafo de atencion tambien se simplifico desde 2026-10-22: se sustituye el `rel_shift` por capa de NeMo (Pad, Reshape, Slice, Reshape, Slice) por un unico Gather sobre un indice de posicion compartido por las 24 capas, pasando de 2264 a 1891 nodos con salidas identicas (diferencia absoluta maxima 0.0 en onnxruntime CPU, lotes de 1 y 2). El dataset de fine-tune asociado es `Olicorne/UltiMed-ASR-FR-v2`.

## Capacidades

- Reconocimiento automatico del habla en frances con decodificacion TDT (predice tokens y duraciones de forma conjunta).
- Transcripcion especializada en vocabulario medico y terminologia clinica en frances.
- Ejecucion en CPU y en WebAssembly (WASM), incluido el despliegue en navegador mediante Parakeet Web.
- Decodificacion por lotes con el decoder fp32 (el decoder int8 usa una escala de cuantizacion de activaciones por lote y puede hacer que una transcripcion dependa de sus vecinos de lote).
- No soporta tool calling, function calling, agentes, vision, audio de entrada mas alla del propio ASR ni modo de razonamiento extendido.
- Capacidad multilingue limitada al frances; no se declaran otros idiomas.

## Casos de uso

- Transcripcion de dictados medicos en frances: el modelo incorpora el delta del fine-tune UltiMed v2 en las 4 ultimas capas del encoder, lo que reduce el WER en vocabulario medico (6.92 % a 4.99 % en el conjunto de diccionario) frente a la mezcla basada en UltiMed v1, y su tamano de 185 MB permite distribuirlo en entornos con ancho de banda limitado.
- Despliegue en navegador sin backend: el encoder w2a8 y el decoder int8 se ejecutan en WASM mediante onnx-asr, lo que permite ofrecer dictado medico en una aplicacion web sin enviar audio a un servidor, util para requisitos de privacidad.
- Prototipado rapido en portatiles sin GPU: al estar disenado solo para CPU, se puede ejecutar en equipos de desarrollo convencionales con onnxruntime, con un coste medido de aproximadamente 1.43-1.45 segundos por clip en 12 nucleos (frente a 1.26-1.11 del redux puro).
- Investigacion sobre cuantizacion ternaria y aritmetica de pesos: sirve como caso de estudio reproducible de empaquetado mixto (2 bits sin perdida en capas congeladas, 8 bits en capas entrenadas) y de su impacto en WER y en tamano de descarga.
- Evaluacion comparativa de pipelines ASR medicos: permite contrastar en CPU el equilibrio precision/tamano frente a UltiMed v2 int8 (598 MB, mas preciso) y redux puro (135 MB, menos preciso) dentro de la misma familia y tokenizer.
- Transcripcion por lotes de audios medicos en servidores sin GPU: usando el decoder fp32 para evitar la dependencia de lote del decoder int8, se puede procesar un conjunto de grabaciones en un servidor CPU estandar.
- No es adecuado para despliegue clinico en produccion segun la propia model card, que lo restringe a uso en investigacion.

## Benchmarks y rendimiento

| Metrica | Este modelo (mezcla v2) | Mezcla v1 (2026-10-07) | UltiMed v2 int8 | Redux puro |
|---|---|---|---|---|
| WER diccionario medico | 4.99 % | 6.92 % | no disponible en la informacion | no disponible en la informacion |
| FLEURS fr | 6.83 % | 6.30 % | no disponible en la informacion | no disponible en la informacion |
| Encoder (zstd) | 185 MB | 172 MB | 598 MB | 135 MB |
| Decoder int8 (zstd) | 24 MB | no disponible | 13 MB | 13 MB |
| Tiempo por clip en CPU (s) | no remedido (grafo identico al de v1) | 1.43 / 1.45 | 1.45 / 1.32 | 1.26 / 1.11 |

Mediciones en CPU con onnxruntime, lote 1, decoder int8, 200 clips de test de diccionario, 12 nucleos, dos pasadas en orden alterno. El modelo es un 25 % mas lento que redux y no mas rapido que UltiMed int8. La velocidad en navegador (WASM) no se ha medido.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. El encoder de 2 bits provoca un acceso ilegal a memoria en el proveedor CUDA de onnxruntime-gpu 1.30.0 (2026-10-06), por lo que no es desplegable en GPU con esa configuracion.
- GPU recomendadas: ninguna para este artefacto; en GPU se recomienda usar UltiMed int8, que es mas rapido y mas preciso.
- Consumer GPU: no procede; el modelo no funciona en el proveedor CUDA de onnxruntime.
- Despliegue: onnxruntime en CPU, onnx-asr, y Parakeet Web sobre WASM en navegador.
- Latencia: aproximadamente 1.43-1.45 segundos por clip en CPU de 12 nucleos (medicion de la build v1, con grafo y empaquetado equivalentes); la velocidad en WASM no esta medida.
- Almacenamiento: 185 MB de encoder y 24 MB de decoder int8 comprimidos con zstd (44 MB el decoder fp32), mas los ficheros de configuracion y el preprocesador en la raiz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medico (diccionario) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (redux + UltiMed v2) | 600 M | no disponible | 4.99 % | CC-BY-4.0 | ONNX, CPU/WASM, 185 MB encoder |
| Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v2-onnx | 600 M | no disponible | no disponible (referencia de mayor precision segun la model card) | CC-BY-4.0 | ONNX, 598 MB encoder int8 |
| moondream/parakeet-redux | 600 M | no disponible | no disponible | no disponible en la informacion | ONNX, 135 MB encoder |
| Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx | 600 M | no disponible | no disponible | no disponible en la informacion | ONNX, base del fine-tune |

## Limitaciones y advertencias

- Es una mezcla aritmetica de pesos, no un modelo entrenado; la model card lo marca como experimental y de uso exclusivo en investigacion, no para despliegue clinico.
- Solo admite frances; no hay soporte declarado de otros idiomas.
- El encoder de 2 bits falla en el proveedor CUDA de onnxruntime (acceso ilegal a memoria con onnxruntime-gpu 1.30.0), por lo que no es viable en GPU.
- El decoder int8 cuantiza las activaciones con una escala por lote, de modo que una transcripcion puede depender de los demas elementos del lote; para decodificacion por lotes debe usarse el decoder fp32.
- Es mas lento que redux (aproximadamente un 25 %) y no mas rapido que UltiMed int8 en CPU de escritorio; su ventaja es el tamano de descarga, no la velocidad.
- Riesgo de alucinacion y de errores en terminologia fuera del dominio medico o en audio con ruido, acentos no cubiertos o solapamiento de hablantes; no se han publicado evaluaciones al respecto en la informacion disponible.
- No se han publicado datos sobre sesgos demograficos o dialectales.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero la propia model card restringe el uso clinico; conviene verificar la compatibilidad con la licencia de los modelos base (`moondream/parakeet-redux` y la familia parakeet de NVIDIA) antes de un uso en produccion.
- El proyecto es autofinanciado y se entrena en una unica GPU de consumo, por lo que la cadencia de mejoras es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-redux-UltiMed-experimental-onnx
- Modelo base redux: https://huggingface.co/moondream/parakeet-redux
- Fine-tune UltiMed v2: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v2-onnx
- Fine-tune UltiMed v1: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v1-onnx
- Modelo base parakeet-ultra: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- Dataset de fine-tune: https://huggingface.co/datasets/Olicorne/UltiMed-ASR-FR-v2
- Sitio del autor: https://olicorne.org
- Claude Code (herramienta usada en la construccion): https://claude.com/claude-code
