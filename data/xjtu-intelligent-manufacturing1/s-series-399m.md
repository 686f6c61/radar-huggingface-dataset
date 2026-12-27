# XJTU-Intelligent-Manufacturing1/S-Series-399M

## Resumen

S-Series-399M es un modelo de lenguaje de 399 millones de parámetros desarrollado por el grupo de investigación XJTU-Intelligent-Manufacturing1 (Universidad Xi'an Jiaotong) para tareas de comprensión lectora y respuesta a preguntas extractiva en inglés y chino, con especial énfasis en la extracción de fechas, horas y cantidades presentes en un pasaje. Parte del checkpoint instruction-tuned HuggingFaceTB/SmolLM2-360M-Instruct, sobre el que el equipo aplicó una expansión selectiva del decodificador seguida de edición directa de pesos.

La arquitectura mantiene 32 bloques decodificador y un residual stream de 960 dimensiones, pero ensancha la atención (de 15 a 20 cabezas de consulta con 5 cabezas clave-valor, es decir, atención con consultas agrupadas de ratio 4:1) y las capas feed-forward (de 2.560 a 2.752 canales SwiGLU por bloque). El resultado es un modelo compacto con contexto de 8.192 tokens, licencia Apache 2.0 y pesos publicados en safetensors y GGUF, ejecutable con Transformers o llama.cpp.

Es relevante ahora porque demuestra que la edición de pesos y la expansión interna de bloques sobre un modelo base pequeño permiten mejorar tareas de lectura extractiva sin reentrenar desde cero, aunque con resultados todavía irregulares fuera de su dominio objetivo (por ejemplo, 0,00 % de abstención correcta en SQuAD 2.0 cuando la respuesta no está en el texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Llama) con GQA y SwiGLU; 32 bloques, hidden size 960 |
| Parametros totales | 399.176.640 (399M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones estándar de llama.cpp); safetensors en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un checkpoint que heredó el modelado de lenguaje de 4 billones (4T) de tokens de preentrenamiento upstream, seguido de supervised fine-tuning (SFT) para patrones de instrucción y DPO para refinar las respuestas. XJTU mantuvo las 32 capas y el residual stream de 960 dimensiones para conservar embeddings de entrada, vocabulario de salida e interfaces entre bloques, y amplió la capacidad interna de cada bloque: atención con 20 cabezas de consulta repartidas sobre 5 cabezas clave-valor (4 consultas por KV head) y feed-forward con 192 canales SwiGLU adicionales por bloque (2.752 canales).

Sobre esa expansión se aplicó una edición directa de pesos guiada por mediciones de activaciones, ajustando pesos seleccionados para adaptar el modelo a lectura de pasajes en chino e inglés. No se indica el volumen de tokens adicionales usados en esa fase ni si hubo un ciclo completo de preentrenamiento tras la expansión.

## Capacidades

- Generación de texto y respuesta a preguntas extractiva: devuelve respuestas cortas extraídas de un pasaje dado.
- Comprensión lectora en inglés y chino, con especial rendimiento en fechas, horas y cantidades (100 % de exact match en horas en ambos idiomas y en cantidades en inglés según la evaluación del autor).
- Plantilla de chat propia incluida en el repositorio.
- Compatibilidad con pipelines de `text-generation` de Transformers y con text-generation-inference.
- Inferencia local mediante Transformers o llama.cpp gracias a los pesos GGUF.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento, visión ni audio.

## Casos de uso

- Extracción de fechas y horas en documentos logísticos o partes de trabajo: el modelo está específicamente evaluado en ese tipo de campos, con coincidencia exacta del 100 % en horas en las pruebas dirigidas del autor.
- Procesamiento de documentos de ingeniería en chino: extracción de cantidades, ubicaciones y nombres desde especificaciones o informes, aprovechando que es uno de los pocos modelos pequeños con lectura bilingüe en y zh.
- Resumen extractivo de fichas de mantenimiento industrial: con 8.192 tokens de contexto puede ingerir una orden de trabajo completa y devolver campos concretos.
- Componente de preprocesado en pipelines RAG: pasa el contexto recuperado y una pregunta corta, y el modelo responde con una frase breve, útil para ahorrar tokens frente a modelos grandes.
- Asistente de lectura en local y entornos sin GPU dedicada: con pesos GGUF y 399M de parámetros puede correr en CPU, adecuado para prototipos o despliegue en el borde.
- Generación de pares pregunta-respuesta para conjuntos de datos de comprensión lectora en chino e inglés, dado su entrenamiento específico en esta tarea.
- Clasificación auxiliar o etiquetado rápido en entornos educativos donde no se dispone de GPU de datacenter.

## Benchmarks y rendimiento

Resultados publicados por el autor (BF16, plantilla de chat propia, decodificación greedy, prompts idénticos entre modelos; Qwen3 con modo de pensamiento desactivado):

| Tarea | S-Series-399M | Qwen2.5-0.5B-Instruct | Qwen3-0.6B |
|---|---|---|---|
| Test dirigido bilingüe (extracción) | 80,97 F1 / 75,00 % EM | no disponible | no disponible |
| Cantidades catalogo chino / inglés | 77,57 / 84,38 F1 | no disponible | no disponible |
| CMRC 2018 | 56,66 F1 | no disponible | no disponible |
| XQuAD inglés | 46,33 F1 (diferencia 0,85 F1 frente a Qwen2.5) | no disponible | no disponible |
| SQuAD 2.0 subconjunto con respuesta presente | 60,42 F1 | 36,63 F1 | 21,91 F1 |
| SQuAD 2.0 subconjunto con respuesta ausente (abstención) | 0,00 % | no disponible | no disponible |
| SQuAD 2.0 total (ponderación equitativa) | 30,21 F1 | no disponible | no disponible |
| XQuAD chino | por debajo de ambos Qwen (intervalos por debajo de cero) | no disponible | no disponible |

El autor advierte de que las muestras públicas son pequeñas: el intervalo bootstrap del 95 % para la ventaja en SQuAD 2.0 incluye el cero. En CMRC 2018, el 43,75 % de las respuestas fueron exactas y otro 37,50 % parciales. No hay datos publicados más allá de los citados.

## Requisitos de hardware

- VRAM estimada: unos 1,6-1,8 GB en BF16 para pesos (~799 MB) más caché KV y overhead de activaciones; en cuantización de 8 bits rondaría 0,6-0,9 GB y en 4 bits entre 0,35 y 0,5 GB.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM en BF16 (GTX 1650, T4, RTX 4090 sobrada); H100/A100 innecesarias para esta escala salvo en tareas de lote masivo.
- Cabe en GPU de consumo y en CPUs modernas con llama.cpp.
- Opciones de despliegue: Transformers (inferencia en Python), llama.cpp, Ollama (a partir de GGUF convertido), text-generation-inference; no se documenta integración específica con vLLM.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, la inferencia en GPU de consumo debería situarse en decenas de tokens por segundo, pero es una estimación no publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| S-Series-399M | 399M | 8.192 | Apache 2.0 | 60,42 F1 en SQuAD 2.0 con respuesta presente; 46,33 F1 en XQuAD inglés; abstención 0 % | safetensors + GGUF en HF |
| Qwen2.5-0.5B-Instruct | ~500M | no disponible en la ficha | no disponible en la ficha | 36,63 F1 en el subconjunto con respuesta de SQuAD 2.0; superior en XQuAD chino | no disponible en la ficha |
| Qwen3-0.6B | ~600M | no disponible en la ficha | no disponible en la ficha | 21,91 F1 en el subconjunto con respuesta de SQuAD 2.0 | no disponible en la ficha |
| SmolLM2-360M-Instruct | 360M | no disponible en la ficha | no disponible en la ficha | base de partida, sin resultados comparativos en la información | no disponible en la ficha |

Nota: la comparativa usa únicamente los datos publicados en la model card; la mayoría de campos de los modelos Qwen no aparecen en la información disponible.

## Limitaciones y advertencias

- Abstención nula: en SQuAD 2.0 la tasa de abstención correcta es 0,00 %, por lo que el modelo tiende a inventar una respuesta cuando no está en el pasaje. Es un riesgo serio para producción en tareas de QA abierto.
- Las ganancias sobre Qwen son pequeñas y con intervalos de confianza que incluyen el cero en SQuAD 2.0; en XQuAD chino queda por debajo de Qwen2.5 y Qwen3.
- Los idiomas están limitados a inglés y chino; no hay indicación de cobertura de castellano ni de otros idiomas.
- Los benchmarks son muestras pequeñas y propias del autor en su test dirigido; no hay evaluación independiente.
- Riesgo de alucinación en nombres y ubicaciones (50 % de exact match en nombres según la prueba del autor).
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías de rendimiento fuera de la tarea de lectura extractiva.
- Es un modelo de 399M con cuantización en GGUF; la precisión puede degradarse más en cuantizaciones muy agresivas.
- La expansión de capas y edición de pesos es un procedimiento poco documentado en detalle (no se especifica número de pasos ni volumen de datos de la edición), lo que dificulta reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/XJTU-Intelligent-Manufacturing1/S-Series-399M
- Informe ilustrado (PDF): https://huggingface.co/XJTU-Intelligent-Manufacturing1/S-Series-399M/resolve/main/figures/S-Series-399M-Illustrated.pdf?download=true
- Resultados solo (PDF): https://huggingface.co/XJTU-Intelligent-Manufacturing1/S-Series-399M/resolve/main/figures/S-Series-399M-Results.pdf?download=true
- Informe técnico en el repositorio: `TECHNICAL_REPORT.md`
- Métodos de evaluación: `evaluation/METHODS.md`
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
