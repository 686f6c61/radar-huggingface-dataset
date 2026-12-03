# Xylolabs/Spark-X2.6-4B-Base-GGUF

## Resumen

Spark-X2.6-4B-Base-GGUF es la colección de cuantizaciones GGUF del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs para su uso con llama.cpp. El modelo subyacente es un transformer de 4.112.079.360 parámetros (aproximadamente 4,1 mil millones), distribuido bajo licencia Apache 2.0 y orientado a generación de texto. Esta ficha cubre específicamente la versión cuantizada, que es la que se distribuye en este repositorio.

La relevancia de esta publicación reside en la escalera de cuantizaciones calibradas con imatrix que ofrece, desde Q2_K (1,79 GB) hasta Q8_0 (4,38 GB), con evaluaciones de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. Esto permite a los desarrolladores elegir el punto de compromiso entre tamaño, calidad y requisitos de memoria con datos objetivos, algo que no siempre está disponible en publicaciones de cuantizaciones.

El repositorio tiene un tamaño total de 26,3 GB, correspondiente a la suma de todos los ficheros de cuantización. El modelo base fue publicado por XHToken y esta versión cuantizada mantiene la licencia Apache 2.0 del original. La información disponible no detalla la composición del dataset de entrenamiento ni los idiomas soportados por el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parámetros totales | 4.112.079.360 (aproximadamente 4,1 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card de esta versión cuantizada no describe la arquitectura interna del modelo base XHToken/Spark-X2.6-4B-Base más allá de su naturaleza de transformer para generación de texto. No se especifican el número de capas, la dimensión de los embeddings, el tipo de atención ni si emplea alguna innovación como atención lineal o decodificación especulativa. Tampoco se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Lo que sí documenta esta publicación es el proceso de cuantización: las versiones GGUF han sido calibradas con imatrix (importance matrix), una técnica que pondera la importancia de cada peso durante la cuantización para preservar mejor la calidad en tasas de bits bajas. La evaluación se realizó midiendo la divergencia KL y el acuerdo top-1 frente a una referencia BF16 en dos conjuntos: WikiText-2 y prosa reservada (held-out prose). Los resultados muestran que Q8_0 alcanza un 98,44% de acuerdo top-1 en WikiText-2 y un 98,93% en held-out, mientras que Q2_K cae hasta el 73,60% y 72,89% respectivamente, lo que evidencia una degradación notable en las cuantizaciones más agresivas.

## Capacidades

- Generación de texto autoregresiva, según el pipeline declarado (text-generation).
- Conversación: la etiqueta "conversational" sugiere uso en diálogo, aunque la model card no detalla el formato de prompt ni si el modelo base está ajustado para instrucciones.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse mediante infraestructura de inferencia estándar.
- Ejecución con llama.cpp: todos los ficheros están en formato GGUF y se pueden ejecutar con `llama-cli -hf Xylolabs/Spark-X2.6-4B-Base-GGUF:Q4_K_M`.
- Contexto de hasta 32K tokens, según la tabla de hardware de la model card.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Despliegue en GPU de consumo: con Q4_K_M (2,60 GB) el modelo cabe holgadamente en tarjetas de 8-12 GB de VRAM, lo que permite ejecutar generación de texto en equipos domésticos sin GPU de datacenter. La calidad medida (91,21% de acuerdo top-1 en WikiText-2) es razonable para tareas no críticas.
- Prototipado rápido con llama.cpp: la invocación directa mediante `llama-cli -hf` permite probar el modelo en minutos sin gestionar descargas manuales ni configurar servidores, adecuado para validar ideas antes de invertir en infraestructura.
- Generación de texto en local para privacidad: al ejecutarse íntegramente en el dispositivo, es apto para procesar documentos sensibles sin enviarlos a APIs externas, siempre que se acepte la calidad de un modelo de 4B.
- Servicio de completado de texto en entornos con memoria limitada: la versión Q2_K (1,79 GB) permite desplegar el modelo en dispositivos con poca memoria, a costa de un acuerdo top-1 del 73,60%, aceptable solo para tareas tolerantes a errores.
- Evaluación comparativa de cuantizaciones: los datos de divergencia KL y top-1 publicados permiten a un equipo decidir qué cuantización usar según su presupuesto de memoria y su tolerancia a la degradación, sin necesidad de repetir las evaluaciones.
- Fine-tuning o experimentación sobre el modelo base: al estar el original en safetensors y bajo Apache 2.0, se puede ajustar el modelo base y luego cuantizar los resultados siguiendo el mismo enfoque, aunque esta ficha cubre solo los GGUF publicados.
- Procesamiento de documentos largos: con 32K tokens de contexto, puede resumir o extraer información de documentos de extensión media en una sola pasada, siempre que la calidad de un modelo de 4B sea suficiente para la tarea.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a la referencia BF16), no benchmarks de tareas como MMLU o HumanEval.

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,79 GB | 0,342462 | 73,60% | 0,327963 | 72,89% |
| Q3_K_M | 2,17 GB | 0,086883 | 86,20% | 0,073539 | 86,87% |
| IQ4_XS | 2,38 GB | 0,039405 | 90,56% | 0,031179 | 91,35% |
| Q4_K_S | 2,43 GB | 0,037025 | 90,67% | 0,031269 | 91,32% |
| Q4_K_M | 2,60 GB | 0,032443 | 91,21% | 0,026768 | 92,02% |
| Q5_K_M | 2,98 GB | 0,010625 | 94,84% | 0,007802 | 95,36% |
| Q6_K | 3,38 GB | 0,005166 | 96,63% | 0,002594 | 97,25% |
| Q8_0 | 4,38 GB | 0,001883 | 98,44% | 0,000674 | 98,93% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,79 GB (Q2_K) y 4,38 GB (Q8_0) solo para los pesos; hay que añadir la memoria para el contexto KV, que crece con la longitud de contexto hasta 32K.
- GPU recomendadas según la model card: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí, cualquier tarjeta con al menos 6-8 GB de VRAM puede ejecutar Q4_K_M o Q5_K_M con contexto moderado; Q8_0 requiere alrededor de 5-6 GB solo para pesos.
- Apple Silicon: la model card menciona Mac Studio M5 Max (128 GB) con Q8_0 y 32K de contexto.
- Opciones de despliegue: llama.cpp (soporte nativo del formato GGUF), y por extensión los servidores compatibles con GGUF como Ollama o llama-server. No se documenta soporte de vLLM o TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Spark-X2.6-4B-Base-GGUF | 4,1 B | 32K | Apache 2.0 | GGUF | Cuantizaciones calibradas con imatrix, con métricas KL publicadas |
| Modelos comparables de 4B | No disponible | No disponible | No disponible | No disponible | No se dispone de información sobre alternativas concretas en la documentación proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento de este modelo con alternativas de su categoría. La comparación objetiva solo es posible, con la información disponible, frente a su propia referencia BF16 mediante las métricas de fidelidad de cuantización.

## Limitaciones y advertencias

- Las cuantizaciones bajas degradan la calidad de forma significativa: Q2_K solo conserva un 73,60% de acuerdo top-1 con la referencia, lo que puede producir texto incoherente o errores frecuentes; no se recomienda para producción.
- No hay información sobre sesgos del modelo base; al ser un modelo de 4B sin documentación de alineación, es probable que reproduzca sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se documentan evaluaciones de veracidad.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera del inglés sin evaluación previa.
- La model card no especifica el formato de prompt ni si el modelo está ajustado para instrucciones; la etiqueta "conversational" no va acompañada de plantilla de chat documentada.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación por parte de la comunidad.
- El contexto de 32K está documentado en la tabla de hardware, pero no se detalla cómo se comporta la calidad en contextos largos ni si el modelo base fue entrenado con esa longitud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Repositorio de herramientas de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
