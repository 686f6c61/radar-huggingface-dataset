# Rumiii/Inkling-2-Mini-CodeThinker-GGUF

## Resumen

Inkling-2-Mini-CodeThinker-GGUF es la distribucion en formato GGUF del modelo multimodal Rumiii/Inkling-2-Mini-CodeThinker, publicada por el usuario Rumiii. Se trata de una cuantizacion orientada a inferencia local con llama.cpp y Ollama, que incluye ademas el proyector de vision (`mmproj`) en BF16 para habilitar la entrada de imagenes junto con texto (pipeline `image-text-to-text`). El modelo base cuenta con aproximadamente 26.070 millones de parametros segun los pesos en safetensors.

La relevancia de esta publicacion radica en que empaqueta un modelo de ~26B multimillonario en siete niveles de cuantizacion (desde Q2_K hasta Q8_0), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con VRAM limitada hasta estaciones de trabajo con aceleradores profesionales. El nombre "CodeThinker" sugiere un enfasis en generacion de codigo y razonamiento, aunque la model card no detalla el entrenamiento ni las capacidades reales.

No se dispone de informacion sobre licencia, idiomas soportados, arquitectura interna ni datos de entrenamiento en la documentacion proporcionada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y practicamente sin validacion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.385.152 (~26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 (mas mmproj en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp), con safetensors en el modelo base |
| Tamano del repo | 105,2 GB |
| Modalidad | image-text-to-text (multimodal con proyector de vision) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, uso de MoE, atencion lineal u otras innovaciones). La model card del repositorio GGUF unicamente describe los ficheros de cuantizacion y las instrucciones de uso, sin aportar detalles sobre el entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares.

Lo unico verificable es que el modelo es multimodal: incorpora un proyector de vision (`mmproj-Inkling-2-Mini-CodeThinker-BF16.gguf`, 0,60 GB) que se carga con `--mmproj` en llama.cpp para procesar imagenes junto con texto. El nombre "CodeThinker" sugiere un enfasis en codigo y razonamiento, pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en Hugging Face).
- Procesamiento de imagenes junto con texto (pipeline `image-text-to-text`), mediante el proyector de vision incluido.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Inferencia local via llama.cpp y Ollama.
- Capacidades de codigo y razonamiento: inferidas del nombre del modelo, no confirmadas en la documentacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Inferencia local de codigo asistido: el modelo, con ~26B parametros y cuantizacion Q4_K_M (16,28 GB), puede ejecutarse en una GPU de consumo de 24 GB como la RTX 4090 para autocompletado y generacion de codigo en entornos sin conexion.
- Analisis de capturas de pantalla y diagramas: gracias al proyector de vision, se pueden enviar imagenes de interfaces, diagramas de arquitectura o errores en pantalla junto con una pregunta en texto para obtener explicaciones tecnicas.
- Despliegue en estaciones de trabajo con Ollama: el comando `ollama run hf.co/Rumiii/Inkling-2-Mini-CodeThinker-GGUF:Q4_K_M` permite levantar un servidor conversacional multimodal sin configuracion adicional.
- Prototipado de asistentes tecnicos multimodales: el formato GGUF con `--jinja` en llama-server facilita integrar el modelo en pipelines que requieran plantillas de chat y entrada de imagenes.
- Documentacion tecnica a partir de imagenes: extraccion de informacion de fotografias de pizarras, planos o esquemas para generar texto descriptivo o codigo asociado.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece siete niveles (Q2_K a Q8_0) que permiten medir el compromiso entre calidad y VRAM en un mismo modelo, util para decidir el despliegue optimo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de contexto):
  - Q2_K: ~10,12 GB
  - Q3_K_M: ~12,78 GB
  - IQ4_XS: ~13,75 GB
  - Q4_K_M: ~16,28 GB
  - Q5_K_M: ~18,54 GB
  - Q8_0: ~25,91 GB
  - Proyector de vision (mmproj BF16): ~0,60 GB adicionales
- GPU recomendadas:
  - Q4_K_M o inferiores: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB, justo para IQ4_XS).
  - Q5_K_M y Q8_0: A100 40 GB, H100, o configuraciones multi-GPU.
  - Cuantizaciones Q2_K y Q3_K_M: viables en GPUs de 12-16 GB con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores; en GPUs de 16 GB con IQ4_XS o Q3_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o consultar el modelo base antes de usarlo en produccion.
- Idiomas soportados no documentados: no hay garantia de calidad en castellano ni en otros idiomas distintos del que se haya entrenado el modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en codigo, razonamiento o vision.
- Riesgo de alucinacion: inherente a los modelos generativos; sin datos de evaluacion no se puede acotar su magnitud.
- Repositorio sin validacion comunitaria (0 descargas, 0 likes): no hay retroalimentacion de terceros sobre el comportamiento real de las cuantizaciones.
- La cuantizacion Q2_K puede degradar notablemente la calidad frente a Q4_K_M o superiores; se recomienda validar cada nivel antes de usarlo en produccion.
- El modelo base no esta documentado en la informacion disponible, por lo que se desconoce su procedencia, datos de entrenamiento y posibles sesgos.
- El tag `base_model:quantized` indica que este repositorio es una derivacion; los problemas del modelo original se heredan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rumiii/Inkling-2-Mini-CodeThinker-GGUF
- Modelo base: https://huggingface.co/Rumiii/Inkling-2-Mini-CodeThinker
