# xxvoidsxx/Minico-M2-1.7B

## Resumen
Minico M2 (1.7B) es un modelo de lenguaje de 1.700 millones de parámetros desarrollado por Mincofficial (usuario de Hugging Face xxvoidsxx), obtenido mediante ajuste fino supervisado y aprendizaje por refuerzo sobre LiquidAI/LFM3-1.7B, el modelo pequeño de tipo transformer de Liquid AI. Su propuesta central es un modo de razonamiento explícito con tres niveles de esfuerzo configurables (`low`, `high` y `max`) que permiten al usuario controlar cuántos tokens dedica el modelo a pensar antes de responder, un mecanismo poco habitual en modelos de este tamaño.

El modelo se presenta como una alternativa de razonamiento eficiente para entornos con recursos limitados: según la model card, reduce un 22 % los tokens por respuesta respecto a su base y mejora la precisión cuando las respuestas se limitan a 16k tokens, aunque el propio autor reconoce que la mejora media de 2 puntos (75,4 frente a 73,4 sobre 8 benchmarks) queda dentro del intervalo de error y no está demostrada estadísticamente. Es relevante ahora porque explora el control del presupuesto de cómputo en modelos pequeños, un área activa para despliegues en producción con latencia y coste acotados.

El repositorio ocupa 3,5 GB, incluye pesos en safetensors con código personalizado (`custom_code`) y se distribuye bajo la licencia LFM1.0 de Liquid AI, no bajo una licencia permisiva estándar. El modelo no declara idiomas soportados y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM3-1.7B) |
| Parámetros totales | 1.728.801.536 (≈1,7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones usan respuestas de hasta 32k tokens, pero no se especifica la ventana de contexto del modelo) |
| Tipos de cuantización | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | LFM1.0 (licencia de Liquid AI, etiquetada como "other") |
| Formato de pesos | safetensors (con código personalizado, `custom_code`) |

## Arquitectura y entrenamiento
El modelo parte de LFM3-1.7B, un transformer de 1,7B parámetros de Liquid AI, y se ajusta mediante un pipeline de aprendizaje por refuerzo (RL) sobre tareas de razonamiento e instrucciones. La model card indica que los datos de RL incluyeron tareas de seguimiento de instrucciones en formatos similares a IFEval e IFBench, aunque sin preguntas de test, y que el entrenamiento añade una mejora de eficiencia de tokens de 0,915× (IC 95 % 0,881–0,951) respecto a la línea de esfuerzo aplicada solo por prompt. No se detalla el volumen de tokens de entrenamiento ni la composición completa del dataset.

La innovación destacable es el control de esfuerzo de razonamiento en tres niveles, implementado mediante una línea de instrucción de esfuerzo en el prompt de chat. El autor reconoce que buena parte de la ganancia de precisión y de ahorro de tokens (15 de los 22 puntos porcentuales) proviene únicamente de esa línea de prompt aplicada también al modelo base, no del entrenamiento. El repositorio usa `custom_code`, lo que implica que la carga del modelo requiere confiar en código remoto del autor. La model card menciona etiquetas think para el razonamiento interno.

