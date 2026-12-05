# tiny-random/ergo-mxfp8

## Resumen

`tiny-random/ergo-mxfp8` es un checkpoint de juguete con inicializacion aleatoria, publicado por el usuario `tiny-random`, cuyo proposito es servir como banco de pruebas para la carga e inferencia de la arquitectura Ergo en formato MXFP8. No es un modelo utilizable para generacion real: sus pesos son aleatorios y la propia model card advierte que la generacion "no es significativa". Su valor esta en validar el stack de carga, el layout de tensores y los kernels fusionados de vLLM para una arquitectura MoE con cuantizacion de expertos en MXFP8.

El modelo es una version reducida del checkpoint `Amazon-FMR/Ergo-mxfp8`, del que hereda la estructura: arquitectura MoE con router sigmoid-topk, atencion GQA con ventana deslizante y atencion global cada cuarto bloque, y expertos serializados en MXFP8 con bloques de 32 elementos y escala UE8M0. Mientras el original declara 20,94B parametros en BF16, 2,28B en F32 y 1,08T en F8_E4M3, esta version comprime todo a 94,3 millones de parametros totales (34,67M BF16, 33,66M F32, 25,17M F8_E4M3 y 786,43K U8).

Es relevante ahora porque vLLM aun no tiene una implementacion publicada de Ergo: la model card indica que hay que compilar el PR #71117 desde el codigo fuente, que anade el modelo, el loader y los kernels fusionados. Este repositorio permite verificar ese pipeline sin necesidad de descargar 1,17 TB de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con router sigmoid-topk y atencion GQA (hibrida: ventana deslizante + atencion global periodica) |
| Parametros totales | 94.278.400 |
| Parametros activos | 8 expertos enrutados por token de 256 totales (misma configuracion que el modelo base) |
| Longitud de contexto | 2.048 tokens en el ejemplo de servicio de vLLM (ventana de atencion de 512, atencion global cada 4 bloques) |
| Tipos de cuantizacion | MXFP8 (F8_E4M3 con escala UE8M0 por bloque de 32 elementos) en las 3 capas de expertos; BF16 y F32 en el resto |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 229,93 MB) |
| Capas / bloques densos | 4 / 1 |
| Atencion | GQA 8 Q / 4 KV, head_dim 64, ventana 512 |
| Ancho de expertos / MLP compartida | 128 / 128 |
| Ancho del primer bloque denso | 512 |
| Vocabulario | 262.144, embeddings no atados |
| Precision de embeddings y cabeza | FP32 / BF16 |

## Arquitectura y entrenamiento

La arquitectura replica la del modelo base Ergo: un transformer MoE con 4 capas (frente a las 64 del original), un bloque denso y atencion global cada cuarto bloque. La atencion es GQA con 8 cabezas de consulta y 4 de clave-valor, dimension de cabeza 64 y ventana deslizante de 512 tokens. El router usa sigmoid-topk con sesgo de correccion en FP32 y escalado sqrt(8); cada token activa 8 de los 256 expertos enrutados. Cada experto incorpora una normalizacion RMS de salida aprendida con escala FP32 de forma [256, 128].

La innovacion tecnica principal es la cuantizacion MXFP8 de los expertos: los pesos se serializan en F8_E4M3 con una escala UE8M0 de tipo U8 por cada bloque de 32 elementos de entrada. Esto reduce drasticamente el peso en disco y memoria frente a BF16, a costa de requerir kernels especificos. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO: el checkpoint es de inicializacion aleatoria y la model card no documenta proceso de entrenamiento alguno.

## Capacidades

- Generacion de texto: tecnicamente soportada por el pipeline `text-generation`, pero sin valor real al ser pesos aleatorios.
- Conversacion: la etiqueta `conversational` aparece en los tags del repositorio, aunque no hay plantilla de chat documentada.
- Carga y servicio de pesos MXFP8: valida que el layout de tensores MXFP8 se carga correctamente en vLLM.
- Ejecucion con tensor parallelism y expert parallelism: el ejemplo verificado usa TP=2 con `--enable-expert-parallel`.
- Compatibilidad con el backend Marlin de vLLM para expertos en SM90.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido documentados.

## Casos de uso

