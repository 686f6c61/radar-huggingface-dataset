# yujiepan/ergo-mxfp4-tiny-random

## Resumen

`yujiepan/ergo-mxfp4-tiny-random` es un checkpoint de juguete (tiny) con inicialización aleatoria construido a partir de la arquitectura del modelo `Amazon-FMR/Ergo`. No es un modelo entrenado ni utilizable para generación real: su propósito declarado es probar y depurar la pila de carga, dequantización y servicio de expertos MXFP4 en vLLM, así como verificar que el diseño de pesos del Ergo original se reproduce correctamente en un formato manejable.

El modelo reproduce fielmente las decisiones arquitectónicas del Ergo completo (atención GQA con ventana de 512, bloques densos y MoE con router sigmoid-topk, normalización RMSNorm por experto en FP32, expertos serializados en MXFP4 con bloques de 32 elementos y escalas UE8M0), pero reduciendo drásticamente las dimensiones: 4 capas en lugar de 64, 8 cabezas de consulta en lugar de 64, anchos de experto de 128 en lugar de 4.096. El resultado es un checkpoint de unos 93,5 millones de parámetros y 217 MB en safetensors, frente a los 626 GB y 20,94B de elementos BF16 del original.

Su relevancia es puramente de ingeniería: sirve como fixture de pruebas para el PR de vLLM que añade soporte a Ergo, y permite validar en hardware modesto (el autor lo verificó en dos H20 SM90 con tensor parallelism 2) que el camino de emulación OCP-MX con `amd-quark` funciona con el layout de tensores publicado. La licencia y los idiomas no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques densos y MoE (estilo Ergo), atención GQA con ventana deslizante de 512 |
| Parametros totales | 93.491.968 |
| Parametros activos | no disponible (el modelo es MoE con 8 expertos enrutados por token de 256, pero no se publica el recuento activo exacto) |
| Longitud de contexto | ventana de atención de 512; `--max-model-len 2048` en el ejemplo de servicio |
| Tipos de cuantizacion | MXFP4 (bloques de 32 elementos de entrada, escala UE8M0 en U8, dos E2M1 por U8) en las capas de expertos; BF16 y FP32 en el resto |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 217,3 MB) |

## Arquitectura y entrenamiento

El modelo replica la estructura del Ergo original en miniatura: 4 capas con 1 bloque denso, atención global cada 4 capas, atención GQA con 8 cabezas de consulta y 4 de clave/valor, `head_dim` de 64 y ventana de 512. El bloque MoE mantiene 256 expertos enrutados con 8 activos por token, router sigmoid-topk con sesgo de corrección en FP32 y escalado raíz de 8, y una normalización RMSNorm de salida por experto con escala aprendida en FP32 de forma [256, 128]. El ancho de experto y del MLP compartido es de 128, y el primer bloque denso tiene anchura 512. El vocabulario y los embeddings atados se mantienen en 262.144 con precisión FP32 para embeddings y BF16 para la cabeza.

Los expertos están serializados en MXFP4 en las 3 capas de expertos, con el mismo esquema de bloques de 32 elementos y escalas UE8M0 que el modelo grande. No hay entrenamiento: el checkpoint es de inicialización aleatoria, generado a partir del hermano BF16 mediante un script (`create_model.py`). No se dispone de información sobre datos de entrenamiento, RLHF o DPO, porque el modelo no ha sido entrenado.

## Capacidades

- Generación de texto: la arquitectura la soporta, pero al ser aleatoria la inicialización la salida no es significativa.
- Razonamiento, código y matemáticas: no evaluables en este checkpoint.
- Tool calling y function calling: la arquitectura base lo contempla, pero no hay pesos entrenados que lo materialicen.
- Agentes y razonamiento multi-paso: no aplicable en este checkpoint.
- Capacidades multilingües: no disponible.
- Capacidad especial: sirve como fixture de pruebas para validar la carga y el servicio de expertos MXFP4 en vLLM con el layout de Ergo.

## Casos de uso

