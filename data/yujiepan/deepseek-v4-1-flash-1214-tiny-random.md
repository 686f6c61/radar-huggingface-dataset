# yujiepan/deepseek-v4.1-flash-1214-tiny-random

## Resumen

`yujiepan/deepseek-v4.1-flash-1214-tiny-random` es un checkpoint aleatorio de dimensiones reducidas derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, la actualizacion de diciembre de 2026 del modelo multimodal MoE de DeepSeek. Lo publica el usuario `yujiepan` con fines de prueba y depuracion: no es un modelo entrenado ni genera texto con sentido, sino una replica a escala minima de la topologia del modelo original.

El interes tecnico del repositorio esta en que reproduce exactamente los nombres de tensores, familias de formas y dtypes de almacenamiento del checkpoint de referencia (FP8 e4m3 con escalas UE8M0 32x32, expertos enrutados en FP4 empaquetado, torre de vision y normas en BF16, parametros Hyper-Connection y sesgos de router en F32), pero con anchuras reducidas: 6 capas de backbone frente a 40, hidden size de 128 frente a 5.120 y 32 expertos frente a 384. El resultado es un safetensors de 96,71 MB que permite validar el runtime nativo de SGLang para DeepSeek-V4.1 (backend de atencion `dsv4`, runner MoE `flashinfer_mxfp4`, decodificacion especulativa DSpark/MTP) sin necesidad de desplegar el checkpoint completo de 510,30 GB.

Es relevante ahora porque DeepSeek-V4.1-Flash-1214 no tiene implementacion en Transformers y depende de un stack de inferencia propio; un checkpoint diminuto con la misma topologia facilita el desarrollo y las pruebas de integracion de dicho stack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE con atencion dispersa comprimida e indexador de dos niveles, Hyper-Connections y DSpark/MTP |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; el checkpoint pesa 96,71 MB) |
| Parametros activos | No disponible (top-6 sobre 32 expertos enrutados mas 1 compartido) |
| Longitud de contexto | No disponible (el ejemplo de servicio usa `--context-length 4096`) |
| Tipos de cuantizacion | FP8 e4m3 con escalas UE8M0 32x32 en la mayoria de lineales; FP4 empaquetado (pares int8 con escalas UE8M0 de 32 valores) en expertos enrutados; BF16 en normas, gates, compresores, cabezas y torre de vision; F32 en Hyper-Connections, attention sinks y sesgos de router |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (un unico `model.safetensors` de 96,7 MB) |

## Arquitectura y entrenamiento

El modelo es una instancia aleatoria, no entrenada, de la topologia de DeepSeek-V4.1-Flash-1214. Conserva las caracteristicas estructurales del original a escala reducida: backbone de texto de 6 capas con hidden size 128, 4 cabezas de atencion con head dim 512 (ABI fijada por SGLang DSV4, con `head_dim >= 32`), RoPE head dim 64, proyecciones Q/O de bajo rango (q=128, o=128, 2 grupos de salida), 32 expertos enrutados mas 1 compartido con top-6 e intermediate size 256 (128 por rango de TP). El vocabulario y los IDs de tokens especiales son identicos a los del original: 129.280 filas, con embedding y LM head sin atar en BF16 (66,2 MB en conjunto).

La atencion es dispersa comprimida con indexador de dos niveles: 2 capas solo sliding, 2 con ratio 2 y 2 con ratio 1 en el backbone, mas 3 capas sliding en MTP. Las capas fuente de KV e indexador son 1 y 3, con index head dim 128, y la capa candidata es la 3. Incluye 4 residual streams de Hyper-Connections, tablas Engram de n-gramas en las capas 1 y 2 (4 cabezas x 64, 6.748 y 7.592 filas) y un borrador DSpark/MTP embebido de 3 etapas con objetivos 3, 4 y 5, rango de Markov 16 y 8 expertos top-3. La torre de vision tiene 2 capas, anchura 64 y 4 cabezas, con patch 14 y downsample 3.

No hay datos de entrenamiento: el checkpoint se genera con `create_model.py` sobre el dispositivo meta y se inicializa de forma aleatoria. No se aplico RLHF, DPO ni ningun otro proceso de alineamiento.

## Capacidades

