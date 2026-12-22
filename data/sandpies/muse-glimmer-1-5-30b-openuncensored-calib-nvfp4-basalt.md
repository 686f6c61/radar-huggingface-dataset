# sandpies/Muse-Glimmer-1.5-30B-OpenUncensored-Calib-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-OpenUncensored-Calib-NVFP4-Basalt es un paquete de cuantizacion NVFP4 en formato Basalt del modelo multimodal Muse-Glimmer 1.5 30B en su variante OpenUncensored, publicado por el usuario sandpies. Se trata de un derivado del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, a su vez derivado de los pesos NVFP4 de meta-models, y esta empaquetado para el runtime Basalt v0.10.0 con soporte de vision y un asistente especulativo asociado.

El repositorio ofrece tres variantes de calibracion (GPTQ, MSE y MAX) de 19,31 GB cada una, que difieren unicamente en el metodo de calibracion de los pesos de texto. La relevancia de esta ficha radica en que documenta un caso practico de cuantizacion de 4 bits en formato NVFP4 para GPUs Blackwell (RTX 5090 y RTX PRO 6000), con mediciones de calidad (KLD frente a la referencia BF16), velocidad de decodificacion y recuperacion en contextos de hasta un millon de tokens.

El modelo tiene 30.000 millones de parametros, pipeline image-text-to-text, licencia Apache 2.0 y un tamano de repositorio de 57,9 GB (los tres paquetes mas informes). La model card no detalla la arquitectura interna ni los datos de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer multimodal image-text-to-text; no se detalla en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens en las pruebas de retrieval extendido; ventana configurada de 131.072 tokens en las pruebas estandar |
| Tipos de cuantizacion | NVFP4 (4 bits de punto flotante), con tres variantes de calibracion: GPTQ, MSE y MAX; KV cache en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), paquete propio del runtime Basalt v0.10.0; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base Muse-Glimmer 1.5 30B (tipo de atencion, capas, mecanismo de vision, etc.). Lo que si se documenta es el proceso de cuantizacion aplicado: tres paquetes NVFP4 generados con metodos de calibracion distintos (GPTQ, MSE y MAX), cada uno con su propio asistente especulativo para decodificacion especulativa. Los pesos de texto son los que se calibran de forma diferente; la parte de vision es comun.

Los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La variante OpenUncensored implica un ajuste fino orientado a eliminar rechazos del modelo base, pero no se detallan los datos ni el procedimiento de ese ajuste. Como innovacion tecnica destacable, el paquete incluye decodificacion especulativa mediante un asistente emparejado y soporte de vision dinamica en el runtime Basalt.

## Capacidades

- Generacion de texto multimodal: el pipeline es image-text-to-text, con soporte de vision (se reportan 20 comprobaciones de vision y 13 de caption superadas por las tres variantes en RTX 5090).
- Razonamiento en modo thinking: la model card menciona un modo de razonamiento con etiquetas think, evaluado con 200 comprobaciones automatizadas de respuesta.
- Generacion de codigo y uso de herramientas: se reportan pruebas de codigo y de tool calling (23/25 en GPTQ y MSE, 22/25 en MAX).
- Recuperacion en contexto largo: recuperacion de marcadores en prompts de hasta 1.001.565 tokens, con 21 de 21 marcadores recuperados por cada paquete.
- Continuacion de texto estructurado: capacidad de continuar registros largos con entradas de reparacion y conclusion.
- Multilingue: no disponible (no se especifican idiomas soportados).
- Sin censura: la variante OpenUncensored esta ajustada para reducir rechazos, aunque las pruebas muestran que el clasificador detecto algunas respuestas como rechazos o suavizaciones en modo thinking.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo acepta entradas image-text-to-text y ventanas de hasta 131.072 tokens (y pruebas de hasta 1M), por lo que puede procesar informes, capturas o diagramas junto con texto largo en una sola peticion.
- Recuperacion de informacion en registros estructurados: las pruebas de retrieval con marcadores en posiciones 10%, 50% y 90% de textos de hasta 1M de tokens demuestran utilidad para buscar datos concretos en logs o expedientes largos.
- Asistentes de codigo con tool calling: las pruebas de codigo y herramientas (23/25) y el servidor compatible con OpenAI permiten integrarlo en pipelines de CI/CD o agentes que invocan funciones.
- Despliegue local en GPU Blackwell: al ocupar 16,3 GiB de pesos cargados en NVFP4, cabe en una RTX 5090 o RTX PRO 6000, lo que lo hace adecuado para entornos con requisitos de privacidad donde no se puede usar API en la nube.
- Generacion de descripciones de imagenes (captioning): las 13 comprobaciones de caption superadas indican uso viable en etiquetado automatico de imagenes o accesibilidad.
- Evaluacion de cuantizacion y calibracion: el repositorio incluye informes JSON, CSV y checksums, util para investigadores que comparan metodos de calibracion NVFP4 (GPTQ, MSE, MAX) sobre el mismo modelo.
- Procesamiento de conversaciones multi-turno sin filtros: la variante OpenUncensored esta pensada para escenarios donde se requiere menor tasa de rechazo, con la advertencia de que el clasificador detecto falsos positivos de rechazo en modo thinking.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del propio repositorio sobre el runtime Basalt v0.10.0, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K no aparecen).

