# tiny-random/inkling-2-mxfp8

## Resumen

inkling-2-mxfp8 es un checkpoint de pruebas publicado por el usuario tiny-random, derivado del modelo thinkingmachines/Inkling-2-Small-MXFP8. No se trata de un modelo entrenado, sino de una inicialización aleatoria de arquitectura reducida que replica la estructura del modelo original (capas de atención, mezcla de expertos, torre de visión y capas de predicción multi-token) para depuración e integración de infraestructura de inferencia. Su interés es funcional: permite validar el soporte de Inkling en SGLang sin necesidad de descargar los 622,80 GB del checkpoint completo.

El repositorio contiene dos ficheros safetensors (model.safetensors de 146,2 MB y mtp.safetensors de 9,0 MB) con 87.651.136 parámetros totales, frente a los cientos de miles de millones del modelo base. La arquitectura conserva rasgos clave del original: 12 capas de decodificador, ciclo de atención de 5 ventanas deslizantes más 1 global, 48 expertos enrutados con 8 activos por token, cuantización MXFP8 con bloques [32, 32] y escala UE8M0, y un vocabulario de 201.024 entradas.

Su relevancia es acotada: sirve como banco de pruebas para validar parsers de razonamiento y tool calling de Inkling, pipelines multimodales imagen-texto y el despliegue distribuido con paralelismo tensorial y de expertos, no para evaluación de calidad de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con mezcla de expertos (MoE), atención híbrida SWA/global y torre de visión; incluye capas MTP |
| Parametros totales | 87.651.136 |
| Parametros activos | 8 expertos enrutados por token sobre 48 totales (dimensiones reducidas, no equiparable al modelo base) |
| Longitud de contexto | 2.048 tokens en el ejemplo de despliegue (valor de configuración, no límite arquitectónico documentado) |
| Tipos de cuantizacion | MXFP8 (F8_E4M3) en capas de expertos, BF16 y F32 en otros tensores; U8 para escalas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, mtp.safetensors) |

## Arquitectura y entrenamiento

El modelo replica la topología de Inkling-2-Small con dimensiones reducidas: 12 capas de decodificador y 6 bloques residuales de atención, con un ciclo de atención de 5 ventanas deslizantes seguidas de 1 atención global (dos ciclos completos). La anchura oculta es de 128 y la anchura de experto de 128, con 48 expertos enrutados y 8 activos por token. La atención usa 8 cabezas de consulta, 4 de clave-valor y dimensión de cabeza 128. La torre de visión tiene anchura 32 y 4 capas. Se incluyen 5 capas MTP con tamaño de bloque 8 y rango de Markov 8, con tomas de características en las capas 5 y 12.

La cuantización MXFP8 se aplica a 12 capas de expertos con forma de bloque [32, 32] y escala UE8M0, manteniendo la misma configuración que el modelo base. El vocabulario es de 201.024 entradas sin embeddings atados. No ha habido entrenamiento: los pesos son aleatorios, generados por un script (.meta/create_model.py) según indica la model card. No se documentan datos de entrenamiento, RLHF ni DPO.

## Capacidades

- No ofrece capacidades reales de generación: los pesos son aleatorios y la salida es ruido estadístico.
- Soporta la interfaz multimodal imagen-texto a nivel de pipeline (entrada con partes image_url en base64).
- Expone parsers de razonamiento y tool calling de Inkling en SGLang (--reasoning-parser inkling, --tool-call-parser inkling2), útiles para validar integración.
- Permite probar el flujo de chat compatible con OpenAI a través del endpoint /v1/chat/completions.
- Sirve para verificar el ciclo de atención híbrida y el enrutamiento MoE con 8 expertos activos.
- Valida la carga de capas MTP y el formato MXFP8 con bloques [32, 32].
- No dispone de capacidades multilingües ni de razonamiento verificables.

## Casos de uso

- Validación de despliegue en SGLang: permite comprobar que la revisión del PR #51926 resuelve correctamente prefill y decode en grafos completos antes de invertir en el checkpoint completo de 622,80 GB.
- Pruebas de integración de parsers: valida que --reasoning-parser inkling y --tool-call-parser inkling2 interpretan correctamente las etiquetas think y las llamadas a herramientas en un entorno controlado.
- Depuración de pipelines multimodales: al aceptar partes image_url con data URL, sirve para verificar el enrutado de imágenes hacia la torre de visión sin coste de GPU elevado.
- CI/CD de infraestructura de inferencia: con 0,2 GB de repositorio, se puede incluir en suites de integración continua que arranquen SGLang con --tp 2 --ep 2 y comprueben el endpoint de chat.
- Pruebas de paralelismo tensorial y de expertos: el ciclo de 48 expertos con 8 activos permite ejercitar el reparto EP/TP en configuraciones pequeñas.
- Verificación de cuantización MXFP8: comprueba que el runtime carga tensores F8_E4M3 con escala UE8M0 y bloques [32, 32] sin errores de forma.
- Benchmarking de latencia de infraestructura: mide el coste de arranque y el throughput del servidor con independencia de la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 155,14 MB en disco (146,2 MB + 9,0 MB); con estado de activaciones y caché KV para 2.048 tokens, cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU con soporte de BF16 y FP8; el ejemplo oficial usa --tp 2 --ep 2, por lo que se probó con al menos dos dispositivos.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4080 y RTX 4090, entre otras.
- Opciones de despliegue: SGLang (verificado en la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ejemplo fija --mem-fraction-static 0.2 y --watchdog-timeout 1800, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tiny-random/inkling-2-mxfp8 | 87,65 M | 2.048 en ejemplo | no disponible | Hugging Face, 53 descargas |
| thinkingmachines/Inkling-2-Small-MXFP8 | no disponible (checkpoint de 622,80 GB) | no disponible | no disponible | Hugging Face |
| Modelos tiny de prueba tipo tiny-random/* | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Pesos aleatorios: no produce texto, código ni respuestas con sentido; cualquier salida es ruido.
- No apto para producción: no debe emplearse en aplicaciones reales ni para evaluar calidad.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor del modelo base.
- Idiomas no documentados: no hay información sobre cobertura lingüística.
- Contexto limitado en el ejemplo: 2.048 tokens configurados; no se documenta el máximo arquitectónico.
- Dependencia de una revisión concreta de SGLang (PR #51926): otras versiones pueden no cargar el modelo.
- El ejemplo desactiva DSpark y usa decodificación simple; no se cubren rutas avanzadas de decodificación especulativa.
- La model card indica que el repositorio fue generado por GPT-6.1-Sol, lo que refuerza su carácter de artefacto de prueba y no de modelo investigable.

## Enlaces

- https://huggingface.co/tiny-random/inkling-2-mxfp8
- https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- https://github.com/sgl-project/sglang/pull/51926
- https://github.com/sgl-project/sglang
