# wimmmm/deepseek-v4.1-flash-iq2xxs-radiance

## Resumen

DeepSeek-V4.1-Flash-1017 IQ2_XXS for Radiance es una conversion cuantizada del checkpoint oficial DeepSeek-V4.1-Flash-1017, un modelo de mezcla de expertos (MoE) de tipo texto desarrollado originalmente por DeepSeek. La conversion la firma el usuario wimmmm y esta pensada para ejecutarse en GPUs AMD RDNA4 (gfx1201, como la Radeon AI PRO R9700) mediante el runtime Radiance, no mediante llama.cpp. Es relevante ahora porque permite ejecutar un modelo de contexto extremadamente largo (1.048.576 tokens configurados) en hardware de gama profesional AMD con una huella de disco de 250,42 GiB, algo impracticable en precision FP8/MXFP4 sobre ese tipo de aceleradores.

El archivo cuantizado se denomina `deepseek41-iq2xxs.rad` y combina expertos enrutados en IQ2_XXS uniforme con tensores de atencion y expertos compartidos en Q6_K, Q5_K y Q8_0. No se aplico abliteracion ni modificacion de comportamiento respecto al modelo original; unicamente cuantizacion. El modelo es de solo texto: se omiten las cabeceras de vision y DSpark, y la decodificacion especulativa esta desactivada.

La ficha documenta tanto las capacidades heredadas del modelo base (que no han sido verificadas de forma independiente por la conversion) como los requisitos y mediciones concretas aportados por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); modelo base DeepSeek-V4.1-Flash-1017 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configurada en runtime; limite de capacidad, no longitud de recuperacion verificada) |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados), Q6_K, Q5_K, Q8_0 (atencion y expertos compartidos), IQ4_NL (Engram); algunos tensores pequenos se mantienen en punto flotante |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), 250,42 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de DeepSeek en su variante V4.1-Flash-1017. La cuantizacion cubre 40 capas con expertos enrutados uniformes en IQ2_XXS para gate/up y down. La atencion y los expertos compartidos usan una mezcla de Q6_K, Q5_K y Q8_0, mientras que los embeddings y la cabeza de salida se cuantizan en Q6_K. El componente Engram use IQ4_NL y las tablas hash se derivaron del tokenizador y la configuracion correspondientes. Los componentes de vision y DSpark se omitieron y la decodificacion especulativa queda desactivada (`num-speculative-tokens: 0`, `spec-ngram: 0`).

La conversion la realizo `rad-convert` (Radiance 2.4.1) partiendo del tronco FP8 oficial y de los expertos MXFP4, aplicando una matriz de importancia especifica de la version (proveniente del repositorio GGUF de unsloth). Las estadisticas de gate y up se fusionaron y las entradas por capa se transmitiron a nombres por experto. El nombre "iq2xxs" describe unicamente a los expertos enrutados, no la totalidad del archivo. Se incrusta una plantilla de chat minima: no implementa conmutador de modo de razonamiento ni llamadas a herramientas; las pruebas de rendimiento historicas solicitaron respuestas directas.

## Capacidades

- Generacion de texto de un solo turno y multi-turno mediante una plantilla de chat minima incrustada; el razonamiento se delega a la plantilla y al runtime, sin conmutador de modo de razonamiento.
- Capacidades de razonamiento, codigo y matematicas heredadas del modelo base DeepSeek-V4.1-Flash-1017 (procedentes del modelo original; no verificadas de forma independiente en esta cuantizacion).
- Contexto configurable de hasta 1.048.576 tokens (limite de capacidad; no constituye garantia de recuperacion de informacion a esa longitud).
- Sin capacidades de vision: los tensores de vision se omitieron deliberadamente.
- Sin decodificacion especulativa: `num-speculative-tokens` y `spec-ngram` estan fijados a 0 en la configuracion de referencia.
- Soporte de tool calling y agentes: no disponible en la plantilla de chat incrustada.
- Capacidades multilingues: no disponibles (la ficha de Hugging Face no lista idiomas).

## Casos de uso

- Inferencia local de solo texto en GPUs AMD RDNA4: la cuantizacion esta disenada para el runtime Radiance y se ha probado en 4 x Radeon AI PRO R9700 (gfx1201, 32 GiB cada una), lo que permite desplegar un MoE de contexto largo en hardware profesional AMD sin recurrir a CUDA.
- Analisis de documentos extensos de un solo paso: el limite configurado de 1.048.576 tokens permite cargar repositorios, contratos o bases de codigo completos en una sola peticion, siempre que se acepte que la longitud de recuperacion real no esta verificada.
- Procesamiento por lotes de bajo coste en memoria: con TP4, cache KV en FP8 y un pool de host de 200.000 MiB, el modelo admite hasta 4 secuencias activas simultaneas; es adecuado para tareas offline donde prioriza el rendimiento agregado (hasta 96,9 tok/s con 8 peticiones concurrentes en Radiance 2.6.0) frente a la latencia por peticion.
- Investigacion sobre cuantizacion extrema: sirve para estudiar el impacto de IQ2_XXS en expertos enrutados y cuantizaciones mixtas en atencion, comparando calidad frente al checkpoint FP8/MXFP4 original en igualdad de hardware.
- Servicio de API local sin autenticacion en un host confiable: el ejemplo de Podman expone `127.0.0.1:8000` con endpoints OpenAI-compatibles (`/v1/chat/completions`), util para integraciones internas de desarrollo.
- Despliegue en entornos sin NVIDIA: como el runtime es Radiance (no llama.cpp), es una opcion practica para equipos con ROCm/RDNA4 que no pueden acceder a herramientas CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor aporta, sin embargo, mediciones de rendimiento de inferencia en 4 x Radeon AI PRO R9700 (gfx1201, 32 GiB), 251 GiB de RAM, 96 nucleos de CPU, TP4, cache KV FP8, pool de host de 200.000 MiB y hasta 4 secuencias activas. Son medidas de decode, no de calidad:

