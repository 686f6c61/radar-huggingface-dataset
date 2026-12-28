# Vadimohka/nauch-bel-gemma-4-e4b-v7.1

## Resumen

NAUCH BEL · Gemma 4 E4B · 7.1 es un checkpoint de investigación de generación de texto en bielorruso, publicado por el proyecto NAUCH BEL bajo la cuenta de Hugging Face Vadimohka. Se trata de un ajuste fino completo (*full fine-tune*) y exclusivamente textual del componente de lenguaje de Google Gemma 4 E4B (revisión `11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd`), orientado a la generación de texto en bielorruso y a la respuesta de preguntas sin documentos adjuntos en la consulta.

El modelo se distribuye en FP32 con todos los pesos de lenguaje aprendidos, incluidos los *embeddings* de entrada por capa (PLE). El entrenamiento combinó continuación de textos bielorrusos, instrucciones, afirmaciones breves, preguntas derivadas y las preguntas originales del proyecto, a partir de fuentes enciclopédicas, ediciones digitalizadas, documentos oficiales, noticias y materiales científicos. El último paso de entrenamiento fue el 59.439, el 24 de diciembre de 2026.

Su relevancia es acotada pero clara: cubre un idioma con muy pocos modelos ajustados de forma abierta y lo hace sobre una base moderna (Gemma 4), con licencia Apache 2.0 y pesos verificables. No obstante, es un artefacto de investigación con una evaluación interna muy limitada y sin validación tras la conversión a Safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (`gemma4_text`) |
| Parametros totales | 7.463.013.376 elementos en 623 tensores entrenables, incluidos PLE |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (ancho de las ventanas de entrenamiento) |
| Tipos de cuantizacion | no disponible (la release se distribuye únicamente en FP32) |
| Idiomas soportados | bielorruso (`be`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32, cinco archivos más índice; 665 tensores contando 42 escalas constantes de capa) |

Otros datos de la ficha del autor: revisión de la base `11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd`, configuración exportada con Transformers 5.23.0 y Tokenizers 0.23.1, tamaño del repositorio de 29,9 GB, y ausencia de `lm_head.weight` en el índice por estar la matriz de salida ligada a los *embeddings* de entrada.

## Arquitectura y entrenamiento

Arquitectura de transformer causal (`Gemma4ForCausalLM`, módulo `gemma4_text`) heredada de Gemma 4 E4B, con pesos de entrada por capa (PLE). El modelo es *text-only*: no acepta audio, imagen ni vídeo. La matriz de vocabulario de salida está atada a los *embeddings* de entrada y las escalas de *embedding* y los búferes de RoPE se reconstruyen desde la implementación de Transformers. No se documenta ningún mecanismo adicional como decodificación especulativa, atención lineal o modo de razonamiento con etiquetas think.

El ajuste se realizó sobre un plan de entrenamiento de 736.353 presentaciones y 338.350.565 posiciones objetivo (con repeticiones), en ventanas de 2.048 tokens. La mezcla incluía continuación de textos bielorrusos, instrucciones, afirmaciones breves, preguntas derivadas y las preguntas originales del proyecto, sobre corpus enciclopédicos, ediciones digitalizadas, documentos oficiales, noticias y materiales científicos, en la edición 7.1 del corpus. Las correcciones posteriores del corpus y de las preguntas no están incluidas en estos pesos. No se menciona RLHF, DPO ni preferencia humana en la información disponible. La entrega excluye datos de entrenamiento, momentos de AdamW, generadores aleatorios y registros.

## Capacidades

- Generación de texto en bielorruso, orientada a continuación de texto y a respuesta de preguntas.
- Respuesta a preguntas sin documentos en la consulta (formato de instrucción con bloque de tarea y bloque de respuesta).
- Seguimiento básico de instrucciones mediante un protocolo de *prompt* específico descrito en la model card.
- Formato de petición reproducible con un único token BOS y texto plano; no se documenta un chat template.
- No soporta visión, audio ni vídeo (el modelo deja explícitamente fuera esas modalidades).
- No se documentan *tool calling*, *function calling*, uso como agente ni razonamiento multi-paso.
- No se documenta modo de pensamiento ni etiquetas think.
- Multilingüismo: solo bielorruso declarado en `language: be`; no se garantiza competencia en otros idiomas.

## Casos de uso

