# sshah03/LFM3-1.7B-recalc-lookup-GGUF

## Resumen

LFM3-1.7B-recalc-lookup-GGUF es un fine-tune experimental del modelo LiquidAI/LFM3-1.7B, publicado por el usuario sshah03 en Hugging Face. Se trata de una adaptación orientada a una tarea muy concreta: extraer un dato puntual (un número, una fecha o un nombre) de un documento de texto y responder con la mayor brevedad posible, o devolver literalmente "Not found" si el dato no está presente. El modelo se distribuye únicamente en formato GGUF, con un tamaño de repositorio de 1,8 GB y 1.728.801.600 parámetros según los metadatos del Hub.

El modelo fue creado para la hoja de cálculo open source recalc (github.com/sshah03/recalc), donde cada celda puede actuar como una sesión de terminal o un agente. Su propósito práctico es servir de filtro barato en local: buscar en grandes volúmenes de documentos antes de delegar en modelos mayores (Claude Code, Codex u otros), ahorrando tokens y coste en suscripciones. La model card lo enmarca explícitamente como "experimental" y advierte de que, por su tamaño, a veces inventa respuestas cuando el dato no existe.

No es un modelo de propósito general: el autor desaconseja su uso para juicios sí/no, comparación entre documentos, sumas de cifras entre ficheros o detección de información ausente. Está entrenado solo para inglés y su licencia es la LFM 1.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 (~1,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (según el Modelfile recomendado por el autor) |
| Tipos de cuantizacion | GGUF; el autor recomienda Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (repo de 1,8 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada; hereda la de LiquidAI/LFM3-1.7B, del que es un fine-tune (relación `base_model_relation: finetune`). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La información disponible se centra en el comportamiento diferencial del fine-tune: está ajustado para producir respuestas extremadamente cortas (una media de 4 palabras con el modo de razonamiento activado, frente a 22 palabras del modelo base) y para usar herramientas de lectura de ficheros (tool calling) con el fin de localizar el dato solicitado. El autor documenta que la ganancia obtenida es en concisión y limpieza de la respuesta, no en la capacidad de encontrar más hechos: el modelo base encuentra ligeramente más respuestas correctas a cualquier longitud (79 frente a 78 sobre 100 tareas), pero el fine-tune acierta mucho más en respuestas de 40 palabras o menos (77 frente a 66) y en coincidencia exacta (32 frente a 11 sobre 75).

El despliegue recomendado es mediante Ollama con un Modelfile que fija el formato de prompt y la ventana de 128k, consumiendo aproximadamente 2,8 GB de memoria. El autor indica que el modo de razonamiento (etiquetas think) debe activarse o desactivarse según el contexto: desactivado dentro de recalc (más rápido y a menudo mejor en búsquedas básicas) y activado fuera de recalc (con él desactivado el modelo tiende a responder "Not found" aunque la respuesta exista).

## Capacidades

- Generación de texto en inglés orientada a respuestas cortas y factuales.
- Extracción de un dato concreto (número, fecha o nombre) de documentos de texto.
- Soporte de tool calling / function calling, demostrado con herramientas de listado, lectura y búsqueda de ficheros.
- Ejecución de bucles de agente multi-paso: el ejemplo de Python muestra un bucle de hasta 10 iteraciones que encadena llamadas a herramientas hasta obtener una respuesta final.
- Modo de razonamiento configurable (etiquetas think) mediante `"think": true/false` en `/api/chat` o `"reasoning_effort": "medium"/"none"` en `/v1`.
- Respuesta controlada "Not found" cuando el dato no está en los ficheros, aunque con fiabilidad limitada.
- Capacidad multilingüe: no disponible (solo inglés).
- Visión, audio, matemáticas avanzadas y razonamiento general: no disponibles o fuera del alcance declarado por el autor.

## Casos de uso

- Búsqueda de datos en grandes volúmenes de documentos en local: el modelo lee ficheros mediante tool calling y devuelve un único valor (por ejemplo, "¿cuál es la renta base mensual en lease.txt?"), evitando enviar documentos completos a modelos mayores y ahorrando tokens.
- Filtrado previo en pipelines de agentes: actuar como primera pasada sobre cientos de documentos para descartar los que no contienen el dato, delegando en un modelo mayor solo los casos restantes.
- Automatización de hojas de cálculo con recalc: cada celda puede invocar el modelo con `@local('…')` para consultar un documento concreto y escribir el resultado en la celda, con el driver de IA orquestando muchas celdas.
- Extracción de campos simples en procesos administrativos: obtener fechas de vencimiento, importes o nombres de partes de contratos y facturas en texto plano, con revisión humana posterior.
- Asistente CLI de consulta documental: integrado vía Ollama en un script de terminal que expone herramientas de lectura de ficheros y responde preguntas puntuales sobre un directorio acotado.
- Prototipado de agentes con tool calling en hardware modesto: sirve como banco de pruebas para validar bucles de llamadas a herramientas y formatos de prompt antes de migrar a modelos mayores.
- Indexación selectiva: localizar en qué fichero de un corpus aparece un número o nombre concreto antes de aplicar un procesamiento más costoso.

## Benchmarks y rendimiento

Resultados publicados por el autor fuera de recalc: 100 tareas construidas a partir de preguntas de SQuAD sobre carpetas pequeñas de ficheros de texto, con herramientas de listado, lectura y búsqueda. En 25 de las tareas la respuesta fue eliminada, de modo que la respuesta correcta era "Not found". "Stock" es LFM3-1.7B en Q8.

| Metrica | Este modelo, thinking on | Stock, thinking on | Este modelo, off | Stock, off |
|---|---|---|---|---|
| Correctas en 40 palabras o menos | 77 | 66 | 51 | 36 |
| Correctas a cualquier longitud | 78 | 79 | 51 | 68 |
| Coincidencia exacta (de 75) | 32 | 11 | 11 | 0 |
| Respuesta inventada (de 25) | 8 | 10 | 3 | 7 |
| Longitud típica de respuesta (palabras) | 4 | 22 | 2 | 44 |
| Tiempo típico en un MacBook (segundos) | 6,8 | 9,5 | 1,8 | 3,6 |

Resultados dentro de recalc:

| Metrica | Thinking off | Thinking on |
|---|---|---|
| Hojas de demostración usadas en desarrollo (380 celdas) | 308 (81%) | 299 (79%) |
| Dos hojas no usadas en entrenamiento (66 celdas) | 42 (64%) | 50 (76%) |
| Respuesta inventada cuando faltaba el dato (50 celdas) | 18 | 19 |

El autor advierte de que una prueba de 100 tareas no permite separar modelos que difieren en pocos puntos, y recomienda esperar resultados cercanos a la fila de 66 celdas en trabajo propio. Como referencia, el LFM3-1.7B stock obtuvo 31 de esas 66 celdas con thinking off y 37 con thinking on, y habitualmente agotaba el límite de dos minutos.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2,8 GB de memoria cargado vía Ollama con el Modelfile recomendado (contexto de 128k); el fichero GGUF Q8_0 ocupa parte del repositorio de 1,8 GB.
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en GPUs de consumo con 4 GB o más de VRAM, aunque el autor solo documenta pruebas en un MacBook (tiempos de 1,8 a 6,8 segundos por tarea según el modo de razonamiento).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM; no hay lista oficial de modelos verificados.
- Opciones de despliegue: Ollama (probado con la versión 0.40.16), usando el Modelfile en lugar de ejecutar el GGUF directamente para fijar el formato de prompt y el contexto de 128k. No se mencionan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: no disponibles como métricas de throughput; el autor reporta tiempos típicos por tarea de 6,8 s (thinking on) y 1,8 s (thinking off) en un MacBook.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-recalc-lookup (este) | ~1,7B | 128k (vía Modelfile) | 77/100 en ≤40 palabras, 32/75 exactas, 8/25 inventadas | lfm1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (stock) | ~1,7B | no disponible | 66/100 en ≤40 palabras, 11/75 exactas, 10/25 inventadas | lfm1.0 | Hugging Face |
| Modelos mayores (Claude Code, Codex) | no disponible | no disponible | no disponible | propietaria | servicios comerciales |

La comparación directa disponible es únicamente con el modelo base del que deriva. Frente a él, el fine-tune gana en concisión, coincidencia exacta y velocidad, y pierde ligeramente en tasa de acierto a cualquier longitud. No hay datos publicados que permitan compararlo con otros modelos de ~1,7B de la misma categoría.

## Limitaciones y advertencias

- Riesgo de alucinación documentado por el autor: en la prueba fuera de recalc inventó una respuesta en 8 de 25 tareas donde el dato no existía (thinking on) y en 3 de 25 (thinking off); dentro de recalc, en 18 y 19 de 50 celdas respectivamente. El autor recomienda verificar las fuentes.
- No apto para juicios sí/no, comparación entre documentos, suma de cifras entre ficheros ni para decidir que algo falta; para esas tareas indica usar un modelo mayor.
- Solo inglés: no hay soporte multilingüe declarado.
- El modo de razonamiento debe configurarse manualmente: con thinking desactivado fuera de recalc el modelo responde "Not found" con frecuencia aunque la respuesta esté presente.
- Si se ejecuta el GGUF sin el Modelfile, Ollama puede aplicar un contexto mucho menor y truncar parte de un documento largo sin avisar.
- Licencia lfm1.0 (etiquetada como "other" en el Hub): deben revisarse las condiciones del modelo base LiquidAI/LFM3-1.7B antes de cualquier uso comercial.
- Modelo experimental, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.
- El autor advierte que la prueba de 100 tareas no distingue modelos separados por pocos puntos, por lo que las cifras deben tomarse como orientativas.
- En las pruebas dentro de recalc el modelo base agotaba a menudo el límite de dos minutos; el fine-tune está optimizado para latencia, pero no hay datos de throughput en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sshah03/LFM3-1.7B-recalc-lookup-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio recalc: https://github.com/sshah03/recalc
- Guía de modelos locales de recalc: https://github.com/sshah03/recalc/blob/main/docs/LOCAL.md
- Ollama: https://ollama.com
- pi: https://pi.dev
- SQuAD (conjunto de evaluación citado): https://rajpurkar.github.io/SQuAD-explorer/
