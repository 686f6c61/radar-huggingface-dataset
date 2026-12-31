# yujiepan/llada3-live-tiny-random

## Resumen

`yujiepan/llada3-live-tiny-random` es un checkpoint minimo, inicializado de forma aleatoria, derivado de la arquitectura de `inclusionAI/LLaDA3.0-Live`. Lo publica el usuario yujiepan con un unico proposito explicito: servir como banco de pruebas y utilidad de depuracion para la pila de inferencia (Thinker, Talker, codificador de audio y protocolo duplex) sin necesidad de cargar el modelo completo de 10,80 B de parametros.

El modelo reproduce fielmente la topologia del original —backbone hibrido MoE con capas KDA y MLA, codificador de audio, Talker con MTP temporal y decodificador Code2Wav— pero con anchos ocultos reducidos (8 en el Thinker, 32 en el Talker) y entre 8 y 19 capas segun el modulo. El resultado son unos 10,14 M de elementos tensoriales en BF16 y 644,66 K en F32, repartidos en dos ficheros safetensors de 22,99 MB.

Su relevancia es puramente de ingenieria: permite validar en segundos rutas de codigo como `new_duplex_session`, la generacion de audio a 24 kHz o el enrutado de tokens en vivo (`live token router`) dentro de `transformers` con `trust_remote_code=True`. No es un modelo utilizable para tareas reales de generacion: sus pesos son aleatorios (con arranque determinista en el decodificador de forma de onda) y su salida solo es coherente a nivel de protocolo, no de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Thinker con backbone MoE de capas KDA + MLA, codificador de audio, Talker con MTP temporal y realimentacion, decodificador Code2Wav y enrutador de tokens en vivo |
| Parametros totales | 10,14 M en BF16 + 644,66 K en F32 (elementos tensoriales del checkpoint) |
| Parametros activos | No disponible de forma explicita; el Thinker tiene 7 capas MoE con top-k = 4 y 1 experto compartido, sobre 16 expertos enrutados |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en BF16 con componentes en FP32) |
| Idiomas soportados | No disponible (el ejemplo de la model card usa chino para la sintesis del Talker) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`thinker/model.safetensors` 5,7 MB y `talker/model.safetensors` 17,3 MB) |

## Arquitectura y entrenamiento

El checkpoint replica la estructura de LLaDA3.0-Live con dimensiones reducidas. El Thinker consta de 8 capas (6 KDA y 2 MLA, con MLA cada cuarta capa), frente a 24 en el original (18 KDA y 6 MLA), con 1 capa densa y 7 MoE, 16 expertos enrutados con top-k 4 y 1 compartido, ancho oculto de 8, ancho denso de 64 y ancho de experto de 64. El MLA usa LoRA Q/KV de 16 y 32, nope+RoPE de 32+32 y V de 32; las cabezas KDA son 2 con dimension 32. Conserva las dos tablas de tokens sin atar de 157.248 filas, que dominan el Thinker en numero de parametros.

En el modulo de audio, el codificador tiene 4 capas, ancho 32 y 4 cabezas (frente a 32/1.280/20 en el original). El Talker usa 4 capas de ancho 32 con 2 cabezas Q y 1 KV, y mantiene 19 capas MTP (4 compartidas y 15 residuales) de dimension 16 con 2 cabezas Q y 1 KV. El decodificador Code2Wav tiene 2 capas, ancho 32 y latente 32 con 16 libros de codigos, y la tabla de texto del Talker es de 151.936 filas con dieciseis tablas de libros de codigos de 2.048 filas cada una.

No hay entrenamiento en sentido estricto: los pesos se inicializan de forma aleatoria. Dos detalles tecnicos documentados por el autor: el decodificador de forma de onda del Talker viene con inicializacion cero aguas arriba (`EuclideanCodebook.embedding_sum` a cero y pila convolucional que atenuaba la senal a ~1e-10), por lo que aqui se inicializa con una normal 0,1 de semilla fija para producir una senal finita y no constante; y como el protocolo duplex puntua `<response>` y `<|im_end|>` a partir de pesos entrenados, se inyectan filas semilla de embedding y cabeza para la cabecera de rol, un token de cuerpo y `<|im_end|>` de modo que los fragmentos sigan siendo validos a nivel de protocolo.

## Capacidades

- Generacion de texto autoregresiva en el Thinker, solo a nivel de mecanica de inferencia, no de calidad linguistica.
- Procesamiento de audio de entrada: `AutoProcessor` acepta fragmentos de 400 ms a 16 kHz mono (6.400 muestras), compatible con el modo `audio-text-to-text`.
- Protocolo duplex completo: `new_duplex_session` en modo `"ar"` devuelve eventos con estados `silence`, `response`, `backchannel` y `listen`, y una lista `protocol_errors` que se espera vacia.
- Sintesis de voz en el Talker: `generate_audio` produce audio a 24 kHz con parametros de idioma, semilla y numero maximo de tramas, y devuelve estadisticas de estado, tramas y frecuencia de muestreo.
- Realimentacion y MTP temporal en 19 capas, con 4 compartidas y 15 residuales.
- Decodificacion desde 16 libros de codigos mediante Code2Wav.
- Enrutado de tokens en vivo (`live token router`) como componente separado.
- Carga con `trust_remote_code=True`: la implementacion se distribuye dentro del propio repositorio.

