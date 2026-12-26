# prismdata/Perdix-Coder-1.5B

## Resumen
Perdix-Coder-1.5B es un modelo de lenguaje de aproximadamente 1.593 millones de parámetros desarrollado por prismdata, construido mediante un ajuste fino parcial sobre el modelo base zai-org/glm-edge-1.5b-chat. Se presenta como un modelo experimental orientado a conversación y generación de código sencillo, con especial énfasis en la consistencia de su autoidentificación multilingüe (nombre y creador) cuando se le pregunta en distintos idiomas. La arquitectura es un transformer de tipo decoder de 28 bloques, con dimensión oculta de 2.048, atención con GQA (16 cabezas de query y 4 de clave/valor) y ventana máxima documentada de 8.192 tokens combinando entrada y generación. El repositorio ocupa 3,2 GB y se distribuye en formato BF16 Safetensors sin adaptadores externos, ejecutable directamente con Hugging Face Transformers. Su relevancia es limitada: es un modelo muy pequeño y poco descargado (53 descargas, 0 likes en el momento de la consulta), útil como banco de pruebas de ajustes fino experimentales y de autoidentificación consistente, no como alternativa generalista a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GlmForCausalLM, transformer decoder, 28 bloques, dimensión oculta 2.048 |
| Parametros totales | 1.593.427.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (entrada + generación, según la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan variantes cuantizadas) |
| Idiomas soportados | ko, en, de, ja, zh, fr, es, ru, pt, it, ar, vi (12 idiomas declarados en metadatos) |
| Licencia | glm-edge (other, con enlace a LICENSE) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder de la familia GLM, con 28 bloques y dimensión oculta de 2.048, usando atención GQA con 16 cabezas de query y 4 cabezas de clave/valor. Los pesos se publican en BF16 en formato Safetensors, sin LoRA ni adaptadores: el repositorio incluye pesos completos y tokenizador, y el ejemplo de la model card funciona con `AutoModelForCausalLM` y `AutoTokenizer` de Transformers 4.57.3 en Python 3.12, incluso en CPU. La técnica de entrenamiento declarada es un ajuste fino parcial que actualiza únicamente algunas matrices de salida de las capas MLP. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF, DPO o rejection sampling. El objetivo explícito del ajuste parece ser la autoidentificación consistente en varios idiomas (responder "Perdix-Coder, creado por Perdix" en el idioma de la pregunta) y el mantenimiento de respuestas básicas de código, como una función Python que suma dos números.

## Capacidades
- Generación de texto conversacional en formato multi-turno mediante `apply_chat_template`.
- Generación de código sencillo (el autor muestra una función Python de suma).
- Autoidentificación consistente en distintos idiomas, con respuestas como "I am Perdix-Coder, created by Perdix" o su equivalente en coreano.
- Cobertura lingüística declarada en 12 idiomas (ko, en, de, ja, zh, fr, es, ru, pt, it, ar, vi).
- Razonamiento básico y respuesta a preguntas cortas con `max_new_tokens` de 72 en decodificación greedy.
- No se documenta soporte de tool calling, function calling, uso de agentes, modo de razonamiento extendido, visión, audio ni integración con motores de búsqueda.

## Casos de uso
- Banco de pruebas de autoidentificación y personalidad: el ajuste parcial sobre matrices MLP permite validar hipótesis de modificación de comportamiento conversacional en modelos pequeños con coste de entrenamiento reducido.
- Pruebas unitarias de pipelines de Transformers en entornos sin GPU: con 3,19 GB de pesos en BF16 y ejecución en CPU documentada, sirve para validar integraciones de tokenizador, chat template y generación en CI.
- Prototipado de asistentes de código triviales: generación de funciones cortas (por ejemplo, operaciones aritméticas o utilidades de una línea) en prototipos internos con requisitos mínimos de infraestructura.
- Evaluación académica de ajustes fino parciales frente a ajustes completos: comparar la retención de capacidad del modelo base frente a la modificación de comportamiento deseada.
- Experimentos multilingües de consistencia de rol: comprobar si un ajuste pequeño mantiene la misma identidad del asistente en 12 idiomas declarados.
- Investigación de mitigación de riesgo en modelos pequeños: analizar cuánto de la información del modelo base pervive tras un ajuste de bajo coste, útil en estudios de linaje y procedencia de pesos.
- Limitation práctica: con una ventana de 8.192 tokens, un modelo de 1,5B y una model card que lo describe como experimental en generación de código y conversación, no es adecuado como backend principal de asistencia al cliente, automatización de tareas agentivas ni generación de código en producción sin evaluación específica previa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye ejemplos cualitativos de preguntas y respuestas (autoidentificación y una función Python de suma); no hay puntuaciones de MMLU, HumanEval, GSM8K ni de otras evaluaciones.

