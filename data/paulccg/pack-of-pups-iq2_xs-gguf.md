# paulccg/Pack-of-Pups-IQ2_XS-GGUF

## Resumen

Pack of Pups IQ2_XS es una conversión cuantizada en formato GGUF del modelo Pack of Pups de Loyal AI, un modelo de mezcla de expertos (MoE) de 35B que combina una base Qwen4-35B-A3B de Alibaba Cloud con una tabla de consulta (lookup table) de 20.480 millones de entradas. La conversión la firmó el usuario paulccg y está pensada para ejecutarse en CPU Linux sin GPU mediante llama.cpp.

El modelo resuelve el problema de ejecutar localmente un MoE de tamaño medio-grande en máquinas con 16 GiB de RAM: la cuantización IQ2_XS Mix reparte los pesos en tres ficheros GGUF que suman 16,00 GB, frente a los 18,64 GB de la alternativa Q2_K, y el servidor llama.cpp alcanzó un pico de 11,48 GiB con seis peticiones cortas a 2K de contexto.

Es relevante como ejemplo práctico de cuantización agresiva de un MoE con componentes compartidos y tablas de consulta, y porque publica su metodología de evaluación y sus scripts de conversión. No obstante, se trata de una conversión independiente y no oficial, con licencia Apache 2.0 y capacidades verificadas muy limitadas (solo seis pruebas de chat, dos de ellas de function calling).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4-35B-A3B, más tabla de consulta de 20.480 millones de entradas |
| Parametros totales | 55.518.065.792 valores según los metadatos del Hub (35B de MoE + 20,48B de la tabla de consulta) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la evaluación se hizo a 2K de contexto; estimaciones de RAM calculadas hasta 128K) |
| Tipos de cuantizacion | IQ2_XS (proyecciones gate y up de expertos), IQ2_S (proyecciones down), PTQ1_0 (tabla de consulta), F32/Q4_K/Q5_K/Q6_K/Q8_0 (tokenizer, metadatos y pesos compartidos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), tres ficheros con rangos de 1,87 GB, 9,65 GB y 4,48 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un MoE Qwen4-35B-A3B de Alibaba Cloud al que Loyal AI añade 20,48 mil millones de entradas de tabla de consulta. El autor de la cuantización no informa del número de parámetros activos, de los tokens de entrenamiento ni de si hubo RLHF o DPO en el entrenamiento original. La conversión a GGUF descompone el modelo en tres partes: el tokenizer, los metadatos y los pesos compartidos (1,87 GB, con mezcla de F32, Q4_K, Q5_K, Q6_K y Q8_0); los expertos enrutados (9,65 GB, con proyecciones gate y up en IQ2_XS y down en IQ2_S); y la tabla de consulta (4,48 GB en PTQ1_0).

Sobre los detalles técnicos de la conversión, el autor afirma haber invertido la tabla de consulta y reproducido los SHA-256 de los 128 ficheros originales de búsqueda. Se reconoce explícitamente que la conversión de los expertos y de los pesos compartidos pierde precisión. El autor proporciona un fichero de auditoría que cubre todas las filas de la tabla de consulta y muestras del resto de pesos. No se ha publicado información sobre decodificación especulativa, atención lineal ni otras innovaciones de inferencia.

## Capacidades

- Generación de texto conversacional con plantilla de chat, aunque el README recomienda desactivar el razonamiento (`--reasoning off` y `enable_thinking: false`).
- Function calling: en la evaluación se ejecutaron dos llamadas a funciones, aunque el propio autor aclara que ninguna función se llegó a ejecutar realmente.
- Formato JSON y copia literal de texto: verificados dentro de las seis pruebas de chat.
- Aritmética: verificada en el conjunto de pruebas publicado.
- Capacidades multilingües: solo se probó francés; no hay lista oficial de idiomas soportados.
- Capacidades de agente y razonamiento multi-paso: no verificadas en la información disponible.
- Visión, audio y decodificación especulativa MTP: explícitamente no probadas por el autor.
- Contexto largo: no se ha validado generación a contexto largo; las pruebas se limitaron a 2K.