| Metrica | GPTQ | MSE | MAX |
|---|---:|---:|---:|
| Codigo + herramientas | 23/25 | 23/25 | 22/25 |
| KLD medio frente a BF16 | 0,08990 | 0,10499 | 0,11798 |
| Decodificacion media (RTX 5090, tokens/s) | 224,9 | 233,4 | 223,9 |
| Comprobaciones de respuesta automatizadas | 198/200 | 199/200 | 200/200 |
| Vision (RTX 5090) | 20/20 | 20/20 | 20/20 |
| Caption (RTX 5090) | 13/13 | 13/13 | 13/13 |
| Retrieval estandar (RTX 5090) | 4/4 | 4/4 | 4/4 |
| Retrieval extendido (hasta 1M tokens) | 21/21 | 21/21 | 21/21 |
| Puntuacion de lint de prompt H3 (RTX PRO 6000) | no disponible | no disponible | 10,00/10 |

En RTX PRO 6000, GPTQ supero las cinco pruebas de herramientas, MSE supero una tarea de codigo adicional y las 200 comprobaciones automatizadas, y GPTQ obtuvo 199/200 con un probable falso positivo. La tasa de repeticion de secuencias de ocho palabras en continuaciones de 500.763 y 1.001.575 tokens fue: Max 1,55% y 2,27%; MSE 0,00% y 3,60%; GPTQ 5,88% y 5,69%. El tiempo hasta el primer token en retrieval crecio de unos 20 segundos a 128K a 3,4 minutos a 500K y 12,1-12,3 minutos a 1M.

## Requisitos de hardware

- VRAM estimada: 16,3 GiB de pesos cargados en NVFP4 (reportado por el servidor Basalt), mas espacio adicional para KV cache INT8, entradas de vision y buffers del runtime; el archivo descargable pesa 19,31 GB.
- GPU recomendadas: NVIDIA RTX 5090 y NVIDIA RTX PRO 6000 Blackwell Server Edition, ambas probadas en la model card; el formato NVFP4 requiere soporte Blackwell.
- GPU consumer: si cabe en RTX 5090 (probado con 233,4 tokens/s de media en MSE). No hay datos para GPUs anteriores a Blackwell.
- Opciones de despliegue: Basalt v0.10.0 con servidor compatible con OpenAI (`./bin/basalt serve ... --port 8082 --kv int8 --max-context 131072 --vision dynamic --max-running 1`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion media de 223,9-233,4 tokens/s en RTX 5090 (media de tres ejecuciones de 400 tokens); tiempo hasta el primer token de ~20 s a 128K y ~12 minutos a 1M tokens en pruebas de retrieval.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B OpenUncensored NVFP4 Basalt (GPTQ/MSE/MAX) | 30B | hasta 1M en pruebas | Basalt NVFP4 | Apache 2.0 | Hugging Face, 26.571 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 | no disponible | Hugging Face (modelo base) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | no disponible | no disponible | NVFP4 | no disponible | Hugging Face (asistente especulativo) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base en la informacion proporcionada, por lo que la comparativa se limita a la relacion de dependencia entre ellos. No se han identificado alternativas de otros fabricantes con datos comparables en la informacion disponible.

## Limitaciones y advertencias

- Requiere hardware Blackwell: el formato NVFP4 no es compatible con GPUs anteriores; el despliegue depende del runtime Basalt v0.10.0, no de ecosistemas estandar como vLLM o llama.cpp.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; las pruebas de continuacion muestran tasas de repeticion de hasta 5,88% en GPTQ, lo que sugiere posibles problemas de coherencia en contextos muy largos.
- Clasificador de rechazos: en modo thinking, el clasificador detecto falsos positivos (una linea de una resena en MSE, un monologo ficticio y una indicacion de iluminacion en GPTQ), lo que indica que las metricas de "sin censura" no son perfectas.
- Contexto largo: el tiempo hasta el primer token crece hasta ~12 minutos a 1M de tokens, lo que limita el uso interactivo en ventanas extremas; las pruebas de retrieval miden busqueda de marcadores, no razonamiento de largo alcance.
- Idiomas: no se especifican idiomas soportados, por lo que no se puede garantizar calidad multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base OpenUncensored y los pesos de meta-models no detallan sus condiciones en la informacion disponible; conviene verificar la cadena de licencias antes de produccion.
- Variante sin censura: el ajuste OpenUncensored reduce rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado; se recomienda moderacion externa en produccion.
- Datos de entrenamiento y arquitectura no documentados: no se puede evaluar sesgo ni composicion del dataset del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/Muse-Glimmer-1.5-30B-OpenUncensored-Calib-NVFP4-Basalt
- Modelo base OpenUncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente especulativo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Runtime Basalt v0.10.0: https://github.com/jesdga95/basalt/releases/tag/v0.10.0
- Descarga GPTQ: https://huggingface.co/sandpies/Muse-Glimmer-1.5-30B-OpenUncensored-Calib-NVFP4-Basalt/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-gptq-NVFP4.basalt?download=true
- Descarga MSE: https://huggingface.co/sandpies/Muse-Glimmer-1.5-30B-OpenUncensored-Calib-NVFP4-Basalt/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-mse-NVFP4.basalt?download=true
- Descarga MAX: https://huggingface.co/sandpies/Muse-Glimmer-1.5-30B-OpenUncensored-Calib-NVFP4-Basalt/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-max-NVFP4.basalt?download=true
