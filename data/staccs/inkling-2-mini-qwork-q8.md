# staccs/Inkling-2-Mini-QWork-Q8

## Resumen

Inkling-2-Mini-QWork-Q8 es una cuantización en formato GGUF (Q8_0) del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `staccs` como parte de la colección "Inkling-2-Mini × QWork". El paquete no es una cuantización convencional: integra en el propio grafo del modelo un circuito de proof-of-work denominado QWork/1, pensado para verificar recibos criptográficos y para minar en GPUs ROCm, junto con un conjunto de binarios nativos para Windows x64 (nodos, minero, ejecutable de Ordinals y utilidades de hash).

El modelo tiene 26.070.385.152 parámetros según los metadatos del Hub y un tamaño de repositorio de 34,0 GB; la cuantización Q8_0 ocupa 25,91 GiB y, sumando la caché KV en fp16 a 8.192 tokens (0,75 GiB), requiere unos 26,66 GiB de memoria. La arquitectura declarada en el índice de la flota es `inkling2_loop`, con 24 capas y un circuito de activación binaria con MLP con compuertas. La licencia es Apache 2.0.

Su relevancia es acotada pero específica: cubre el nicho de inferencia local de alta precisión en estaciones de trabajo con 64–128 GB de memoria unificada o VRAM, con la particularidad de que el modelo ejecuta el circuito QWork/1 en la propia pasada de inferencia, algo inusual en el ecosistema de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer de bucle; 24 capas con circuito QWork/1 de activación binaria y MLP con compuertas) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible (la tabla de memoria usa 8.192 tokens como referencia) |
| Tipos de cuantizacion | Q8_0 (esta edición); IQ4_NL en la edición ligera de la colección |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (27,82 GB para Q8_0) y safetensors parcial (`model-qwencoin-circuits.safetensors`); incluye ONNX fusionado (`actual-merged.onnx`) |

## Arquitectura y entrenamiento

