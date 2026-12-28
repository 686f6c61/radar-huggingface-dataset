# rusting-studio/Kaze-T1-10M-A7M

## Resumen

Kaze-T1-10M-A7M (también referido en su model card como SparkV1 10M-A7M) es un modelo de lenguaje en inglés de escala ultrapequeña desarrollado por rusting-studio, entrenado desde cero en una única GPU RTX 3060 de 12 GB. Su objetivo es explorar cuánto rendimiento se puede alcanzar con un presupuesto de cómputo mínimo en conversaciones cortas en inglés: el modelo de chat declara 9,21 M de parámetros de transformer y 16,79 M de valores aprendidos en tablas n-gram, con aproximadamente 6,84 M de pesos activos por token.

La arquitectura combina seis bloques de transformer con "Mixture of Recursions" (dos bloques pueden ejecutarse hasta tres veces según compuertas aprendidas), "Mixture of Experts" (un experto compartido y dos de ocho enrutados por token en los bloques de bucle) y memoria n-gram con ocho tablas hash que aportan patrones de pares y ternas de tokens. El contexto declarado en los metadatos es de 32.768 posiciones y el tokenizador tiene 8.192 entradas.

Su relevancia radica en la comparación publicada: en una evaluación propia de 3.000 preguntas de opción múltiple, el modelo respondió correctamente el 40,3 % frente al 42,3 % de GPT-2 124M, con menos de una décima parte de los parámetros de transformer y ejecutándose en CPU mediante el runtime RustingStrata en Rust. Se distribuye en GGUF bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Mixture of Recursions (2 de 6 bloques con hasta 3 iteraciones), Mixture of Experts (1 experto compartido + 2 de 8 enrutados por token) y memoria n-gram (8 tablas hash) |
| Parametros totales | 25.991.608 valores aprendidos según metadatos del Hub (9,21 M de transformer + 16,79 M en tablas n-gram) |
| Parametros activos | ~6,84 M de pesos de transformer activos por token (contando cada bloque compartido una vez); el autor redondea a 7 M en la nomenclatura "A7M" |
| Longitud de contexto | 32.768 posiciones (metadatos del GGUF) |
| Tipos de cuantizacion | F32 (104,5 MB), F8 con valores E4M3FN escalados almacenados en tensores I8 (26,6 MB), Q6_K (23,3 MB), Q4_K (16,9 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el archivo incluye pesos, tokenizador, umbrales de enrutamiento, tablas n-gram y plantilla de conversación) |

## Arquitectura y entrenamiento

El modelo está construido sobre seis bloques de transformer con tres mecanismos diferenciados. Por un lado, el "Mixture of Recursions": dos bloques pueden ejecutarse hasta tres veces por token, y compuertas aprendidas deciden qué tokens continúan la recursión. Por otro, el "Mixture of Experts" dentro de esos bloques de bucle, con un experto compartido y dos de ocho expertos enrutados seleccionados por token. Finalmente, la memoria: atención local, atención latente global y estado recurrente procesan la conversación, mientras ocho tablas hash proporcionan patrones aprendidos de pares y ternas de tokens (cada token lee 128 entradas de esas tablas). El tokenizador tiene 8.192 entradas.

El entrenamiento se realizó íntegramente desde cero en una RTX 3060 de 12 GB. El preentrenamiento cubrió 2.280 millones de posiciones de token en 556.201 actualizaciones con ventanas de 512 tokens. Los primeros 500 millones de posiciones se repartieron a partes iguales entre código Rust e inglés de FineWeb-Edu; después se mezcló FineWeb-Edu, Cosmopedia v2 y más código Rust. Para el ajuste conversacional se eliminó la cabeza auxiliar de predicción y se congelaron las tablas n-gram, entrenando sobre respuestas del asistente, con ranking de respuestas plausibles a preguntas de ciencias y práctica de aritmética y correcciones. El código de entrenamiento en Rust está disponible en el repositorio SparkTraining, aunque los datasets originales no se incluyen.

## Capacidades

