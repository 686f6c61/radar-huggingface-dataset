# youshinh/syki-lite

## Resumen

syki-lite es un modelo de lenguaje en japonés derivado de `llm-jp/llm-jp-4-8b-instruct` mediante un proceso de compresión agresiva en tres etapas: poda de capas (de 32 a 16), recorte de vocabulario (de 196.608 a 32.768 tokens) y recuperación con QLoRA sobre un corpus reducido de 5.286 ejemplos. El resultado es un modelo de aproximadamente 3,76 mil millones de parámetros, distribuido en formato GGUF con cuantización Q4_K_M de 2,12 GiB, pensado para inferencia local en CPU y entornos con recursos limitados.

Lo desarrolla el usuario youshinh y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La relevancia del modelo reside en su enfoque de "destilación estructural": en lugar de entrenar desde cero, elimina capas intermedias concretas (conserva los índices 0-6, 8-10, 20-23 y 30-31) y reduce el vocabulario, aplicando después un ajuste fino con QLoRA para recuperar calidad tras la poda. La perplejidad en un conjunto de evaluación de 20 elementos cae de 1171,37 a 16,13 tras el proceso de recuperación.

El modelo es de nicho: está especializado en japonés, entrenado sobre un corpus muy pequeño y heterogéneo (libros técnicos, literatura de Aozora Bunko y preguntas de nivel educativo). No está pensado como un modelo de propósito general, sino como un ejemplo funcional de compresión de LLM para despliegue local en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`llm-jp-4`), 16 capas conservadas de 32 |
| Parametros totales | 3.758.231.552 (~3,76 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (indicado en el nombre "32k") |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos base en safetensors tras QLoRA |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`syki-lite-Q4_K_M.gguf`), safetensors |

## Arquitectura y entrenamiento

El modelo parte de `llm-jp/llm-jp-4-8b-instruct`, un transformer de 32 capas con 8,59 B de parámetros y vocabulario de 196.608 tokens. La compresión se realiza en tres fases. Primero, poda de capas: se conservan únicamente las capas con índices `[0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 20, 21, 22, 23, 30, 31]`, eliminando 16 capas intermedias y reduciendo el cómputo a la mitad. Segundo, recorte de vocabulario: el vocabulario se reduce de 196.608 a 32.768 tokens mediante SentencePiece UNIGRAM con `byte_fallback=True`, verificado con `<unk>` a 0 sobre un corpus de 2,15 millones de caracteres. Tercero, recuperación con QLoRA sobre 5.286 ejemplos (~2,15 M de caracteres) que incluyen ocho libros (ensayos sobre filosofía de la manufactura japonesa, ciencia de la madera, ensayos de Sori Yanagi, manuales de vivienda y materiales de madera, glosarios técnicos, "Sapiens" en dos volúmenes y "LIFE 3.0"), preguntas y respuestas de nivel de secundaria y bachillerato en lengua japonesa, y 16 obras de Aozora Bunko ("Rashomon", "La telaraña de la araña", "Corre, Melos", "Sangetsuki", "Kokoro", "Botchan", entre otras).

La innovación técnica es la combinación de poda de capas selectiva (no uniforme) con recorte de vocabulario y recuperación ligera, un pipeline que permite pasar de un modelo de 8,59 B a 3,76 B conservando coherencia en el dominio de entrenamiento. No se menciona en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en japonés, con especial solidez en registros formales y literarios presentes en el corpus de entrenamiento.
- Razonamiento y respuesta a preguntas de nivel educativo (secundaria y bachillerato) en japonés.
- Comprensión de textos literarios clásicos modernos japoneses (Aozora Bunko).
- Conocimiento técnico limitado a los dominios del corpus: ciencia de la madera, manufactura, filosofía y divulgación científica.
- No se ha documentado soporte de tool calling ni function calling en la información disponible.
- No se ha documentado soporte de agentes ni razonamiento multi-paso explícito.
- Capacidad multilingüe limitada al japonés; el vocabulario recortado a 32.768 tokens reduce la cobertura de otros idiomas.
- No se documenta modo de razonamiento explícito (thinking), visión ni audio.

## Casos de uso

