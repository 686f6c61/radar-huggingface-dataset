# simoniceberg/Nex-IC-Flash-GGUF

## Resumen

Nex-IC-Flash GGUF for DwarfStar es una conversión experimental (v0.1) del modelo Nex-IC-Flash de Nex-AGI, publicada por el usuario simoniceberg, orientada a la generación y verificación local de RTL y al diseño de circuitos. El modelo base adapta Qwen3.8 Flash Next a tareas de diseño analógico, digital y físico, y esta release lo empaqueta en formato GGUF con cuantizaciones de muy baja precisión para su ejecución con el runtime DwarfStar (ds4) en hardware local.

La relevancia de esta ficha radica en que se trata de una cuantización extrema de un modelo de gran tamaño (187.604.114.048 parámetros según los metadatos del Hub, con un repositorio de 323,9 GB) pensada para caber en memoria de GPU de gama alta o sistemas como el DGX Spark GB10. El autor advierte explícitamente de que la conversión es experimental, que solo se ha probado con entrada de texto y que los cargadores GGUF genéricos no están verificados.

La licencia heredada es Qwen Community License 1.0, con condiciones de uso comercial que deben revisarse antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base adapta Qwen3.8 Flash Next; la model card no detalla la arquitectura interna) |
| Parametros totales | 187.604.114.048 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens en la configuración de ejecución probada (--ctx 16384); el modelo original reporta pruebas con presupuesto de salida de 96K y 98.304 tokens |
| Tipos de cuantizacion | IQ2_XXS-Q2_K (Q2 con 32.768 tokens de calibración de material IC) y Q4_K-MXFP4 (conversión directa Q4) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (con 102,4 GB de tablas de búsqueda BF16 leídas desde SSD) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base. Se sabe que Nex-IC-Flash adapta Qwen3.8 Flash Next para tareas de diseño analógico, digital y físico, y que el checkpoint original de Nex-AGI reporta un 85,4 % en CVDP Verified con un arnés de agente y un 35,2 % en AnalogPortBench con el máximo esfuerzo de razonamiento y un presupuesto de salida de 96K.

En cuanto al proceso de cuantización, el autor indica que la variante Q2 se calibró con 32.768 tokens procedentes de material de circuitos integrados (IC), mientras que la variante Q4 es una conversión directa. Ambos ficheros incorporan 102,4 GB de tablas de búsqueda en BF16 que se leen desde SSD durante la inferencia, un detalle relevante para el dimensionamiento del almacenamiento y del ancho de banda de E/S. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto orientada a RTL: el autor la ha probado con entrada de texto para generación y verificación de RTL y diseño de circuitos.
- Diseño analógico, digital y físico: heredadas del modelo base Nex-IC-Flash, que adapta Qwen3.8 Flash Next a estas tres áreas.
- Razonamiento con esfuerzo configurable: el modelo original reporta resultados con "highest reasoning effort" y presupuestos de salida de 96K tokens; la model card menciona pruebas con etiquetas think desactivadas y con razonamiento máximo.
- Soporte de agentes: el resultado de 85,4 % en CVDP Verified se obtuvo con un arnés de agente, lo que indica capacidad para flujos multi-paso.
- Entrada de texto: la release solo ha sido probada con entrada de texto; no hay evidencia de capacidades multimodales en esta conversión.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub está vacío.

## Casos de uso

- Generación de RTL para bloques digitales: el modelo puede producir descripciones RTL a partir de especificaciones en texto, un escenario validado por el autor con 40 tareas RTL fáciles sin código de partida (24/40 resueltas en ambas variantes). Es adecuado porque el checkpoint base está específicamente adaptado a diseño digital.
- Verificación de circuitos: el modelo está orientado a verificación además de generación, por lo que puede emplearse para revisar y comprobar diseños RTL existentes dentro de un flujo de trabajo local.
- Diseño analógico asistido: con 54 prompts analógicos evaluados, el modelo puede abordar tareas de diseño analógico, aunque los resultados medidos en esta cuantización son bajos (2/54 en Q2 y 0/54 en Q4) y debe usarse con verificación humana.
- Diseño físico: el modelo base cubre tareas de diseño físico, por lo que puede asistir en etapas de disposición y planificación física dentro de un pipeline de EDA.
- Prototipado local con privacidad de diseños: al ejecutarse con DwarfStar en hardware local (probado en DGX Spark GB10), permite trabajar con especificaciones de circuitos que no deben salir de la organización.
- Evaluación de cuantizaciones para EDA: el repositorio incluye BENCHMARKS.md y measurements.json, lo que lo convierte en un caso de uso en sí mismo para comparar el impacto de Q2 frente a Q4 en tareas de RTL antes de adoptar una variante en producción.
- Integración vía API compatible con OpenAI: el servidor ds4 expone /v1/models y un endpoint de chat, lo que permite conectarlo a herramientas existentes que hablen el protocolo de la API de chat.

## Benchmarks y rendimiento

Los datos disponibles corresponden a pruebas del autor de esta conversión, no al checkpoint original. Las pruebas se realizaron a temperatura cero, con etiquetas think desactivadas, en un solo intento, con 40 tareas RTL fáciles sin código de partida y los 54 prompts analógicos, con límites de 2.048 y 4.096 tokens generados respectivamente.

