# stealth-model/ox-alpha

## Resumen

Ox Alpha es el nombre en clave con el que Z.ai publicó inicialmente GLM-5.3-Flash, un modelo de lenguaje multimodal de contexto largo (1M de tokens) que admite entrada de texto e imagen y llamadas a herramientas. Debutó el 20 de agosto de 2026 sin desarrollador identificado y fue revelado el 26 de agosto de 2026, cuando Z.ai liberó los pesos oficiales bajo licencia MIT en el repositorio zai-org/GLM-5.3-Flash.

El repositorio stealth-model/ox-alpha en Hugging Face actúa como punto de entrada del proyecto de seguimiento de Stealth Models: redistribuye cuantizaciones GGUF (Q5_K_XL e IQ2_XXS) para llama.cpp y documenta los resultados de la evaluación StealthMark 1.10.3. Según esos datos, el modelo obtiene una puntuación global de 43,8, con 39,1 en inteligencia general y 55,4 en inteligencia visual, destacando especialmente en tareas de reconstrucción de escenas en código (Ground Truth, 63,8) y de generación de personajes originales (Selfie, 76,6).

Su relevancia actual radica en que combina pesos abiertos bajo MIT, una ventana de contexto de un millón de tokens y capacidades multimodales, lo que lo sitúa como una alternativa desplegable en infraestructura propia frente a modelos propietarios de gama alta. No obstante, el repositorio no publica ficha técnica detallada: ni el número de parámetros, ni la arquitectura, ni la composición del entrenamiento están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | Q5_K_XL e IQ2_XXS (GGUF publicados por Stealth Models) |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 en este repositorio; MIT en los pesos oficiales de Z.ai (zai-org/GLM-5.3-Flash) |
| Formato de pesos | GGUF en este repositorio; formato de los pesos oficiales no disponible |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura del modelo: no se indica si se trata de un transformer denso, un modelo de mezcla de expertos (MoE) o una arquitectura híbrida. Tampoco se detallan el número de parámetros totales o activos, la cantidad de tokens de entrenamiento, la composición del corpus ni si se emplearon técnicas de ajuste como RLHF o DPO.

Los únicos datos técnicos confirmados son la longitud de contexto de 1M de tokens, la modalidad de entrada (texto e imagen), el soporte de llamadas a herramientas y una velocidad observada de aproximadamente 89 tokens por segundo en las pruebas de Stealth Models. El modelo se distribuye en cuantizaciones GGUF Q5_K_XL (calidad cercana a la original) e IQ2_XXS (pensada para equipos con 128 GB de memoria), lo que sugiere un modelo de gran tamaño, aunque no se concreta su cifra de parámetros.

## Capacidades

- Generación de texto con ventana de contexto de hasta 1M de tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Entrada multimodal: acepta texto e imágenes como entrada, con resultados destacados en tareas de inteligencia visual según StealthMark (55,4).
- Llamadas a herramientas (tool calling / function calling): confirmado en la ficha del modelo.
- Programación y reconstrucción de escenas en código: es la tarea donde obtiene su mejor resultado en Ground Truth (63,8) dentro de StealthMark 1.10.3.
- Generación creativa de personajes originales: 76,6 en la tarea Selfie, el mejor resultado del conjunto evaluado.
- Capacidades multilingües: no disponible (los idiomas soportados no se detallan).
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: la ventana de 1M de tokens permite mantener el historial completo de conversaciones extensas y documentación de producto sin truncar el contexto, reduciendo la pérdida de información en soporte técnico de varios turnos.
- Asistente sobre repositorios de código: al aceptar texto largo y llamadas a herramientas, el modelo puede indexar y consultar ficheros de un proyecto completo en una sola pasada de contexto y ejecutar funciones auxiliares para búsquedas o cálculos.
- Reconstrucción de interfaces o escenas a partir de imágenes: su rendimiento en Ground Truth (63,8) lo hace adecuado para generar código (HTML, CSS, SVG) que reproduzca una captura o diseño de referencia.
- Generación de personajes y material creativo: la puntuación de 76,6 en Selfie indica buen comportamiento en la creación de personajes originales a partir de una descripción breve, útil en prototipado de videojuegos o guiones.
- Análisis de documentos largos con imágenes intercaladas: informes, contratos o papers de cientos de páginas con figuras pueden procesarse en una única petición gracias al contexto de 1M y a la entrada visual.
- Despliegue en infraestructura propia con llama.cpp: los GGUF Q5_K_XL e IQ2_XXS permiten ejecutar el modelo en servidores locales sin depender de API externas, con la cuantización IQ2_XXS orientada a máquinas de 128 GB de memoria.
- Pipelines agénticos con múltiples pasos: el soporte de tool calling combinado con contexto largo facilita agentes que encadenan búsquedas, edición de código y verificación sobre un estado acumulado extenso.

