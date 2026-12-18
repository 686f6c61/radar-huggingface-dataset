# tiny-random/deepseek-v4.1-flash-1214

## Resumen

`tiny-random/deepseek-v4.1-flash-1214` es un checkpoint diminuto de inicialización aleatoria derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por la organización `tiny-random` el 14 de diciembre de 2026. No es un modelo entrenado ni utilizable para generar contenido: su propósito explícito es servir como banco de pruebas para depurar y validar la pila de inferencia de DeepSeek-V4.1 en SGLang (backend de atención `dsv4`, runner de MoE `flashinfer_mxfp4`, decodificación especulativa DSpark/MTP y torre de visión).

Aun con pesos aleatorios, el repositorio preserva íntegra la topología del modelo grande a escala reducida: 6 capas de backbone (frente a 40), hidden size 128 (frente a 5.120), 4 cabezas de atención con `head_dim` 512, 32 expertos enrutados con top-6, atención dispersa comprimida con indexador de dos niveles, Hyper-Connections de 4 flujos residuales, tablas Engram de n-gramas y un borrador DSpark/MTP de tres etapas. El vocabulario se mantiene idéntico (129.280 tokens con los IDs especiales originales de BOS/EOS/PAD/imagen), de modo que el esquema de tensores y los dtypes de almacenamiento coinciden con el checkpoint publicado de 96.085 tensores.

Su relevancia es estrictamente de ingeniería: permite validar el particionado TP=2, la captura de grafos CUDA nativos y las rutas de ejecución de visión, atención dispersa, MoE y decodificación especulativa sin necesidad de aprovisionar los 510,30 GB (48 ficheros) del modelo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE disperso, atención dispersa comprimida con indexador de dos niveles, Hyper-Connections y torre de visión |
| Parametros totales | No disponible (el recuento de parámetros es sin verificar; no se infiere tamaño de pesos a partir de él) |
| Parametros activos | No disponible (MoE con 32 expertos enrutados, 1 compartido y top-6) |
| Longitud de contexto | No disponible en la model card; el ejemplo de servicio usa `--context-length 4096` |
| Tipos de cuantizacion | FP4 en expertos enrutados, FP8 en la mayoría de las demás lineales, escalas UE8M0, bloques 32x32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, 96,7 MB); repositorio de 0,1 GB |
| Libreria / runtime | sglang (no existe implementación en Transformers) |
| Pipeline | image-text-to-text |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| Fecha de creacion | 2026-12-14 |

## Arquitectura y entrenamiento

El checkpoint reproduce a escala reducida la arquitectura de DeepSeek-V4.1-Flash. El backbone consta de 6 capas con hidden size 128, 4 cabezas de atención y `head_dim` 512 (restricción del ABI DSV4 de SGLang, que exige `head_dim >= 32`), con RoPE de dimensión 64. Las proyecciones Q/O son de bajo rango (q=128, o=128, 2 grupos de salida). La capa MoE combina 32 expertos enrutados más 1 compartido con top-6 y tamaño intermedio 256 (128 por rango de TP). La atención dispersa se reparte en 2 capas solo deslizantes, 2 con ratio 2 y 2 con ratio 1, más 3 capas deslizantes en el módulo MTP; las capas fuente de KV e índice son la 1 y la 3, con `head_dim` de índice 128, y la capa candidata es la 3.

Se preservan además las Hyper-Connections de 4 flujos residuales, las tablas Engram en las capas 1 y 2 (4 cabezas x 64, con 6.748 y 7.592 filas), el borrador DSpark/MTP de 3 etapas con objetivos en las capas 3, 4 y 5, rango Markov 16 y 8 expertos top-3, y una torre de visión de 2 capas, anchura 64 y 4 cabezas con patch 14 y downsample 3. La composición de tensores es de 37,81 M elementos BF16, 222,14 K F32, 8,72 M F8_E4M3, 699,85 K F8_E8M0 y 10,62 M I8.

No hay entrenamiento: los pesos son aleatorios por construcción. La model card indica que el repositorio se genera automáticamente con DeepSeek-V4.1-Flash y que existe código de creación en `.meta/create_model.py`, con registro en `.meta/model.log` y entorno en `.meta/env.json`.

## Capacidades

- Ejecución de la ruta de visión: acepta prompts intercalados de imagen y texto a través del pipeline `image-text-to-text`.
- Ejecución de la ruta de atención dispersa comprimida con indexador de dos niveles (backend `dsv4`).
- Ejecución de la ruta MoE con cuantización FP4/FP8 y runner `flashinfer_mxfp4`.
- Ejecución de decodificación especulativa DSpark/MTP con bloque de 5 y captura de grafos CUDA nativos.
- Servicio de API compatible con OpenAI (`/v1/chat/completions`) mediante `sglang serve`.
- Particionado tensor paralelo TP=2 verificado: todas las anchuras, cabezas, expertos y filas de vocabulario son divisibles por 2.
- Generación de texto: no aplica. La model card advierte explícitamente de que la salida de texto no es significativa.
- Tool calling, agentes, razonamiento multilingüe y modo de pensamiento: no disponibles en este checkpoint.

## Casos de uso

