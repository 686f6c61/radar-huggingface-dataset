# Xylolabs/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es la colección de cuantizaciones en formato GGUF del modelo base openbmb/MiniCPM5-2B, publicada por Xylolabs. El modelo original es un transformer denso de aproximadamente 2.500 millones de parámetros (2.516.756.480 según los pesos en safetensors), desarrollado por OpenBMB, y esta versión empaqueta los pesos en el formato GGUF de llama.cpp para facilitar su despliegue en entornos con recursos limitados.

El interés de esta publicación reside en la metodología de cuantización: Xylolabs aplica una estrategia denominada MIX, que combina distintos tipos de cuantización por capa (Q6_K, Q5_K, Q4_K, IQ4, Q3_K, IQ3, Q2_K) con el objetivo de preservar la fidelidad respecto a BF16 medida en KL-divergence y top-1 sobre WikiText-2, datos de chat y texto reservado. El repositorio incluye además una matriz de calibración (imatrix.gguf) empleada para las variantes IQ.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las condiciones de la propia licencia. El modelo está pensado para inferencia conversacional y despliegue local, y el autor indica compatibilidad con endpoints. No se dispone de información sobre idiomas soportados ni sobre el pipeline declarado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base MiniCPM5-2B; detalles de atención no disponibles) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de ejecución con `-c 32768`; contexto máximo del modelo base no disponible) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, Q2_K (variantes MIX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer denso de 2.500 millones de parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones de arquitectura como atención lineal o decodificación especulativa.

La contribución técnica de esta publicación es la cuantización. Xylolabs emplea una estrategia MIX que asigna tipos de cuantización distintos a diferentes capas o tensores, calibrada con una imatrix propia. La evaluación compara cada fichero con BF16 sobre tres particiones (WikiText-2, chat y texto reservado) mediante KL-divergence y top-1, con un umbral de fidelidad: por encima de 4,5 bits por peso se exige conservar todos los ítems correctos en BF16, un KL medio máximo de 1,5 veces el de Q4_K_M estándar y perder como mucho un ítem adicional; por debajo de 4,5 bits se exige al menos un 80 % de retención a partir de 3 bits y un 60 % por debajo.

## Capacidades

- Generación de texto conversacional multi-turno, según la orientación del modelo base y la etiqueta `conversational`.
- Compatibilidad con endpoints, indicada en las etiquetas del repositorio.
- Inferencia local mediante llama.cpp, con soporte de cuantizaciones de baja precisión para entornos con memoria limitada.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue conversacional en local: con la variante MIX-Q4_K_M (1,56 GB) el modelo cabe en equipos de consumo y permite mantener conversaciones multi-turno con contexto de hasta 32.768 tokens, útil para asistentes personales sin conexión.
- Prototipado en portátiles y estaciones de trabajo sin GPU dedicada: las variantes Q3_K_S o IQ3_S (en torno a 1,19 GB) permiten ejecutar el modelo en CPU con llama.cpp para pruebas de concepto y validación de prompts.
- Integración en aplicaciones de escritorio y herramientas CLI: el formato GGUF y la compatibilidad con llama.cpp b12847 o superior facilitan embeber el modelo en utilidades de línea de comandos o asistentes de terminal.
- Evaluación de estrategias de cuantización: el repositorio incluye métricas de KL y top-1 por variante, lo que permite seleccionar el punto de equilibrio entre tamaño y fidelidad para un caso concreto (por ejemplo, Q5_K_M con 5,75 bits por peso y KL medio de 0,0197 frente a BF16).
- Servicio de inferencia ligero en entornos con restricciones de memoria: la variante Q8_0 (2,68 GB) ofrece una fidelidad casi idéntica a BF16 (KL medio de 0,0016) con la mitad de tamaño, adecuada para endpoints de baja latencia en hardware modesto.
- Investigación sobre calibración con imatrix: el fichero imatrix.gguf permite reproducir y auditar el proceso de calibración de las variantes IQ, útil para estudiar el impacto de la cuantización en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización respecto a BF16:

| Cuantizacion | Bytes | bpw | KL medio | Wiki KL / top-1 | Chat KL / top-1 | Respuestas estrictas | Respuestas clave |
|---|---|---|---|---|---|---|---|
| BF16 | 5.039.005.120 | 16,0175 | 0,000000 | 0,000000 / 100,000 % | 0,000000 / 100,000 % | 4/6 | 4/6 |
| Q8_0 | 2.679.709.120 | 8,5180 | 0,001584 | 0,001610 / 97,794 % | 0,001346 / 98,407 % | 4/6 | 4/6 |
| MIX-Q6_K | 2.070.183.584 | 6,5805 | 0,007360 | 0,007806 / 95,020 % | 0,006496 / 96,250 % | 4/6 | 4/6 |
| MIX-Q5_K_M | 1.808.043.680 | 5,7472 | 0,019735 | 0,021628 / 92,696 % | 0,017174 / 93,701 % | 5/6 | 5/6 |
| MIX-Q5_K_S | 1.771.474.592 | 5,6310 | 0,023808 | 0,026255 / 91,725 % | 0,021045 / 92,868 % | 4/6 | 4/6 |
| MIX-Q4_K_M | 1.561.284.256 | 4,9628 | 0,043269 | 0,045977 / 89,608 % | 0,037769 / 91,311 % | 3/6 | 4/6 |
| MIX-IQ4_NL | 1.500.933.792 | 4,7710 | 0,054981 | 0,056446 / 87,922 % | 0,049257 / 89,522 % | 4/6 | 5/6 |
| MIX-Q4_K_S | 1.498.463.904 | 4,7632 | 0,066125 | 0,069187 / 86,686 % | 0,061944 / 88,713 % | 4/6 | 5/6 |
| MIX-Q4_0 | 1.490.353.824 | 4,7374 | 0,077542 | 0,080537 / 85,765 % | 0,069846 / 88,517 % | 5/6 | 5/6 |
| MIX-IQ4_XS | 1.433.337.504 | 4,5561 | 0,080585 | 0,080... / no disponible | no disponible | no disponible | no disponible |

Nota: la tabla de la model card aparece truncada en la información proporcionada para las variantes por debajo de IQ4_XS; los valores de esas filas no están disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más el overhead del contexto. BF16 requiere unos 5 GB, Q8_0 unos 2,7 GB, Q5_K_M unos 1,8 GB y Q4_K_M unos 1,6 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con 6-8 GB de VRAM o más puede alojar las variantes Q4-Q8; una RTX 4090 o A100 no son necesarias para este modelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4-8 GB de VRAM para las variantes de 4 bits en adelante; las variantes Q2_K y Q3 permiten incluso GPUs de 2-3 GB.
- Opciones de despliegue: llama.cpp (versión b12847 o superior), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, servidores compatibles con llama.cpp).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base en benchmarks estándar, por lo que la comparativa se limita a parámetros y licencia:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MiniCPM5-2B (este, cuantizado) | 2.516.756.480 | 32.768 (según ejemplo) | Apache 2.0 | GGUF |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo de 2,5 B de parámetros, es esperable una fiabilidad limitada en tareas de conocimiento factual y razonamiento complejo.
- Limitaciones de contexto o idioma: el contexto máximo del modelo base no está documentado; el ejemplo de ejecución usa 32.768 tokens. Los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base openbmb/MiniCPM5-2B y de los pesos originales.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q3, IQ3, Q2) están marcadas por el autor como orientadas a entornos con memoria limitada y presentan mayor degradación de fidelidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicación reciente sin validación comunitaria.
- La tabla de métricas de la model card aparece truncada para las variantes de menor precisión, lo que impide evaluar su fidelidad con los datos disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper referenciado (arXiv:2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arXiv:2602.09003): https://arxiv.org/abs/2602.09003
