# yujiepan/qwen4-moe-tiny-random

## Resumen

`yujiepan/qwen4-moe-tiny-random` es un checkpoint de inicializacion aleatoria de tamano minimo construido a partir de la arquitectura del modelo `Qwen/Qwen4-35B-A3B`. No es un modelo entrenado ni utilizable para generacion real: su proposito es servir como banco de pruebas para verificar que el cargador, el esquema de tensores y el pipeline de inferencia de la arquitectura Qwen4 MoE funcionan correctamente en distintas herramientas (Transformers, SGLang). Lo publica el usuario yujiepan con fecha de diciembre de 2026.

El checkpoint reproduce fielmente el contrato de carga del modelo original: nombre de clase `Qwen4MoeForConditionalGeneration`, embeddings y cabeza LM sin atar de 248.320 filas, tabla PLE fragmentada en 128 shards y esquema de pesos `mtp.*` para decodificacion especulativa. Sin embargo, todas las dimensiones internas estan drasticamente reducidas: 8 capas en lugar de 40, hidden size de 8 en lugar de 2.048, 32 expertos enrutados en lugar de 256 y un vocabulario PLE de 9.216 filas frente a los 160 millones del original. El resultado son apenas 5,4 millones de parametros en un unico fichero safetensors de 10,86 MB.

Su relevancia es puramente de ingenieria: permite a desarrolladores de frameworks y kernels validar la integracion de la arquitectura Qwen4 MoE (atencion hibrida con capas lineales y QSA, hyper-connections, PLE, vision encoder y MTP) sin necesidad de descargar los 113,65 GB del modelo completo. Tambien es util para escribir tests de CI que comprueben que un nuevo release de Transformers o SGLang sigue cargando el formato de pesos correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoE (transformer hibrido MoE con atencion lineal + QSA, hyper-connections, PLE, vision encoder y MTP) |
| Parametros totales | 5.405.723 |
| Parametros activos | no disponible (el modelo es MoE con top-k 8 sobre 32 expertos, pero no se publica el computo activo) |
| Longitud de contexto | no disponible (el ejemplo de SGLang usa `--context-length 2048`; el original declara un token budget QSA de 2.048) |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), un unico fichero `model.safetensors` de 10,86 MB |

## Arquitectura y entrenamiento

El modelo replica la topologia de Qwen4-35B-A3B a escala mini. El backbone consta de 8 capas con hidden size 8, atencion con 16 cabezas Q y 2 cabezas KV de dimension 32, y un ciclo de atencion de 3 capas lineales mas 1 QSA repetido dos veces. Las capas lineales usan 4 cabezas key y 8 cabezas value con dimension 32. La capa MoE tiene 32 expertos enrutados con top-k 8 y tamano intermedio de 128 tanto para expertos como para la parte compartida. Incorpora hyper-connections con rango de mezcla 4 y QSA con 4 cabezas, dimension 128, token budget 2.048 y factor de compresion 4.

Elementos distintivos que se conservan del original: la tabla PLE (Prediction Layer Embedding) con 2 capas, ordenes n-gram 2 y 3, 8 cabezas por orden, 9.216 filas de embedding de 1 columna en BF16, base de hash 512 con layout de primos oficial, convolucion dilatada de 4 y 128 shards serializados. Tambien se mantiene la cabeza MTP (Multi-Token Prediction) con 1 capa QSA y fusion HC. El vision encoder tiene profundidad 2, hidden size 64 y salida 8, con patch 16, patch temporal 2 y merge 2. El M-RoPE intercalado sigue la cabeza de 32 dimensiones con reparto `[2, 1, 1]` en lugar de `[11, 11, 10]`.

No hay entrenamiento: el checkpoint es de inicializacion aleatoria. No se aplico RLHF, DPO ni preentrenamiento. La model card no documenta datos de entrenamiento porque no existen.

## Capacidades

- Carga y ejecucion del grafo completo Qwen4 MoE en Transformers (verificado con snapshot de desarrollo 5.27.0) y en SGLang (rama `qwen4`, commit `b69214f`), incluyendo atencion hibrida lineal + QSA.
- Procesamiento multimodal de texto, imagen y video: el processor acepta mensajes con `image`, `video` y `text`, y el ejemplo oficial construye un video de 4 frames RGB con metadatos temporales.
- Soporte de la tabla PLE con sharding en 128 fragmentos y offload a memoria de host via pinned memory en SGLang.
- Compatibilidad con el esquema de pesos MTP (`mtp.*`) para decodificacion especulativa.
- Interfaz `endpoints_compatible` declarada en los tags del repo.
- Generacion de texto: tecnicamente posible pero sin significado, al ser pesos aleatorios.
- Tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponibles ni verificables en un checkpoint aleatorio.

## Casos de uso

