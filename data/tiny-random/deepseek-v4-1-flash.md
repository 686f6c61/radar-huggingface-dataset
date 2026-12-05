# tiny-random/deepseek-v4.1-flash

## Resumen

`tiny-random/deepseek-v4.1-flash` es un modelo de depuracion (debug) publicado por el usuario `tiny-random` en Hugging Face. No es un modelo funcional: se trata de una reinicializacion aleatoria de pesos construida a partir de la configuracion del modelo `deepseek-ai/DeepSeek-V4.1-Flash`, con el objetivo de servir como banco de pruebas para infraestructura de inferencia. Su proposito es permitir a los desarrolladores validar pipelines de despliegue, kernels y topologias de particionado sin necesidad de descargar el checkpoint completo del modelo original.

El checkpoint tiene 67.984.458 parametros reales (segun safetensors) y un tamano de repositorio de 0,1 GB, frente a los aproximadamente 510,3 GB y 96.085 tensores del modelo original. La topologia se preserva a escala reducida: atencion dispersa con indexador, Hyper-Connections, Engram, DSpark/MTP, torre de vision y cuantizacion FP4/FP8. Esto lo convierte en una herramienta util para probar el stack de SGLang con soporte para DeepSeek-V4.1 antes de abordar el despliegue del modelo real.

La relevancia de esta publicacion es practica: permite validar configuraciones de tensor parallelism (TP=2), decodificacion especulativa DSpark/MTP y peticiones multimodales texto+imagen en hardware modesto, reproduciendo la interfaz de inferencia (ABI) del modelo de produccion. Los pesos son aleatorios, por lo que no genera texto coherente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision) con atencion dispersa, indexador, Hyper-Connections y DSpark/MTP |
| Parametros totales | 67.984.458 |
| Parametros activos | no disponible (top-6 de 32 expertos enrutados, pero sin cifra oficial de parametros activos) |
| Longitud de contexto | 1.048.576 posiciones maximas (`max_position_embeddings`), con RoPE YaRN factor 16 sobre 65.536 originales |
| Tipos de cuantizacion | FP8 en la mayoria de lineales, FP4 en expertos enrutados, escalas UE8M0 con bloques 32x32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (un unico `model.safetensors` de 96,7 MB) |

## Arquitectura y entrenamiento

El modelo replica la topologia del DeepSeek-V4.1-Flash original con anchos y conteos reducidos. El backbone de texto tiene 6 capas (frente a 40 del original), hidden size de 128 (frente a 5.120), 4 cabezas de atencion con `head_dim` de 512 (448 sin RoPE + 64 con RoPE), proyecciones Q/O de bajo rango (q_lora_rank y o_lora_rank de 128, 2 grupos de salida) y un MoE con 32 expertos enrutados y 1 compartido, top-6, con tamano intermedio de 256. La atencion dispersa combina 2 capas solo deslizantes, 2 con ratio 2 y 2 con ratio 1; las capas fuente de KV e indexador son la 1 y la 3.

Se preservan componentes estructurales del original: Hyper-Connections con 4 flujos residuales, Engram en las capas 1 y 2 (4 cabezas x 64, 6.748 y 7.592 filas por tabla), DSpark/MTP de 3 etapas con objetivos en las capas 3, 4 y 5, rango de Markov 16 y 8 expertos top-3, y una torre de vision de 2 capas con ancho 64 y 4 cabezas, parche 14 y downsample 3. El vocabulario es de 129.280 entradas con los IDs especiales originales (BOS 0, EOS 1, PAD 2, imagen 129.264).

No hubo entrenamiento: los pesos son aleatorios, inicializados sobre meta device a partir de la implementacion de inferencia del modelo fuente (`DeepSeek-V4.1-Flash-1017`). No se dispone de informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones de entrenamiento, porque el modelo no se entreno.

## Capacidades

- Generacion de texto: la arquitectura la soporta, pero al tener pesos aleatorios la salida no es coherente ni util.
- Razonamiento, codigo y matematicas: no aplicable con pesos aleatorios.
- Vision: la torre de vision esta presente a escala reducida (2 capas, ancho 64, 4 cabezas) y acepta peticiones imagen+texto, pero sin capacidad real de comprension visual.
- Tool calling / function calling: la topologia lo permite, pero no hay comportamiento aprendido.
- Agentes y razonamiento multi-paso: no aplicable.
- Multilingue: no disponible.
- Capacidades especiales de infraestructura: decodificacion especulativa DSpark/MTP integrada de 3 etapas, atencion dispersa con indexador, cuantizacion FP4/FP8 y compatibilidad con el backend `dsv4` de SGLang.