## Casos de uso

- Pruebas unitarias de integracion en CI: cargar Thinker y Talker en segundos y verificar que `new_duplex_session` no emite `protocol_errors` y que el estado siempre pertenece al conjunto permitido, usando 5 fragmentos de silencio de 400 ms como hace el ejemplo oficial. Al ocupar 22,99 MB, cabe en cualquier runner.
- Validacion de tuberias de audio en produccion: comprobar dimensiones de salida (`audio.shape[-1] == frames * samples_per_frame`), finitud de la senal y amplitud maxima por encima de 1e-3 antes de desplegar el modelo completo.
- Desarrollo de un enrutador de tokens en vivo: iterar sobre la logica de seleccion y fragmentacion sin pagar el coste de cargar 22,06 GB de pesos, y validar contratos de entrada y salida con el mismo esquema de tensores.
- Depuracion de kernels y precisión mixta: verificar rutas KDA/MLA, atencion, MoE y convolucion con BF16 y FP32 en arreglos pequenos donde los errores numericos son faciles de aislar.
- Formacion tecnica y pruebas de concepto de arquitecturas hibridas KDA+MLA: mostrar en una sola carga de 23 MB como se combinan capas de atencion lineal, MoE, MTP temporal y decodificacion neuronal de audio.
- Banco de pruebas de cuantizacion: convertir el checkpoint a formatos comprimidos y comparar comportamientos numericos entre cuantizaciones con un coste minimo de memoria y tiempo.
- Evaluacion de compatibilidad entre versiones de `transformers`: comprobar que la implementacion embebida con `trust_remote_code=True` sigue cargando y ejecutando tras actualizaciones de la libreria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Se trata de un checkpoint inicializado aleatoriamente, por lo que no aplica evaluacion de calidad de tarea.

## Requisitos de hardware

- Memoria: los pesos suman 22,99 MB en dos ficheros safetensors; en BF16 la huella es de decenas de MB, muy por debajo de cualquier umbral de VRAM relevante.
- GPU: funciona en cualquier GPU CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el ejemplo oficial ejecuta ambos modulos con `.cuda()`. Tambien es viable en CPU.
- Consumidor: si, cabe con holgura en cualquier GPU de consumo e incluso en portatiles integrados.
- Despliegue: el ejemplo verificado usa `transformers` con `AutoProcessor`, `AutoModelForCausalLM` y `AutoModel` y `trust_remote_code=True`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma oficial; al tratarse de pesos de 10 M de parametros, la latencia medira practicamente no depende del modelo sino de la sobrecarga de Python y del protocolo.
- Nota de fichero: la model card declara 0,0 GB de tamano de repositorio, mientras que los ficheros listados suman 22,99 MB.

## Comparativa con modelos similares

Comparativa con el modelo base del que deriva:

| Modelo | Parametros | Capas Thinker | Expertos enrutados / top-k | Tabla de tokens | Ficheros de pesos | Licencia |
|---|---|---|---|---|---|---|
| inclusionAI/LLaDA3.0-Live | 10,80 B BF16 + 114,70 M F32 | 24 (18 KDA + 6 MLA) | 128 / 8, 1 compartido | 157.248 sin atar | 22,06 GB (2 ficheros) | no disponible |
| yujiepan/llada3-live-tiny-random | 10,14 M BF16 + 644,66 K F32 | 8 (6 KDA + 2 MLA) | 16 / 4, 1 compartido | 157.248 sin atar | 22,99 MB (2 ficheros) | no disponible |

Otros modelos comparables de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no genera texto, codigo ni voz utiles; su salida solo es valida a nivel de protocolo y de forma de onda, no de contenido.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido. Conviene consultar la licencia del modelo base `inclusionAI/LLaDA3.0-Live` antes de cualquier uso derivado.
- Requiere `trust_remote_code=True`: se ejecuta codigo arbitrario incluido en el repositorio del autor, algo inaceptable en entornos productivos sin auditoria previa.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion porque el modelo no ha sido entrenado.
- El decodificador de forma de onda usa una inicializacion normal 0,1 de semilla fija para evitar la atenuacion a ~1e-10 del inicializacion cero original; la senal resultante es finita y no constante, pero no es voz inteligible.
- Las filas semilla inyectadas en embedding y cabeza para la cabecera de rol, un token de cuerpo y `<|im_end|>` son sinteticas y no provienen de entrenamiento.
- El checkpoint fue generado automaticamente por DeepSeek-V4.1-Flash, segun indica la model card; conviene revisar los ficheros de `.meta/` (script de creacion, log de estructura y entorno) para reproducir exactamente el proceso.
- El repositorio registra 0 descargas y 0 likes, y se creo y actualizo el mismo 2026-12-31; su mantenimiento no esta garantizado.
- Longitud de contexto e idiomas soportados no estan documentados, lo que impide usarlo en pruebas de contexto largo o multilingues con resultados interpretables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yujiepan/llada3-live-tiny-random
- Modelo base: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Script de creacion del checkpoint: `.meta/create_model.py` (dentro del repositorio)
- Log de estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno de generacion: `.meta/env.json` (dentro del repositorio)
