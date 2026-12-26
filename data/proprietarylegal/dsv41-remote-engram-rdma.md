# ProprietaryLegal/dsv41-remote-engram-rdma

## Resumen

DeepSeek-V4.1-Flash remote Engram RDMA es un paquete de codigo fuente, publicado por PLI Labs (Proprietary Legal Intelligence) en Hugging Face bajo el identificador `ProprietaryLegal/dsv41-remote-engram-rdma`, que permite servir las tablas Engram del modelo DeepSeek-V4.1-Flash desde la memoria RAM de un host x86 en lugar de leerlas desde el NVMe local de cada nodo DGX Spark. El repositorio no contiene pesos ni corpus: es un overlay de motor de inferencia (libreria vLLM) que transporta filas de embedding mediante RDMA sobre RoCE hacia buffers de staging registrados.

La motivacion es de rendimiento en prefill: las lecturas aleatorias de disco de las tablas Engram alargan el tiempo hasta el primer token en prompts largos. El autor midio mejoras de entre el 5,2 % y el 5,7 % en TTFT en frio con contextos de 32K y 150K, sin ninguna ganancia en decodificacion. El modelo subyacente mantiene Engram en las capas 1 y 14, con filas de 256 bytes de valores FP8 mas 8 bytes de escalas y 24 columnas de hash repartidas entre los rangos de tensor parallelism.

El propio autor marca el paquete como retirado ("Retired"): se conserva como registro del metodo y no forma parte de ningun build activo. El uso esta restringido a un topologia muy concreta: dos nodos DGX Spark GB10 en TP2 con la imagen `ghcr.io/henryous/deepseek-v41-1017-dgx-spark:v5` y un host x86 con unos 190 GiB de RAM libre y enlace RoCE dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es un overlay de transporte para el modelo DeepSeek-V4.1-Flash; Engram en capas 1 y 14) |
| Parametros totales | No disponible (los pesos se publican en otro repositorio, en EXL3 a 2,75 bpw) |
| Parametros activos | No disponible |
| Longitud de contexto | 327.680 tokens (longitud maxima configurada en las pruebas del autor) |
| Tipos de cuantizacion | Pesos EXL3 a 2,75 bpw en el checkpoint de referencia; filas Engram en FP8 (256 bytes de valores + 8 bytes de escalas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio no contiene pesos; el checkpoint de referencia es EXL3) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura o el entrenamiento del modelo base DeepSeek-V4.1-Flash en la informacion proporcionada. Lo que si describe la model card es el mecanismo Engram: un sistema de recuperacion de filas de embedding dependientes del historial de tokens que se inyectan en el residual stream del modelo. En este caso las tablas residen en las capas 1 y 14, cada fila ocupa 264 bytes (FP8 mas escalas) y las 24 columnas de hash se reparten entre los dos rangos de tensor parallelism.

El componente publicado es un overlay de servidor: al arrancar, carga y calcula el hash de las tablas una sola vez en la RAM del host x86; las peticiones identifican tabla y rango de filas, y el overlay las obtiene por RDMA sobre RoCE hacia buffers de staging registrados, preservando el flujo de entrega de streams y el kernel de lookup de la imagen original. Si se produce un timeout, un error de transporte o un rechazo de identidad, el lookup vuelve al lector local en disco de la imagen, y la reconexion ocurre en segundo plano. El autor declara que las filas devueltas fueron identicas byte a byte en las pruebas.

## Capacidades

- Servicio de inferencia del modelo DeepSeek-V4.1-Flash con las tablas Engram alojadas en RAM remota sobre RDMA.
- Fallback exacto al lector local de shards Engram en caso de fallo de transporte, timeout o rechazo de identidad.
- Reconexion automatica en segundo plano tras perdidas de transporte.
- Optimizacion de prefill en frio para prompts largos (hasta 327.680 tokens en la configuracion probada).
- Compatibilidad con la imagen de inferencia `ghcr.io/henryous/deepseek-v41-1017-dgx-spark:v5` sobre dos nodos GB10 en TP2.
- Modo de razonamiento "thinking high" en la configuracion de pruebas del autor.
- Verificacion de identidad mediante manifiesto fiable con tamanos y hashes de shard.
- No se documentan capacidades adicionales del modelo base (codigo, matematicas, tool calling, vision, multilingue) en la informacion proporcionada.

## Casos de uso

- Prefill de prompts legales largos: el overlay reduce el tiempo hasta el primer token en documentos extensos (medido en 5,4 % a 32K y 5,7 % a 150K en frio), lo que encaja con el enfasis del autor en el trabajo juridico; resulta mas util cuanto mas limitado esta el prefill por las lecturas de Engram en disco.
- Despliegue en clúster de dos DGX Spark con un host x86 ya disponible: si la organizacion dispone de un servidor x86 con RAM sobrante y un enlace RoCE directo a cada Spark, el modelo libera a los nodos del trabajo de lectura NVMe asociado.
- Evaluacion y reproduccion experimental: el paquete incluye codigo de servidor y de cliente suficiente para reproducir las mediciones del autor, separando prompts frios y calientes, y comparar TTFT y tiempo de tarea frente al lector local.
- Infraestructura de investigacion sobre offload: sirve como base para probar transportes alternativos sobre verbs/RDMA, politicas de fallback o manifiestos de integridad en arquitecturas tensor-parallel.
- Integracion en pipelines de inferencia vLLM: al declararse con `library_name: vllm` y mantener el kernel de lookup de la imagen, puede encajar como capa de almacenamiento en un entorno de servicio basado en vLLM con esa imagen concreta.
- Registro de metodo en proyectos derivados: el autor lo conserva como referencia historica para el desarrollo de DGX 2X AmPLIfy, DGX sPLIce y los frameworks de medicion y drafting muestreado enlazados.