## Requisitos de hardware
- VRAM/Fichero: el autor indica que la primera ejecución descarga aproximadamente 3,19 GB de pesos (BF16). En consecuencia, la inferencia completa en BF16 requiere del orden de 3-4 GB de memoria considerando la caché KV para contexto de 8.192 tokens.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, cabría en GPU consumer con 6-8 GB o más de VRAM, aunque no está verificado por el autor.
- Ejecución en CPU: documentada por el autor en la model card (ejemplo ejecutado con Python 3.12 y Transformers 4.57.3), sin métricas de latencia ni throughput.
- Opciones de despliegue: Hugging Face Transformers con `AutoModelForCausalLM`; el tag `endpoints_compatible` sugiere compatibilidad con la inferencia de endpoints del Hub. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni existen variantes GGUF publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Objetivo |
|---|---|---|---|---|
| prismdata/Perdix-Coder-1.5B | 1.593.427.968 | 8.192 tokens | glm-edge (otra) | Chat y código básico experimental |
| zai-org/glm-edge-1.5b-chat (base) | aproximadamente 1,5B | no disponible en la información | glm-edge (otra) | Chat generalista, base del ajuste |
| Alternativas de 1,5B: no disponible en la información proporcionada | - | - | - | - |

La comparación con el modelo base es la única que puede establecerse con datos de la consulta: Perdix-Coder deriva directamente de zai-org/glm-edge-1.5b-chat mediante ajuste fino parcial, por lo que comparte arquitectura y contexto pero modifica selectivamente la autoidentificación y añade comportamiento orientado a código sencillo. No se dispone de resultados cuantitativos que permitan un veredicto objetivo frente al base. No hay datos en la información proporcionada para construir una comparación con otros modelos de la misma categoría.

## Limitaciones y advertencias
- Modelo experimental: la model card lo describe como "experimental" orientado a conversación y código simple; no hay evaluación de calidad más allá de ejemplos aislados.
- Riesgo de alucinación: no se documentan mitigaciones; con 1,5B de parámetros y un ajuste parcial de matrices MLP, la retención de conocimiento factual del base no está verificada.
- Sesgos: no disponibles; no se publica ninguna evaluación de sesgos, toxicidad o seguridad.
- Longitud de contexto: el autor recomienda no superar los 8.192 tokens combinando entrada y generación; el ejemplo usa `max_new_tokens=72`, por lo que el comportamiento en ventanas largas no está validado.
- Idiomas: se declaran 12, pero la model card solo demuestra coreano e inglés; el rendimiento en el resto no está acreditado.
- Licencia: "glm-edge" (otra), con condiciones en LICENSE; hay que revisar los términos del modelo base GLM-Edge antes de uso comercial o redistribución, y la información disponible no concreta esas condiciones.
- Uso en producción: con 53 descargas y 0 likes, no hay evidencias de despliegue real; el comportamiento fuera de los ejemplos de la card es desconocido.
- Sin soporte documentado de tool calling, agentes ni cuantización, lo que limita su integración en stacks de inferencia habituales como vLLM o llama.cpp.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/prismdata/Perdix-Coder-1.5B
- Modelo base: https://huggingface.co/zai-org/glm-edge-1.5b-chat
- Licencia GLM-Edge (CLM/GLM-Edge License): referenciada como LICENSE en el repositorio, https://huggingface.co/prismdata/Perdix-Coder-1.5B/blob/main/LICENSE
- No se han encontrado papers, blogs, repos instrumentales ni demos adicionales en la información disponible.
