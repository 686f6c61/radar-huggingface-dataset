# redthing1/DeepSeek-V4.1-Flash-1214-EXL3-2.87bpw-Quantseekv3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.87bpw-Quantseekv3 es una cuantización de precisión mixta del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario redthing1 bajo el método Quantseek v3. El checkpoint reduce el peso original de 307,22 GB a 206,82 GB (un ahorro de 100,40 GB) manteniendo el pipeline image-text-to-text, la torre de visión, la cabeza de salida en BF16 exacta y las tres etapas de borrador DSpark calibradas.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con atención FP8 y expertos compartidos conservados sin pérdida. La cuantización combina MXFP4 para los expertos de las dos primeras capas y EXL3 para el resto, con un promedio de 2,874 bits por peso en los 543,58 mil millones de pesos enrutados. La ventana de contexto indicada en la model card es de 1.048.576 tokens, con instrucciones de usar la plantilla de chat de 1214, razonamiento alto o máximo, temperatura 1 y top-p 1.

Su relevancia radica en que permite desplegar un modelo de escala masiva con fidelidad medida frente al original: 96,58 % de coincidencia en el token top para todas las predicciones del asistente, 99,25 % en tokens de llamadas a herramientas y 99,63 % en elecciones de alta confianza en tareas de escritura y análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con atención FP8 y expertos compartidos; incluye torre de visión |
| Parametros totales | no disponible (pesos enrutados cuantizados: 543,58 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 (2,87 bpw promedio), MXFP4 en expertos de primeras capas, FP8 en atención y expertos compartidos, BF16 en cabeza de salida |
| Idiomas soportados | no disponibles (la model card menciona evaluación en inglés, chino y español) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención en FP8 y expertos compartidos. La cuantización Quantseek v3 se calibró sobre 3.662.660 tokens distribuidos en 28 proyectos, de los cuales 3.415.605 corresponden a razonamiento largo y uso de herramientas, y diez proyectos adicionales cubren escritura, explicación científica y análisis en inglés, chino y español. Se midieron 2.498 codificaciones alternativas para 2.084 expertos y un solver exacto de mochila múltiple asignó precisión a un presupuesto fijo de bytes según el error medido, la sensibilidad del enrutamiento aguas abajo y el tráfico de pesos de los expertos activos.

Los 768 expertos enrutados de las dos primeras capas conservan sus valores MXFP4 originales; en las 40 capas restantes, los 7.478 expertos MXFP4 originales reciben el 85,27 % del peso de enrutamiento en los siete proyectos técnicos. Los otros 7.882 expertos se codifican en EXL3, ajustando la proyección down a las activaciones producidas por las proyecciones gate y up cuantizadas; en 691 expertos tempranos, un coeficiente de seis bits por canal de salida predice parte de gate a partir de up, y los coeficientes caben dentro de las escalas FP16 existentes. El checkpoint incluye visión y las tres etapas de borrador DSpark calibradas, y requiere cargar los shards 47 y 48 de Engram del modelo original junto al checkpoint.

## Capacidades

- Generación de texto conversacional con plantilla de chat de 1214.
- Razonamiento de alto y máximo esfuerzo, con modo de pensamiento (etiquetas think).
- Uso de herramientas y llamadas a funciones, con fidelidad medida del 99,25 % en tokens de tool calls.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Procesamiento de contexto largo de hasta 1.048.576 tokens, con fidelidad del 97,23 % en tokens del asistente más allá de 128K.
- Razonamiento multi-paso y proyectos técnicos largos (estructuras de datos concurrentes, optimización SIMD, matemáticas combinatorias).
- Capacidades multilingües en inglés, chino y español según la evaluación de la model card.
- Decodificación especulativa mediante las tres etapas DSpark incluidas en el checkpoint.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener historiales extensos y documentación de producto sin truncar.
- Generación de código en producción: soporta tool calling con un 99,25 % de acuerdo en tokens de llamadas a herramientas, adecuado para integrarse en pipelines de CI/CD y asistentes de edición de código.
- Agentes autónomos de larga duración: las tres etapas DSpark y el razonamiento de alto esfuerzo permiten planificación multi-paso con contexto superior a 128K tokens.
- Análisis de documentos técnicos extensos: la ventana de 1M tokens y la fidelidad del 97,23 % más allá de 128K lo hacen apto para revisiones de especificaciones, auditorías de código y análisis de repositorios completos.
- Asistencia multimodal: el pipeline image-text-to-text permite describir imágenes, extraer información de capturas y responder preguntas sobre diagramas.
- Escritura y análisis multilingüe: la evaluación en inglés, chino y español con 99,63 % de acuerdo en elecciones de alta confianza respalda tareas de redacción técnica y análisis cuantitativo.
- Investigación matemática y algorítmica: la model card reporta fidelidad completa en problemas de optimización C++20 y conteo combinatorio con esfuerzo de razonamiento alto y máximo.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K), sino métricas de fidelidad de la cuantización frente al modelo original:

