# tiny-random/deepseek-v4.1-flash-1214

## Resumen

`tiny-random/deepseek-v4.1-flash-1214` es un checkpoint diminuto inicializado de forma aleatoria, derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario `tiny-random` con fines de prueba y depuración. No es un modelo entrenado ni utilizable para generar contenido real: su propósito es reproducir la topología, los nombres de tensores, las formas y los tipos de almacenamiento del checkpoint original de DeepSeek para validar pilas de inferencia (concretamente SGLang) sin cargar los 510,30 GB del modelo completo.

El modelo base, DeepSeek-V4.1-Flash-1214, es la actualización de diciembre de 2026 de DeepSeek-V4.1-Flash: un checkpoint multimodal MoE de 96.085 tensores con torre de visión, atención dispersa comprimida con indexador de dos niveles, Hyper-Connections, tablas Engram, borrador DSpark/MTP embebido y cuantización mixta FP4/FP8. El checkpoint diminuto conserva todas esas rutas de ejecución reduciendo anchuras, número de capas y expertos, de modo que el backend `dsv4` de SGLang y el runner `flashinfer_mxfp4` lo cargan sin modificaciones.

Su relevancia es exclusivamente de ingeniería: permite a desarrolladores de infraestructura probar el pipeline de servicio (TP=2, decodificación especulativa DSpark, atención dispersa, MoE con expertos enrutados) en hardware modesto antes de desplegar el modelo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE con atención dispersa comprimida, Hyper-Connections (4 flujos residuales), Engram y DSpark/MTP |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se debe inferir tamaño de pesos a partir de él) |
| Parametros activos | No disponible (top-6 de 32 expertos enrutados + 1 compartido en el modelo diminuto; top-6 de 384 + 1 en el base) |
| Longitud de contexto | No disponible en la model card; el ejemplo de servicio usa `--context-length 4096` |
| Tipos de cuantizacion | FP8 E4M3 con escalas UE8M0 en bloques 32x32 (lineales), FP4 empaquetado en pares int8 con escalas UE8M0 de 32 valores (expertos enrutados), BF16 (normas, gates, compresores, cabezas, torre de visión), F32 (Hyper-Connections, attention sinks, sesgos de router) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, 96,7 MB) |

## Arquitectura y entrenamiento

El modelo diminuto replica la arquitectura del checkpoint DeepSeek-V4.1-Flash-1214 con anchuras reducidas: 6 capas de backbone de texto (frente a 40 del original), hidden size de 128 (frente a 5.120), 4 cabezas de atención con `head_dim` de 512 (ABI fijada por SGLang DSV4), proyecciones Q/O de bajo rango (q=128, o=128, 2 grupos), 32 expertos enrutados y 1 compartido con top-6, tamaño intermedio MoE de 256 (128 por rango TP), y torre de visión de 2 capas con anchura 64 y 4 cabezas. Mantiene las proporciones de atención dispersa (2 capas solo sliding, 2 con ratio-2, 2 con ratio-1 en el backbone; 3 solo sliding en MTP), las capas fuente de KV/índice (1 y 3, con `head_dim` de índice 128), la capa candidata 3, las Hyper-Connections de 4 flujos, las tablas Engram en capas 1 y 2 (4 cabezas x 64, 6.748 y 7.592 filas) y el borrador DSpark/MTP de 3 etapas con objetivos 3, 4 y 5, rango Markov 16 y 8 expertos con top-3.

No hay entrenamiento: los pesos son aleatorios y el propio autor indica que la salida de texto no tiene significado. Lo que sí se reproduce con exactitud es el esquema de tensores y los dtypes de almacenamiento del checkpoint liberado (37,81M elementos BF16, 222,14K F32, 8,72M F8_E4M3, 699,85K F8_E8M0 y 10,62M I8). El vocabulario y los IDs especiales (BOS/EOS/PAD/imagen) se mantienen en 129.280 filas, con embedding y LM head sin atar de 66,2 MB conjuntos, lo que fija el tamaño final en 96,7 MB.

## Capacidades

