# thefiredev/kodros-cluster-recipes

## Resumen

Kodros cluster recipes no es un modelo de lenguaje, sino un repositorio de recetas de despliegue (serving recipes) publicado por el usuario thefiredev. Contiene lanzadores, imagenes de contenedor, parches, perfiles y benchmarks para servir modelos de terceros en un cluster domestico compuesto por dos nodos DGX Spark con SoC GB10 (128 GB de memoria unificada cada uno), un sobremesa con RTX 4080 de 16 GB y un portatil M4 Pro con 48 GB unificados. El repositorio no aloja pesos: cada modelo de terceros se referencia por su repositorio y revision upstream, y el contenido propio son los scripts y configuraciones.

El modelo que se sirve en produccion segun la model card es Qwen4-35B-A3B con el nucleo Flare `gb10-tp1`, desplegado en dos motores detras de un router con balanceo por carga y afinidad de conversacion para mantener caliente la cache de prefijos. El repositorio documenta recetas para Flare 0.6.2, vLLM (con parches para decodificacion especulativa DFlash2 y correccion de data-parallel multi-nodo), llama.cpp en el portatil via Vulkan y un catalogo local bajo demanda con llama-swap en el sobremesa.

La relevancia de este repositorio es practica: ofrece numeros medidos de throughput en hardware GB10, parches concretos para fallos conocidos (seccomp bloqueando `io_uring`, error de zmq en DP multi-nodo por urllib3) y una topologia completa de orquestacion con autenticacion, control de swap y perfiles de modelos. Es material de referencia para quien quiera replicar un despliegue similar, no un artefacto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de recetas, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | NVFP4 (vLLM), IQ3_XXS (llama.cpp en portatil), GGUF en catalogo local |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica al repositorio; referencia pesos upstream (GGUF, NVFP4, nucleos Flare firmados) |

## Arquitectura y entrenamiento

El repositorio describe una arquitectura de servicio, no de modelo. La topologia consta de cuatro maquinas: un nodo cabeza (spark, DGX Spark GB10) que ejecuta el motor Flare 1, el router de peticiones y el control de swap; un nodo trabajador (ascent, ASUS Ascent GX10 GB10) con el motor Flare 2 y TTS por GPU; un sobremesa con RTX 4080 que sirve speech-to-text (Parakeet TDT v2), embeddings (Qwen3-Embedding-0.6B), TTS en CPU, un modelo de decision y modelos bajo demanda mediante llama-swap; y un portatil M4 Pro que ejecuta Qwen4-35B-A3B en IQ3_XXS y Gemma 4 E4B de forma offline con llama.cpp sobre Vulkan (Honeykrisp).

El flujo de peticiones pasa por un proxy en loopback en el sobremesa que anade la credencial del cluster, un controlador de swap en spark que comprueba el perfil residente y reenvia al router, y un router que asigna cada conversacion al motor menos cargado manteniendo los seguimientos en el mismo motor para conservar aciertos de cache de prefijos. Cada motor admite hasta 16 streams concurrentes. La innovacion tecnica documentada es la decodificacion especulativa DFlash2 (con K=7 en la receta Flare y K=3 en la receta vLLM) y el uso de nucleos Flare firmados con clave de publicador. No hay informacion sobre datos de entrenamiento, tokens ni RLHF, porque el repositorio no entrena modelos.

## Capacidades

- Servicio de inferencia OpenAI-compatible mediante Flare 0.6.2 y vLLM, con endpoints `/v1/models`.
- Decodificacion especulativa con drafter DFlash2 para Qwen4, con mayor tasa de aceptacion en prompts de generacion de codigo.
- Enrutado con balanceo por carga y afinidad de conversacion (sticky) para aprovechar la cache de prefijos.
- Control de swap y perfiles de modelos con comprobaciones previas (preflight checks), drenaje y guardas.
- Despliegue multi-nodo con data-parallel en vLLM, corregido mediante pin de urllib3 2.x para evitar el error "Invalid zmq path ...:0".
- Servicios auxiliares de voz: speech-to-text con Parakeet TDT v2, TTS con Qwen3-TTS y Kokoro.
- Embeddings con Qwen3-Embedding-0.6B y catalogo de modelos bajo demanda con llama-swap.
- Ejecucion offline en portatil Apple Silicon mediante llama.cpp con backend Vulkan.

## Casos de uso

- Replicar un cluster domestico de inferencia: las recetas `flare-dp2` y `vllm-dp2` permiten levantar dos nodos GB10 con un router delante, partiendo de los scripts `start.sh` y las variables `HEAD_LAN_IP` y `WORKER_LAN_IP`.
- Servir un modelo de 35B con contexto de 262.144 tokens: util para asistentes con documentos largos o conversaciones multi-turno extensas, aprovechando la afinidad de conversacion del router para no perder la cache de prefijos.
- Generacion de codigo en produccion: la receta con DFlash2 alcanza 149 tok/s en prompts de codigo, adecuada para autocompletado o agentes de codigo que necesitan baja latencia.
- Despliegue de voz extremo a extremo: combinar Parakeet TDT v2 para transcripcion, Qwen4 para razonamiento y Qwen3-TTS o Kokoro para sintesis, con tunel SSH entre nodos.
- Catalogos de modelos bajo demanda: el uso de llama-swap en el sobremesa permite cargar Gemma 4 o variantes GGUF de Qwen4 solo cuando se solicitan, liberando VRAM el resto del tiempo.
- Trabajo offline en portatil: la receta con llama.cpp Vulkan en M4 Pro permite usar Qwen4-35B-A3B en IQ3_XXS y Gemma 4 E4B sin conexion al cluster.
- Benchmarking de recetas de serving: los scripts incluyen un benchmark de streams en Rust para medir throughput single, code y agregado bajo carga concurrente.