- Generación de texto en inglés orientada a conversaciones cortas.
- Capacidad de selección de respuesta en preguntas de opción múltiple mediante suma de log-probabilidades (protocolo zero-shot empleado en la evaluación del autor).
- Razonamiento limitado de ciencias y aritmética básica, potenciado durante el ajuste conversacional.
- Selección experta dinámica y cómputo adaptativo por token mediante recursión condicionada por compuertas aprendidas.
- Memoria de patrones de corto alcance mediante tablas n-gram de pares y ternas de tokens.
- Soporte de plantilla de conversación incluida en el propio archivo GGUF.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentación educativa en arquitecturas MoE con recursión condicional: el modelo es lo bastante pequeño (16,9 MB en Q4_K) para que un investigador o estudiante inspeccione y modifique el código de inferencia en Rust y observe el efecto de las compuertas de recursión y del enrutado de expertos en un CPU.
- Evaluación de runtimes GGUF propios: sirve como banco de pruebas para desarrolladores que implementan cargadores GGUF o runtime de inferencia en Rust, por su formato compacto y su metadato de 32.768 posiciones.
- Despliegue en entornos sin GPU para demostraciones de chat en inglés: con 16,9 MB en Q4_K y ejecución en CPU con RustingStrata, puede empotrarse en dispositivos de recursos muy limitados para tener una demo conversacional funcional.
- Pruebas de pipelines de cuantización y conversión: el autor publica cuatro formatos (F32, F8, Q6_K, Q4_K) que permiten comparar tamaño, comprobaciones de generación y precisión en un mismo modelo sin necesidad de GPU.
- Investigación sobre mezcla de código y lenguaje natural: el preentrenamiento alternó Rust y texto en inglés, por lo que puede usarse como caso de estudio de interiorización temprana de sintaxis de código en modelos de escala mínima.
- Generación de texto de bajo coste en inglés para clasificación o selección entre opciones: el runner del autor elige la respuesta con mayor log-probabilidad, uso aplicable a encuestas simples o filtrados de opciones fijas en pipelines internos.

## Benchmarks y rendimiento

Evaluación del autor sobre 3.000 preguntas de opción múltiple (500 por tarea, mismos prompts zero-shot, selección por suma de log-probabilidad). La adivinanza uniforme promedio es del 37,5 %.

| Modelo | Parámetros transformer | Precisión media | Cómputo de preentrenamiento (PFLOP) |
|---|---|---|---|
| SparkV1 Chat (Kaze-T1-10M-A7M) | 9,21 M | 40,3 % | 104,5 |
| FineWeb 10M Base | 10,10 M | 35,5 % | 12,1 |
| Pythia 14M | 14,07 M | 36,4 % | 13.700 |
| Pythia 31M | 30,49 M | 38,1 % | 31.700 |
| Pythia 70M | 70,43 M | 40,1 % | 80.400 |
| GPT-2 | 124,44 M | 42,3 % | no disponible |
| SmolLM2 135M | 134,52 M | 49,3 % | 1.610.000 |
| SmolLM2 135M Instruct | 134,52 M | 44,0 % | 1.610.000 |
| LFM2-350M | 354,48 M | 40,6 % | 21.300.000 |
| Qwen2.5 0.5B Instruct | 494,03 M | 52,4 % | no disponible |

Desglose de SparkV1 por tarea:

| Tarea | Precisión |
|---|---|
| ARC-Easy | 34,2 % |
| OpenBookQA | 18,4 % |
| PIQA | 55,2 % |
| HellaSwag | 24,8 % |
| WinoGrande | 50,8 % |
| BoolQ | 58,4 % |

El autor ha declarado que las comparativas solo cubren el preentrenamiento en el cómputo y que la precisión refleja el checkpoint final de cada modelo. Las cifras de los formatos F8, Q6_K y Q4_K no tienen precisión verificada.

## Requisitos de hardware