- Ejecución de las rutas de inferencia de DeepSeek-V4.1 en SGLang: atención dispersa `dsv4`, indexador de dos niveles, Hyper-Connections y MoE con expertos enrutados.
- Carga del runner MoE `flashinfer_mxfp4` con el layout de cuantización FP4/FP8 intacto.
- Decodificación especulativa DSpark/MTP de 3 etapas con `--speculative-dspark-block-size 5`.
- Procesamiento de entradas multimodal imagen+texto a través de la torre de visión (patch 14, downsample 3).
- Servicio de endpoint compatible con OpenAI (`/v1/chat/completions`) mediante `sglang serve`.
- Reparto por tensor paralelo TP=2: todas las anchuras, cabezas, expertos y filas de vocabulario son divisibles entre 2.
- No dispone de capacidades reales de generación de texto, razonamiento, código o matemáticas: los pesos aleatorios producen salidas sin sentido.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Validación de pilas de inferencia SGLang: cargar el checkpoint con `--attention-backend dsv4 --moe-runner-backend flashinfer_mxfp4` para comprobar que el runtime nativo de DeepSeek-V4.1 arranca, compila y sirve peticiones antes de desplegar el modelo de 510 GB.
- Pruebas de integración continua de kernels: ejercitar las rutas de atención dispersa, MoE FP4 y DSpark/MTP en GPUs pequeñas para detectar regresiones en kernels personalizados sin consumir un nodo completo.
- Desarrollo de plantillas de chat y codificación de prompts: verificar el nuevo chat template con codificación de prompt del release 1214 usando el vocabulario de 129.280 entradas y los IDs especiales originales.
- Depuración de sharding TP=2: comprobar que el reparto de expertos, cabezas y filas de vocabulario entre dos rangos de tensor es correcto y que `--disable-custom-all-reduce` funciona como se espera.
- Pruebas de decodificación especulativa: ajustar `--speculative-dspark-block-size` y el número de etapas del borrador MTP con un checkpoint que conserva las 3 etapas y el rango Markov reducido.
- Verificación de cuantización mixta: inspeccionar la carga de escalas UE8M0 en bloques 32x32 y de pares int8 FP4 en los expertos enrutados, validando el parser de safetensors frente a los dtypes del checkpoint liberado.
- Pruebas de multimodalidad en pipeline: enviar prompts intercalados imagen+texto al endpoint para confirmar que la torre de visión y el preprocesado (patch 14, downsample 3) se ejecutan sin errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo tiene pesos aleatorios y su salida de texto no es significativa, por lo que no procede evaluar calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 96,7 MB en disco; con el ejemplo de servicio (`--context-length 4096`, `--max-total-tokens 4096`, `--mem-fraction-static 0.5`) cabe holgadamente en cualquier GPU con varios GB de VRAM.
- GPU recomendadas: el ejemplo de la model card usa TP=2 (dos GPU). No se especifica modelo de GPU; por el tamaño reducido, cualquier GPU con soporte de FP8/BF16 y SGLang (por ejemplo, A100, H100, L40S o RTX 4090) debería ser suficiente, aunque no está verificado en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX con al menos unos pocos GB de VRAM; no se aportan medidas de VRAM reales.
- Opciones de despliegue: SGLang con soporte DeepSeek-V4.1 (build preview/main), `--trust-remote-code`, `--tp-size 2`, `--ep-size 1`, `--attention-backend dsv4`, `--moe-runner-backend flashinfer_mxfp4`, `--speculative-algorithm DSPARK`. No hay implementación en Transformers según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Capas texto | Hidden size | Expertos enrutados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tiny-random/deepseek-v4.1-flash-1214 | 6 | 128 | 32, top-6 | No disponible | No disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 40 | 5.120 | 384, top-6 | No disponible | No disponible | Hugging Face (modelo base) |
| Otros checkpoints "tiny-random" de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con su modelo base: el checkpoint diminuto conserva el esquema de 96.085 tensores, los dtypes de almacenamiento y las rutas de ejecución, pero reduce el tamaño de 510,30 GB (48 archivos safetensors) a 96,7 MB (1 archivo). No se dispone de datos sobre alternativas comparables de otros autores.

## Limitaciones y advertencias

- Los pesos son aleatorios: la salida de texto no tiene significado y el modelo no debe usarse para ninguna tarea de generación, razonamiento o visión real.
- No es apto para producción: es un artefacto de prueba y depuración.
- La licencia no está disponible, por lo que no se puede confirmar si permite uso comercial; conviene consultar la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`.
- Los idiomas soportados no están documentados.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Requiere un build de SGLang con soporte DeepSeek-V4.1 (preview/main) y `--trust-remote-code`; no hay implementación en Transformers.
- El ejemplo de servicio con TP=2 y DSpark/MTP está marcado como no verificado en la propia model card.
- La longitud de contexto del modelo base no se documenta; el valor 4096 del ejemplo es solo una configuración de servicio.
- El checkpoint se generó automáticamente (según la model card, "generated by DeepSeek-V4.1-Flash") y su fecha de creación es 2026-12-14.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/deepseek-v4.1-flash-1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Script de creación: `.meta/create_model.py` (en el repositorio)
- Log de estructura: `.meta/model.log` (en el repositorio)
- Entorno: `.meta/env.json` (en el repositorio)