## Benchmarks y rendimiento

Los numeros son tokens de salida por segundo, medidos por el autor. Las fechas importan porque kernels y drafters cambian con frecuencia.

| Fecha | Modelo y receta | Hardware | Single | Code | Agregado |
|---|---|---|---:|---:|---:|
| 2026-12-07 | Qwen4-35B-A3B Flare `gb10-tp1`, DFlash2 K=7, 2x TP1 + router | 2x GB10 | 81 | 149 | 812 |
| 2026-12-05 | Qwen4-35B-A3B NVFP4 + DFlash2 K=3, vLLM parcheado | 1x GB10 | 52-55 | 87,0 | 144,8 (3 streams) |
| 2026-12-05 | Qwen4-35B-A3B NVFP4, vLLM sin especulacion | 1x GB10 | 38,8 | 39,1 | 89,8 (3 streams) |
| 2026-10-02 | GLM-5.3-Flash, vLLM TP2 | 2x GB10 | 38,4 | 68,3 | 91 (6 streams) |

El agregado de Flare es el throughput total bajo carga concurrente en ambos motores, cada uno con hasta 16 streams. "Code" corresponde a un prompt de generacion de codigo, donde la aceptacion del drafter es maxima. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Dos nodos DGX Spark o ASUS Ascent GX10 con SoC GB10 y 128 GB de memoria unificada cada uno para la receta Flare `gb10-tp1` en dos motores.
- Un sobremesa con RTX 4080 de 16 GB y 128 GB de RAM para STT, embeddings, TTS en CPU, modelo de decision y modelos GGUF bajo demanda.
- Un portatil Apple Silicon M4 Pro con 48 GB unificados y Arch Linux ARM para la receta offline con llama.cpp Vulkan.
- Red de cluster LAN con RoCE entre los nodos GB10.
- Despliegue mediante Docker con Flare 0.6.2 (requiere `--security-opt seccomp=unconfined` por el uso de `io_uring`), vLLM con imagenes propias (`qwen4-urllib3`, `qwen4-dflash`) y llama.cpp con backend Vulkan en el portatil.
- Throughput medido: 81 tok/s en single stream, 149 tok/s en codigo y 812 tok/s agregados en la configuracion de dos GB10 con router.
- No se dispone de datos de latencia ni de VRAM estimada por cuantizacion mas alla de las configuraciones descritas.

## Comparativa con modelos similares

| Receta | Hardware | Single (tok/s) | Code (tok/s) | Agregado (tok/s) | Notas |
|---|---|---:|---:|---:|---|
| Qwen4-35B-A3B Flare DFlash2 K=7, 2x TP1 + router | 2x GB10 | 81 | 149 | 812 | Receta en produccion del autor |
| Qwen4-35B-A3B NVFP4 + DFlash2 K=3, vLLM | 1x GB10 | 52-55 | 87,0 | 144,8 (3 streams) | Requiere parche DFlash2 |
| Qwen4-35B-A3B NVFP4, vLLM sin especulacion | 1x GB10 | 38,8 | 39,1 | 89,8 (3 streams) | Linea base |
| GLM-5.3-Flash, vLLM TP2 | 2x GB10 | 38,4 | 68,3 | 91 (6 streams) | Alternativa de otro modelo |

La comparativa es de recetas de serving sobre el mismo hardware, no de calidad de modelo. No hay datos de benchmarks de calidad para comparar modelos entre si en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo propio: cualquier uso requiere descargar los modelos upstream referenciados y respetar sus licencias respectivas, que pueden diferir de la Apache 2.0 del repositorio.
- Los numeros de rendimiento son mediciones puntuales del autor con fecha concreta; kernels y drafters cambian con frecuencia, por lo que no deben tratarse como valores estables.
- La receta Flare exige nucleos firmados y una clave de publicador (`PUBLISHER_KEY`), lo que anade un paso de configuracion y una dependencia de confianza en el publicador.
- Docker bloquea `io_uring` con el perfil seccomp por defecto; es necesario `seccomp=unconfined`, lo que reduce el aislamiento del contenedor.
- El data-parallel multi-nodo de vLLM falla con el error "Invalid zmq path ...:0" si no se fija urllib3 2.x; la imagen `qwen4-urllib3` lo corrige pero es un parche propio.
- La topologia depende de hardware especifico (GB10, RTX 4080, M4 Pro) y de red RoCE; no es portable directamente a otras configuraciones sin adaptar los lanzadores.
- No hay informacion sobre sesgos, alucinacion o limitaciones linguisticas del modelo servido, porque esos datos corresponden a las model cards upstream de Qwen4, no a este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-07); no hay evidencia de uso por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thefiredev/kodros-cluster-recipes
- Nucleo Flare referenciado: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-FLARE (revision `gb10-tp1`)
- Resultados de la receta vLLM DFlash2: `cluster/recipes/vllm-dp2/images/qwen4-dflash/src/results/` (ruta interna del repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