- Asistente local de japonés en CPU: con 2,12 GiB en Q4_K_M, el modelo cabe en cualquier portátil y puede ejecutarse con llama.cpp sin GPU, lo que lo hace adecuado para aplicaciones de escritorio o embebidas que requieran privacidad total.
- Generación de texto literario y creativo en japonés: el corpus incluye obras de Aozora Bunko, por lo que el modelo reproduce estilos narrativos de la literatura japonesa moderna en tareas de continuación o reescritura.
- Respuesta a preguntas educativas: útil como tutor de lengua japonesa para niveles de secundaria y bachillerato, dado el componente de Q&A del corpus de entrenamiento.
- Procesamiento de documentación técnica sobre madera y materiales: el corpus incluye manuales y glosarios especializados, lo que permite consultas terminológicas en ese dominio concreto.
- Prototipado y experimentación con técnicas de compresión: sirve como caso de estudio reproducible de poda de capas, recorte de vocabulario y recuperación con QLoRA para investigadores que quieran replicar el pipeline.
- Despliegue en entornos con restricciones de memoria: al ocupar 2,12 GiB, puede integrarse en contenedores ligeros o dispositivos edge donde un modelo de 8 B no cabría.
- Filtrado y clasificación de texto japonés en pipelines de bajo coste: la ventana de 32k tokens permite procesar documentos largos en una sola pasada en hardware modesto.

## Benchmarks y rendimiento

| Metrica | Baseline (antes de QLoRA) | Post-QLoRA |
|---|---|---|
| Perplejidad en evaluación (20 elementos held-out) | 1171,37 | 16,13 |
| Loss en evaluación | 7,0659 | 2,7809 |

| Prueba de inferencia en CPU (`llama-bench -ngl 0`, Colab, 1 hilo) | Resultado |
|---|---|
| Prompt processing (`pp128`) | 10,25 tok/s |
| Token generation (`tg128`) | 3,16 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, JGLUE u otros) en la información disponible. Los datos de perplejidad corresponden a un conjunto de evaluación propio de solo 20 elementos, por lo que no son comparables con evaluaciones estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU en cuantización Q4_K_M (2,12 GiB de pesos); en FP16 serían aproximadamente 7,52 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060). Para FP16, una RTX 3060 de 12 GB o superior.
- Cabe en GPU de consumo: sí, en todas las GPU consumer actuales con 4 GB o más de VRAM en Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: en CPU con un solo hilo, 10,25 tok/s de procesamiento de prompt y 3,16 tok/s de generación (medido en Colab). El rendimiento en GPU no está documentado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Formato |
|---|---|---|---|---|---|
| syki-lite | ~3,76 B | 32.768 | Apache 2.0 | Japonés | GGUF, safetensors |
| llm-jp/llm-jp-4-8b-instruct (base) | 8,59 B | no disponible | no disponible | Japonés, inglés | safetensors |
| Modelos japoneses ligeros de ~3-4 B (p. ej. variantes de Swallow o llm-jp destilados) | ~3-4 B | variable | variable | Japonés | variable |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. El modelo base `llm-jp-4-8b-instruct` es el referente inmediato: syki-lite reduce parámetros a menos de la mitad y el vocabulario a un sexto, a costa de especializarse en un corpus muy reducido. No se dispone de datos de benchmarks que permitan comparar rendimiento con otras alternativas.

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeño (5.286 ejemplos, ~2,15 M de caracteres): el modelo puede sobreajustar a los dominios concretos de esos textos y generalizar mal fuera de ellos.
- Riesgo alto de alucinación en temas ajenos al corpus, especialmente en conocimiento factual actualizado, matemáticas o código.
- Vocabulario recortado a 32.768 tokens: cobertura limitada de otros idiomas y posible aumento de tokens necesarios para representar texto no japonés.
- La poda de capas no uniforme puede degradar capacidades del modelo base que no se hayan recuperado con los 5.286 ejemplos de QLoRA.
- Evaluación basada en solo 20 elementos held-out: la métrica de perplejidad no es representativa de la calidad general.
- Modelo de nicho sin benchmarks estándar publicados; no se recomienda para producción en tareas de propósito general sin evaluación propia.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `llm-jp/llm-jp-4-8b-instruct` y de los textos de entrenamiento (obras de Aozora Bunko son de dominio público en Japón, pero los libros técnicos y "Sapiens" o "LIFE 3.0" tienen derechos de autor vigentes; el uso de sus contenidos para entrenamiento puede tener implicaciones legales).
- El rendimiento medido en CPU es bajo (3,16 tok/s en generación con un hilo), lo que limita su uso interactivo sin GPU o sin paralelización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-lite
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4-8b-instruct