## Casos de uso

- Validacion del stack SGLang para DeepSeek-V4.1: permite arrancar `sglang serve` con `--attention-backend dsv4` y `--speculative-algorithm DSPARK` sin descargar 510 GB, verificando que la version de SGLang compila y sirve peticiones correctamente.
- Pruebas de tensor parallelism: con TP=2 todos los anchos, cabezas, expertos y filas de vocabulario dividen de forma exacta; sirve para validar el particionado y el all-reduce antes de pasar al modelo completo.
- Validacion de kernels MXFP4/FP8: el checkpoint usa el mismo esquema de cuantizacion (expertos FP4, resto FP8, escalas UE8M0, bloques 32x32), lo que permite probar `flashinfer_mxfp4` y detectar problemas de kernel en hardware pequeno.
- Pruebas de decodificacion especulativa: el DSpark/MTP de 3 etapas con block size 5 se puede activar y medir en dos NVIDIA H20, comprobando la integracion del draft embebido con CUDA Graph.
- Integracion continua (CI) de infraestructura: al ocupar 96,7 MB, se puede incluir en pipelines de CI para hacer smoke tests de servidores de inferencia, endpoints compatibles y parseo de peticiones multimodales.
- Validacion de peticiones imagen+texto: permite probar el flujo completo de vision (tokenizacion de imagen, IDs especiales, torre de vision) sin el coste del modelo real.
- Depuracion de configuraciones: util para comparar `config.json` e indices de checkpoint entre releases, ya que el autor indica que el original y la release 1017 tienen ficheros byte-identicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 para los 68 M de parametros; con cuantizacion FP8/FP4 el peso en disco es de 96,7 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte para FlashInfer MXFP4; el autor valido el ejemplo en dos NVIDIA H20 con TP=2.
- GPU consumer: cabe en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU mediante llama.cpp si se convierte el checkpoint, aunque el autor solo documenta SGLang.
- Opciones de despliegue: SGLang (con backend `dsv4`, `flashinfer_mxfp4`, `--speculative-algorithm DSPARK`, `--tp-size 2`, `--ep-size 1`, `--context-length 4096`, `--max-total-tokens 4096`, `--chunked-prefill-size 512`, `--mem-fraction-static 0.5`, `--disable-custom-all-reduce`). Requiere una build preview/main de SGLang con soporte DeepSeek-V4.1.
- Latencia y throughput: no disponibles; al ser un modelo de depuracion, las cifras no serian representativas del modelo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| tiny-random/deepseek-v4.1-flash | 68 M | 1.048.576 | no disponible | Depuracion de infraestructura |
| deepseek-ai/DeepSeek-V4.1-Flash | no disponible (checkpoint de ~510,3 GB) | 1.048.576 | no disponible | Modelo multimodal MoE de produccion |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | 1.048.576 | no disponible | Release de implementacion del mismo modelo |

No se dispone de datos de rendimiento comparables, ya que el modelo tiny no ha sido evaluado y el modelo original no aporta cifras en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no produce texto, codigo ni respuestas coherentes; cualquier uso como modelo generativo es invalido.
- No es un modelo entrenado: no ha visto datos, no tiene RLHF ni DPO, y no refleja sesgos aprendidos porque no ha aprendido nada.
- No usar en produccion: su unico proposito es depuracion de infraestructura y pruebas de integracion.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor del repositorio y al modelo base.
- Idiomas no disponibles: no hay informacion sobre cobertura linguistica.
- Dependencia de SGLang preview: el ejemplo de uso requiere una build con soporte DeepSeek-V4.1 y el backend `dsv4`; otras versiones pueden no cargar el checkpoint.
- Compatibilidad de pesos: el checkpoint usa el nombrado de la implementacion de inferencia, no el de transformers estandar, por lo que `AutoModelForCausalLM` puede no cargarlo directamente.
- Fecha de creacion futura (2026-10-19): conviene verificar la procedencia y vigencia del repositorio antes de integrarlo en un pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiny-random/deepseek-v4.1-flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Release de implementacion: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio SGLang (requerido para el ejemplo de uso): https://github.com/sgl-project/sglang