## Capacidades
- Generación de texto conversacional y razonamiento multi-paso con modo de pensamiento explícito antes de responder.
- Control del presupuesto de razonamiento mediante tres niveles de esfuerzo (`low`, `high`, `max`), con distinto consumo de tokens y precisión.
- Razonamiento matemático: 95,8 en MATH-500 y 70,8 en AIME 2025–2026 en modo `high`.
- Generación de código: 95,2 en HumanEval+ y 52,9 en LiveCodeBench en modo `high`.
- Conocimiento general y científico: 60,3 en MMLU-Pro y 66,7 en GPQA Diamond.
- Seguimiento de instrucciones: 96,0 en IFEval y 65,0 en IFBench.
- Tareas de navegación web simulada en texto (82 de 100 en la comprobación interna del autor, no concluyente).
- Capacidades multilingües: no disponible; el modelo no declara idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Razonamiento matemático con presupuesto controlado: en modo `low` el modelo resuelve problemas con un consumo medio de 2.957 tokens por respuesta, adecuado para asistentes educativos donde la latencia importa más que la precisión máxima; en modo `max` alcanza 99,2 en MATH-500 para cálculo de alta exigencia.
- Generación de código en entornos con recursos limitados: con 95,2 en HumanEval+ y un tamaño de 1,7B, puede desplegarse en una sola GPU de consumo para autocompletado y generación de funciones en editores o pipelines de CI, aunque su rendimiento en LiveCodeBench (52,9) aconseja supervisión humana en código competitivo.
- Asistentes de razonamiento con control de coste: la selección de esfuerzo permite al operador fijar un presupuesto de tokens por consulta; la tabla de presupuesto del autor muestra que en modo `low` con 1k tokens se obtiene un 42,4 % de acierto medio, útil para clasificación y respuestas rápidas.
- Seguimiento de instrucciones en agentes: con 96,0 en IFEval y 65,0 en IFBench, el modelo puede ejecutar instrucciones de formato estricto en pipelines de extracción de datos o generación de informes estructurados.
- Evaluación de QA científico: con 66,7 en GPQA Diamond, sirve como modelo de apoyo para preguntas de nivel posgrado en dominios científicos, siempre con verificación posterior por su tendencia a la alucinación.
- Navegación web simulada en texto: el autor reporta 82 de 100 tareas resueltas en un navegador de texto simulado, lo que lo hace candidato para prototipos de agentes que operan sobre representaciones textuales de páginas.
- Despliegue en hardware de consumo: con 1,7B parámetros y pesos safetensors de 3,5 GB, cabe en GPUs de 8 GB en cuantización de 4 bits (estimación, no confirmada por el autor) para prototipos locales de razonamiento.

## Benchmarks y rendimiento
Resultados de la model card: 591 preguntas de test en 8 benchmarks, 2 intentos por pregunta, temperatura 0,6, top_p 0,95, respuestas de hasta 32k tokens (16k en IFEval, IFBench, MMLU-Pro y HumanEval+).

| Benchmark (preguntas) | M2 high | LFM3-1.7B | Diferencia (IC 95 %) | M2 low | M2 max |
|---|---|---|---|---|---|
| AIME 2025–2026 (60) | 70,8 | 68,3 | +2,5 (−5,8 a +10,8) | 53,3 | 70,0 |
| GPQA Diamond (99) | 66,7 | 62,6 | +4,0 (−2,0 a +10,1) | 55,1 | 65,2 |
| HumanEval+ (21) | 95,2 | 92,9 | +2,4 (0,0 a +7,1) | 92,9 | 95,2 |
| IFBench (50) | 65,0 | 60,0 | +5,0 (−6,0 a +16,0) | 54,0 | 67,0 |
| IFEval (100) | 96,0 | 93,5 | +2,5 (−0,5 a +6,0) | 90,5 | 94,5 |
| LiveCodeBench (51) | 52,9 | 48,0 | +4,9 (−1,0 a +11,8) | 43,1 | 50,0 |
| MATH-500 (60) | 95,8 | 97,5 | −1,7 (−6,7 a +2,5) | 93,3 | 99,2 |
| MMLU-Pro (150) | 60,3 | 64,0 | −3,7 (−8,3 a +1,0) | 58,3 | 65,3 |
| **Media** | **75,4** | **73,4** | **+2,0** (−0,3 a +4,3) | 67,6 | 75,8 |
| Tokens por respuesta | 6.787 | 8.683 | −22 % (0,782×) | 2.957 | 7.949 |
| Respuestas truncadas | 4,5 % | 11,2 % | — | 1,5 % | 5,5 % |

Rendimiento bajo presupuesto de tokens (media sobre los 8 benchmarks; respuestas más largas que el presupuesto cuentan como incorrectas):

