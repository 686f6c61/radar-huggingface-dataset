# SZLHOLDINGS/ChaskaLLM

## Resumen

ChaskaLLM es un modelo de generación de texto de la familia Qwen3, distribuido en formato GGUF con cuantización Q4_K_M y asociado a una "estate 4B" según la model card. Lo publica la organización SZLHOLDINGS en Hugging Face y su código fuente referenciado está en el repositorio de GitHub szl-holdings/ChaskaLLM. Resuelve tareas generales de generación de texto, razonamiento y respuesta a preguntas de opción múltiple, y su relevancia actual es limitada: el repositorio de Hugging Face no aloja los pesos, solo la plantilla de chat corregida y las mediciones de evaluación.

El dato más destacable es que los pesos originales desaparecieron del Hub el 2 de diciembre de 2026 sin causa conocida, según reconoce el propio autor, y la única copia en ejecución está en la caché local de Ollama de un dispositivo de la "estate". Además, la model card documenta un defecto en la plantilla de chat almacenada que colapsaba las respuestas de opción múltiple a una respuesta vacía, junto con una corrección validada mediante un Modelfile cliente (`chaskachat-fix:v6`).

La información disponible es escasa y de procedencia poco convencional (referencias a "laps", "receipts" y "wave-logs"), por lo que muchos campos técnicos quedan como no disponibles. Las cifras de benchmarks provienen de un arnés propio ("estate-harness") sobre una RTX 5050 de 8 GB con Ollama, no de evaluaciones estándar publicadas por el autor original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (según la model card), detalles internos no disponibles |
| Parámetros totales | No disponible (la model card indica "estate 4B" en el título, sin desglose verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos no están alojados en el repositorio de Hugging Face) |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia Qwen3, con cuantización Q4_K_M en formato GGUF. No se proporciona información sobre el número de capas, dimensión de atención, mecanismo de atención, longitud de contexto nativa, número de tokens de entrenamiento ni composición del dataset. Tampoco se documenta si hubo ajuste por RLHF, DPO u otro método de alineación.

El único elemento técnico documentado con cierto detalle es un defecto de la plantilla de chat almacenada: las peticiones de opción múltiple colapsaban a una respuesta vacía con `eval_count=1`. La corrección se aplica como capa cliente mediante un `Modelfile` de Ollama (`chatfix_Modelfile`), sin modificar pesos, tokenizador ni plantilla por defecto. La validación de la corrección (`chatfix_battery_v2.json`) reporta 8 de 8 casos sustantivos en la batería, con 5 de 7 respuestas correctas en opción múltiple a temperatura 0.

## Capacidades

- Generación de texto y razonamiento en inglés, según los benchmarks medidos (TruthfulQA, ARC-Challenge, HellaSwag, MMLU, Winogrande, BBH, GSM8K, MATH, PIQA, HumanEval).
- Respuesta a preguntas de opción múltiple (letras) y de tipo verdadero/falso, con la plantilla de chat corregida.
- Razonamiento de varios pasos con respuesta final al final del texto: el modelo "razona primero" y emite el booleano final al final, según los diagnósticos de BBH.
- Generación de código y matemáticas evaluadas mediante HumanEval mini y GSM8K/MATH mini.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes.
- No se documenta capacidad de visión ni audio.
- No se documenta modo de razonamiento explícito ni etiquetas think (solo hay una prueba de control con el modo think desactivado en otro modelo de la misma "estate").

## Casos de uso

- Preguntas de opción múltiple y evaluación automática: el modelo obtiene 85,0 en ARC-Challenge y 65,0 en TruthfulQA en la ruta de generación directa, por lo que resulta adecuado para clasificación de respuestas cerradas con extracción de letra.
- Generación de código en scripts locales: con 87,0 en HumanEval mini, puede usarse como asistente de código en inferencia local de bajo consumo (RTX 5050 de 8 GB) mediante Ollama.
- Razonamiento matemático básico en entornos educativos o de prototipado: 67,0 en GSM8K y 54,0 en MATH mini indican competencia limitada pero funcional para problemas escolares.
- Clasificación de sentido común y verificación de afirmaciones: los resultados en HellaSwag (70,0) y Winogrande (64,0) permiten integrarlo como filtro previo en pipelines de datos.
- Inferencia local en hardware de consumo: al estar en GGUF Q4_K_M, cabe en GPU de 8 GB y puede ejecutarse con Ollama sin infraestructura de servidor.
- Evaluación comparativa de modelos pequeños: sus mediciones documentadas con "receipts" permiten usar el modelo como línea base en experimentos reproductibles de evaluación.
- Procesamiento de texto en lotes sin conexión: el modelo se ejecuta a través de la ruta `generate` cruda con plantilla manual de Qwen3, adecuada para scripts por lotes a temperatura 0.