- Aprendizaje supervisado de bielorruso: generación de textos de ejemplo para estudiantes e investigadores que necesiten material sintético en bielorruso, usando el formato de instrucción documentado y verificando las salidas.
- Normalización de textos digitalizados: continuación y reescritura de ediciones digitalizadas y documentos oficiales bielorrusos, tarea para la que el corpus de entrenamiento es afín.
- Asistente de consulta enciclopédica en un entorno cerrado: integración en una herramienta interna de Q&A en bielorruso, con recuperación externa y validación humana, dado que el modelo se entrenó para responder sin documentos y tiende a completar detalles no confirmados.
- Investigación en evaluación lingüística: uso del checkpoint como línea base reproducible (paso 59.439, FP32, versión exacta de Transformers) para comparar futuros ajustes en bielorruso.
- Generación de respuestas breves o afirmaciones: producción de frases cortas y respuestas concisas en bielorruso para catálogos, fichas o glosarios, con revisión editorial posterior.
- Prototipado de pipelines de generación en Transformers: validación de carga, tokenización y generación en un entorno con Transformers con soporte de Gemma 4 y Accelerate, sin dependencia de código remoto.

## Benchmarks y rendimiento

La única métrica publicada es la evaluación interna del proyecto: en la “diagnóstica abierta 7.1”, en el último paso de entrenamiento, la relectura contó como respuesta completa 43 de 112 tareas. De 16 familias con pregunta didáctica relacionada, ambas formulaciones se resolvieron en 5 familias; de 16 familias sin pregunta didáctica relacionada, ninguna de las dos formulaciones se resolvió. El autor advierte explícitamente de que la panel es pequeño y reutilizado muchas veces y no permite estimar calidad en preguntas nuevas arbitrarias. Además, la generación no se ejecutó tras la conversión.

No hay datos de MMLU, HumanEval, GSM8K ni comparativas publicadas.

## Requisitos de hardware

- VRAM: los pesos en FP32 ocupan aproximadamente 27,8 GiB, según la propia model card, sin contar memoria para carga, contexto y generación.
- La release se distribuye solo en FP32; no se publican cuantizaciones (GGUF, AWQ, GPTQ, bitsandbytes) ni instrucciones para generarlas.
- Recomendación de GPU: no disponible en la información. Por volumen de pesos en FP32, encaja en GPU profesionales de gran memoria (A100 80 GB, H100 80 GB) con holgura; no cabe en tarjetas de consumo de 24 GB (RTX 4090) en su formato nativo.
- Opciones de despliegue documentadas: únicamente Transformers (5.23.0) con Accelerate (1.15.0) y `device_map="cpu"` para el ejemplo de reproducción. No se documentan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.
- Nota: el ejemplo de la model card no ejecutó generación durante la exportación, por lo que el rendimiento real de inferencia no está verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NAUCH BEL Gemma 4 E4B v7.1 | 7.463.013.376 (FP32) | 2.048 tokens (ventanas de entrenamiento) | Apache 2.0 | Hugging Face, solo safetensors FP32 |
| google/gemma-4-E4B | no disponible en la información proporcionada | no disponible | no disponible en la información proporcionada | Hugging Face |
| Otros ajustes en bielorruso | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (ajustes abiertos en bielorruso o variantes de Gemma 4) en la búsqueda realizada, por lo que la comparativa se limita al modelo base declarado.

## Limitaciones y advertencias

- Riesgo de alucinación reconocido por el autor: errores de hecho, confusión entre objetos homónimos, adición de detalles no confirmados, repetición de texto y reproducción de fragmentos de los datos de entrenamiento.
- El modelo está pensado para investigación en generación en bielorruso y para responder sin documentos; no debe usarse como única base para decisiones de consecuencias graves.
- Evaluación interna muy limitada (43/112 respuestas completas en un panel pequeño y reutilizado), no generalizable a preguntas nuevas.
- Las correcciones posteriores del corpus y de las preguntas (ediciones posteriores a 7.1) no están incluidas en estos pesos.
- La generación no se verificó después de la conversión a Safetensors; solo se validaron configuración, equivalencia del tokenizador, formas, bytes y digests.
- Formato FP32: 27,8 GiB solo de pesos, lo que descarta su uso directo en GPU de consumo sin cuantizar.
- La licencia Apache 2.0 no transmite derechos sobre los corpus subyacentes.
- El proyecto no implica respaldo de Google DeepMind, autor del modelo base.
- Descargas y *likes* a cero en el momento de la consulta (repositorio creado el 27 de diciembre de 2026), sin evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vadimohka/nauch-bel-gemma-4-e4b-v7.1
- Modelo base: https://huggingface.co/google/gemma-4-E4B/tree/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd
- NOTICE del repositorio: https://huggingface.co/Vadimohka/nauch-bel-gemma-4-e4b-v7.1/blob/main/NOTICE
- LICENSE del repositorio: https://huggingface.co/Vadimohka/nauch-bel-gemma-4-e4b-v7.1/blob/main/LICENSE
- Metadatos de exportación: https://huggingface.co/Vadimohka/nauch-bel-gemma-4-e4b-v7.1/blob/main/export.json
- Digests de archivos: https://huggingface.co/Vadimohka/nauch-bel-gemma-4-e4b-v7.1/blob/main/SHA256SUMS