## Casos de uso

- Ejecución local en CPU sin GPU: el modelo está diseñado para correr con llama.cpp en un equipo de 16 GiB de RAM, siguiendo los parámetros del README (por ejemplo `-ngl 0 -t 4 -tb 4 -fa on -b 512 -ub 128 -c 2048`). Es adecuado para entornos donde no hay GPU disponible.
- Asistentes conversacionales de contexto corto: con 2K de contexto probados y un pico de 11,48 GiB, puede usarse para chat breve con usuarios únicos en una máquina de escritorio o servidor de laboratorio.
- Prototipos de function calling: al haberse verificado dos llamadas a funciones en las pruebas del autor, sirve para experimentar con tool calling en local antes de pasar a un modelo mayor.
- Investigación sobre cuantización de MoE: los ficheros de auditoría, el código de conversión y los planes de memoria permiten estudiar el efecto de IQ2_XS, IQ2_S y PTQ1_0 sobre la perplejidad y la distribución de probabilidades.
- Validación de pipelines de llama.cpp: el repositorio incluye comandos reproducibles y sumas SHA-256, lo que lo hace útil como caso de prueba para verificar builds de llama.cpp y despliegues offline.
- Educación y análisis de modelos: el anteproyecto de evaluación y los resultados por pasaje permiten ilustrar cómo se mide la divergencia KL y la perplejidad entre cuantizaciones.
- Despliegue en servidores con recursos muy limitados: la opción de cargar la tabla de consulta de 4,17 GiB página a página reduce el uso de RAM, aunque el README advierte de que las lecturas repetidas desde un disco lento pueden detener la generación.

## Benchmarks y rendimiento

El autor compara IQ2_XS Mix con la cuantización Q2_K de Hugme06 sobre 16 pasajes de WikiText-2, con 256 tokens siguientes por pasaje (4.096 predicciones en total):

| Test | IQ2_XS Mix | Q2_K |
|---|---|---|
| Descarga | 16,00 GB | 18,64 GB |
| Pico de RAM del servidor en las comprobaciones de chat | 11,48 GiB | 13,63 GiB |
| Comprobaciones de chat superadas | 6 / 6 | 6 / 6 |
| Perplejidad en las mismas 4.096 predicciones | 10,62 | 10,78 |
| Pasajes con menor pérdida | 9 / 16 | 7 / 16 |
| Elecciones principales correctas | 2.068 | 2.079 |

El ratio de perplejidad fue de 0,9852 en el conjunto y osciló entre 0,854 y 1,089 por pasaje. La primera opción cambió en 957 de las 4.096 predicciones, y la divergencia KL media fue de 0,3015 nats en un sentido y 0,3042 en el otro. El propio autor advierte de que estos resultados no aíslan el efecto de un cuantizador concreto ni permiten predecir la calidad general de chat.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no se han publicado pruebas en GPU; las cifras existentes son de RAM de CPU.
- RAM estimada en CPU según los planes del autor (F16 de caché): 15,03 GiB a 2K, 15,18 GiB a 8K, 15,77 GiB a 32K y 18,18 GiB a 128K. Estas cifras incluyen la tabla de consulta completa (4,17 GiB) y excluyen el sistema operativo, otras aplicaciones y el overhead del runtime.
- Memoria medida: pico de 11,48 GiB del proceso servidor con seis peticiones cortas a 2K de contexto.
- Equipo objetivo: ordenador de 16 GiB de RAM; con 2 GiB reservados y 8K de contexto caben unos 3 GiB de la tabla de consulta de 4,17 GiB, y el sistema operativo decide qué páginas permanecen en memoria.
- GPU recomendadas: no disponible; el README indica explícitamente `-ngl 0` y el autor no ha probado GPU ni móviles.
- Cabe en GPU consumer: no disponible para este formato GGUF IQ2_XS de 16 GB; no hay pruebas con RTX 4090 ni similares.
- Opciones de despliegue: llama.cpp (probado con la build b13638 y `llama-server`), más Hugging Face CLI para la descarga y verificación de checksums.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pack of Pups IQ2_XS Mix (este repositorio) | 55,5B totales (35B MoE + 20,48B de tabla de consulta) | No disponible (evaluado a 2K) | GGUF, 16,00 GB | Apache 2.0 | Hugging Face (paulccg) |
| Pack of Pups Q2_K (Hugme06) | 55,5B totales | No disponible | GGUF, 18,64 GB | Apache 2.0 | Hugging Face (Hugme06) |
| Pack of Pups original (Loyal AI) | 55,5B totales | No disponible | No disponible | Apache 2.0 | Hugging Face (LoyalAI) |
| Qwen4-35B-A3B (Alibaba Cloud, modelo base) | 35B | No disponible | No disponible | Apache 2.0 | Hugging Face (Alibaba Cloud) |