- Inferencia en CPU: el modelo está publicado en GGUF y el runtime propio de rust-studio (RustingStrata) ejecuta desde CPU sin GPU.
- Tamaños de archivo: F32 104,5 MB; F8 26,6 MB; Q6_K 23,3 MB; Q4_K 16,9 MB. La VRAM o RAM necesaria es, por tanto, de unos 17 a 105 MB para los pesos, más el estado de las tablas n-gram y las cachés (no cuantificados de forma explícita en la información disponible).
- Cualquier GPU de consumo, incluida una RTX 3060 de 12 GB o mucho menor, puede alojar el modelo completo sin cuantizar.
- No se proporcionan cifras de latencia ni de throughput en tokens por segundo en la información disponible.
- Opciones de despliegue declaradas: RustingStrata con el comando `rustingstrata chat --model <archivo> --temp 0`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; es necesario un build de RustingStrata que acepte el metadato de 32.768 posiciones.
- Una build antigua de RustingStrata rechazará el modelo si no admite ese contexto; el autor indica construir desde la rama main actual.

## Comparativa con modelos similares

| Modelo | Parámetros transformer | Contexto | Precisión media (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaze-T1-10M-A7M (SparkV1 Chat) | 9,21 M | 32.768 | 40,3 % | Apache 2.0 | GGUF en HF, runtime Rust |
| FineWeb 10M Base | 10,10 M | no disponible | 35,5 % | no disponible | no disponible en la información |
| Pythia 14M | 14,07 M | no disponible | 36,4 % | no disponible | no disponible en la información |
| GPT-2 | 124,44 M | 1.024 (histórico) | 42,3 % | no disponible en la información | no disponible en la información |
| LFM2-350M | 354,48 M | no disponible | 40,6 % | no disponible | no disponible en la información |

Nota del autor: frente a LFM2-350M la diferencia global de 0,27 puntos porcentuales (40,3 % frente a 40,57 %) no constituye una ventaja clara; en las 870 preguntas donde solo acertó uno de los dos modelos, Spark acertó 431 y LFM2 439.

## Limitaciones y advertencias

- Idioma: soporta únicamente inglés; no hay evaluación ni garantías en castellano u otros idiomas.
- Tamaño mínimo: con 9,21 M de parámetros de transformer el conocimiento factual y la coherencia en conversación abierta son muy limitados; el propio autor señala que los resultados "dicen poco sobre chat abierto".
- Riesgo de alucinación alto por escala y por entrenamiento reducido (2.280 millones de posiciones de token).
- Contaminación posible del benchmark: el modelo vio ejemplos de entrenamiento de las mismas familias de benchmarks evaluados; aunque el autor filtró solapamientos, la exposición previa sigue siendo posible y además se inspeccionaron las muestras públicas durante el desarrollo.
- La comparativa de benchmarks es una evaluación propia no revisada por pares, con prompts diseñados por el autor y selección de respuesta por log-probabilidad, no una generación libre.
- Los formatos cuantizados (F8, Q6_K, Q4_K) no tienen precisión de benchmark verificada; solo superaron comprobaciones de conversión y generación. Para reproducir los resultados hay que usar el archivo F32.
- Compatibilidad de runtime: builds antiguas de RustingStrata pueden rechazar el modelo por el metadato de 32.768 posiciones.
- Inconsistencia de nomenclatura: los pesos son anteriores al cambio de nombre de Spark a Kaze, por lo que el modelo puede presentarse como Kaze en las respuestas.
- Licencia Apache 2.0: permite uso comercial, pero incluye cláusulas estándar de atribución y de preservación de avisos; no se han encontrado restricciones adicionales en la información disponible.
- Los datasets originales de entrenamiento no se distribuyen, lo que dificulta auditar la composición exacta de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusting-studio/Kaze-T1-10M-A7M
- GGUF F32 (104,5 MB): https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F32.gguf?download=true
- GGUF F8 (26,6 MB): https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F8.gguf?download=true
- GGUF Q6_K (23,3 MB): https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q6_K.gguf?download=true
- GGUF Q4_K (16,9 MB): https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q4_K.gguf?download=true
- Repositorio del runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Repositorio de entrenamiento SparkTraining: https://github.com/RustingStudio/SparkTraining
- Guía de entrenamiento del modelo de 10M: https://github.com/RustingStudio/SparkTraining/tree/main/models/spark-v1-10m
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2001.08361