- Validacion de kernels MXFP8 en vLLM: permite comprobar que el runner Marlin carga y ejecuta expertos cuantizados sin descargar el checkpoint completo de 1,17 TB. Es el caso de uso principal y el unico verificado por el autor.
- Desarrollo de la implementacion Ergo en vLLM: sirve como fixture de integracion continua para el PR #71117, verificando que el loader y los kernels fusionados funcionan tras cada cambio.
- Pruebas de tensor parallelism y expert parallelism: con TP=2 y `--enable-expert-parallel` se puede validar la comunicacion entre rangos y el requisito de que la RMSNorm por experto reciba la salida completa en un solo rango.
- Depuracion de compatibilidad CUDA: util para reproducir el problema de JIT de `gptq_marlin_repack` con `size_n=256` en drivers anteriores a CUDA 13 y verificar la solucion de anteponer la libreria de compatibilidad en `LD_LIBRARY_PATH`.
- Benchmarking de latencia del stack de carga: al ser un modelo diminuto, aísla el coste de carga y arranque del servidor del coste de computo real.
- Pruebas de configuracion de memoria: con `--gpu-memory-utilization 0.2` y `--max-model-len 2048` se puede medir el overhead del servidor vLLM sin interferencia del tamano del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni ninguna otra, y al tratarse de un checkpoint con inicializacion aleatoria cualquier evaluacion careceria de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 229,93 MB en disco; con overhead de vLLM y cache KV para 2.048 tokens de contexto y 8 secuencias, el consumo es minimo (inferior a 2 GB en la configuracion de ejemplo con `--gpu-memory-utilization 0.2`).
- GPU verificadas: dos H20 (SM90) con tensor parallelism 2 y expert parallelism, CUDA 13.0 y GCC 14.3.
- GPU consumer: no se ha verificado en GPUs consumer; los kernels Marlin requieren SM90 para la ruta documentada, por lo que no hay confirmacion en RTX 4090 (SM89) ni en generaciones anteriores.
- Opciones de despliegue: unicamente vLLM compilado desde el commit `0f15915d99e0f64e0efbfa750a71a7a14297c70c` del PR #71117; no hay soporte documentado en llama.cpp, Ollama ni TGI.
- Requisitos de build: GCC >= 13 (DeepGEMM usa C++20 ``) y toolkit de CUDA.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random/ergo-mxfp8 | 94,3M | 2.048 (ejemplo) | MXFP8 en expertos | no disponible | Hugging Face |
| Amazon-FMR/Ergo-mxfp8 | 20,94B BF16 + 2,28B F32 + 1,08T F8_E4M3 (checkpoint de 1,17 TB) | no disponible | MXFP8 en 63 capas de expertos | no disponible | Hugging Face |
| Modelos tiny-random de otras arquitecturas | variable | variable | variable | variable | Hugging Face |

La comparativa con alternativas de la misma categoria no esta disponible: no se han identificado en la informacion proporcionada otros checkpoints de juguete para la arquitectura Ergo ni modelos MXFP8 comparables de tamano similar.

## Limitaciones y advertencias

- Pesos con inicializacion aleatoria: la generacion de texto no es significativa y no debe usarse para ninguna tarea real.
- Sin datos de entrenamiento: no hay informacion sobre dataset, tokens vistos ni alineacion, por lo que no se pueden evaluar sesgos.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion; hay que consultar el repositorio del modelo base `Amazon-FMR/Ergo-mxfp8`.
- Dependencia de una version no publicada de vLLM: requiere compilar el PR #71117 desde fuente, con riesgo de cambios incompatibles en el futuro.
- Requisito de hardware especifico: la ruta verificada usa GPUs SM90 (H20); en otros chips el comportamiento de los kernels Marlin no esta documentado.
- Restriccion de tensor parallelism: la RMSNorm por experto exige la salida completa del experto en un solo rango, por lo que TP>1 obliga a `--enable-expert-parallel`.
- Problema conocido de JIT en drivers anteriores a CUDA 13: sin la libreria de compatibilidad en `LD_LIBRARY_PATH`, `gptq_marlin_repack` no compila su kernel con `size_n=256`.
- Contexto limitado en el ejemplo: `--max-model-len 2048`, aunque la ventana de atencion local es de 512 y la global aparece cada 4 bloques.
- El repositorio esta generado por DeepSeek-V4.1-Flash segun la propia model card, lo que conviene tener en cuenta al auditar su procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tiny-random/ergo-mxfp8
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- PR de vLLM con la implementacion de Ergo: https://github.com/vllm-project/vllm/pull/71117
- Commit de vLLM usado en el ejemplo: https://github.com/vllm-project/vllm/commit/0f15915d99e0f64e0efbfa750a71a7a14297c70c
- Script de creacion del modelo: https://huggingface.co/tiny-random/ergo-mxfp8/blob/main/.meta/create_model.py
- Estructura del modelo: https://huggingface.co/tiny-random/ergo-mxfp8/blob/main/.meta/model.log
- Entorno de creacion: https://huggingface.co/tiny-random/ergo-mxfp8/blob/main/.meta/env.json