En la comparación directa con Q2_K, IQ2_XS Mix ocupa 2,64 GB menos, usa 2,15 GiB menos de pico de RAM y tiene una perplejidad ligeramente inferior (10,62 frente a 10,78), aunque acierta menos veces en la primera opción (2.068 frente a 2.079). La tabla de consulta representa 4,48 GB de los tres ficheros y 4,17 GiB en memoria.

## Limitaciones y advertencias

- Conversión no oficial: el autor es un usuario independiente, no Loyal AI ni Alibaba Cloud, y el README incluye un aviso de cambios respecto al modelo original.
- Evaluación muy reducida: solo seis pruebas de chat (dos con function calling), 16 pasajes de WikiText-2 y ninguna capacidad de visión, MTP, GPU, móvil o contexto largo probada.
- Riesgo de alucinación: no hay evaluación de alucinación ni de robustez conversacional; las pruebas no miden calidad general de chat.
- Pérdida de precisión: el autor reconoce que la conversión de los expertos y de los pesos compartidos pierde precisión, y la cuantización IQ2_XS es de bit ancho muy bajo.
- Contexto: la ventana real no está verificada; a 128K la estimación de RAM sube a 18,18 GiB y supera un equipo de 16 GiB.
- Memoria escasa: en equipos de 16 GiB la tabla de consulta se carga bajo demanda y las lecturas repetidas desde disco lento pueden detener la generación.
- Idiomas: no hay lista de idiomas soportados; solo se probó francés.
- Licencia: Apache 2.0 permite uso comercial, pero el aviso de cambios del conversor debe revisarse; hay derechos de autor de Alibaba Cloud en el modelo base.
- Razonamiento: el autor recomienda desactivar el modo de razonamiento (`--reasoning off`, `enable_thinking: false`), una pista de que el modo activado no está validado.
- Metadatos: descargas y likes en 0 en el momento de la consulta; los IDs de conversión dependen de una revisión concreta del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paulccg/Pack-of-Pups-IQ2_XS-GGUF
- Modelo base (Loyal AI): https://huggingface.co/LoyalAI/Pack-of-Pups
- Revisión del modelo base usada en la conversión: https://huggingface.co/LoyalAI/Pack-of-Pups/tree/0fd0bfd5114e9bb85a1423a2908c6eac22ccdc66
- Cuantización Q2_K de Hugme06: https://huggingface.co/Hugme06/Pack-of-Pups-GGUF/tree/364d0f8aa8e71092dfddc8c2fe13369fb9beda31
- Plan de evaluación: https://github.com/paul-cch/which-gguf/blob/98a25aec8479bafbc0ddf460f8d57c0d6c1fa9dc/tools/pups/evaluation.md
- Código de conversión: https://github.com/paul-cch/which-gguf/tree/main/tools/pups
- Calculadora de RAM y contexto: https://paul-cch.github.io/which-gguf/pack-of-pups/
- Comparativa de formatos de caché a 32K: https://paul-cch.github.io/which-gguf/pack-of-pups/#ram=16&reserve=2&ctx=32&k=q8_0&v=q4_0&variant=iq2_mix
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Ficheros adjuntos del repositorio: manifest.json, SHA256SUMS, server-memory.csv, results.json, predictions.csv, chat.json, audit.json, NOTICE y LICENSE
