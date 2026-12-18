# yujiepan/deepseek-v4.1-flash-1214-tiny-random

## Resumen

`yujiepan/deepseek-v4.1-flash-1214-tiny-random` es un checkpoint aleatorio de tamano reducido derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario `yujiepan` con fines de prueba y depuracion. No es un modelo entrenado: sus pesos se inicializan de forma aleatoria y su salida de texto carece de significado. Su valor reside en que reproduce fielmente la estructura del modelo original (torre de vision, atencion dispersa comprimida con indexador de dos niveles, Hyper-Connections, tablas Engram, borrador DSpark/MTP y esquema de cuantizacion FP4/FP8) con anchuras reducidas.

El modelo esta pensado para validar y depurar el stack de inferencia de DeepSeek-V4.1 en SGLang, no para tareas de produccion. Al conservar el esquema de tensores y los dtypes de almacenamiento del checkpoint original de 96.085 tensores, permite ejercitar las rutas de ejecucion de vision, atencion dispersa, MoE y DSpark sin necesitar los 510,30 GB de pesos reales. El repositorio ocupa 0,1 GB y contiene un unico fichero `model.safetensors` de 96,71 MB.

La relevancia actual es practica para ingenieros de infraestructura: permite probar configuraciones de SGLang (TP=2, backend de atencion `dsv4`, runner MoE `flashinfer_mxfp4`, decodificacion especulativa DSPARK) en hardware modesto antes de desplegar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE, atencion dispersa comprimida con indexador de dos niveles, Hyper-Connections (4 flujos residuales), tablas Engram y DSpark/MTP; torre de vision |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el repo ocupa 0,1 GB) |
| Parametros activos | No disponible (MoE con 32 expertos enrutados + 1 compartido, top-6) |
| Longitud de contexto | No disponible en la model card; el ejemplo de SGLang usa `--context-length 4096` |
| Tipos de cuantizacion | Expertos enrutados FP4; mayoria de lineales restantes FP8; escalas UE8M0; bloques 32x32 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, 96,71 MB); libreria `sglang` |

## Arquitectura y entrenamiento

El checkpoint replica la arquitectura de DeepSeek-V4.1-Flash-1214 con dimensiones reducidas: 6 capas de backbone de texto (frente a 40 en el original), hidden size de 128 (frente a 5.120), 4 cabezas de atencion con head dim 512, proyecciones Q/O de bajo rango (q=128, o=128, 2 grupos), 32 expertos enrutados y 1 compartido con top-6, y tamano intermedio MoE de 256 (128 por rango TP). Mantiene el vocabulario y los IDs de tokens especiales originales (129.280), el head dim de RoPE (64), las relaciones de atencion dispersa (2 capas solo sliding, 2 con ratio 2 y 2 con ratio 1 en el backbone; 3 solo sliding en MTP), las capas fuente de KV/index (1 y 3, con index head dim 128), la capa candidata (3), las Hyper-Connections de 4 flujos residuales, las tablas Engram en capas 1 y 2 (4 cabezas x 64; 6.748 y 7.592 filas) y el DSpark/MTP de 3 etapas con objetivos 3, 4 y 5, rango Markov 16 y 8 expertos top-3.

La torre de vision tiene 2 capas, anchura 64 y 4 cabezas, con patch 14 y downsample 3, igual que el original. La cuantizacion conserva el layout FP4/FP8 con escalas UE8M0 en bloques 32x32. El reparto de elementos por dtype es: 37,81M BF16, 222,14K F32, 8,72M F8_E4M3, 699,85K F8_E8M0 y 10,62M I8. No ha habido entrenamiento ni ajuste: los pesos son aleatorios, por lo que no existe informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones de entrenamiento aplicables a este checkpoint.

## Capacidades

