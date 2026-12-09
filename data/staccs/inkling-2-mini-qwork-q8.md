# staccs/Inkling-2-Mini-QWork-Q8

## Resumen

Inkling-2-Mini-QWork-Q8 es una cuantización en Q8_0 del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `staccs` como parte de la colección «Inkling-2-Mini × QWork». El modelo base es un transformer de 26.070.385.152 parámetros (aproximadamente 26,1 mil millones) desarrollado por Thinking Machines, y esta versión lo distribuye en formato GGUF de 27,82 GB con precisión de 8 bits, junto con un grafo ONNX fusionado y una tabla de consenso de proof-of-work denominada `qwork.bin`.

La particularidad de esta ficha no es el modelo lingüístico en sí, sino el paquete que lo acompaña: el autor integra un circuito de proof-of-work llamado `QWork/1` directamente en el grafo del modelo, de modo que la inferencia puede verificar recibos criptográficos de la red Qwencoin sin salir del proceso de generación. El repositorio incluye binarios nativos para Windows x64 (demonio de nodo, cliente CLI, minero GPU ROCm, herramientas de Ordinals y utilidades de hash), un lanzador que configura el entorno automáticamente y scripts de verificación independientes en NumPy.

Es relevante ahora porque combina dos tendencias: la cuantización de alta precisión para inferencia local en estaciones de trabajo con mucha memoria (64-128 GB de VRAM o memoria unificada) y la experimentación con mecanismos de consenso y prueba de trabajo embebidos en el propio modelo. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el ecosistema Qwencoin y los binarios incluidos añaden capas de complejidad operativa que conviene evaluar con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura declarada `inkling2_loop` en el índice de la flota); el circuito QWork/1 es un MLP binario de 24 capas con activaciones binarias |
| Parametros totales | 26.070.385.152 (26,1 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 8.192 tokens (según el `config.json` del modelo base, citado para el cálculo de KV en fp16) |
| Tipos de cuantizacion | Q8_0 (esta edición); IQ4_NL en la edición ligera `staccs/Inkling-2-Mini-QWork-IQ4` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, 27,82 GB), safetensors y ONNX (`actual-merged.onnx`) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer de 26,1 mil millones de parámetros con una ventana de contexto de 8.192 tokens según su configuración. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco describe innovaciones de atención o decodificación del modelo lingüístico. La etiqueta de arquitectura que aparece en el índice de la flota es `inkling2_loop`, sin más especificación técnica.

La innovación destacable de este paquete es externa al transformer: el circuito `QWork/1`, un MLP con activaciones binarias de 24 capas con estructura `1024 → 3584 → 1024`, almacenado en la tabla `qwork.bin` (528 MB, SHA-256 `8f53884f...`) y expuesto como tensores `qwork.v1.blk.*` anexados al GGUF. El circuito se ejecuta dentro del grafo del modelo y produce recibos `[QWORK_RECEIPT v=1 ...]` deterministas y verificables de forma independiente. El minero GPU ROCm 7.2 usa WMMA INT8 sin pérdida (`w = 256*hi + lo`, acumulación INT32) y alcanza entre 18.875 y 20.535 H/s en una Radeon 8060S (`gfx1151`), frente a 13,2 H/s con 8 hilos de CPU.

## Capacidades

- Generación de texto conversacional en local, sin APIs en la nube.
- Ejecución del circuito de proof-of-work `QWork/1` dentro del grafo del modelo, con verificación criptográfica de recibos.
- Modo de minado desactivado por defecto: solo se activa con los comandos `/work PROMPT` o `/mine`.
- Separación del texto de deliberación del texto de salida (el autor reporta una salida exacta de `42` en una verificación con Q8 sobre Radeon 8060S).
- Soporte de los seis roles nativos de Windows x64: `qwencoind.exe`, `qwencoin-cli.exe`, `qsha.dll`, `qwork.dll`, `ord.exe` 0.29.1 y `hashfund.exe`/`hashfun-cli.exe`.
- Verificación independiente mediante `verify_qwork.py`, un script NumPy sin dependencias.
- Compatibilidad con endpoints declarada en las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido para el modelo lingüístico.

## Casos de uso