| Predicciones | Posiciones | Mismo token top | Solapamiento de probabilidad | KL (nats) |
|---|---:|---:|---:|---:|
| Todos los tokens del asistente | 911.574 | 96,58 % | 97,23 % | 0,007142 |
| Razonamiento | 626.127 | 95,42 % | 96,33 % | 0,009372 |
| Llamadas a herramientas | 284.690 | 99,25 % | 99,30 % | 0,002025 |
| Tokens del asistente más allá de 128K | 222.582 | 97,23 % | 97,69 % | 0,006026 |
| Llamadas a herramientas más allá de 128K | 101.439 | 98,89 % | 98,99 % | 0,002879 |

En 1.071.442 predicciones técnicas se preservan 620.805 de 620.807 elecciones de alta confianza; en 284.690 tokens de tool calls se preservan 259.990 de 259.991 elecciones de alta confianza. En 159.868 predicciones de programación y matemáticas independientes se preservan las 90.760 elecciones de alta confianza. En escritura y análisis (9.977 tokens de respuesta final) el acuerdo es de 95,15 % en token top y 99,63 % en alta confianza (8.151 de 8.181).

## Requisitos de hardware

- Tamaño del repositorio: 206,8 GB en safetensors, por lo que la inferencia requiere al menos ~207 GB de VRAM o memoria combinada CPU/GPU.
- No cabe en GPU de consumo individual (RTX 4090 con 24 GB, RTX 5090 con 32 GB) ni en configuraciones de dos tarjetas de consumo.
- Despliegue realista en nodos multi-GPU de centro de datos: H100 (80 GB) en configuración de 4 o más unidades, A100 80 GB en configuración equivalente, o sistemas con memoria unificada de gran capacidad.
- Requiere cargar además los shards 47 y 48 de Engram del modelo original DeepSeek-V4.1-Flash-1214.
- Opciones de despliegue: el método incluye un lector de referencia (quantseek_v3.py) que decodifica los formatos sin pérdida y expone códigos EXL3, escalas y coeficientes de gate; no se indica soporte nativo en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible (307,22 GB) | 1.048.576 | MIT | Referencia de fidelidad; sin cuantizar |
| DeepSeek-V4.1-Flash-1214-EXL3-2.87bpw-Quantseekv3 | no disponible (206,82 GB, 543,58B enrutados) | 1.048.576 | MIT | Cuantización EXL3/MXFP4 con fidelidad medida |
| Alternativas de cuantización del mismo base | no disponible | no disponible | no disponible | No se han publicado en la información disponible |

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible: 95,42 % de coincidencia en tokens de razonamiento y 96,58 % global, con divergencias concentradas en predicciones de baja confianza.
- El checkpoint no es autocontenido: requiere los shards 47 y 48 de Engram del modelo original para funcionar.
- El lector de referencia es un script Python; no se documenta integración con servidores de inferencia estándar, lo que puede dificultar el despliegue en producción.
- La model card no detalla sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas más allá de las lenguas evaluadas (inglés, chino, español).
- El tamaño de 206,8 GB exige infraestructura de centro de datos; no es viable en hardware de consumo.
- La licencia MIT permite uso comercial, pero el modelo base y los shards de Engram deben cumplir también su propia licencia.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, solo métricas de fidelidad frente al original.

## Enlaces

- Hugging Face: https://huggingface.co/redthing1/DeepSeek-V4.1-Flash-1214-EXL3-2.87bpw-Quantseekv3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Shard 47 de Engram: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/resolve/8108c1f477ea07125394e8be834696f6f9b13cfe/model-00047-of-00048.safetensors
- Shard 48 de Engram: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/resolve/8108c1f477ea07125394e8be834696f6f9b13cfe/model-00048-of-00048.safetensors
- Lector de referencia: quantseek_v3.py (incluido en el repositorio del checkpoint)