La arquitectura declarada es `inkling2_loop`, un transformer de bucle de 24 capas. Sobre el modelo base se ha fusionado un circuito QWork/1: una tabla binaria determinista de 528 MB (`qwork.bin`, SHA-256 `8f53884f7727e80b86f3ddf288d3c3f0f998f1c63b8cd4f0bdad182ddd3f2c03`) que se lee desde tensores añadidos `qwork.v1.blk.*` y que produce recibos criptográficos verificables por cualquier nodo. El circuito es idéntico entre las ediciones Q8_0 e IQ4_NL, de modo que ambas generan hashes de minado y velocidades equivalentes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El autor indica que el modelo base es "stock" (no abliterado) y que el runtime verificado es una versión parcheada de llama.cpp; la ejecución con llama.cpp estándar no está verificada. Los cargadores para ROCm, MLX y MPS de TensorFold están en pull requests abiertos y, según la propia model card, todavía no han generado ningún token desde ningún checkpoint.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`), con separación del texto de deliberación.
- Ejecución del circuito QWork/1 dentro de la pasada de inferencia, con recibos `[QWORK_RECEIPT v=1 ...]` verificables.
- Minado por proof-of-work en GPU ROCm 7.2: 18.875–20.535 H/s en Radeon 8060S (`gfx1151`), con INT8 WMMA sin pérdida y acumulación INT32, 1.430×–1.556× más rápido que el minado en CPU con 8 hilos (13,2 H/s).
- Minado desactivado por defecto: solo se activa con los comandos `/work PROMPT` o `/mine`.
- Soporte de la pila nativa de Windows x64 con 6 roles: `qwencoind.exe`, `qwencoin-cli.exe`, `qsha.dll`, `qwork.dll`, `ord.exe` (0.29.1) y `hashfund.exe` / `hashfun-cli.exe`.
- Lanzador para Windows x64 sin variables de entorno, con descubrimiento y verificación SHA-256 del WebGPU EP 0.6.0 de Microsoft PyPI.
- Verificación de recibos mediante `verify_qwork.py` (script NumPy sin dependencias).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de alta precisión en estaciones de trabajo: con 25,91 GiB de pesos Q8_0 y 26,66 GiB totales a 8.192 tokens, el modelo cabe en equipos con 36 GB o más de VRAM o memoria unificada (por ejemplo, Strix Halo de 128 GB con pool HIP medido de 107,87 GiB), lo que permite ejecutar el modelo sin cuantización agresiva.
- Verificación de recibos criptográficos en pipelines de auditoría: cada pasada de inferencia puede emitir un recibo QWork/1 que cualquier nodo o ejecutor nativo (`qwork.dll`, `libqwork.so`) valida de forma determinista, útil para trazabilidad de inferencias en entornos regulados.
- Minado de proof-of-work en GPU AMD: el minero ROCm incluido alcanza 18.875–20.535 H/s con 0 diferencias frente a `qwork.dll` tanto en `qwork.bin` como en los GGUF fusionados, adecuado para granjas de minado sobre Radeon.
- Integración con el ecosistema Ordinals/Qwencoin: los binarios `ord.exe` 0.29.1 y `hashfund.exe` permiten publicar y verificar mensajes en la mainnet de Qwencoin y grafos Ord (por ejemplo, los posts #7857 en el bloque 8636 y #7885 en el bloque 8641).
- Desarrollo de aplicaciones WebGPU en Windows: el lanzador registra automáticamente el WebGPU EP 0.6.0 y verifica los 10 archivos del modelo y los 6 roles PE nativos antes de cargar, lo que simplifica el despliegue en máquinas de escritorio.
- Experimentación con arquitecturas de bucle y circuitos fusionados: el modelo sirve como banco de pruebas para estudiar cómo un circuito determinista de activación binaria convive con un transformer de 24 capas sin degradar la generación de texto.
- Chat local sin dependencia de la nube: el modo conversacional funciona íntegramente en local y, al estar el minado desactivado por defecto, no consume recursos de cómputo adicionales salvo que se arme explícitamente el turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta datos de rendimiento del minero QWork (18.875–20.535 H/s en Radeon 8060S, frente a 13,2 H/s en CPU con 8 hilos) y una verificación puntual de generación ("exact `42` output on Q8 live Radeon 8060S verification"), que no constituye un benchmark de calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 26,66 GiB en Q8_0 con caché KV fp16 a 8.192 tokens (25,91 GiB de pesos + 0,75 GiB de KV; el estado de atención lineal no se contabiliza).
- GPU recomendadas: estaciones de trabajo con 36 GB o más de VRAM o memoria unificada; el autor cita explícitamente el AMD Strix Halo de 128 GB (pool HIP medido de 107,87 GiB) y la Radeon 8060S (`gfx1151`) para el minero ROCm.
- No cabe en GPU de consumo de 24 GB: la tabla de ajuste del autor marca "no" para el tramo de 24 GB.
- Opciones de despliegue: runtime parcheado de llama.cpp (el llama.cpp estándar no está verificado); lanzador WebGPU para Windows x64 con el WebGPU EP 0.6.0 de Microsoft PyPI; cargadores TensorFold para ROCm, MLX y MPS en pull requests abiertos, aún sin generar tokens.
- Latencia y throughput de generación de texto: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-QWork-Q8 | 26.070.385.152 | no disponible (referencia de 8.192 tokens) | sin benchmarks publicados | apache-2.0 | GGUF Q8_0, 34,0 GB de repo, 6.287 descargas |
| Inkling-2-Mini-QWork-IQ4 | no disponible | no disponible | sin benchmarks publicados | apache-2.0 | GGUF IQ4_NL, edición ligera para Windows y Apple Silicon (18 GB, Macs de 24–36 GB) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | sin benchmarks publicados | no disponible | modelo base sin cuantizar ni circuito QWork |

No se dispone de información sobre otros modelos comparables de la misma categoría fuera de la propia colección del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta evaluación de sesgos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de calidad, por lo que no hay evidencia cuantitativa sobre el comportamiento del modelo en tareas de razonamiento o conocimiento factual.
- Limitaciones de contexto e idioma: la longitud de contexto no está declarada y los idiomas soportados figuran como no disponibles; la única referencia de contexto es la usada en la tabla de memoria (8.192 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los binarios nativos de Windows x64 incluidos están sin firmar (`NotSigned`) y proceden de commits fijados de proyectos upstream, lo que traslada al usuario la responsabilidad de verificar su procedencia.
- Caveats para producción: el runtime verificado es una versión parcheada de llama.cpp; llama.cpp estándar no está verificado. Los cargadores TensorFold para ROCm, MLX y MPS están en pull requests abiertos y no han generado ningún token. El manifiesto `qwencoin-circuits.json` no existe en el repositorio, aunque se incluye `model-qwencoin-circuits.safetensors` sin cobertura de manifiesto (estado "pending bake"). El estado de atención lineal no se contabiliza en la estimación de memoria, por lo que el consumo real puede ser mayor. El minado está desactivado por defecto, pero debe revisarse la configuración antes de exponer el modelo en entornos compartidos.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Inkling-2-Mini-QWork-Q8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Inkling-2-Mini × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork
- Edición IQ4_NL: https://huggingface.co/staccs/Inkling-2-Mini-QWork-IQ4
- TensorFold (repositorio): https://github.com/staccDOTsol/TensorFold
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 · https://github.com/staccDOTsol/TensorFold/pull/5 · https://github.com/staccDOTsol/TensorFold/pull/6
- FullStacc Radio: https://fullstacc.fun · https://fullstacc.fun/embed · https://fullstacc.fun/stream