- Inferencia local de alta precisión en estación de trabajo: con 25,91 GiB de pesos en Q8_0 y unos 26,66 GiB contando KV en fp16 a 8.192 tokens, el modelo cabe en equipos de 36 GB o en un Strix Halo de 128 GB, lo que permite ejecutar chat completamente offline sin degradar la precisión a 4 bits.
- Verificación de recibos de proof-of-work en pipelines propios: un nodo puede generar un recibo con el circuito embebido y validarlo después con `qwork.dll`, `libqwork.so` o el script NumPy, lo que sirve para auditar la integridad de registros sin depender de servicios externos.
- Experimentación con consenso en el propio modelo: investigadores que estudien la intersección entre modelos generativos y mecanismos de prueba de trabajo pueden reproducir el circuito `QWork/1` y comparar los hashes entre las ediciones Q8_0 e IQ4_NL, que según el autor producen resultados idénticos porque el minero solo lee los tensores anexados.
- Despliegue en Windows sin configuración manual: el lanzador `launch_inkling_windows.py` descubre, verifica por SHA-256 y registra el WebGPU EP 0.6.0 de Microsoft, además de comprobar los 10 archivos del modelo y los 6 roles PE nativos antes de cargar, lo que reduce el trabajo de puesta en marcha en máquinas Windows.
- Minería GPU en hardware AMD: el minero ROCm 7.2 incluido permite ejecutar el circuito a 18.875-20.535 H/s en una Radeon 8060S, unas 1.430-1.556 veces más rápido que la CPU con 8 hilos, útil para pruebas de rendimiento de circuitos binarios.
- Integración con el ecosistema Ordinals y Qwencoin: los binarios `ord.exe` y `hashfund.exe` permiten publicar mensajes y anclajes en la red, con ejemplos reales de mensajes de mainnet y publicaciones del grafo Ord Qwencoin documentados en la model card.
- Reproducción de investigación en entornos Apple Silicon: la edición IQ4_NL de 18 GB está pensada para Macs de 24-36 GB con un paquete firmado y notarizado por Apple, lo que facilita comparar el mismo circuito en arquitecturas distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas del minero QWork/1 y de la verificación del circuito:

| Metrica | Valor |
|---|---|
| Rendimiento del minero ROCm 7.2 (Radeon 8060S, gfx1151) | 18.875-20.535 H/s |
| Rendimiento del minero CPU (8 hilos) | 13,2 H/s |
| Aceleración GPU frente a CPU | 1.430x-1.556x |
| Diferencias frente a `qwork.dll` en `qwork.bin` y GGUF fusionados | 0 |
| Salida de verificación Q8 en Radeon 8060S | 42 (exacta) |

## Requisitos de hardware

- VRAM estimada para Q8_0: 25,91 GiB de pesos más 0,75 GiB de KV en fp16 a 8.192 tokens, es decir, 26,66 GiB en total (el estado de atención lineal no se contabiliza).
- El presupuesto se calcula como el tamaño del tier menos 2 GiB; con ese criterio, Q8_0 no cabe en 24 GB y sí en 36 GB y en los 128 GB del Strix Halo (que usa un pool HIP medido de 107,87 GiB).
- GPU recomendadas: estaciones de trabajo con 36 GB o más de VRAM, o plataformas de memoria unificada de 128 GB como el Strix Halo con Radeon 8060S.
- No cabe en GPUs de consumo de 24 GB (por ejemplo, RTX 4090) en esta cuantización; para esos equipos existe la edición IQ4_NL de 18 GB.
- Opciones de despliegue: llama.cpp con el runtime parcheado de la flota (`inkling2_loop`); el runtime estándar de llama.cpp no está verificado. También se incluye un grafo ONNX y un lanzador WebGPU para Windows x64.
- TensorFold para ROCm, MLX y MPS está en desarrollo: los cargadores están en PRs abiertos (#4, #5, #6) y, según el autor, todavía no se ha generado ningún token desde esos checkpoints.
- Latencia y throughput de generación de texto: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-QWork-Q8 (este) | 26,1 mil millones | 8.192 | Q8_0, 27,82 GB | Apache 2.0 | Incluye circuito QWork/1 y binarios Windows x64 |
| Inkling-2-Mini-QWork-IQ4 | 26,1 mil millones (base) | 8.192 | IQ4_NL, 18 GB | Apache 2.0 | Edición ligera para Macs de 24-36 GB, paquete firmado por Apple |
| thinkingmachines/Inkling-2-Mini | 26,1 mil millones | 8.192 | safetensors (dtype no indicado) | no disponible en la informacion proporcionada | Modelo base sin cuantizar ni circuito embebido |

No se dispone de datos de benchmarks que permitan comparar el rendimiento lingüístico con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni evaluación multilingüe del modelo base; no hay información sobre idiomas soportados.
- El contexto está limitado a 8.192 tokens según la configuración citada, lo que restringe tareas de documento largo.
- El runtime estándar de llama.cpp no está verificado para esta arquitectura `inkling2_loop`; se requiere el runtime parcheado de la flota QWork.
- Los seis binarios nativos de Windows x64 están sin firmar (`NotSigned`), lo que supone un riesgo de seguridad y puede requerir ajustes en políticas de ejecución.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre, y el modo de circuitos figura como `pending bake`; conviene auditar el contenido antes de usarlo en producción.
- El minado está desactivado por defecto, pero la presencia de componentes de prueba de trabajo y de nodos de red añade superficie de ataque y consumo de recursos si se activa.
- TensorFold para ROCm, MLX y MPS no está operativo: los cargadores siguen en PRs abiertos y no se ha generado ningún token desde esos checkpoints.
- Aunque la licencia es Apache 2.0, el uso de los binarios de Qwencoin, Ord y hashfund puede estar sujeto a las condiciones de sus proyectos upstream, compilados desde commits fijados.
- El tamaño de 27,82 GB y los 26,66 GiB de memoria necesarios excluyen su uso en GPUs de consumo de 24 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Inkling-2-Mini-QWork-Q8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edición IQ4_NL: https://huggingface.co/staccs/Inkling-2-Mini-QWork-IQ4
- Colección Inkling-2-Mini × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork
- TensorFold (motor): https://github.com/staccDOTsol/TensorFold
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
