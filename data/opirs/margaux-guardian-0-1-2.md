# opirs/Margaux-Guardian-0.1.2

## Resumen

Margaux Guardian 0.1.2 es un modelo especializado en seguridad informática desarrollado por OPIRS (opirs.org) mediante ajuste fino del modelo base Gemma 4 E2B de Google. Con 2.300 millones de parámetros efectivos (5.123 millones de parámetros totales según los metadatos del Hub), está diseñado para ejecutarse en dispositivos de consumo como portátiles y teléfonos móviles, lo que lo convierte en una opción viable para despliegues en el borde.

El modelo resuelve tareas de ciberseguridad en lenguaje natural: responde preguntas técnicas, mapea descripciones de vulnerabilidades a debilidades CWE (CVE a CWE) y proporciona nombres MITRE para el 67% de las debilidades más empleadas en CVE, frente al 8% de la versión 0.1. Su relevancia radica en que logra un rendimiento comparable a modelos de seguridad de 8.000 millones de parámetros (como Cisco Foundation-Sec-8B-Reasoning) con menos de un tercio de parámetros efectivos, y supera a todos los modelos comparados en un conjunto de 547 CVE publicados con posterioridad a sus fechas de entrenamiento.

El modelo se distribuye bajo licencia Apache 2.0, en inglés, con formato safetensors y compatibilidad con la librería transformers. Está orientado a generación de texto conversacional y clasificación de debilidades, con soporte para cuantización en 4 bits (GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E2B) |
| Parametros totales | 5.123.178.051 (5,12B) |
| Parametros activos | 2,3B efectivos (según model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit GGUF (mencionado en model card); no se detallan otros |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible para cuantización 4-bit |

## Arquitectura y entrenamiento

Margaux Guardian 0.1.2 se construye sobre Gemma 4 E2B de Google, un modelo de 2.300 millones de parámetros efectivos diseñado para ejecutarse en dispositivos de consumo. OPIRS realizó un ajuste fino adicional sobre material público de vulnerabilidades publicado hasta el 22 de julio de 2026, incluyendo descripciones de CVE, debilidades CWE y datos de inteligencia de amenazas. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal del modelo reside en su especialización: el entrenamiento en seguridad mantuvo las capacidades generales del modelo base (3.048 aciertos frente a 3.066 de Gemma 4 E2B en el conjunto heldout_v8 de OPIRS, diferencia estadísticamente no significativa con p = 0,38). El modelo emplea las etiquetas think en su formato conversacional, aunque las evaluaciones se realizaron con el modo de razonamiento desactivado, decodificación greedy y hasta 2.048 tokens de generación.

## Capacidades

- Generación de texto conversacional en el dominio de ciberseguridad, con respuestas en lenguaje natural.
- Clasificación y mapeo de vulnerabilidades CVE a debilidades CWE.
- Identificación de nombres MITRE para debilidades CWE (67% de cobertura en las más usadas en CVE).
- Razonamiento sobre inteligencia de amenazas (CTI) y técnicas de ataque (con rendimiento limitado en extracción de técnicas, inferior al 3% en el framework FAITH).
- Evaluación de severidad y contexto de vulnerabilidades.
- Capacidades multilingües: solo inglés.
- No se menciona soporte de tool calling, function calling, agentes ni visión en la información disponible.
- Capacidad de ejecución en dispositivos de consumo (teléfonos y portátiles) gracias a sus 2,3B parámetros efectivos.

## Casos de uso

- Triaje automatizado de vulnerabilidades: el modelo puede recibir descripciones de CVE y devolver la debilidad CWE asociada, integrándose en pipelines de gestión de parches para priorizar vulnerabilidades según su naturaleza.
- Asistente de análisis de seguridad para desarrolladores: responde preguntas técnicas en lenguaje natural sobre debilidades y vectores de ataque, adecuado para consultas rápidas en entornos locales sin conexión a la nube.
- Enriquecimiento de bases de datos de inteligencia de amenazas: clasificación automática de informes y boletines en categorías CWE y MITRE, aprovechando su rendimiento en CTIBench RCM (76,1 en el test de OPIRS).
- Evaluación de riesgo en pipelines CI/CD: integración como paso de análisis que mapea hallazgos de escáneres (SAST/DAST) a debilidades CWE estandarizadas para generar informes de cumplimiento.
- Formación y concienciación en ciberseguridad: generación de explicaciones claras sobre vulnerabilidades y debilidades para equipos no especializados, con la ventaja de ejecutarse localmente en portátiles.
- Análisis de CVE recientes: su rendimiento en el conjunto de 547 CVE publicados tras el entrenamiento (61,6%, el más alto de la comparativa) lo hace adecuado para clasificar vulnerabilidades nuevas en entornos donde la actualización del modelo no es inmediata.
- Despliegue en el borde para defensa en profundidad: al caber en dispositivos de consumo, puede ejecutarse en estaciones de trabajo aisladas o entornos air-gapped donde no se permite el envío de datos a servicios externos.

## Benchmarks y rendimiento

Resultados en el test de seguridad security_v1 de OPIRS (7.682 preguntas, modo think desactivado, decodificación greedy):

| Modelo | Parámetros | Overall | CyberMetric-2000 | SecEval | CTIBench MCQ | CTIBench RCM |
|---|---|---|---|---|---|---|
| Margaux Guardian 0.1.2 | 2,3B efectivos | 73,1 | 85,6 | 67,9 | 62,9 | 76,1 |
| Cisco Foundation-Sec-8B-Reasoning | 8,0B | 73,0 | 83,2 | 66,0 | 70,6 | 72,1 |
| Margaux Guardian 0.1 | 2,3B efectivos | 72,7 | 85,5 | 67,6 | 62,6 | 74,8 |
| Cisco Foundation-Sec-1.1-8B-Instruct | 8,0B | 69,1 | 85,1 | 57,2 | 66,0 | 68,2 |
| Gemma 4 E2B (base) | 2,3B efectivos | 68,5 | 85,6 | 67,1 | 62,6 | 58,5 |
| Cisco Foundation-Sec-8B-Instruct | 8,0B | 68,3 | 84,0 | 57,1 | 64,0 | 68,0 |
| MiniCPM5-2B | 2B | 60,7 | 80,8 | 60,9 | 63,2 | 38,0 |
| Qwen3.5-2B | 2B | 55,9 | 81,8 | 56,4 | 58,3 | 27,2 |
| LFM3-1.7B | 1,7B | 54,4 | 79,5 | 51,2 | 56,4 | 30,3 |
| Aion-1.0-Instruct-2.3B | 2,3B | 50,3 | 79,6 | 45,5 | 62,2 | 14,1 |
| Cisco Antares 1B | 1,8B | 49,9 | 65,1 | 44,9 | 52,5 | 37,2 |

Resultados en el conjunto de 547 CVE publicados entre el 23 de julio y el 7 de diciembre de 2026 (ninguno visto en entrenamiento):

| Modelo | Aciertos de 547 | Porcentaje |
|---|---|---|
| Margaux Guardian 0.1.2 | 337 | 61,6% |
| Margaux Guardian 0.1 | 298 | 54,5% |
| Cisco Foundation-Sec-8B-Reasoning | 284 | 51,9% |
| Cisco Foundation-Sec-1.1-8B-Instruct | 230 | 42,0% |
| Gemma 4 E2B (base) | 206 | 37,7% |
| Cisco Antares 1B | 36 | 6,6% |

Resultados en el framework FAITH de Cisco (media de 9 tests):

| Test FAITH | Margaux Guardian 0.1.2 | Cisco Foundation-Sec-8B-Reasoning | Cisco Foundation-Sec-1.1-8B-Instruct | Cisco Foundation-Sec-8B-Instruct | Gemma 4 E2B |
|---|---|---|---|---|---|
| CTIBench RCM | 75,4 | 74,8 | 69,3 | 66,6 | 56,0 |
| CWE-Prediction (2.889 preguntas) | 59,0 | 65,9 | 58,6 | 59,4 | 46,0 |
| CTI-Reasoning | 41,3 | 40,5 | 30,5 | 32,2 | 40,3 |
| SecBench | 72,0 | 73,6 | 69,1 | 70,5 | 71,0 |
| SecBench reasoning | 66,7 | 67,4 | 57,4 | 56,6 | 64,3 |
| SecEval | 86,4 | 84,9 | 84,1 | 85,4 | 86,2 |
| CyberMetric-2000 | 83,4 | 85,3 | 83,1 | 84,1 | 83,5 |
| MMLU computer security | 73,0 | 74,0 | 76,3 | 72,3 | 75,0 |
| CTIBench MCQ | 62,3 | 69,2 | 64,4 | 64,5 | 61,2 |
| Media de los nueve | 68,9 | 70,7 | 66,0 | 65,8 | 65,0 |

En capacidad general (heldout_v8 de OPIRS, 4.227 preguntas): 3.048 aciertos frente a 3.066 de Gemma 4 E2B (p = 0,38, diferencia no significativa).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 5,12B parámetros totales con 2,3B efectivos, en cuantización 4-bit GGUF requiere aproximadamente 3-4 GB de VRAM; en fp16 completo, alrededor de 10-11 GB.
- GPU recomendadas: el modelo está diseñado para ejecutarse en portátiles y teléfonos, por lo que cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores; en cuantización 4-bit puede ejecutarse en GPUs con 6-8 GB de VRAM.
- Cabe en GPU de consumo: sí, especialmente en cuantización 4-bit GGUF.
- Opciones de despliegue: transformers (librería nativa), llama.cpp / GGUF para cuantización 4-bit, vLLM (versión 0.34.0, ya que la 0.18.1 no soporta Gemma 4 según la model card). No se mencionan Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento seguridad (OPIRS) | CVE frescos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Margaux Guardian 0.1.2 | 2,3B efectivos (5,12B totales) | No disponible | 73,1 | 61,6% | Apache 2.0 | Hugging Face |
| Cisco Foundation-Sec-8B-Reasoning | 8,0B | No disponible | 73,0 | 51,9% | No disponible en la información | No disponible en la información |
| Cisco Foundation-Sec-1.1-8B-Instruct | 8,0B | No disponible | 69,1 | 42,0% | No disponible en la información | No disponible en la información |
| Gemma 4 E2B (base) | 2,3B efectivos | No disponible | 68,5 | 37,7% | No disponible en la información | No disponible en la información |
| MiniCPM5-2B | 2B | No disponible | 60,7 | No evaluado | No disponible en la información | No disponible en la información |
| Qwen3.5-2B | 2B | No disponible | 55,9 | No evaluado | No disponible en la información | No disponible en la información |

La ventaja clave de Margaux Guardian 0.1.2 frente a los modelos de Cisco es su tamaño: con menos de un tercio de parámetros efectivos iguala o supera el rendimiento en seguridad, y en el conjunto de CVE frescos supera al modelo de razonamiento de Cisco en 9,7 puntos porcentuales.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; al estar entrenado solo en inglés, el rendimiento en otros idiomas no está caracterizado.
- Riesgo de alucinación: la model card advierte explícitamente de que los nombres y descripciones de CWE deben verificarse contra cwe.mitre.org antes de confiar en ellos, lo que indica riesgo de imprecisión en la clasificación.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está especificada en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Gemma 4 E2B, cuyos términos de licencia subyacentes no se detallan en la información proporcionada.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validación comunitaria; la versión de vLLM necesaria (0.34.0) es reciente y la model card indica que la 0.18.1 no soporta Gemma 4; el rendimiento en extracción de técnicas de ataque es inferior al 3% en el framework FAITH, por lo que no es adecuado para esa tarea; los resultados de benchmarks proceden de evaluaciones del propio autor (OPIRS) y de Cisco, sin validación independiente.
- El modelo está entrenado con datos hasta el 22 de julio de 2026; vulnerabilidades posteriores pueden no estar cubiertas adecuadamente.

## Enlaces

- Hugging Face: https://huggingface.co/opirs/Margaux-Guardian-0.1.2
- OPIRS: https://opirs.org
- MITRE CWE: https://cwe.mitre.org
- Framework FAITH de Cisco: https://github.com/cisco-foundation-ai/faith (commit 35e6a713108b)
