# tiny-random/inkling2-loop

## Resumen

`tiny-random/inkling2-loop` es un checkpoint diminuto de inicialización aleatoria derivado de `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `tiny-random` con fines exclusivos de prueba y depuración de infraestructura de inferencia. No es un modelo entrenado: sus pesos son aleatorios y su propósito es validar que las herramientas de servicio (en este caso SGLang) cargan correctamente la arquitectura del modelo original, incluyendo sus particularidades de enrutamiento de expertos, atención híbrida y capas de predicción multi-token.

El interés técnico del repositorio reside en que reproduce a escala mínima la geometría del modelo base: 12 capas decodificadoras con bloques residuales de atención, un núcleo recurrente ("loop core") con 3 pasadas por token, ciclo de atención compuesto por 5 ventanas deslizantes más 1 atención global, 96 expertos enrutados con 8 activos por token, vocabulario de 201.024 tokens y capas MTP (multi-token prediction). Todo ello con tan solo 94.976.276 parámetros totales y un repositorio de 0,2 GB.

Su relevancia es práctica para ingenieros de plataformas de inferencia: permite iterar sobre parsers de razonamiento y de tool calling, validar el soporte multimodal imagen-texto y comprobar configuraciones de tensor/pipeline parallelism sin consumir recursos de GPU a gran escala. No debe emplearse para ninguna tarea de producción ni evaluarse como modelo de lenguaje funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con núcleo recurrente (loop core), mezcla de expertos (MoE), atención híbrida SWA/global y capas MTP |
| Parametros totales | 94.976.276 |
| Parametros activos | No disponible (el modelo base activa 8 de 128 expertos por token; este checkpoint, 8 de 96) |
| Longitud de contexto | No disponible en la model card; el ejemplo de servicio usa `--context-length 2048` |
| Tipos de cuantizacion | Pesos en BF16, F32, F8_E4M3 y U8; expertos en NVFP4 y MXFP8 (10 capas NVFP4 + 2 MXFP8) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors` 153,8 MB; `mtp.safetensors` 6,7 MB) |

## Arquitectura y entrenamiento

El checkpoint replica la estructura de `thinkingmachines/Inkling-2-Mini` a escala reducida. Consta de 12 capas decodificadoras organizadas en bloques residuales de atención de 6 capas, con un núcleo recurrente que realiza 3 pasadas por token sobre un rango de 6 a 11 capas del núcleo (24 visitas de capa en total, frente a las 48 del modelo original). El patrón de atención alterna 5 capas de ventana deslizante (SWA) con 1 capa de atención global, completando dos ciclos en este checkpoint. La dimensión oculta es de 128 y la anchura de experto también de 128, con 8 cabezas de consulta, 4 de clave/valor y dimensión de cabeza 128.

La mezcla de expertos emplea 96 expertos enrutados con 8 activos por token, distribuidos en dos regiones de precisión: 10 capas en NVFP4 y 2 en MXFP8. El vocabulario es de 201.024 tokens con embeddings no atados. Incorpora un módulo de visión de 4 capas y anchura 32, y 3 capas MTP con tamaño de bloque 8 y rango de Markov 8 (frente a 256 en el original), con puntos de extracción de características en las capas 5, 11, 23 y 24.

No hubo entrenamiento: los pesos son de inicialización aleatoria, generados mediante el script `.meta/create_model.py` y documentados en `.meta/model.log` y `.meta/env.json`. La model card indica que el repositorio fue generado por "GPT-6.1-Sol". No se dispone de información sobre datasets, número de tokens, RLHF, DPO ni ninguna otra fase de alineamiento.

## Capacidades

