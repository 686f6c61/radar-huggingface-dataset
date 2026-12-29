# omeryildizce/Necosy-Bilge-Embedding-1B-GGUF

## Resumen

Necosy-Bilge-Embedding-1B-GGUF es una conversión independiente a formato GGUF del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado por TÜBİTAK BİLGEM. Se trata de un modelo de 1.268.058.144 parámetros (aproximadamente 1,27 mil millones) orientado a la extracción de características y a la similitud semántica de frases, con soporte para turco e inglés. Su función principal es generar representaciones vectoriales de 2048 dimensiones que permiten la búsqueda semántica sobre documentos: localizar pasajes relevantes aunque las palabras de la consulta no aparezcan literalmente en el texto.

La relevancia de esta versión radica en que permite ejecutar la búsqueda semántica de forma completamente offline en hardware de consumo, sin necesidad de enviar documentos a un servidor. Al estar cuantizado en GGUF, el modelo puede ejecutarse con llama.cpp en CPU o GPU, con tamaños de archivo que van desde 831,92 MB (Q4_K_M) hasta 1353,12 MB (Q8_0). Se publica bajo la licencia bilge-community-1.0 y está pensado para casos de uso de recuperación de información (RAG) en entornos con requisitos de privacidad o sin conectividad.

Cabe destacar que este repositorio no tiene relación de asociación con TÜBİTAK ni con BİLGEM, y que estas versiones no son productos oficiales de dichas instituciones, según indica el propio autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de embeddings; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.268.058.144 (aproximadamente 1,27 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (los ejemplos de uso emplean `-c 512`, sin especificar el máximo del modelo) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0; también se mencionan variantes MLX 4bit y MLX 8bit en las pruebas del autor |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base BILGEM-AI/Bilge-embedding-1B, ni sobre el volumen de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de RLHF o DPO. Lo que sí se especifica es que el modelo produce vectores de 2048 números por entrada y que, en los ejemplos de uso, se aplica pooling de tipo media (`--pooling mean`) con un separador de embedding personalizado (`<#sep#>`) para procesar consultas de dos líneas como una única entrada.

Esta versión GGUF es una cuantización del modelo original, realizada de forma independiente por el autor del repositorio (omeryildizce). El proceso de conversión preserva la forma en que el modelo original procesa el texto, según señala la model card. El autor advierte de que llama.cpp puede emitir una advertencia relacionada con el último token (SEP/EOS) durante la ejecución, lo cual es esperado y no indica un fallo.

## Capacidades

- Generación de embeddings de 2048 dimensiones para similitud semántica y extracción de características.
- Búsqueda semántica sobre documentos: localiza pasajes relevantes aunque la consulta no comparta términos literales con el texto (por ejemplo, relacionar "¿cuánto sube el alquiler?" con una cláusula sobre incremento según el IPC).
- Soporte multilingüe limitado a turco e inglés.
- Ejecución offline en el dispositivo mediante llama.cpp, sin envío de documentos a servidores externos.
- Integración en pipelines de recuperación aumentada por generación (RAG): el modelo vectoriza fragmentos de documentos y consultas, y la aplicación compara vectores para ordenar resultados por proximidad.
- No incluye capacidades de generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es un modelo exclusivamente de embeddings.
- El modelo no abre PDF, no localiza números de página ni redacta respuestas por sí mismo; esas funciones corresponden a la aplicación que lo integra.

## Casos de uso

- Búsqueda semántica en contratos y documentación legal: el modelo permite recuperar cláusulas relevantes aunque la consulta use un vocabulario distinto al del contrato, lo que resulta útil para localizar condiciones de alquiler, penalizaciones o plazos sin conocer la redacción exacta.
- Asistentes de consulta documental offline: al ejecutarse con llama.cpp en CPU o GPU de consumo, permite construir herramientas que respondan preguntas sobre manuales o normativas sin conexión a internet y sin enviar datos sensibles a terceros.
- Sistemas RAG con requisitos de privacidad: en entornos sanitarios, legales o administrativos donde los documentos no pueden salir de la organización, los vectores se generan localmente y la búsqueda se realiza en la propia infraestructura.
- Indexación y recuperación de conocimiento interno en turco: para organizaciones que gestionan documentación mayoritariamente en turco, el modelo ofrece similitud semántica nativa en ese idioma con un tamaño de 1,27 mil millones de parámetros, adecuado para equipos modestos.
- Clasificación y agrupación de textos por similitud: los vectores de 2048 dimensiones pueden alimentar tareas de clustering de documentos, detección de duplicados o recomendación de contenido relacionado.
- Filtrado y enrutamiento de consultas en pipelines de CI/CD de datos: el modelo puede ayudar a decidir qué fragmento de documentación técnica es relevante para una consulta o incidencia, integrado en flujos automatizados de soporte a desarrolladores.
- Prototipado rápido en portátiles: la versión Q4_K_M (831,92 MB) permite levantar una demostración funcional de búsqueda semántica en un portátil sin GPU dedicada, usando únicamente el comando `llama-embedding`.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 200 preguntas (160 con respuesta y 40 sin respuesta) en 180 páginas de 30 documentos ficticios, combinando búsqueda léxica y vectorial mediante RRF. Los resultados por versión son los siguientes:

| Versión | Primero en la lista | En los 5 primeros | MRR | Falso emparejamiento |
|---|---:|---:|---:|---:|
| Q4_K_M | 116/160 | 145/160 | 0,7906 | 6/40 |
| Q5_K_M | 115/160 | 145/160 | 0,7905 | 6/40 |
| Q6_K | 114/160 | 143/160 | 0,7842 | 5/40 |
| Q8_0 | 113/160 | 143/160 | 0,7799 | 5/40 |
| MLX 4bit | 110/160 | 143/160 | 0,7687 | 5/40 |
| MLX 8bit | 113/160 | 143/160 | 0,7793 | 5/40 |

Además se menciona una prueba de desarrollo con 300 preguntas (240 con respuesta y 60 sin respuesta) sobre los mismos 30 documentos y 180 páginas, con fragmentos de hasta 500 caracteres y dos frases, aunque la model card no incluye la tabla completa de resultados para esa prueba. No se dispone de resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, ya que se trata de un modelo de embeddings y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del archivo GGUF varía entre 831,92 MB (Q4_K_M) y 1353,12 MB (Q8_0), y el autor advierte de que el tamaño del archivo no es igual a la memoria necesaria en ejecución.
- GPU recomendadas: no disponible. Los ejemplos de la model card emplean CPU (`--device none --ngl 0`), lo que indica que el modelo está pensado para ejecutarse sin GPU dedicada.
- Cabe en GPU de consumo: sí, por tamaño (por debajo de 1,4 GB en pesos), aunque no se publican requisitos de memoria mínimos ni pruebas específicas en tarjetas como RTX 4090.
- Opciones de despliegue: llama.cpp mediante el comando `llama-embedding`; también se mencionan variantes MLX (4bit y 8bit) para entornos Apple. No se indica soporte para vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible. Los ejemplos usan ventana de contexto de 512 (`-c 512 -b 512 -ub 512`) para procesar consultas y fragmentos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Necosy-Bilge-Embedding-1B-GGUF | 1,27 mil millones | No disponible | tr, en | bilge-community-1.0 | GGUF para llama.cpp, MLX mencionado |
| BILGEM-AI/Bilge-embedding-1B | No disponible en la información proporcionada | No disponible | tr, en | bilge-community-1.0 | Modelo base en Hugging Face (relación quantized) |
| Alternativas de embeddings multilingües | No disponible | No disponible | No disponible | No disponible | No disponible |

Únicamente se dispone de datos detallados del modelo base BILGEM-AI/Bilge-embedding-1B (origen de esta cuantización) y de las propias versiones cuantizadas del mismo. No hay información en la documentación proporcionada sobre modelos comparables de otros desarrolladores, por lo que no se presentan cifras de terceros.

## Limitaciones y advertencias

- El modelo es exclusivamente de embeddings: no genera texto, no responde preguntas y no localiza páginas ni documentos por sí mismo.
- El rendimiento reportado (MRR 0,7906 para Q4_K_M) procede de una evaluación propia sobre 30 documentos ficticios; el autor advierte de que en documentos reales los resultados pueden variar y recomienda verificar números y fechas en la página de origen.
- Riesgo de falso emparejamiento: en la prueba con 40 preguntas sin respuesta, entre 5 y 6 casos devolvieron un resultado incorrecto según la versión.
- Soporte idiomático limitado a turco e inglés; no se garantiza el rendimiento en otros idiomas.
- La licencia bilge-community-1.0 incluye condiciones específicas; el enlace a la licencia es https://bilge.gov.tr/license y debe revisarse antes de cualquier uso comercial.
- Esta conversión GGUF es independiente y no cuenta con el respaldo de TÜBİTAK ni BİLGEM; no es un producto oficial.
- Para documentos escaneados es necesario aplicar un paso previo de OCR.
- No se recomienda mezclar versiones (por ejemplo, Q4_K_M para consultas y Q8_0 para documentos): si se cambia de versión, hay que regenerar los vectores de los documentos.
- La longitud máxima de contexto no está documentada; los ejemplos emplean ventanas de 512 tokens y fragmentos de hasta 500 caracteres.
- llama.cpp puede mostrar una advertencia relativa al token SEP/EOS durante la ejecución; el autor la considera esperada.

## Enlaces

- Hugging Face: https://huggingface.co/omeryildizce/Necosy-Bilge-Embedding-1B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia: https://bilge.gov.tr/license
- Sitio de Bilge: https://bilge.gov.tr
