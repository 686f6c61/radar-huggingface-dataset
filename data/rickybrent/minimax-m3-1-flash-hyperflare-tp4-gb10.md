# rickybrent/MiniMax-M3.1-Flash-HYPERFLARE-TP4-gb10

## Resumen

MiniMax-M3.1-Flash-HYPERFLARE-TP4-gb10 es un paquete de runtime preparado por el usuario rickybrent para servir el modelo base MiniMaxAI/MiniMax-M3.1-Flash sobre cuatro estaciones NVIDIA DGX Spark (arquitectura GB10, SM121) en paralelo de tensor grado 4 (TP4) conectadas mediante un anillo RoCE ConnectX-7. No se trata de un modelo nuevo ni de un ajuste fino, sino de un empaquetado de despliegue que incluye pesos ya troceados por rango, metadatos firmados y contratos de servicio listos para el motor de inferencia Hyperflare 0.6.2 (nombre en clave Orbit). El modelo subyacente es multimodal de tipo image-text-to-text, con atención de bloques dispersos MSA, caché KV en FP8 y especulación de borrador DSpark.

La relevancia de este repositorio es practica: permite levantar un modelo de contexto muy largo (1.048.576 tokens por peticion) y capacidad de vision sobre hardware de sobremesa de NVIDIA, sin depender de clústeres de centro de datos. El paquete ocupa 237 GiB repartidos en 261 ficheros, con unos 59,1 GiB de pesos cargados por rango y una caché KV de 42,1 GiB que aloja 1.949.696 tokens. El autor declara contribuciones propias limitadas a tres parches de compatibilidad SM121 y al empaquetado, firma y validacion de humo del despliegue.

El interes practico para desarrolladores e investigadores es que documenta un caso real de despliegue multi-nodo en hardware consumer/prosumer, con decisiones tecnicas concretas (orden fisico del anillo, tokens de borrador adaptativos, tamano de trozo de prefill de 4096 tokens) que sirven como referencia para replicar configuraciones similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion de bloques dispersos MSA; destino SM121 (GB10) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por peticion |
| Tipos de cuantizacion | Pesos en MXFP8/NVFP4 (etiquetas del paquete); cache KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | minimax-community (licencia de comunidad MiniMax) |
| Formato de pesos | safetensors troceados por rango (`weights/tp4/rank-{0..3}/`), payload format v2, prepared model contract 3 |
| Vocabulario | 200.064 tokens |
| Paralelismo | TP4 sobre anillo RoCE ConnectX-7 (2 railes) |
| Concurrencia maxima | 32 peticiones |
| Trozo de prefill | 4096 tokens |
| Especulacion | DSpark, anchos de borrador 1 a 6 (hasta 5 tokens de borrador) |
| Tamano del paquete | 237 GiB / 254.100.022.698 bytes en 261 ficheros |
| Pesos cargados por rango | 59,1 GiB |
| Cache KV al cargar | 42,1 GiB, 1.949.696 tokens KV, 15.232 paginas KV, 5.434 slots de snapshot compartidos |
| Recursos por rango | 59,99 GiB de dispositivo, 358,0 MiB de host mapeado, 113 grafos |
| Kernels cargados al arranque | 11.895 (autotune effort default) |
| Version de runtime | Hyperflare 0.6.2 (Orbit) |

## Arquitectura y entrenamiento