- Generación de texto: técnicamente posible en cuanto a forma, pero sin valor semántico por tratarse de pesos aleatorios.
- Procesamiento imagen-texto: pipeline `image-text-to-text` con torre de visión de 4 capas; acepta partes de contenido `image_url` con URL `data:` en el endpoint compatible con OpenAI.
- Tool calling: el ejemplo de servicio configura `--tool-call-parser inkling2`, lo que indica soporte de parseo de llamadas a herramientas en la arquitectura.
- Razonamiento: el ejemplo configura `--reasoning-parser inkling`, asociado a las etiquetas think del formato del modelo base.
- Predicción multi-token (MTP): 3 capas MTP con tamaño de bloque 8, orientadas a decodificación especulativa.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Validación de despliegue en SGLang: sirve para comprobar que una revisión concreta de SGLang (PR #51926) resuelve correctamente las rutas de prefill y decode del modelo Inkling a grafos completos, sin flags de CUDA graph.
- Pruebas de parsers de razonamiento y tool calling: permite verificar de extremo a extremo que `--reasoning-parser inkling` y `--tool-call-parser inkling2` procesan respuestas con etiquetas think y llamadas a funciones sin necesidad de un modelo grande.
- Integración continua de pipelines multimodales: al ocupar 0,2 GB, se puede incluir en tests automatizados que envíen peticiones con imágenes en base64 al endpoint `/v1/chat/completions` y comprueben el contrato de la API.
- Validación de paralelismo tensor/pipeline: el ejemplo usa `--tp 2 --ep 2`, de modo que el checkpoint sirve para probar configuraciones de reparto de expertos entre GPUs y detectar errores de comunicación colectiva.
- Depuración de geometría MTP y decodificación especulativa: con 3 capas MTP y tamaño de bloque 8, permite validar el cableado de las cabezas de predicción multi-token antes de pasar al modelo completo.
- Pruebas de cuantización mixta NVFP4/MXFP8: al incluir capas en ambas precisiones, es útil para verificar kernels de dequantización y rutas Marlin en SM90 sin coste de memoria relevante.
- Benchmarking de servidores de inferencia: permite medir latencia de arranque, tiempo de carga de safetensors y overhead del servidor con un modelo de tamaño despreciable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint de pesos aleatorios, cualquier métrica de calidad (MMLU, HumanEval, GSM8K) carecería de significado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 para los 94,98 M de parámetros (unos 190 MB de pesos), más overhead de activaciones y del servidor.
- GPU recomendadas: cualquier GPU con soporte de BF16 y de los kernels NVFP4/MXFP8 del modelo base; el ejemplo de la model card asume arquitectura SM90 (Hopper), por la mención al "SM90 Marlin floor" en la dimensión oculta.
- GPU de consumo: cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante), aunque la ruta de cuantización mixta puede requerir kernels específicos no disponibles en todas ellas.
- Opciones de despliegue: SGLang es la vía verificada, instalando la revisión del PR #51926 con `SGLANG_BUILD_RUST_EXTS=none`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Configuración de referencia: `--tp 2 --ep 2 --dtype bfloat16 --attention-backend fa4 --enable-multimodal --context-length 2048 --mem-fraction-static 0.2 --watchdog-timeout 1800`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| tiny-random/inkling2-loop | 94,98 M | No disponible (ejemplo con 2048) | No disponible | Pruebas de infraestructura |
| thinkingmachines/Inkling-2-Mini (modelo base) | No disponible en la informacion proporcionada | No disponible | No disponible | Modelo funcional multimodal |
| Otros checkpoints "tiny-random" de Hugging Face | Variable (tipicamente < 100 M) | No disponible | Variable | Pruebas de carga y pipelines |

La comparación con alternativas de la misma categoría funcional (modelos multimodales pequeños realmente entrenados) no está disponible en la información proporcionada, ya que este checkpoint no compite en calidad de salida con ningún modelo entrenado.

## Limitaciones y advertencias

- Pesos de inicialización aleatoria: el modelo no produce texto coherente ni respuestas útiles; cualquier salida es ruido estadístico.
- No apto para producción: no debe desplegarse en aplicaciones reales, ni siquiera como fallback o demo pública.
- Licencia no especificada: la ausencia de licencia impide determinar condiciones de uso comercial; debe asumirse que no está permitido hasta confirmación del autor.
- Idiomas no declarados: no hay garantía de cobertura lingüística alguna.
- Sesgos: no evaluables, al no haber entrenamiento; no obstante, hereda la estructura del vocabulario del modelo base (201.024 tokens), cuyo sesgo subyacente no se ha analizado aquí.
- Riesgo de alucinación: total, en el sentido de que toda salida es inventada por construcción.
- Dependencia de una revisión concreta de SGLang: el ejemplo fija el commit `87d973030a5903c52b656e43bad37de15a4c9132` del PR #51926; otras versiones pueden no resolver las rutas de prefill/decode del modelo.
- Requisitos de kernels específicos: las capas NVFP4/MXFP8 y la dimensión oculta de 128 (suelo de Marlin en SM90) pueden fallar en GPUs no Hopper o en backends alternativos.
- Contexto de ejemplo limitado a 2048 tokens: no se documenta la ventana real del modelo base.
- Trazabilidad: la model card indica generación automática por "GPT-6.1-Sol", sin revisión humana documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tiny-random/inkling2-loop
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pull request de SGLang referenciado: PR #51926 en https://github.com/sgl-project/sglang
- Commit de SGLang usado en el ejemplo: https://github.com/sgl-project/sglang/commit/87d973030a5903c52b656e43bad37de15a4c9132
- Script de creación: `.meta/create_model.py` (dentro del repositorio)
- Log de estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno de generación: `.meta/env.json` (dentro del repositorio)