## Benchmarks y rendimiento

Resultados de StealthMark 1.10.3 publicados en la model card del repositorio:

| Tarea | Puntuación |
|---|---|
| Global (StealthMark) | 43,8 |
| Inteligencia general | 39,1 |
| Inteligencia visual | 55,4 |
| Selfie | 76,6 |
| Beach | 76,3 |
| Ground Truth | 63,8 |
| Raccoon | 55,1 |
| Mona Lisa | 49,5 |
| Foresight | 47,0 |
| Last Hour | 38,0 |
| Stitchlight | 32,0 |
| Newton's Mirror | 27,6 |
| Latch | 3,6 (ejecución parcial, 4 de 5 niveles) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explícita; la model card indica que la cuantización IQ2_XXS está pensada para máquinas con 128 GB de memoria, y recomienda Q5_K_XL para calidad cercana a la original (requerirá bastante más memoria que IQ2_XXS, pero no se da la cifra).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el requisito mencionado de 128 GB para IQ2_XXS apunta a que no cabe en GPU de consumo individuales.
- Opciones de despliegue: los GGUF están preparados para llama.cpp; no se mencionan vLLM, Ollama, TGI ni otros motores.
- Latencia y throughput: aproximadamente 89 tokens por segundo en las pruebas de Stealth Models (hardware no especificado).

## Comparativa con modelos similares

La model card enlaza una comparación en StealthMark con DeepSeek V4.1 Flash, MiMo V2.6 Pro, Qwen 3.8 Flash y MiniMax M3.1 Flash, pero no se incluyen los valores numéricos de esa comparación en la información disponible.

| Modelo | Contexto | Licencia | Datos disponibles |
|---|---|---|---|
| Ox Alpha (GLM-5.3-Flash) | 1M tokens | MIT (pesos oficiales) / CC BY 4.0 (este repo) | StealthMark global 43,8; velocidad ~89 tok/s |
| DeepSeek V4.1 Flash | No disponible | No disponible | No disponible |
| MiMo V2.6 Pro | No disponible | No disponible | No disponible |
| Qwen 3.8 Flash | No disponible | No disponible | No disponible |
| MiniMax M3.1 Flash | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La ficha del repositorio no documenta arquitectura, número de parámetros ni datos de entrenamiento, lo que dificulta evaluar su idoneidad técnica antes de desplegarlo.
- El resultado de la tarea Latch es muy bajo (3,6) y corresponde a una ejecución parcial (4 de 5 niveles); en Newton's Mirror también obtiene un rendimiento discreto (27,6), por lo que el rendimiento es desigual según la tarea.
- Riesgo de alucinación: no cuantificado en la información disponible; como en cualquier modelo de lenguaje, debe validarse la salida en aplicaciones críticas.
- Idiomas soportados no disponibles: no puede confirmarse el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Licencias: este repositorio se publica bajo CC BY 4.0, mientras que los pesos oficiales de Z.ai están bajo MIT; conviene verificar qué licencia aplica a cada artefacto (GGUF frente a pesos originales) antes de un uso comercial.
- La cuantización IQ2_XXS implica una compresión agresiva y, previsiblemente, pérdida de calidad frente a Q5_K_XL; no se ofrecen métricas comparativas entre ambas.
- La velocidad de ~89 tokens por segundo procede de pruebas de terceros sin hardware especificado y no es extrapolable a otros entornos.
- Los enlaces a GLM-5.5 son especulativos según la propia model card ("maybe", "leaked") y no deben tomarse como información confirmada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stealth-model/ox-alpha
- Pesos oficiales de Z.ai: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF de Stealth Models: https://huggingface.co/stealth-model/GLM-5.3-Flash-GGUF
- Guía de Ox Alpha: https://stealthmodels.com/ox-alpha
- Revelación de identidad: https://stealthmodels.com/ox-alpha#identity
- Resultados de GLM-5.3-Flash: https://stealthmodels.com/benchmarks/models/glm-5.3-flash
- Comparativa con otros modelos abiertos: https://stealthmodels.com/benchmarks?models=glm-5.3-flash,deepseek-v4.1-flash,mimo-v2.6-pro,qwen3.8-flash,minimax-m3.1-flash
- Benchmark Ground Truth: https://stealthmark.ai/benchmarks/ground-truth
- StealthMark: https://stealthmark.ai/
- Jugar contra GLM-5.3-Flash: https://stealthmark.ai/models/glm-5.3-flash
- Leaderboard de StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Información sobre GLM-5.5 (especulativa): https://stealthmodels.com/glm-5-5