- Validación de la pila de inferencia SGLang: arrancar el servidor con `--attention-backend dsv4`, `--moe-runner-backend flashinfer_mxfp4` y `--speculative-algorithm DSPARK` para comprobar que las rutas de atención dispersa, MoE y decodificación especulativa compilan y producen tensores con las formas esperadas antes de desplegar el modelo real.
- Pruebas de integración continua de SGLang: usar el checkpoint de 96,7 MB como fixture en pipelines de CI para detectar regresiones en el parser de configuración, el cargador de safetensors o el esquema de nombres de tensores de DeepSeek-V4.1 sin consumir 510,30 GB de almacenamiento.
- Verificación de particionado TP=2: comprobar que el reparto de expertos (32/2), cabezas (4/2) y filas de vocabulario (129.280/2) es exacto y que el all-reduce deshabilitado (`--disable-custom-all-reduce`) no rompe la coherencia numérica.
- Depuración de la torre de visión: enviar prompts intercalados de imagen y texto para validar el preprocesado con patch 14 y downsample 3, y la proyección de parches hacia el backbone de 128 dimensiones.
- Pruebas de las tablas Engram: ejercitar las capas 1 y 2 con 6.748 y 7.592 filas para verificar la lógica de búsqueda de n-gramas y su integración con los flujos residuales de Hyper-Connections.
- Benchmark de latencia y memoria del runtime: medir el coste fijo de captura de grafos CUDA, chunked prefill de 512 tokens y `mem-fraction-static` 0,5 con un modelo de huella mínima, aislando el overhead del servidor del coste computacional real.
- Pruebas de compatibilidad de cuantización: validar la carga de tensores F8_E4M3, F8_E8M0 e I8 con bloques 32x32 y escalas UE8M0 en el runner MXFP4 sin necesidad de GPUs de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo de inicialización aleatoria, cualquier métrica de calidad (MMLU, HumanEval, GSM8K, etc.) carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 96,7 MB en safetensors; con overhead de activaciones, KV cache y grafos CUDA, el consumo es de unos pocos GB, dominado por el runtime y no por los pesos. No se dispone de una estimación oficial.
- GPU recomendadas: no disponible. El ejemplo de la model card está verificado con TP=2, por lo que se necesitan al menos 2 GPU con soporte de FP8 y `flashinfer_mxfp4`. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado. La cuantización FP4/FP8 y el backend `flashinfer_mxfp4` apuntan a GPU con soporte de tipos reducidos, pero la model card no lo verifica en hardware consumer.
- Opciones de despliegue: SGLang con build preview/main que incluya soporte de DeepSeek-V4.1 (`sglang serve --trust-remote-code --tp-size 2 --ep-size 1 --attention-backend dsv4 --moe-runner-backend flashinfer_mxfp4 --speculative-algorithm DSPARK --speculative-dspark-block-size 5`). No hay implementación en Transformers, por lo que llama.cpp, Ollama y TGI no son opciones viables.
- Latencia y throughput: no disponibles. La model card solo indica que se deben dejar ausentes los flags de grafos CUDA para que SGLang capture sus grafos nativos de target y draft.
- Configuración de contexto del ejemplo: `--context-length 4096`, `--max-total-tokens 4096`, `--chunked-prefill-size 512`, `--mem-fraction-static 0.5`.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (checkpoints diminutos de depuración con topología DeepSeek-V4.1 preservada). La única referencia directa es el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, del que este checkpoint es una versión reducida:

| Aspecto | DeepSeek-V4.1-Flash-1214 | Este tiny model |
|---|---|---|
| Capas del backbone de texto | 40 | 6 |
| Hidden size | 5.120 | 128 |
| Cabezas / head dim | 64 / 512 | 4 / 512 |
| Expertos enrutados / compartidos | 384 / 1, top-6 | 32 / 1, top-6 |
| Tamano intermedio MoE | 2.304 | 256 (128 por rango TP) |
| Torre de vision | 32 capas, anchura 1.024, 16 cabezas | 2 capas, anchura 64, 4 cabezas |
| Ficheros de pesos | 510,30 GB (48 ficheros) | 96,71 MB (1 fichero) |
| Elementos del checkpoint | 1,98 B BF16, 42,31 M F32, 204,02 B F8_E4M3, 23,56 B F8_E8M0, 278,59 B I8 | 37,81 M BF16, 222,14 K F32, 8,72 M F8_E4M3, 699,85 K F8_E8M0, 10,62 M I8 |
| Vocabulario | 129.280 | 129.280 (mismo) |

## Limitaciones y advertencias

- Los pesos son aleatorios: la salida de texto no es significativa y el modelo no debe usarse para ninguna tarea de generación, razonamiento o visión real.
- No es un modelo entrenado, por lo que no hay datos de entrenamiento, RLHF, DPO ni composición de dataset que evaluar.
- La licencia no está disponible en la información proporcionada; no se puede asumir uso comercial permitido. El modelo base pertenece a DeepSeek y sus términos podrían aplicar en cascada.
- Los idiomas soportados no están declarados.
- El recuento de parámetros está marcado como sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Requiere una build preview/main de SGLang con soporte de DeepSeek-V4.1 y `--trust-remote-code`; no funciona con Transformers, llama.cpp, Ollama ni TGI.
- El despliegue verificado usa TP=2, lo que implica al menos dos GPU y descarta entornos de una sola GPU sin validación adicional.
- La longitud de contexto real del modelo base no se documenta en la model card; los 4096 tokens del ejemplo son una configuración de servicio, no una especificación del modelo.
- El repositorio se genera automáticamente con DeepSeek-V4.1-Flash; los cambios en el modelo base pueden no reflejarse en este checkpoint.
- Riesgo de alucinación: no aplica como métrica de calidad, pero cualquier texto generado es ruido y no debe interpretarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tiny-random/deepseek-v4.1-flash-1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Código de creación del checkpoint: `.meta/create_model.py` (dentro del repositorio)
- Registro de estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno de generación: `.meta/env.json` (dentro del repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