- Ejecucion de las rutas de inferencia de vision, atencion dispersa, MoE y DSpark del runtime de SGLang.
- Acepta prompts de texto e intercalados de imagen y texto (pipeline `image-text-to-text`).
- Soporte de decodificacion especulativa mediante el borrador DSpark/MTP embebido (`--speculative-algorithm DSPARK`).
- Compatibilidad con el backend de atencion `dsv4` y el runner MoE `flashinfer_mxfp4`.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`).
- No genera texto con sentido: los pesos son aleatorios y la salida no es utilizable.
- No disponible: tool calling, razonamiento multi-paso, capacidades multilingues reales o modo thinking.

## Casos de uso

- Pruebas de integracion del runtime SGLang para DeepSeek-V4.1: el checkpoint permite arrancar `sglang serve` con `--attention-backend dsv4`, `--moe-runner-backend flashinfer_mxfp4` y `--speculative-algorithm DSPARK` sin reservar 510 GB de pesos, validando que el stack compila y sirve peticiones.
- Validacion de esquemas de tensores y dtypes: al reproducir los 96.085 nombres de tensor del original con las mismas familias de formas y dtypes (FP8 e4m3, FP4 empaquetado, escalas UE8M0, BF16, F32), sirve para comprobar cargadores, conversores de shards y herramientas de inspeccion.
- Desarrollo de plantillas de chat: el repositorio incorpora la plantilla actualizada de codificacion de prompt de la release 1214, por lo que se puede probar el formateo de mensajes y tokens especiales (BOS/EOS/PAD/imagen) sin el modelo grande.
- Pruebas de paralelismo tensorial: todas las anchuras, numeros de cabezas, expertos y filas de vocabulario son divisibles por TP=2, lo que permite verificar el particionado y el all-reduce en configuraciones multi-GPU pequenas.
- Depuracion de la torre de vision: el checkpoint conserva la torre de vision (2 capas, anchura 64, 4 cabezas, patch 14, downsample 3) y acepta prompts con imagen, util para probar el preprocesado y el flujo multimodal de extremo a extremo.
- Benchmarking de latencia del stack: al ser un modelo de 96,7 MB, permite medir la sobrecarga del servidor, del scheduler y de los kernels (sin CUDA graphs, para que SGLang capture sus grafos nativos de target y draft) aislando el coste de infraestructura del coste de computo.
- Pruebas de regresion en CI: el peso reducido y la generacion determinista con `temperature: 0` facilitan tests automatizados de arranque, carga de checkpoint y respuesta de la API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El checkpoint ocupa 96,71 MB en disco; el ejemplo del autor usa TP=2 con `--mem-fraction-static 0.5`, `--context-length 4096`, `--max-total-tokens 4096` y `--chunked-prefill-size 512`.
- GPU recomendadas: no disponibles. El ejemplo se ejecuta con TP=2 y `--disable-custom-all-reduce`, lo que sugiere un entorno de dos GPU, pero no se especifica modelo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: SGLang con soporte DeepSeek-V4.1 (build preview/main), backend de atencion `dsv4`, runner MoE `flashinfer_mxfp4` y decodificacion especulativa DSPARK. No hay implementacion en Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `yujiepan/deepseek-v4.1-flash-1214-tiny-random` | No disponible (checkpoint de 96,71 MB) | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | No disponible (checkpoint de 510,30 GB en 48 safetensors) | No disponible | No disponible | Hugging Face (modelo base) |
| `deepseek-ai/DeepSeek-V4.1-Flash-1017` | No disponible | No disponible | No disponible | Hugging Face (release anterior citada en la model card) |

La comparativa se limita a estos tres porque la informacion disponible no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Los pesos son aleatorios: la salida de texto no es significativa y el modelo no debe usarse para tareas reales de generacion, razonamiento o vision.
- No se ha entrenado ni ajustado con datos; no hay alineamiento, RLHF ni DPO.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible; el valor de 4096 aparece solo como parametro de ejemplo en el comando de servicio.
- El recuento de parametros del Hub no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Requiere un build de SGLang con soporte DeepSeek-V4.1 y `--trust-remote-code`; no funciona con Transformers.
- El ejemplo de servicio con TP=2 y DSpark/MTP esta marcado como no verificado por el autor.
- No se recomienda su uso en produccion bajo ninguna circunstancia: su proposito es exclusivamente testing y debugging.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yujiepan/deepseek-v4.1-flash-1214-tiny-random
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Codigo de creacion: `.meta/create_model.py` (dentro del repositorio)
- Estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno: `.meta/env.json` (dentro del repositorio)
