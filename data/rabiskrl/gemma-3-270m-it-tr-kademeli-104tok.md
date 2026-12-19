# rabiskrl/gemma-3-270m-it-tr-kademeli-104tok

## Resumen
`rabiskrl/gemma-3-270m-it-tr-kademeli-104tok` es un ajuste fino del modelo `google/gemma-3-270m-it` realizado por el usuario rabiskrl. Su objetivo es experimental: enseñar de forma escalonada (en tres fases) 70 palabras turcas de uso frecuente que el tokenizador original de Gemma fragmentaba en dos o más piezas, convirtiéndolas en tokens únicos. El resultado es una expansión del vocabulario del tokenizador de 262.145 a 262.249 entradas (104 tokens nuevos, incluyendo variantes de escritura con mayúscula y espacio inicial).

El modelo mantiene la arquitectura y el tamaño del base (268.165.376 parámetros, aproximadamente 270 millones), por lo que es un modelo pequeño orientado a generación de texto conversacional en turco e inglés. La relevancia de este trabajo es metodológica: documenta un procedimiento reproducible de expansión de vocabulario con congelación de embeddings previos y una penalización de "retracción" para evitar el uso innecesario de los nuevos tokens, con métricas antes/después en cada fase.

La ficha se basa exclusivamente en la model card y los metadatos del Hub; no hay información sobre benchmarks estándar ni sobre evaluación externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parámetros totales | 268.165.376 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el modelo base admite cuantización estándar, pero no se documenta en esta ficha) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 1,1 GB |
| Tokenizador | Extendido: 262.145 → 262.249 entradas (104 tokens nuevos en 3 fases) |
| Modelo base | `google/gemma-3-270m-it` |
| Librería | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 con 268 millones de parámetros. El ajuste no modifica la arquitectura de la red: solo amplía el vocabulario del tokenizador y entrena las filas de embedding correspondientes a los tokens nuevos. Gemma utiliza embeddings de entrada y salida compartidos (tied embeddings), de modo que cada token nuevo tiene una única fila que determina tanto su representación de entrada como su probabilidad de salida.

El procedimiento se organiza en tres fases con 20, 30 y 20 palabras respectivamente (30, 49 y 25 tokens contando variantes de escritura). Los candidatos se seleccionaron entre las 20.000 palabras turcas más frecuentes según wordfreq, filtrando aquellas que Gemma fragmentaba en dos o más piezas pero que un tokenizador turco propio (`rabiskrl/rk-tr-tokenizer-64k`) trataba como una sola, excluyendo nombres propios y palabras que ya se dividían correctamente en la frontera raíz-sufijo. Para cada palabra se contaron cuatro variantes de escritura (" palabra", " Palabra", "palabra", "Palabra") en tweets turcos y en el dataset Atlas; las variantes con una cuota igual o superior al 10 % se convirtieron en tokens independientes.

Las filas nuevas se inicializaron con la media de las filas de sus piezas originales (FVT). Durante cada fase se congelaron el cuerpo del modelo, las filas de Gemma y las filas de las fases anteriores, entrenando únicamente las filas nuevas con AdamW (lr 1e-3; 500 pasos en la fase 1 y 1.000 pasos en las fases 2 y 3, en una GPU T4). Los datos de entrenamiento combinan frases con la palabra nueva extraídas de tweets turcos (`yankihue/tweets-turkish`), `AlicanKiraz0/Turkce-Atlas-Instruct` y Wikipedia en turco (hasta 300 por variante), ejemplos de repetición de fases previas (hasta 100 por variante) y 2.000 textos turcos sin la palabra nueva. En las fases 2 y 3 se añadió una penalización de retracción (peso 0,5, margen 1) que penaliza al modelo cuando asigna más probabilidad a un token nuevo que al mejor token antiguo en posiciones donde no corresponde un token nuevo.

## Capacidades
- Generación de texto conversacional en turco e inglés, heredada del modelo base ajustado con instrucciones.
- Tokenización más eficiente de 70 palabras turcas frecuentes: cada una se codifica como un único token en lugar de dos o más.
- Manejo de variantes de escritura con mayúscula inicial y espacio inicial como tokens separados para las formas más frecuentes.
- Capacidad de continuar texto y responder preguntas en formato conversacional (hereda el formato instruct de Gemma 3).
- Soporte de tool calling / function calling: no documentado en esta ficha; depende del modelo base y no se detalla.
- Soporte de agentes y razonamiento multi-paso: no documentado; el tamaño de 270 M limita este tipo de tareas.
- Capacidades multilingües: turco e inglés; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; `gemma3_text` es un modelo de solo texto.

## Casos de uso
- Investigación sobre expansión de vocabulario: el modelo sirve como referencia reproducible para estudiar cómo añadir tokens a un tokenizador existente sin degradar el rendimiento previo, gracias a las métricas de preferencia, omisión y uso innecesario documentadas por fase.
- Procesamiento de texto turco en entornos con presupuesto de cómputo muy limitado: con 268 millones de parámetros puede ejecutarse en CPU o en GPU de gama baja para tareas de generación corta, clasificación o extracción en turco.
- Prototipado de asistentes conversacionales en turco: el modelo responde en formato instruct y codifica de forma más compacta palabras frecuentes del turco cotidiano (por ejemplo, "evet", "hayır", "yarın", "seviyorum"), lo que reduce el número de tokens por frase.
- Evaluación de técnicas de congelación de embeddings: los resultados comparativos de la model card (congelar frente a entrenar despacio, penalización de retracción con distintos pesos) son útiles para diseñar experimentos similares en otros idiomas.
- Análisis de fugas entre idiomas: la model card mide el uso de tokens turcos nuevos en textos en inglés (0 en las tres fases), lo que permite usar el modelo como caso de estudio de contaminación cruzada de vocabulario.
- Docencia y divulgación: el modelo ilustra de forma concreta el impacto del tokenizador en la eficiencia y en el comportamiento de un modelo pequeño, con métricas antes y después medibles y verificables.
- Generación de texto en turco para aplicaciones de bajo coste (chatbots simples, autocompletado, resúmenes cortos) donde no se requiere razonamiento complejo ni contexto largo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas propias del experimento de expansión de vocabulario:

| Fase | Tokens nuevos | Penalización | Preferencia (antes → después) | Omisión (después) | Uso innecesario en 100 textos TR | Uso en 100 textos EN |
|---|---|---|---|---|---|---|
| 1 | 30 | No | 7,6 % → 88,3 % | 2,4 % (248 usos / 6 omisiones) | 0 → 6 | No medido |
| 2 | 49 | 0,5 | 4,9 % → 75,6 % | 8,3 % (100 usos / 9 omisiones) | 9 → 11 | 0 |
| 3 | 25 | 0,5 | 6,1 % → 72,6 % | 8,6 % (85 usos / 8 omisiones) | 9 → 9 | 0 |

Comparación de métodos en la fase 2 (mismos datos, mismo examen, misma inicialización):

| Método | Preferencia fase 1 | Preferencia fase 2 | Omisión fase 2 | Uso innecesario en 100 textos TR |
|---|---|---|---|---|
| Antes de entrenar | 83,9 % | 4,9 % | 35,6 % | 9 |
| Filas de fase 1 entrenadas 10 veces más despacio | 75,4 % (olvido) | 82,0 % | 6,2 % | 20 |
| Filas de fase 1 congeladas | 83,9 % | 82,0 % | 7,3 % | 17 |
| Congeladas + datos mezclados con inglés y código | 83,9 % | 80,4 % | 5,2 % | 24 |
| Congeladas + penalización de retracción 1 | 83,6 % | 74,0 % | 13,2 % | 9 |
| Congeladas + penalización de retracción 0,5 | 83,9 % | 75,6 % | 8,3 % | 11 |

Retención de fases previas tras la fase 3 (modelo final, examen de la fase 3):

| Métrica | Antes del entrenamiento de fase 3 | Después |
|---|---|---|
| Fase 1: usos / omisiones | 109 / 6 | 115 / 6 |
| Fase 2: usos / omisiones | 107 / 18 | 112 / 16 |
| Uso innecesario en 100 textos TR | 9 | 9 |
| Uso innecesario en 100 textos EN | 0 | 0 |

## Requisitos de hardware
- VRAM estimada para inferencia: con 268 millones de parámetros en fp16/bf16, aproximadamente 0,5-0,6 GB de pesos más la caché KV; en cuantización de 8 bits, alrededor de 0,3 GB; en 4 bits, alrededor de 0,2 GB. El tamaño del repositorio en el Hub es de 1,1 GB, lo que incluye pesos y otros ficheros.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el entrenamiento documentado se realizó en una T4.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y también en CPU.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta en el Hub) y endpoints compatibles; no se documentan integraciones específicas con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rabiskrl/gemma-3-270m-it-tr-kademeli-104tok` | 268.165.376 | No disponible | tr, en | Gemma | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `google/gemma-3-270m-it` (modelo base) | ~270 M | No disponible en esta ficha | Multilingüe (según el modelo base) | Gemma | Hugging Face, ampliamente disponible |
| `rabiskrl/rk-tr-tokenizer-64k` | No aplica (tokenizador) | No aplica | Turco | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la única comparación cuantitativa es la del propio experimento frente al modelo base antes del ajuste.

## Limitaciones y advertencias
- Tamaño reducido: con 268 millones de parámetros, el modelo tiene capacidad limitada para razonamiento complejo, matemáticas avanzadas, generación de código extenso o tareas de múltiples pasos.
- Sesgos: no se documentan análisis de sesgos; al entrenarse parcialmente con tweets turcos, puede heredar sesgos de ese corpus.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; el modelo base instruct de 270 M tiene tendencia a inventar datos en preguntas factuales.
- Uso innecesario de tokens nuevos: la model card reporta hasta 9-11 usos innecesarios de tokens nuevos en 100 textos turcos sin esas palabras, lo que puede producir elecciones léxicas extrañas en generación libre.
- Omisión de tokens nuevos: entre el 2,4 % y el 8,6 % de las veces el modelo escribe la palabra con sus piezas antiguas en lugar del token nuevo.
- Contexto: la longitud máxima de contexto no está documentada en esta ficha; conviene consultar la del modelo base antes de usarlo en producción.
- Idiomas: solo turco e inglés; no hay soporte documentado para otros idiomas.
- Licencia: sujeta a los términos de la licencia Gemma de Google; es necesario revisar las restricciones de uso comercial y las condiciones de redistribución antes de desplegarlo.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Tokenizador modificado: cualquier integración debe cargar el tokenizador del repositorio, no el del modelo base, para que los 104 tokens nuevos funcionen correctamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rabiskrl/gemma-3-270m-it-tr-kademeli-104tok
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Tokenizador turco del autor: https://huggingface.co/rabiskrl/rk-tr-tokenizer-64k
- Dataset de tweets turcos: https://huggingface.co/datasets/yankihue/tweets-turkish
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Wikipedia en turco: https://huggingface.co/datasets/wikimedia/wikipedia