- Ejecucion de las rutas de inferencia de DeepSeek-V4.1 en SGLang: vision, atencion dispersa con indexador, MoE y DSpark/MTP.
- Soporte de entrada multimodal imagen-texto a nivel estructural (pipeline `image-text-to-text`), aunque la salida no es coherente.
- Compatibilidad con el endpoint OpenAI de SGLang (`/v1/chat/completions`) con prompts de texto o imagen+texto intercalados.
- Decodificacion especulativa mediante DSpark/MTP de 3 etapas.
- Cuantizacion FP4/FP8 con escalas UE8M0 y bloques 32x32.
- No dispone de capacidades reales de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingue, al tratarse de pesos aleatorios.

## Casos de uso

- Validacion de despliegue en SGLang: permite comprobar que una build de SGLang con soporte DeepSeek-V4.1 arranca correctamente con `--tp-size 2`, `--attention-backend dsv4` y `--moe-runner-backend flashinfer_mxfp4` antes de invertir en el modelo completo.
- Pruebas de integracion continua del stack de inferencia: al ocupar 0,1 GB, se puede incluir en pipelines de CI para detectar regresiones en el cargador de tensores, el esquema de nombres o el backend de atencion.
- Depuracion de decodificacion especulativa: el borrador DSpark/MTP de 3 etapas permite verificar la captura de grafos CUDA y el algoritmo DSPARK con `--speculative-dspark-block-size 5`.
- Pruebas de compatibilidad de cuantizacion: valida que el runner `flashinfer_mxfp4` y las escalas UE8M0 se cargan sin cambios con el layout FP4/FP8.
- Desarrollo de herramientas cliente: sirve para probar clientes HTTP contra el endpoint OpenAI-compatible con prompts de texto e imagen sin coste de GPU elevado.
- Verificacion de paralelismo tensorial: todas las anchuras, cabezas, expertos y filas de vocabulario son divisibles por TP=2, lo que permite testear el sharding y `--disable-custom-all-reduce`.
- Pruebas de la torre de vision: ejercita el pipeline `image-text-to-text` con prompts intercalados imagen+texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint con pesos aleatorios, cualquier metrica de calidad seria carente de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 96,71 MB; con overhead de SGLang y grafos CUDA, el consumo es bajo, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible; el ejemplo oficial usa TP=2, por lo que se necesitan al menos 2 GPU con soporte de FP8/FP4 y FlashInfer.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del checkpoint, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: SGLang con soporte DeepSeek-V4.1 (build preview/main), backend de atencion `dsv4`, runner MoE `flashinfer_mxfp4`, algoritmo especulativo DSPARK. No hay implementacion en Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yujiepan/deepseek-v4.1-flash-1214-tiny-random | No disponible (repo 0,1 GB) | No disponible | No disponible | Hugging Face, 105 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible (checkpoint 510,30 GB, 96.085 tensores) | No disponible | No disponible | Hugging Face (modelo base) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (checkpoints tiny aleatorios para testing de stacks de inferencia).

## Limitaciones y advertencias

- Los pesos son aleatorios: la salida de texto no es significativa y el modelo no debe usarse para tareas reales de generacion, razonamiento ni vision.
- No se han publicado datos de licencia; se desconoce si el uso comercial esta permitido.
- No se han publicado idiomas soportados.
- No existe implementacion en Transformers; requiere SGLang con soporte DeepSeek-V4.1 (build preview/main).
- El recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- Requiere `--trust-remote-code` y configuracion especifica de backend (`dsv4`, `flashinfer_mxfp4`); no incluye flags de CUDA-graph para permitir que SGLang capture sus grafos nativos.
- El ejemplo de despliegue fija `--context-length 4096` y `--max-total-tokens 4096`, sin que se documente la longitud de contexto real del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujiepan/deepseek-v4.1-flash-1214-tiny-random
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Script de creacion: `.meta/create_model.py` (en el repositorio)
- Estructura del modelo: `.meta/model.log` (en el repositorio)
- Entorno: `.meta/env.json` (en el repositorio)