El modelo base MiniMax-M3.1-Flash es un transformer multimodal con salida image-text-to-text. Segun la informacion del paquete, incorpora atencion de bloques dispersos MSA (una variante de atencion dispersa estructurada que reduce el coste computacional en contextos largos), vision nativa y un mecanismo de especulacion de borrador DSpark con anchos de 1 a 6 tokens. La cache KV se almacena en FP8, lo que permite sostener la ventana de 1.048.576 tokens con 42,1 GiB por rango. Los pesos se distribuyen en MXFP8 y NVFP4, formatos de baja precision orientados a las unidades tensor de las GPU Blackwell.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. El paquete documenta unicamente la preparacion y el despliegue: el autor cita parches de compatibilidad para SM121 en los repositorios hyperflare-recipes (PR #238) y flashinfer (PR #268 y #269), ademas de un workaround con `PYTHONMALLOC=debug` durante la preparacion multi-rango en Python. La inferencia en produccion es Rust/CUDA nativo, sin dependencia de Python en los hosts de servicio. Tambien se menciona una adaptacion de SGLang para el top-k de DSA en SM120 y contribuciones de la comunidad (@jcartu, PR #202 y #227) que este build antecede parcialmente.

## Capacidades

- Generacion de texto y razonamiento de proposito general sobre el modelo base MiniMax-M3.1-Flash.
- Procesamiento de vision nativa: pipeline image-text-to-text, admite imagenes junto con texto en la misma peticion.
- Contexto muy largo de hasta 1.048.576 tokens por peticion, adecuado para documentos extensos, repositorios de codigo o historiales de conversacion prolongados.
- Decodificacion especulativa DSpark con anchos de borrador de 1 a 6 y verificacion adaptativa (`--mtp-adaptive-verification`), orientada a reducir la latencia de generacion.
- Atencion de bloques dispersos MSA para contener el coste de atencion en ventanas de contexto grandes.
- Servicio concurrente de hasta 32 peticiones por instancia TP4.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un arbol de codigo extenso y responder preguntas de arquitectura, dependencias o refactorizaciones sin trocear el contenido. El prefill en trozos de 4096 tokens mantiene el uso de memoria acotado.
- Procesamiento de documentacion tecnica y contratos: ingesta de manuales, normativas o expedientes de cientos de miles de tokens para extraccion de clausulas y resumenes con referencias cruzadas, aprovechando la ventana larga y la vision para documentos escaneados.
- Asistencia sobre imagenes tecnicas: diagramas de arquitectura, capturas de pantalla, planos o graficos entran por el pipeline image-text-to-text y se combinan con preguntas en lenguaje natural sobre el contenido visual.
- Despliegue on-premise en laboratorio: cuatro DGX Spark conectadas por RoCE permiten servir un modelo de contexto millonario sin salir de la red local, util para equipos con requisitos de confidencialidad.
- Prototipado de agentes con memoria larga: la ventana de un millon de tokens permite mantener historiales de interaccion completos y trazas de herramientas sin resumir, aunque la informacion sobre tool calling no este documentada en este paquete.
- Evaluacion comparativa de kernels y precisiones: el paquete expone metricas de carga (11.895 kernels, 113 grafos, 59,1 GiB de pesos por rango) que sirven para medir el impacto de MXFP8/NVFP4 y de la cache KV FP8 en latencia y throughput.
- Servicio de chat concurrente a escala de equipo: con 32 peticiones concurrentes y verificacion adaptativa, puede atender a un equipo pequeno de investigacion o desarrollo con una sola instancia TP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paquete incluye metricas de despliegue (pesos cargados, cache KV, kernels, grafos) pero no cifras de MMLU, HumanEval, GSM8K ni comparaciones de calidad con otros modelos.

## Requisitos de hardware

- Cuatro nodos NVIDIA DGX Spark con GPU GB10 (arquitectura SM121); no es posible ejecutarlo en una sola GPU.
- Interconexion obligatoria mediante anillo RoCE ConnectX-7 de dos railes (`rocep1s0f1,roceP2p1s0f1` y `rocep1s0f0,roceP2p1s0f0`), con los rangos lanzados en el orden fisico del cableado.
- Memoria por rango: 59,99 GiB de dispositivo en uso y 59,1 GiB de pesos cargados; la cache KV ocupa 42,1 GiB adicionales al arrancar.
- Almacenamiento: 237 GiB para el paquete completo (261 ficheros).
- No cabe en GPU consumer convencionales (RTX 4090, etc.): requiere el hardware GB10 distribuido en cuatro nodos.
- Despliegue mediante el runtime Hyperflare 0.6.2 con `flare run` y `--roce-ring`; la inferencia es Rust/CUDA nativo, sin Python en los hosts de servicio.
- La preparacion multi-rango en Python requiere el workaround `PYTHONMALLOC=debug` en SM121.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el paquete se posiciona frente a despliegues del mismo modelo base (MiniMaxAI/MiniMax-M3.1-Flash) en configuraciones de mayor escala, pero no se aportan cifras comparativas.

## Limitaciones y advertencias

- No es un modelo nuevo: es un paquete de runtime preparado para un hardware y una topologia concretos (4x DGX Spark GB10, TP4, anillo RoCE). Fuera de esa configuracion no es directamente utilizable.
- El orden fisico de los rangos en el anillo RoCE es critico; un orden incorrecto rompe la comunicacion entre nodos.
- La licencia `minimax-community` debe revisarse y aceptarse antes del primer uso; las condiciones de uso comercial no se detallan en la informacion disponible.
- El paquete depende de la revision concreta `ce7f4df87d2e05262f5775f373dac4772f134041` del modelo base; cambios upstream pueden invalidar los parches de compatibilidad incluidos.
- El build antecede la adopcion completa del PR #227 (logits de borrador pre-troceados y anchos empaquetados reducidos), por lo que puede no incorporar todas las mejoras de especulacion posteriores.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base, que no se detallan.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue concreta.
- Soporte de tool calling, agentes y otras capacidades avanzadas no esta documentado en este paquete.
- La preparacion en Python en SM121 requiere el workaround `PYTHONMALLOC=debug`; sin el, el proceso de preparacion puede fallar.
- Solo 46 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad sobre este empaquetado.

## Enlaces

- Repositorio del paquete: https://huggingface.co/rickybrent/MiniMax-M3.1-Flash-HYPERFLARE-TP4-gb10
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/ce7f4df87d2e05262f5775f373dac4772f134041/LICENSE
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- PR #202 (hyperflare-recipes): https://github.com/local-inference-lab/hyperflare-recipes/pull/202
- PR #227 (hyperflare-recipes): https://github.com/local-inference-lab/hyperflare-recipes/pull/227
- PR #238 (hyperflare-recipes): https://github.com/local-inference-lab/hyperflare-recipes/pull/238
- PR #268 (flashinfer): https://github.com/local-inference-lab/flashinfer/pull/268
- PR #269 (flashinfer): https://github.com/local-inference-lab/flashinfer/pull/269
