# thoddnn/Inkling-2-Mini-oQ4e-mtp

## Resumen

Inkling-2-Mini-oQ4e-mtp es una cuantización de precisión mixta en formato MLX del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario thoddnn. El modelo base es un transformer multimodal de tipo mezcla de expertos (MoE) con 26,4 mil millones de parámetros totales y 3,4 mil millones de parámetros activos por token, capaz de procesar entradas de texto e imagen dentro de una ventana de contexto de hasta 1 millón de tokens. Su rasgo arquitectónico más distintivo es el bucle de capas: las 12 capas centrales se ejecutan tres veces por cada token, lo que incrementa la profundidad efectiva de cómputo sin aumentar el número de parámetros.

Esta versión concreta emplea la herramienta oQ (oMLX v0.8.1) para aplicar cuantización de precisión mixta: mantiene los expertos enrutados de las capas 0 a 19 en su formato NVFP4 original, recuantiza los expertos MXFP8 de las capas 20 a 23 a 4 bits afín, y conserva proyecciones de atención, embeddings y cabeza de vocabulario en 8 bits afín. El resultado es un checkpoint de 16,9 GB con un promedio efectivo de 4,915 bits por peso en el modelo de lenguaje y el codificador visual.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de contexto extremadamente largo en hardware Apple Silicon mediante MLX, algo que el checkpoint original en BF16 no facilitaría. Además, incluye el borrador DSpark en `mtp.safetensors`, que oMLX Lightning MTP utiliza para decodificación especulativa, acelerando la generación. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE con bucle de capas (looped MoE) |
| Parametros totales | 26.388.646.400 (26,4B) |
| Parametros activos | 3,4B |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | Precision mixta: NVFP4 grupo 16, afín 4 bits grupo 64, afín 8 bits grupo 64, BF16, FP32; promedio efectivo 4,915 bits/peso (5,047 incluyendo DSpark) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), con `mtp.safetensors` para el borrador DSpark |
| Libreria | MLX (requiere oMLX 0.8.1 o superior) |
| Tamano del repo | 16,9 GB |
| Componentes | Modelo de lenguaje (26,070B), codificador visual (0,318B), borrador DSpark MTP (0,318B) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26,4B de parámetros totales y 3,4B activos, diseñado para entradas multimodales de texto e imagen. La innovación central es el bucle de capas: las 12 capas intermedias se ejecutan tres veces por token, de modo que el modelo reutiliza los mismos pesos en pasadas sucesivas para aumentar la profundidad computacional efectiva sin escalar el número de parámetros. Esta estrategia de "looping" reduce el coste de almacenamiento frente a un modelo denso de profundidad equivalente.

La cuantización aplicada por oQ distribuye los pesos en cinco formatos según su sensibilidad: los expertos enrutados de las capas 0 a 19 conservan NVFP4 (grupo 16), los expertos MXFP8 de las capas 20 a 23 se recuantizan a 4 bits afín (grupo 64), las proyecciones de atención, embeddings y cabeza de vocabulario pasan a 8 bits afín, el codificador visual y el borrador DSpark se mantienen en BF16, y el router y los controladores del bucle permanecen en FP32. Esta asignación selectiva preserva la precisión en los componentes críticos (enrutamiento y control del bucle) mientras comprime agresivamente los expertos, que concentran el 92,7% de los pesos lógicos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de texto e imagen (pipeline image-text-to-text) con ventana de contexto de hasta 1M tokens.
- Mezcla de expertos con 3,4B de parámetros activos, lo que reduce el coste de cómputo por token frente a un modelo denso de 26,4B.
- Decodificación especulativa mediante el borrador DSpark incluido en `mtp.safetensors`, integrado en oMLX Lightning MTP.
- Procesamiento de documentos largos y conversaciones multi-turno gracias al contexto de 1M tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar informes, contratos o expedientes de cientos de miles de tokens junto con sus figuras y tablas escaneadas, gracias a la ventana de 1M tokens y al codificador visual integrado.
- Asistencia sobre capturas y diagramas técnicos: un desarrollador puede adjuntar diagramas de arquitectura o capturas de errores y mantener una conversación multi-turno para depurar, aprovechando la modalidad image-text-to-text.
- Procesamiento por lotes en Mac con Apple Silicon: al ser un checkpoint MLX de 16,9 GB, permite ejecutar un MoE multimodal de 26,4B en equipos con memoria unificada de 32 GB o superior, sin GPU dedicada.
- Generación asistida con baja latencia: el borrador DSpark y la decodificación especulativa de oMLX Lightning MTP aceleran la generación de tokens, adecuado para prototipos interactivos en local.
- Investigación sobre arquitecturas con bucle de capas: sirve como banco de pruebas para estudiar el comportamiento de modelos "looped" cuantizados y comparar su calidad frente al checkpoint BF16 original.
- Extracción de información de documentos largos con contexto visual: pipelines de investigación que requieran resumir o extraer datos de PDFs con gráficos, donde el contexto de 1M tokens evita la fragmentación en trozos.
- Evaluación de cuantización de precisión mixta: útil para medir la degradación de calidad al mantener routers en FP32 y expertos en 4 bits, comparando contra el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 15,7 GiB de almacenamiento de pesos; se recomienda al menos 20-24 GB de memoria disponible para inferencia con overhead de activaciones y caché KV.
- Hardware objetivo: Apple Silicon con MLX (requiere oMLX 0.8.1 o superior); no está pensado para GPUs NVIDIA ni CUDA.
- Cabe en equipos con memoria unificada de 32 GB (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max); en 24 GB es ajustado y depende de la longitud de contexto.
- Despliegue: exclusivamente mediante oMLX 0.8.1 o superior; no compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX y la cuantización NVFP4/afín mixta.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa con DSpark debería reducir la latencia frente a generación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ4e-mtp (esta ficha) | 26,4B | 3,4B | 1M | Apache 2.0 | MLX safetensors, 4,915 bits/peso |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | 3,4B | 1M | Apache 2.0 | Safetensors BF16 |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre benchmarks ni sobre otros modelos comparables en la documentación proporcionada, por lo que la comparación se limita al modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.1 o superior: no funciona con otras herramientas de inferencia, lo que limita el despliegue a entornos Apple Silicon.
- Cuantización agresiva en los expertos (4 bits): puede producir degradación de calidad frente al modelo base BF16, especialmente en tareas de razonamiento fino o código; no se han publicado evaluaciones comparativas.
- Riesgo de alucinación inherente a los modelos de lenguaje; el contexto de 1M tokens no elimina este riesgo y puede amplificar la confusión si el contexto contiene información contradictoria.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas sin evaluación previa.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El checkpoint tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-04); se trata de una publicación muy reciente sin validación comunitaria.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de uso comercial en producción.
- El borrador DSpark se mantiene en BF16 y ocupa 0,592 GiB adicionales; su inclusión es necesaria para la decodificación especulativa, pero puede omitirse si no se usa MTP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thoddnn/Inkling-2-Mini-oQ4e-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