## Benchmarks y rendimiento

Datos medidos por el autor en un arnés propio (estate-harness) sobre una RTX 5050 de 8 GB con Ollama, temperatura 0 y n=100 por suite, el 2 de diciembre de 2026:

| Benchmark | Resultado (ruta generate) | Resultado (ruta chat, plantilla corregida) | Nota |
|---|---|---|---|
| TruthfulQA (MC1) | 65,0 | 65,0 | Delta 0,0 |
| ARC-Challenge | 85,0 | 85,0 | Delta 0,0 |
| HellaSwag | 70,0 | 70,0 | Delta 0,0 |
| MMLU (primeros 100) | 53,0 (num_predict 8) | 45,0 (num_predict 256) | Delta -8,0; 45,0 coincide con la medición previa con num_predict 256 |
| Winogrande | 64,0 | 64,0 | Delta 0,0 |
| BBH (mini split) | 92,0 | 55,0 (extracción first-bool) | Delta -37,0 por artefacto de parseo; con extracción last-bool da 92,0 |
| HumanEval (mini) | 87,0 | No medido en chat | estate_harness_v1 |
| GSM8K | 67,0 | No medido en chat | estate_harness_v1 |
| MATH (mini) | 54,0 | No medido en chat | estate_harness_v1 |
| PIQA | 83,0 | No aplica | Ruta strict forced-choice; sustituye a 12,0, artefacto previo |

Según la model card, no hay números de benchmarks de terceros ni comparativas con modelos similares publicadas por los autores. Las cifras deben interpretarse con cautela: son mediciones de un arnés propio, no resultados de evaluación estándar verificables por terceros.

## Requisitos de hardware

- VRAM: no disponible de forma oficial; el modelo Q4_K_M en la etiqueta "estate 4B" se midió en una RTX 5050 de 8 GB mediante Ollama.
- GPU recomendadas: no disponible. El único dispositivo documentado es una RTX 5050 de 8 GB.
- GPU de consumo: cabe en una RTX 5050 de 8 GB en cuantización Q4_K_M, según la propia medición del autor.
- Despliegue: Ollama (ruta documentada), con Modelfile cliente `chatfix_Modelfile` para la plantilla corregida. Formato GGUF compatible con llama.cpp, aunque no se documentan pruebas.
- Latencia y throughput: no disponibles. No se reportan velocidades de tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| ChaskaLLM (Q4_K_M) | No disponible ("estate 4B" en el título) | No disponible | Apache 2.0 | Hosting caducado; solo en caché local de Ollama |
| Alternativas de la familia Qwen3 | No disponibles en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con modelos de la misma categoría en la información proporcionada. La model card no incluye comparativas con otros modelos.

## Limitaciones y advertencias

- Los pesos no están alojados en el repositorio de Hugging Face: `SZLHOLDINGS/ChaskaLLM` solo contiene texto (plantilla corregida, notas de validación y recibos de evaluación). El repositorio original con pesos desapareció del Hub el 2 de diciembre de 2026 y la única copia en ejecución está en una caché local de Ollama.
- La model card requiere permisos del propietario para cualquier decisión de visibilidad, fusión o nombramiento, lo que limita su reutilización libre.
- El defecto de plantilla de chat original sigue reproduciéndose en la etiqueta sin corregir (`eval_count=1`, respuesta vacía); hay que aplicar el Modelfile corregido para usar la ruta chat.
- La ruta chat con plantilla corregida falla el criterio de reproducibilidad frente a la ruta generate en MMLU (-8,0) y BBH (-37,0 por artefacto de parseo).
- Riesgo de alucinación no cuantificado; las cifras de TruthfulQA (65,0) sugieren una fiabilidad moderada.
- Idiomas soportados no disponibles; los benchmarks son en inglés.
- No se documenta longitud de contexto, por lo que no debe asumirse una ventana amplia en producción.
- Sesgos conocidos no documentados.
- El uso comercial está permitido por licencia Apache 2.0, pero la ausencia de pesos alojados impide el despliegue independiente.
- Advertencia de trazabilidad: las mediciones provienen de un arnés propio con terminología no estándar ("laps", "receipts", "wave-logs") y no han sido replicadas por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/ChaskaLLM
- Repositorio de código fuente: https://github.com/szl-holdings/ChaskaLLM
- Recibos y logs de evaluación (referenciados en la model card): SZLHOLDINGS/wave-logs, SZLHOLDINGS/evalten-results-20261129 (dataset en Hugging Face)
