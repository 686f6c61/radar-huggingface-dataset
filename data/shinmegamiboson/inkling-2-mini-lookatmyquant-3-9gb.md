# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-3.9GB es una compilación cuantizada extrema del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario shinmegamiboson bajo el método propietario LookAtMyQuant v4. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 26.400 millones de parámetros totales y 5.400 millones activos a lo largo de 48 visitas lógicas de capa, con 18,89 GB de pesos de texto nativos en BF16. Esta versión comprime esos pesos de texto a 3,846 GB (3,58 GiB), lo que equivale a 1,18 bits por parámetro, manteniendo intacta la torre de visión en BF16 de 636,6 MB (4,483 GB totales en disco).

La relevancia de esta ficha radica en que demuestra una compresión por debajo de los dos bits por parámetro con un coste de divergencia medible y acotado: 0,2590 nats/token de KL en inglés general y 0,3935 nats/token en 13 idiomas frente al profesor BF16 intacto. El método combina optimización con restricción de tasa (RCO) sobre una biblioteca compartida de 24 capas con 48 visitas, destilación de vocabulario completo de 160 pasos sin bytes adicionales (`qad_spine`) y enrutadores MoE con cota L2.

El resultado es un modelo ejecutable en Apple Silicon y en GPUs NVIDIA con 16 GB o más de VRAM, con decodificación especulativa sin pérdida mediante un drafter DSpark de 4 bits de 179 MB. La licencia es Apache 2.0 y el pipeline declarado es text-generation con soporte conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente de 3 pasadas (capas físicas 6–17), 24 capas físicas y 48 visitas lógicas de capa; incluye torre de visión BF16 |
| Parametros totales | 26.400 millones (modelo base) |
| Parametros activos | 5.400 millones (a lo largo de 48 visitas lógicas de capa) |
| Longitud de contexto | No disponible en la informacion proporcionada (se mencionan pruebas de recall multi-aguja a 16K) |
| Tipos de cuantizacion | LookAtMyQuant v4 (RCO multi-visita + QAD de 160 pasos); 1,18 bits por parámetro de texto; drafter DSpark de 4 bits; KV cache FP16 o `k2v1` de dos niveles |
| Idiomas soportados | Inglés y multilingüe (evaluación KL sobre 13 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (compilados por la librería `trellis`, runtime `lookatmyquant >= 0.8.0`) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 26.400 millones de parámetros totales y 5.400 millones activos, organizada como una biblioteca compartida de 24 capas físicas que se visitan 48 veces en total. Las capas 6 a 17 forman un bucle recurrente de tres pasadas. La compilación LookAtMyQuant v4 se calibra sobre secuencias verificadas contra fugas de prosa en inglés, código, 13 idiomas y trazas de razonamiento generadas on-policy. En el bucle recurrente, cada capa física acumula curvatura de Hessiana a lo largo de sus tres visitas en lugar de aproximarla solo desde la pasada cero, y la optimización con restricción de tasa asigna anchos de bits de forma conjunta entre embeddings, proyecciones de atención, cabeza de salida y buckets de expertos bajo un límite exacto de bytes de texto.

Por debajo de dos bits por parámetro, las tres pasadas del bucle recurrente amplifican la deriva de la cuantización post-entrenamiento. Para contrarrestarlo, el método aplica RCO seguido de 160 pasos de destilación de vocabulario completo sin bytes adicionales (`qad_spine`) sobre los parámetros continuos del espinazo (normalizaciones, consultas residuales, compuertas de mensaje entre pasadas y convoluciones cortas), enrutadores MoE con cota L2 y escalas de fila FP16 existentes. Esto no modifica ningún código de peso cuantizado ni añade bytes a los ficheros `.safetensors` distribuidos. El resultado es una reducción del 35% en divergencia KL multilingüe (0,6058 → 0,3935 nats/token) respecto al build v5 del mismo límite de bytes.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat.
- Razonamiento de cadena larga con modo de pensamiento de alto esfuerzo (hasta 8.192 tokens de techo en la evaluación).
- Razonamiento matemático y resolución de problemas (evaluado en MATH-500, AIME y MMLU-Pro).
- Generación y comprensión de código (clase `code` con KL de 0,3426 nats/token).
- Llamada a herramientas y function calling (clase `tools` con KL de 0,3003 nats/token).
- Capacidades agénticas y razonamiento multi-paso (clase `agentic` con KL de 0,2438 nats/token).
- Comprensión visual: la torre de visión BF16 de 636,6 MB se preserva intacta y mantiene 4/4 en preguntas de respuesta visual.
- Multilingüismo: evaluación de divergencia sobre 13 idiomas.
- Recuperación de contexto largo: 16/16 en prueba multi-aguja a 16K.
- Decodificación especulativa sin pérdida mediante drafter DSpark de 4 bits.

## Casos de uso

- Razonamiento matemático asistido en local: el modelo resuelve problemas de tipo AIME y MATH-500 con modo de pensamiento activado, adecuado para entornos sin conectividad donde no se puede recurrir a APIs en la nube.
- Generación de código en estaciones de trabajo: con 3,9 GB de pesos y soporte CUDA/MLX, se puede integrar en editores y pipelines de CI/CD en máquinas con 16 GB de VRAM, aceptando la mayor divergencia en la clase `code`.
- Agentes autónomos con tool calling: la clase `tools` mantiene una KL de 0,3003 nats/token, suficiente para orquestar llamadas a funciones en flujos multi-paso sobre hardware de consumo.
- Atención al cliente multilingüe: el soporte de 13 idiomas con KL de 0,3935 nats/token permite desplegar conversaciones multi-turno en varios idiomas en una sola GPU consumer.
- Análisis de documentos con componente visual: la torre de visión intacta permite responder preguntas sobre imágenes manteniendo el resto del modelo comprimido, útil en pipelines de inspección documental.
- Recuperación aumentada con contexto largo: el rendimiento 16/16 en multi-aguja a 16K lo hace apto para resumir y consultar documentación extensa en memoria.
- Experimentación e investigación en cuantización extrema: sirve como referencia reproducible para estudiar el impacto de 1,18 bits por parámetro en distintas clases de tarea.

## Benchmarks y rendimiento

Divergencia KL frente al profesor BF16 intacto (nats/token, menor es mejor):

| Build | Tamano texto (GB) | Bits/param | KL ingles general | KL 13 idiomas | KL 6 clases | KL thinking |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 original | 18,89 | 5,80 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| LookAtMyQuant 12,8 GB | 12,739 | 3,91 | 0,0106 | 0,0159 | 0,0597 | 0,0101 |
| LookAtMyQuant 11,2 GB | 11,159 | 3,42 | 0,0166 | 0,0243 | 0,0741 | 0,0151 |
| LookAtMyQuant 8,9 GB | 8,849 | 2,72 | 0,0348 | 0,0497 | 0,0930 | 0,0296 |
| LookAtMyQuant 5,4 GB | 5,378 | 1,65 | 0,1169 | 0,1657 | 0,1591 | 0,1107 |
| LookAtMyQuant 4,7 GB | 4,716 | 1,45 | 0,1735 | 0,2518 | 0,1987 | 0,1506 |
| **Este fichero (3,9 GB)** | **3,846** | **1,18** | **0,2590** | **0,3935** | **0,2467** | **0,2469** |

Desglose por clase del build de 3,9 GB (KL en nats/token): razonamiento 0,1450; multilingüe 0,2405; prosa 0,2082; agéntico 0,2438; código 0,3426; herramientas 0,3003; media de 6 clases 0,2467.

Resultados del build de 5,4 GB en la suite retenida de 1.206 ítems con pensamiento de alto esfuerzo (techo 8.192 tokens, temperatura 1,0): 938/1.206 resueltos (77,8%) frente a 766/1.206 (63,5%) del build v5, con 211 ítems ganados y 39 perdidos (p = 9,6e-30). Desglose: AIME 48,3% (antes 10,0%), GPQA 46,0% (antes 18,7%), MATH-500 77,5% (antes 62,0%), MMLU-Pro 74,5% (antes 58,0%) y recall multi-aguja a 16K 16/16 (antes 14/16). Estos datos corresponden al build de 5,4 GB, no al de 3,9 GB.

## Requisitos de hardware

- VRAM estimada: 4,483 GB en disco (3,846 GB de texto + 636,6 MB de torre de visión); en ejecución hay que sumar la KV cache.
- GPUs NVIDIA: el runtime `lamq` activa `--global-kv auto` por defecto en GPUs con 16 GB de VRAM o más, manteniendo KV cache FP16 si hay margen y cambiando a `k2v1` de dos niveles si la memoria aprieta.
- Apple Silicon: soportado vía MLX.
- GPU consumer: cabe en tarjetas con 8–16 GB de VRAM; en CUDA con 16 GB o más se dispone de margen para contexto largo.
- Despliegue: librería `lookatmyquant >= 0.8.0` (instalable desde GitHub), con comandos `lamq generate` y `lamq chat`; drafter opcional DSpark de 4 bits (179 MB) para decodificación especulativa sin pérdida.
- Nota de contexto largo: en ejecuciones de contexto largo sobre CUDA se recomienda omitir `--drafter`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LookAtMyQuant 3,9 GB (este) | 26,4B totales / 5,4B activos | No disponible (probado a 16K) | Apache 2.0 | Hugging Face | 1,18 bits/param, KL inglés 0,2590 |
| Inkling-2-Mini-LookAtMyQuant 5,4 GB | 26,4B totales / 5,4B activos | No disponible | Apache 2.0 | Hugging Face | 1,65 bits/param, KL inglés 0,1169; 77,8% en suite de 1.206 ítems |
| Inkling-2-Mini-LookAtMyQuant 8,9 GB | 26,4B totales / 5,4B activos | No disponible | Apache 2.0 | Hugging Face | 2,72 bits/param, KL inglés 0,0348 |
| thinkingmachines/Inkling-2-Mini (BF16) | 26,4B totales / 5,4B activos | No disponible | No disponible | Hugging Face | Profesor sin cuantizar, 18,89 GB de pesos de texto |

No se dispone de datos de benchmarks de modelos de otros autores en la información proporcionada para establecer comparaciones cruzadas.

## Limitaciones y advertencias

- La compresión a 1,18 bits por parámetro introduce una divergencia KL de 0,2590 nats/token en inglés general y 0,3935 en 13 idiomas; la clase de código es la más afectada (0,3426 nats/token).
- Los benchmarks de resolución (77,8% en la suite de 1.206 ítems) corresponden al build de 5,4 GB, no a este de 3,9 GB; no se han publicado resultados equivalentes para el build de 3,9 GB.
- El modelo requiere la librería propietaria `lookatmyquant >= 0.8.0`, lo que limita la portabilidad frente a runtimes estándar como vLLM, llama.cpp, Ollama o TGI.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización extrema en tareas de razonamiento largo.
- La model card solo declara inglés como idioma; el multilingüismo se evalúa por divergencia KL sobre 13 idiomas, sin garantías de calidad generativa en todos ellos.
- En ejecuciones de contexto largo sobre CUDA se recomienda desactivar el drafter especulativo.
- La licencia Apache 2.0 permite uso comercial, pero el método de cuantización y el runtime son desarrollos del autor de la compilación; conviene revisar los términos del repositorio `lookatmyquant` antes de producción.
- No se dispone de información sobre sesgos específicos del modelo base ni sobre su composición de datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark de 4 bits: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio del proyecto: https://lookatmyquant.com