- Validación de la implementación de Ergo en vLLM: cargar el checkpoint con el PR #71117 y comprobar que el modelo, el loader y los kernels fusionados funcionan de extremo a extremo sin errores de forma.
- Prueba del camino de emulación OCP-MX: verificar que el runner de emulación con `amd-quark` dequantiza correctamente los pesos MXFP4 con el layout publicado antes de pasar al modelo completo.
- Depuración de tensor parallelism y expert parallelism: el modelo exige `--enable-expert-parallel` cuando TP>1 por la RMSNorm por experto; sirve para reproducir y aislar ese requisito en hardware pequeño.
- Integración continua de vLLM: usar el checkpoint como fixture ligero (217 MB) en tests de regresión del backend MoE y de atención FLEX_ATTENTION.
- Verificación de compatibilidad de toolchain: comprobar que una build con GCC >= 13, CUDA 13 y `TORCH_CUDA_ARCH_LIST=9.0` arranca el servidor con los parámetros del ejemplo.
- Pruebas de memoria y planificación de GPU: medir el consumo con `--gpu-memory-utilization 0.2` y `--max-num-seqs 8` para calibrar configuraciones antes de desplegar el Ergo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint es de inicialización aleatoria y no produce salidas significativas, por lo que cualquier métrica de calidad carece de sentido.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 217,3 MB en disco; con overhead de runtime y caché KV para `--max-model-len 2048` y `--max-num-seqs 8`, el autor usa `--gpu-memory-utilization 0.2` sobre GPUs H20.
- GPU recomendadas: el autor lo verificó en dos NVIDIA H20 (SM90) con tensor parallelism 2; el camino de emulación OCP-MX está pensado para Hopper.
- GPU de consumo: no hay datos publicados sobre funcionamiento en RTX 4090 u otras consumer; el requisito de SM90 en el ejemplo verificado sugiere que no es el objetivo.
- Despliegue: exclusivamente vLLM, compilado desde el commit `0f15915d99e0f64e0efbfa750a71a7a14297c70c` (PR #71117), con `amd-quark==0.13` para la dequantización en vuelo y `--attention-backend FLEX_ATTENTION --moe-backend emulation`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Proposito |
|---|---|---|---|---|---|
| yujiepan/ergo-mxfp4-tiny-random | 93,5M | ventana 512 | safetensors MXFP4/BF16/FP32 | no disponible | Fixture de pruebas de Ergo en vLLM |
| Amazon-FMR/Ergo | 20,94B BF16 + 2,28B F32 + 574,99B U8 (626 GB) | no disponible | safetensors | no disponible | Modelo base MoE de referencia |
| Hermano BF16 tiny de Ergo (mencionado en el change log) | no disponible | no disponible | safetensors | no disponible | Base BF16 de la que se cuantizó este checkpoint |

No se dispone de información sobre otros modelos comparables de la misma categoría (fixtures de prueba para backends MoE).

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: la generación no es coherente ni utilizable; el propio autor lo advierte.
- No es un modelo para producción: no debe desplegarse para tareas reales de generación, razonamiento o agentes.
- Licencia no declarada: no se puede asumir uso comercial; hay que consultar la licencia del modelo base `Amazon-FMR/Ergo`.
- Dependencia de una build no publicada de vLLM: requiere compilar desde un commit concreto y GCC >= 13 con C++20 ``.
- El camino verificado es la emulación OCP-MX en SM90; el runner nativo MXFP4 de vLLM (Marlin) no encaja con la RMSNorm por experto de Ergo porque redondea el ancho oculto a 256.
- TP>1 obliga a `--enable-expert-parallel` por el requisito de salidas completas de experto en un solo rango.
- En hosts con driver anterior a CUDA 13 hay que anteponer una librería de compatibilidad en `LD_LIBRARY_PATH`.
- Idiomas y sesgos: no disponibles, al no haber entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/ergo-mxfp4-tiny-random
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- PR de vLLM con soporte Ergo: https://github.com/vllm-project/vllm/pull/71117
- Commit de vLLM usado: https://github.com/vllm-project/vllm/commit/0f15915d99e0f64e0efbfa750a71a7a14297c70c
- Script de creación: `.meta/create_model.py` (dentro del repo)
- Log de estructura: `.meta/model.log` (dentro del repo)
- Entorno: `.meta/env.json` (dentro del repo)
