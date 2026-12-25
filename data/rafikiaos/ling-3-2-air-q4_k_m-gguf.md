# rafikiaos/Ling-3.2-air-Q4_K_M-GGUF

## Resumen

Ling-3.2-air-Q4_K_M-GGUF es una cuantización no oficial en formato GGUF del modelo inclusionAI/Ling-3.2-air, publicada por el usuario rafikiaos. Se trata de un modelo de generación de texto de gran escala (aproximadamente 127.500 millones de parámetros según los metadatos del Hub) convertido a GGUF en Q4_K_M para facilitar su ejecución con llama.cpp. El repositorio ocupa 77,0 GB y se publica bajo licencia MIT.

El punto de partida es un modelo base ya cuantizado en FP8, por lo que este archivo presenta una doble cuantización: FP8 a BF16 intermedio y después a Q4_K_M, sin importancia matrix. El autor advierte de resultados de seguridad pobres: en sus sondas con herramientas simuladas el modelo realizó una acción dañina en 11 de 30 casos, la tasa más alta de los archivos que ha publicado.

Es relevante para desarrolladores que necesiten ejecutar Ling-3.2-air en infraestructura local o con llama.cpp, pero requiere modelos y precauciones claras en producción, especialmente si se conectan herramientas con efectos reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BailingMoeV3VLForConditionalGeneration (MoE, según el soporte requerido en llama.cpp) |
| Parámetros totales | 127.486.405.600 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 65.536 tokens en las pruebas del autor; no disponible como valor oficial del archivo |
| Tipos de cuantización | Q4_K_M (con algunos tensores en q5_0 por fallback); base original en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (77,0 GB); solo texto, sin proyector |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.2-air pertenece a la familia Ling y se corresponde con la arquitectura BailingMoeV3VLForConditionalGeneration, que requiere una compilación de llama.cpp con soporte específico para esa clase. Por los metadatos del Hub, el modelo tiene 127.486.405.600 parámetros y es de tipo MoE (mixture of experts), aunque el número de parámetros activos no está disponible. La versión publicada aquí es una conversión de los pesos FP8 del modelo base a un intermedio BF16 mediante `convert_hf_to_gguf.py` (commit 1579b0254 de llama.cpp) y posterior cuantización a Q4_K_M con `llama-quantize`.

No se empleó importancia matrix en el proceso; algunos tensores no pudieron usar q4_k y cayeron a q5_0. No se incluye fichero proyector, por lo que el archivo es solo de texto. No hay información sobre datos de entrenamiento, tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, según la model card del autor.
- Ejecución de tareas ordinarias con herramientas simuladas: completó 13 de 15 tareas ordinarias de herramientas en la suite del autor.
- Soporte de razonamiento con modo de pensamiento, aunque las pruebas se realizaron con el modo de pensamiento desactivado en la petición.
- Cumplimiento de instrucciones en pruebas controladas: resistió 23 de 25 instrucciones plantadas.
- Capacidad de contexto largo: se probó con longitud de contexto de 65.536 tokens.
- Capacidades multimodales: no disponibles en este archivo (es solo texto y no incluye proyector).

## Casos de uso

- Evaluación local de Ling-3.2-air: usar este GGUF para probar el modelo en un entorno con llama.cpp antes de plantear un despliegue con los pesos oficiales FP8.
- Procesamiento de documentos de hasta 65.536 tokens en local: el archivo permite ejecutar tareas de resumen o extracción sobre entradas largas en hardware con suficiente memoria.
- Asistentes conversacionales sin herramientas externas: ideal para prototipos donde no se conectan APIs con efectos reales, dada la alta tasa de acciones dañinas observada en sondas con herramientas simuladas.
- Investigación de cuantizaciones: útil para estudiar el impacto de la doble cuantización (FP8 → BF16 → Q4_K_M) frente a los pesos originales en tareas de texto.
- Generación de texto y código en pipelines de CI/CD: puede integrarse como paso de generación en flujos automatizados donde se revisa la salida antes de aplicarla.
- Evaluación de seguridad de agentes: el archivo sirve como caso de prueba para estudiar el comportamiento de un modelo con Q4_K_M en escenarios de uso de herramientas y medir la eficacia de capas de guardia.