| Presupuesto por respuesta | 1k | 2k | 4k | 8k | 16k |
|---|---|---|---|---|---|
| M2 high | 16,1 | 32,4 | 51,9 | 63,5 | 70,8 |
| M2 low | 42,4 | 56,2 | 61,1 | 65,3 | 66,8 |
| M2 max | 1,9 | 8,5 | 42,4 | 61,6 | 72,4 |
| LFM3-1.7B | 13,6 | 28,6 | 43,8 | 57,4 | 69,1 |
| LFM3-1.7B + línea de esfuerzo de M2 | 15,1 | 31,1 | 48,5 | 62,6 | 70,9 |

En chat, sobre 220 prompts nuevos juzgados por Qwen3.5-397B, la tasa de victoria de M2 fue del 49,1 % (IC 95 % 44,8–53,6), es decir, paridad con LFM3-1.7B. El autor advierte que ninguna diferencia individual es concluyente con corrección de Bonferroni (99,4 %) y que la mejora media no está demostrada.

## Requisitos de hardware
- VRAM estimada para inferencia: no confirmada por el autor. Con 1,7B parámetros, los pesos en fp16 ocupan unos 3,5 GB; en cuantización de 4 bits se estiman unos 1 GB, más overhead de contexto y KV cache.
- GPU recomendadas: por tamaño, cabe en RTX 3060/4060 de 8 GB y superiores en fp16; A100 o H100 no son necesarias para este tamaño, pero permitirían mayor throughput en batching.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: el repositorio usa `custom_code`, por lo que la carga requiere `trust_remote_code=True` en Transformers. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF limita el despliegue con llama.cpp sin conversión previa.
- Latencia y throughput: no disponibles de forma oficial; la model card reporta 6.787 tokens por respuesta en modo `high` y 2.957 en modo `low`, lo que da una idea del coste computacional relativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media en 8 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M2 1.7B | 1,7B | No disponible | 75,4 (high) | LFM1.0 | Hugging Face, safetensors |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | 73,4 | LFM1.0 | Hugging Face |
| Otros modelos pequeños de razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona una comparación con otros modelos pequeños sobre las mismas 591 preguntas, pero el fragmento disponible no incluye la tabla completa, por lo que no se pueden citar cifras de terceros. La comparación directa con LFM3-1.7B muestra paridad estadística en precisión media y una reducción del 22 % en tokens, atribuible en su mayor parte a la línea de esfuerzo del prompt.

## Limitaciones y advertencias
- La mejora media de +2,0 puntos (75,4 frente a 73,4) tiene un IC 95 % de −0,3 a +4,3: el autor reconoce que el modelo está a la par de su base, no demostradamente por encima.
- La mayor parte de la ganancia de precisión y de ahorro de tokens proviene de la línea de esfuerzo del prompt, que también mejora a LFM3-1.7B; el entrenamiento aporta solo una fracción.
- El modelo empeora en MATH-500 (−1,7) y MMLU-Pro (−3,7) respecto a la base.
- Riesgo de alucinación: no se publican evaluaciones de veracidad ni de calibración; el tamaño de 1,7B y el modo de razonamiento extenso no garantizan respuestas correctas en dominios abiertos.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no declarados; no hay evidencia de capacidades multilingües.
- Licencia LFM1.0: no es una licencia permisiva estándar; es necesario revisar sus términos antes de uso comercial, y el autor la etiqueta como "other".
- `custom_code`: requiere ejecutar código remoto del autor (`trust_remote_code=True`), lo que supone un riesgo de seguridad en producción.
- El autor advierte de que las tareas de AIME y GPQA se usaron durante el desarrollo y de que las comprobaciones de desarrollo no son parte del test final.
- Los resultados se obtuvieron con MLX en un Mac y con un juez Qwen3.5-397B; la reproducibilidad en otras plataformas no está garantizada.
- El repositorio no registra descargas ni valoraciones, y la fecha de creación (2026-12-13) es posterior a la de la mayoría de modelos de referencia, lo que dificulta la validación independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xxvoidsxx/Minico-M2-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM1.0: incluida en el repositorio como archivo LICENSE (no se dispone de URL pública en la información proporcionada)
- Paper, blog o demo: no disponibles en la información proporcionada.