| Runtime | Peticiones | Tokens de salida | Tok/s agregado | Tok/s por flujo |
|---|---:|---:|---:|---:|
| 2.6.0 | 1 | 128 | 54,6 | 54,6 |
| 2.6.0 | 4 | 140 | 65,6 | 16,4 |
| 2.6.0 | 8 | 280 | 96,9 | 12,1 |
| baKon | 1 | 128 | 52,9 | 52,9 |
| baKon | 4 | 512 | 142,7 | 35,7 |
| baKon | 8 | 280 | 95,0 | 11,9 |

Las pruebas de humo (smoke tests) obtuvieron 8/8 en la version 2.6.0 de Radiance. La compilacion "baKon" marco texto repetitivo en la sonda de divisibilidad. El autor aclara que superar las pruebas de humo no equivale a una puntuacion de calidad general. La comparacion con la compilacion baKon queda limitada porque parte de sus resultados se truncan por paradas tempranas (el numero de tokens generados difiere).

## Requisitos de hardware

- VRAM: las pruebas se realizaron en 4 x Radeon AI PRO R9700 de 32 GiB cada una (128 GiB de VRAM total) con TP4, un pool de host de 200.000 MiB y 251 GiB de RAM. El archivo de pesos ocupa 250,42 GiB en disco y requiere "al menos 251 GiB" mas espacio de cache y runtime.
- GPU recomendadas: Radeon AI PRO R9700 (gfx1201, RDNA4). No hay datos de ejecucion en GPUs NVIDIA ni en otras AMD.
- GPUs de consumo: no disponible; no se ha documentado ejecucion en GPUs de escritorio.
- Opciones de despliegue: runtime Radiance (imagen `docker.io/stilldeadcode/radiance:2.6.0`, ejecucion con Podman y `--privileged`, acceso a `/dev/kfd` y `/dev/dri`). Explicitamente **no** es compatible con llama.cpp.
- Requisitos de sistema: `uv`, Podman, driver AMD con acceso a `/dev/kfd` y `/dev/dri`, memoria bloqueada suficiente (`--ulimit memlock=-1`) para el pool de host.
- Latencia y throughput: 54,6 tok/s por flujo con 1 peticion y 96,9 tok/s agregados con 8 peticiones concurrentes en Radiance 2.6.0 (hasta 128 tokens de salida por peticion, generacion greedy). Con 8 peticiones y `max-num-seqs: 4` la latencia incluye encolamiento.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo describe el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017` y una compilacion alternativa de runtime ("baKon"); no se incluyen datos de otros modelos de cuantizacion del mismo modelo ni de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion en IQ2_XXS altera las salidas respecto al checkpoint original; el autor indica explicitamente que "cuantizar puede cambiar las salidas".
- La longitud de contexto de 1.048.576 tokens es un limite de capacidad configurado, no una longitud de recuperacion de informacion verificada.
- Las pruebas de humo pasaron 8/8 en Radiance 2.6.0, pero la compilacion baKon marco texto repetitivo en una sonda de divisibilidad. Superar las pruebas de humo no es una puntuacion de calidad general.
- La plantilla de chat incrustada es minima: no implementa conmutador de modo de razonamiento ni llamadas a herramientas. Cualquier flujo de agentes o function calling debe construirse fuera del modelo.
- No hay capacidades de vision ni decodificacion especulativa (ambas desactivadas u omitidas).
- El runtime no es llama.cpp; requiere Radiance y podria no ser compatible con ecosistemas GGUF.
- Las instrucciones de ejemplo con Podman usan `--privileged`, red `host` y servidor sin autenticacion en `127.0.0.1:8000`; solo deben usarse en hosts confiables.
- El acceso a GPU requiere `/dev/kfd` y `/dev/dri`, y el pool de host exige `memlock` elevado.
- No hay informacion sobre sesgos conocidos ni usuarios idiomaticos listados; la ficha de Hugging Face no especifica idiomas soportados.
- Licencia MIT en la ficha de la conversion; verificar la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes a la fecha de actualizacion (2026-12-18); el mantenimiento no esta garantizado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/wimmmm/deepseek-v4.1-flash-iq2xxs-radiance
- Repositorio base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Matriz de importancia (GGUF de unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Commit de la version 2.6.0 de Radiance: https://codeberg.org/StillDeadcode/radiance/commit/63965a4e2c146b131a54d2e28e8e4b3ab8fabc86
- Imagen de contenedor: docker.io/stilldeadcode/radiance:2.6.0