- Test de integracion en CI para Transformers: cargar el checkpoint con `Qwen4MoeForConditionalGeneration.from_pretrained` y comprobar que el esquema de tensores, el processor y el forward no rompen tras un cambio en la libreria. Adecuado por su tamano de 10,86 MB y su contrato de carga identico al original.
- Validacion de kernels de atencion en SGLang: arrancar `sglang serve` con `--trust-remote-code` y verificar que el backend FA3 y las configuraciones de CUDA-graph (prefill `breakable`, decode `full`) cargan correctamente la arquitectura Qwen4 MoE.
- Pruebas de offload de la tabla PLE: ejercitar el camino de pinned offload a memoria de host con los 128 shards, comprobando que el layout de primos y la base de hash 512 se serializan y recuperan sin corrupcion.
- Desarrollo de soporte vLLM: como vLLM main aun no incluye `qwen4_moe`, este checkpoint sirve para iterar la implementacion del modelo y el parser de pesos antes de escalar al checkpoint real.
- Validacion del pipeline multimodal: construir entradas con imagen y video de 4 frames, pasar `VideoMetadata` con `total_num_frames`, `fps` y `frames_indices`, y comprobar que el processor genera los tokens de prompt con timestamps correctos.
- Verificacion de la cabeza MTP: comprobar que los pesos `mtp.*` se cargan y que la fusion HC y los embeddings compartidos funcionan en el grafo de decodificacion especulativa.
- Pruebas de compatibilidad de driver CUDA: el ejemplo de SGLang documenta el caso de nodos R535 con driver anterior a CUDA 13, util para validar el `LD_LIBRARY_PATH` con la libreria de compatibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint es de inicializacion aleatoria y la model card indica explicitamente que la generacion no es significativa; solo se verifica que el layout de tensores carga y ejecuta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (5,4 M de parametros); el fichero de pesos ocupa 10,86 MB.
- GPU recomendadas: cualquier GPU con soporte BF16 y CUDA; el ejemplo verificado en SGLang se ejecuto en una H20.
- Cabe en cualquier GPU consumer (RTX 3060, 4060, 4090, etc.) y en CPU para el forward en Transformers.
- Opciones de despliegue: Transformers (con `attn_implementation="sdpa"`, `use_kernels=False`), SGLang (rama `qwen4`, requiere `sglang-kernel==0.4.11` y FlashInfer 0.7.4). vLLM main no soporta `qwen4_moe` todavia.
- Latencia y throughput: no disponibles; al ser un modelo aleatorio y minimo, las cifras no serian representativas de Qwen4-35B-A3B.
- Nota de despliegue: en SGLang se recomienda `--mem-fraction-static 0.25`, `--max-running-requests 4` y `--context-length 2048`; la tabla PLE permanece en memoria de host por el offload pinned por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Proposito |
|---|---|---|---|---|---|
| yujiepan/qwen4-moe-tiny-random | 5,4 M | no disponible | no disponible | Hugging Face | Test y debug de la arquitectura Qwen4 MoE |
| Qwen/Qwen4-35B-A3B | 56,82 B (BF16) | no disponible | no disponible | Hugging Face | Modelo base real, multimodal texto/imagen/video |
| Otros tiny-random de Qwen | no disponible | no disponible | no disponible | Hugging Face | Patron habitual para validar cargadores de arquitecturas nuevas |

La comparativa directa con alternativas de la misma categoria (checkpoints tiny-random de otras familias) no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia es de cuatro ordenes de magnitud en parametros y de tres ordenes en tamano de pesos (10,86 MB frente a 113,65 GB).

## Limitaciones y advertencias

- Pesos de inicializacion aleatoria: la generacion de texto, imagen o video no tiene significado. No debe usarse para inferencia real ni para evaluar calidad.
- No es un modelo entrenado: no hay datos de preentrenamiento, RLHF ni DPO; no se puede hablar de sesgos aprendidos, pero tampoco de capacidades reales.
- Licencia no disponible: no se puede asumir uso comercial permitido; contactar con el autor antes de cualquier uso fuera de test.
- Idiomas no declarados: no hay soporte multilingue verificable.
- Contexto no declarado: el ejemplo de SGLang fija 2048 tokens, pero no es una especificacion del modelo.
- Soporte de frameworks limitado: requiere Transformers con implementacion nativa Qwen4 MoE (snapshot 5.27.0) y `trust_remote_code=True` para el processor; vLLM main no lo soporta y SGLang necesita una rama concreta.
- Dependencias fragiles: SGLang requiere `sglang-kernel==0.4.11` y FlashInfer 0.7.4; en drivers anteriores a CUDA 13 hay que anteponer la libreria de compatibilidad en `LD_LIBRARY_PATH`.
- Riesgo de confusion: el nombre puede llevar a pensar que es un modelo Qwen4 funcional; no lo es.
- No apto para produccion bajo ninguna circunstancia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yujiepan/qwen4-moe-tiny-random
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de creacion del repo: `.meta/create_model.py` (dentro del repositorio)
- Log de estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno de creacion: `.meta/env.json` (dentro del repositorio)
- Rama SGLang `qwen4` (commit `b69214f35e86050e9e7663fefb0836c2b630b323`): https://github.com/sgl-project/sglang/tree/b69214f35e86050e9e7663fefb0836c2b630b323
- Repositorio SGLang: https://github.com/sgl-project/sglang
- Repositorio Transformers: https://github.com/huggingface/transformers