| Variante | CVDP easy | AnalogPortBench | Límites de salida analógica alcanzados |
|---|---|---|---|
| Q2 IC32k | 24/40 | 2/54 | 21 |
| Q4 | 24/40 | 0/54 | 4 |

El autor advierte de que los protocolos difieren de los empleados por Nex-AGI, por lo que la diferencia de puntuación no puede interpretarse como pérdida por cuantización. Como referencia, Nex-AGI reporta 85,4 % en CVDP Verified (con arnés de agente) y 35,2 % en AnalogPortBench (máximo esfuerzo de razonamiento, presupuesto de salida de 96K) para el checkpoint original.

## Requisitos de hardware

- VRAM/memoria estimada: 49,61 GiB para la variante IQ2_XXS-Q2_K a 16K de contexto y 77,62 GiB para la variante Q4_K-MXFP4 a 16K de contexto, según la tabla de la model card.
- Almacenamiento: los ficheros ocupan 146,61 GB (Q2) y 176,68 GB (Q4); además, cada uno incluye 102,4 GB de tablas de búsqueda BF16 que se leen desde SSD, por lo que se recomienda almacenamiento NVMe con buen ancho de banda.
- GPU probada: DGX Spark GB10, el único hardware mencionado como validado por el autor.
- GPU consumer: no disponible; no hay información sobre si cabe en tarjetas de consumo como la RTX 4090.
- Opciones de despliegue: DwarfStar (ds4-server) en la revisión concreta dd23541a2df726dae82fbba1cbb4fb233a6e5f02 del repositorio antirez/ds4. Los cargadores GGUF genéricos no están verificados.
- Comando de ejecución de referencia: ./ds4-server --model Nex-IC-Flash-IQ2_XXS-Q2_K.gguf --host 127.0.0.1 --port 8000 --ctx 16384.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de la misma categoría (modelos adaptados a EDA/RTL) en la documentación proporcionada. La única referencia directa es el checkpoint original del que deriva esta cuantización:

| Modelo | Parámetros | Contexto | CVDP Verified | AnalogPortBench | Licencia | Formato |
|---|---|---|---|---|---|---|
| Nex-IC-Flash (original, nex-agi) | No disponible | No disponible (pruebas con salida de 96K) | 85,4 % con arnés de agente | 35,2 % con máximo razonamiento | Qwen Community License 1.0 | No disponible |
| Nex-IC-Flash GGUF Q2 IC32k (esta release) | 187.604.114.048 | 16.384 en ejecución probada | 24/40 en CVDP easy (protocolo distinto) | 2/54 | Qwen Community License 1.0 | GGUF |
| Nex-IC-Flash GGUF Q4 (esta release) | 187.604.114.048 | 16.384 en ejecución probada | 24/40 en CVDP easy (protocolo distinto) | 0/54 | Qwen Community License 1.0 | GGUF |

## Limitaciones y advertencias

- Conversión experimental v0.1: el propio autor la califica como tal y solo la ha probado con entrada de texto.
- Cargadores GGUF genéricos no verificados: solo DwarfStar (ds4) en una revisión concreta está validado; otros runtimes pueden no funcionar.
- Limitación de respuestas largas en Q2: en pruebas separadas de razonamiento máximo en DGX Spark, los prompts de OTA de cinco transistores y de polarización cascode de 1,2 V consumieron los 98.304 tokens de salida sin devolver respuesta final; ambos se consideraron inválidos.
- Salidas malformadas en Q4: tres respuestas cortas de Q4 contenían UTF-8 mal formado y se contabilizaron como inválidas.
- Rendimiento bajo en tareas analógicas: 2/54 en Q2 y 0/54 en Q4 en AnalogPortBench, con 21 y 4 casos respectivamente que agotaron el límite de tokens de salida.
- Dependencia de E/S: 102,4 GB de tablas de búsqueda BF16 leídas desde SSD, lo que condiciona el rendimiento según el almacenamiento disponible.
- Licencia: Qwen Community License 1.0, con condiciones de uso comercial que deben revisarse; el Hub la etiqueta como "other".
- Verificación obligatoria: el autor recomienda verificar de forma independiente los diseños generados antes de usarlos.
- Idiomas y sesgos: no hay información disponible sobre idiomas soportados ni sobre sesgos conocidos.
- Riesgo de alucinación: no cuantificado en la documentación; los fallos observados (límites de tokens sin respuesta final, UTF-8 mal formado) indican que las salidas deben validarse en producción.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/simoniceberg/Nex-IC-Flash-GGUF
- Modelo base Nex-IC-Flash: https://huggingface.co/nex-agi/Nex-IC-Flash
- Revisión concreta del modelo base citada: https://huggingface.co/nex-agi/Nex-IC-Flash/tree/70ebbec752ece1b3c94b2e25b5fdde2acc588051
- Repositorio DwarfStar (ds4) en la revisión probada: https://github.com/antirez/ds4/tree/dd23541a2df726dae82fbba1cbb4fb233a6e5f02
- Métodos de calibración y resultados detallados: BENCHMARKS.md (incluido en el repositorio)
- Mediciones legibles por máquina: measurements.json (incluido en el repositorio)
- Licencia Qwen Community License 1.0: LICENSE (incluido en el repositorio)
