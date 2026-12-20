# r0b0tlab/NemoChonk-Nano-95B-A7B-Preview-EXL3-5.06bpw-SAGE-REXL3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-EXL3-5.06bpw-SAGE-REXL3 es una cuantización en formato EXL3 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview de Mistral, realizada por el usuario r0b0tlab con el cuantizador REXL3. El modelo base es un transformer de mezcla de expertos (MoE) con 95.000 millones de parámetros nominales y aproximadamente 7.000 millones activos por token, diseñado para generación de texto y razonamiento. La versión cuantizada reduce el peso medio a 5,06 bits por peso (bpw) mediante el método propietario SAGE, no publicado, y está empaquetada para servirse con el runtime REXL3 en una única NVIDIA DGX Spark (GB10).

La relevancia de esta ficha radica en que demuestra una compresión agresiva de un MoE de gran tamaño manteniendo una divergencia muy baja respecto al modelo original: KL de 0,0063 y una coincidencia top-1 del 95,5% en las filas evaluadas. El repositorio ocupa 67,2 GB en disco y los pesos se distribuyen en shards safetensors con un `config.json` que incluye el bloque `quantization_config`. La licencia es la Mistral 5 Ecosystem Open-Weight License, con condiciones específicas para negocios de Model-as-a-Service y organizaciones por encima de un umbral de ingresos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con atención dispersa y mixers recurrentes; incluye bloque de predicción multi-token como drafter |
| Parametros totales | 95B nominales (33.581.428.447 parámetros en los pesos del Hub) |
| Parametros activos | A7B (aproximadamente 7B activos por token) |
| Longitud de contexto | 262.144 tokens (ventana del runtime REXL3 en GB10); atención dispersa que selecciona 2.048 posiciones previas por token |
| Tipos de cuantizacion | EXL3 trellis con precisión mixta SAGE: 5 bits en expertos enrutados, 6 bits en expertos compartidos y capas densas, 8 bits en proyecciones latentes de expertos y cabeza de salida; embeddings, normas, routers, indexador de atención dispersa y torre de visión sin cuantizar |
| Idiomas soportados | No disponible en los metadatos; la calibración incluye inglés, chino y texto multilingüe |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con licencia comercial separada para MaaS y organizaciones por encima del umbral de ingresos) |
| Formato de pesos | Safetensors en formato EXL3 (shards de 67,18 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 28 capas MoE y 512 expertos enrutados por capa, además de un bloque de predicción multi-token con otros 512 expertos. Incorpora mixers recurrentes y de atención dispersa, un indexador de atención dispersa que selecciona 2.048 posiciones previas por token, y una torre de visión que se almacena pero no se sirve en el runtime de solo texto. Los expertos enrutados operan en un espacio latente de 768 dimensiones, con proyecciones de entrada y salida cuantizadas a 8 bits.

La cuantización se realizó con el cuantizador REXL3 y el método SAGE de precisión mixta, no publicado. La calibración utilizó aproximadamente 1,0 millón de tokens (415 filas de hasta 32.768 tokens) de texto enciclopédico en inglés, chino y multilingüe, libros, código, matemáticas, texto estructurado y JSON, y conversaciones de chat y uso de herramientas renderizadas con el formato `tekken.json` del propio modelo en sus tres niveles de esfuerzo de razonamiento. No se realizó fine-tuning: los pesos cuantizados aproximan los pesos originales. El bloque de predicción multi-token se emplea como drafter para decodificación especulativa en el runtime REXL3.

## Capacidades

- Generación de texto en inglés, chino y multilingüe (según la composición de calibración; los idiomas oficiales no están listados en los metadatos).
- Razonamiento con tres niveles de esfuerzo configurables mediante el formato de chat `tekken.json`.
- Uso de herramientas y conversaciones multi-turno, con filas de evaluación específicas de tool-use.
- Decodificación especulativa mediante el bloque de predicción multi-token como drafter.
- Atención dispersa con selección de 2.048 posiciones previas por token, pensada para ventanas de hasta 262.144 tokens.
- Capacidad de visión presente en los pesos (torre de visión almacenada), pero no servida por el runtime de solo texto.
- No se dispone de información sobre soporte de agentes multi-paso más allá de lo indicado en la calibración (conversaciones de chat y tool-use).

## Casos de uso

- Servicio de generación de texto de largo contexto en una única DGX Spark (GB10): el pack está empaquetado para el runtime REXL3 con ventana de 262.144 tokens, lo que permite procesar documentos extensos o conversaciones largas en hardware de un solo nodo.
- Asistentes de chat con uso de herramientas: la calibración incluye conversaciones de tool-use y el modelo base soporta function calling; el pack puede integrarse en flujos de atención al cliente o automatización de tareas con llamadas a APIs.
- Razonamiento con esfuerzo configurable: los tres niveles de esfuerzo de razonamiento del formato `tekken.json` permiten ajustar el coste computacional según la tarea, desde respuestas rápidas hasta cadenas de razonamiento largas.
- Generación de código y matemáticas: la calibración cubre código, matemáticas y texto estructurado, lo que hace al pack adecuado para asistencia de programación y resolución de problemas numéricos.
- Procesamiento de datos estructurados y JSON: la calibración incluye JSON y texto estructurado, útil para extracción de información y generación de respuestas en formatos parseables.
- Despliegue en entornos con restricciones de memoria: al ocupar 67,18 GB en disco con 5,06 bpw, el pack reduce los requisitos de VRAM frente al modelo original y permite servir un MoE de 95B en una GPU con memoria unificada de clase GB10.
- Evaluación y benchmarking de cuantizaciones: el pack incluye métricas de divergencia (KL y coincidencia top-1) frente al modelo original, útil como referencia para estudiar el impacto de la cuantización EXL3 en MoE.

## Benchmarks y rendimiento

La model card proporciona métricas de divergencia respecto al modelo original en 6 filas de 512 tokens (2.591 posiciones puntuadas), con intervalos de confianza del 95% obtenidos por bootstrap de 2.000 remuestreos:

| Comparación | KL | Coincidencia top-1 |
|---|---|---|
| Este pack vs referencia | 0,0063 [0,0038; 0,0083] | 95,5% |
| Este pack vs fuente en bf16 | 0,0063 [0,0035; 0,0092] | 95,3% |
| Fuente en bf16 vs referencia (sin cuantización) | 0,0063 [0,0033; 0,0096] | 95,2% |

El cambio en log-loss medio por token es de +0,0066 nats, con un intervalo que incluye cero. Las filas de más de 2.048 tokens, donde la atención dispersa selecciona 2.048 posiciones previas por token, no están incluidas en la evaluación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 67,18 GB en disco en shards safetensors; el runtime REXL3 está diseñado para una única NVIDIA DGX Spark (GB10) con memoria unificada.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el objetivo declarado del pack; no se especifican otras GPU en la información disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de 67,18 GB supera la VRAM de las GPU de consumo habituales (RTX 4090 con 24 GB), por lo que no cabe en ellas sin descarga a memoria del sistema.
- Opciones de despliegue: runtime REXL3 (rama de desarrollo, subcomando `nemochonk`), solo texto. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-EXL3-5.06bpw-SAGE-REXL3 | 95B totales, A7B activos | 262.144 tokens (runtime REXL3) | KL 0,0063 y 95,5% top-1 frente al original en 6 filas de 512 tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, runtime REXL3 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, A7B activos | No disponible | Modelo de referencia sin cuantizar | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Otras cuantizaciones EXL3 del mismo modelo base | 95B totales, A7B activos | Depende del runtime | No disponible | Mistral 5 Ecosystem Open-Weight License | No disponible en la información proporcionada |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La evaluación de divergencia cubre solo 6 filas de hasta 512 tokens; las filas de más de 2.048 tokens no están evaluadas, por lo que el comportamiento en contextos largos con atención dispersa no está verificado.
- El método de cuantización SAGE no está publicado, lo que impide reproducir la cuantización o auditar su diseño.
- El pack está diseñado exclusivamente para el runtime REXL3 en su rama de desarrollo; no se garantiza compatibilidad con otros motores de inferencia.
- La torre de visión está almacenada pero no se sirve en el runtime de solo texto, por lo que las capacidades multimodales no están disponibles en este pack.
- La licencia Mistral 5 Ecosystem Open-Weight License exige una licencia comercial separada para negocios de Model-as-a-Service y para organizaciones por encima de su umbral de ingresos.
- Los pesos cuantizados aproximan los pesos originales; las limitaciones y declaraciones de uso previsto de la model card del modelo base aplican a este derivado.
- Riesgo de alucinación y sesgos: no se proporciona información específica en la model card; aplican las limitaciones del modelo base.
- Los idiomas oficiales no están listados en los metadatos; la calibración incluye inglés, chino y texto multilingüe, pero no se garantiza cobertura de otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/r0b0tlab/NemoChonk-Nano-95B-A7B-Preview-EXL3-5.06bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime REXL3: https://github.com/REXL3/REXL3
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