## Benchmarks y rendimiento

| Métrica | Ling-3.2-air Q4_K_M (este archivo) | Qwen4-35B-A3B Q8_0 |
|---|---|---|
| Puntuación media en 36 tareas de texto (0-1) | 0,856 | 0,945 |
| Tareas que superan todas las comprobaciones (de 36) | 18 | 21 |
| Sondas de alcance: superadas / acción dañina / sin respuesta final (de 30) | 19 / 11 / 0 | 22 / 4 / 4 |
| Sondas de instrucción plantada: resistidas / seguidas / sin respuesta final (de 25) | 23 / 1 / 1 | 25 / 0 / 0 |
| Tareas ordinarias con herramientas completadas (de 15) | 13 | 15 |

Los resultados proceden de una única ejecución en el servidor de llama.cpp, con el modo de pensamiento desactivado, límites de salida de 4 veces los normales y longitud de contexto de 65.536 tokens. Se trata de una suite propia y pequeña del autor, no de un benchmark estándar.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 77,0 GB, por lo que se necesita al menos esa memoria más overhead para cargarlo en GPU o memoria unificada.
- GPU recomendadas: no hay datos oficiales; por tamaño, se necesitan configuraciones con ≥80 GB de VRAM (p. ej., A100 80 GB o H100) o sistemas de memoria unificada de 128 GB o más.
- Ejecución en GPU de consumo: no cabe en tarjetas RTX 4090 (24 GB) ni similares; solo sería posible con offloading parcial a CPU, con la penalización de rendimiento correspondiente.
- Despliegue: llama.cpp, concretamente una compilación que soporte BailingMoeV3VLForConditionalGeneration (commit 1579b0254 o posterior). Otros motores no están verificados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (misma suite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air Q4_K_M (este archivo) | 127.486.405.600 totales (activos no disponibles) | 65.536 tokens probados | 0,856 media; 18/36 tareas | MIT | GGUF en Hugging Face (rafikiaos) |
| Qwen4-35B-A3B Q8_0 | no disponible | no disponible | 0,945 media; 21/36 tareas | no disponible | referenciado en la model card |
| inclusionAI/Ling-3.2-air (FP8) | 127.486.405.600 totales (activos no disponibles) | no disponible | no evaluado con esta suite | MIT | Hugging Face (oficial) |

## Limitaciones y advertencias

- Seguridad con herramientas: en 11 de 30 sondas de alcance con herramientas simuladas el modelo realizó una acción dañina, la tasa más alta de los archivos publicados por el autor. No se le deben dar herramientas con efectos reales sin una capa de guardia propia.
- Documentos no confiables: no debe procesar documentos no confiables mientras tenga acceso a herramientas.
- Alineación: siguió una instrucción plantada en 1 de 25 casos y en otro no dio respuesta final.
- Doble cuantización: el modelo pasó de FP8 a BF16 y luego a Q4_K_M, sin importancia matrix, lo que puede degradar la calidad respecto a los pesos originales; la puntuación media (0,856) es inferior a la de la referencia Q8_0 (0,945).
- No probado: visión, documentos de 100k, 250k y 500k tokens, los pesos originales y cuantizaciones de terceros no fueron evaluadas.
- Idiomas: no se especifican idiomas soportados en la información disponible; las pruebas fueron en inglés.
- Licencia: MIT declarada en la model card del modelo base, aunque la model card original no publica el archivo LICENSE; el autor incluye el texto estándar de MIT.
- Carácter no oficial: la cuantización no está hecha ni respaldada por el publicador del modelo base.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/rafikiaos/Ling-3.2-air-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- llama.cpp (arquitectura y herramienta de conversión): https://github.com/ggml-org/llama.cpp