## Benchmarks y rendimiento

Mediciones del autor sobre dos DGX Spark GB10 en TP2, pesos EXL3 a 2,75 bpw, mismas condiciones de target y drafter, longitud maxima 327.680, thinking high, temperature 1, top_p 1 y concurrencia 1 (22 de octubre de 2026, UTC). Solo cambia el origen de las filas Engram:

| Contexto / metrica / repeticiones | Disco local | RAM remota / RDMA | Cambio |
|---|---:|---:|---:|
| Frio 32K; TTFT | 15,53 ± 0,12 s | 14,70 ± 0,07 s | −5,4 % |
| Frio 150K; TTFT | 73,62 ± 0,11 s | 69,44 ± 0,04 s | −5,7 % |
| Caliente 32K; TTFT; 2 repeticiones | 0,53 s | 0,53 s | 0 |
| Caliente 150K; TTFT; 1 repeticion | 0,96 s | 0,91 s | −5 % |
| Frio 150K prefill + 1.500 tokens de salida; tiempo de tarea | 100,35 ± 0,55 s | 95,17 ± 1,61 s | −5,2 % |

No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Dos nodos DGX Spark GB10 en TP2 con la imagen `ghcr.io/henryous/deepseek-v41-1017-dgx-spark:v5`; el autor indica que otras imagenes no estan cualificadas.
- Aproximadamente 190 GiB de RAM en el host x86 para las tablas, mas buffers de conexion y margen del sistema operativo (memoria residente medida: 189 GiB).
- NIC compatible con RoCE en ambos extremos; en las pruebas se usaron ConnectX-7 en Spark y ConnectX-5 Ex en x86, cables DAC de 40 Gb/s, MTU Ethernet 9000 y MTU de verbs activa 4096.
- Compiladores C y C++ en el host x86, cabeceras y runtime de libibverbs, pthreads y el entorno PyTorch/CUDA de la imagen para compilar la extension del overlay.
- Engram usa RAM del host y ninguna GPU del x86: no se requieren las RTX 3090 de ese host para esta funcion.
- El paquete no reduce el consumo de GPU ni de memoria unificada de los Spark, porque las tablas ya estaban en disco en la configuracion de referencia; los shards locales siguen siendo necesarios para el fallback.
- Ejecucion mediante vLLM con el overlay y la imagen especificada; no figuran opciones para llama.cpp, Ollama ni TGI.
- Latencia: TTFT en frio de 14,70 s a 32K y 69,44 s a 150K con RAM remota; en caliente, 0,53 s a 32K y 0,91 s a 150K.
- No se registran ganancias de decodificacion ni cifras de throughput en el fragmento disponible.

## Comparativa con modelos similares

| Alternativa | Naturaleza | Diferencia relevante | Licencia | Disponibilidad |
|---|---|---|---|---|
| DGX 2X AmPLIfy (DeepSeek-V4.1-Flash 1214 EXL3, 2xDGX Spark TP2) | Build activo del mismo autor para dos DGX Spark | Sustituye a este paquete retirado como build vigente | No indicada | Hugging Face |
| DGX sPLIce (DeepSeek-V4.1-Flash, 2xDGX Spark + 2xRTX 3090, drafter y offload x86) | Build del mismo autor con drafter y offload | Incluye drafter y offload por GPU x86; el paquete comparado solo mueve las tablas Engram a RAM | No indicada | GitHub |
| Lector local de shards Engram en disco (linea base de la imagen) | Metodo por defecto del servidor | Mismo modelo sin overlay; TTFT en frio un 5,2-5,7 % mayor y sin dependencia de RoCE | No indicada | Dentro de la imagen |

No se dispone de comparaciones con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta retirado y no se mantiene como build activo: no debe desplegarse en produccion sin sustituirlo por el build vigente.
- No contiene pesos ni corpus; requiere un manifiesto fiable con tamanos y hashes de shard y un layout de staging especifico del sitio.
- Requiere hardware y topologia concretos (dos GB10 en TP2, imagen HeNryous v5, enlaces RoCE dedicados, alrededor de 190 GiB de RAM libre): fuera de ese entorno no esta validado.
- En prompts cortos, prefijos ya cacheados o hosts con RAM limitada el beneficio puede ser minimo o nulo.
- No aporta mas memoria GPU ni decodificacion mas rapida; el autor advierte explicitamente contra usarlo para afirmar tales mejoras.
- Las ganancias medidas son modestas y provienen de pruebas del propio autor con concurrencia 1 y pocas repeticiones, algunas con una sola muestra (caso caliente de 150K).
- Al ser una capa que consulta filas por red, anade superficie de fallo adicional; el fallback local mitiga la disponibilidad, pero la verificacion de identidad del manifiesto debe conservarse.
- No hay informacion sobre sesgos, alucinacion, idiomas o rendimiento de calidad del modelo base en la documentacion proporcionada.
- La licencia declarada es Apache 2.0, pero no se detalla la licencia de los pesos del checkpoint de referencia ni de la imagen de contenedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-remote-engram-rdma
- Codigo y documentacion: https://github.com/ProprietaryLegal/dsv41-remote-engram-rdma
- Build vigente (DGX 2X AmPLIfy): https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- DGX sPLIce: https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Coleccion completa: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Archivo de fuente del 27 de octubre: https://github.com/ProprietaryLegal/dsv41-offload
- Arnés de medicion: https://github.com/ProprietaryLegal/dsv41-window-harness
- Drafting muestreado: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Informe del proyecto (27 de octubre): https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- Pesos EXL3 2,75 bpw de referencia: https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
