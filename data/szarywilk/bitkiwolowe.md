# Szarywilk/Bitkiwolowe

## Resumen

Bitkiwolowe es un modelo de lenguaje experimental de tipo Llama entrenado desde cero por el autor independiente Szarywilk (Filip Majchrzak). Se trata de un juguete de investigación (research toy) de 34.976 parámetros, diseñado explícitamente para estudiar cómo se comporta la métrica de eficiencia E = S / (P × T) de un leaderboard de modelos pequeños (SLM Efficiency Leaderboard) cuando se reduce al mínimo el producto parámetros × tokens.

El modelo se entrenó con 10.002.432 tokens del dataset cosmopedia (subconjuntos stories, openstax, stanford y web_samples_v2) en una única pasada de 1.221 pasos, completando el entrenamiento en 73 segundos sobre una CPU de 4 núcleos en precisión float32. Su arquitectura es un transformer LlamaForCausalLM de 2 capas, dimensión oculta 32 y contexto de 256 tokens, con embeddings de entrada y salida compartidos (tied embeddings) y un tokenizador BPE a nivel de bytes propio de 512 tokens.

El propio autor advierte de que el modelo es un juguete de investigación y no un generador de texto útil: sus puntuaciones en benchmarks están dentro del ruido estadístico respecto al azar, y una tabla de bigramas construida con los mismos tokens de entrenamiento obtiene resultados equivalentes o superiores. Su interés radica, por tanto, en el estudio metodológico de la evaluación de modelos diminutos y de la correlación entre conjuntos de desarrollo y de evaluación, no en aplicaciones prácticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (`LlamaForCausalLM`), 2 capas, embeddings de entrada y salida compartidos |
| Parametros totales | 34.976 (embeddings compartidos contados una sola vez; coincide con el total de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (el modelo se publica y evalúa en float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

Otros datos arquitectónicos indicados en la model card: dimensión oculta 32, 4 cabezas de atención (2 cabezas key-value, tamaño de cabeza 8), MLP de tamaño 64 con activación SwiGLU y vocabulario de 512 tokens BPE a nivel de bytes con dígitos separados.

## Arquitectura y entrenamiento

El modelo es un transformer causal estilo Llama con solo 2 capas, hidden size 32 y 4 cabezas de atención (atención GQA con 2 cabezas key-value y tamaño de cabeza 8). El bloque MLP es SwiGLU con tamaño intermedio 64. Los embeddings de entrada y de salida están atados, lo que reduce el recuento total a 34.976 parámetros únicos. El tokenizador es un BPE a nivel de bytes de 512 tokens, entrenado por el autor sobre los primeros 2.000 documentos de cada uno de los cuatro ficheros de datos utilizados.

El entrenamiento utilizó el primer fichero parquet de cuatro subconjuntos de Cosmopedia (`stories`, `openstax`, `stanford`, `web_samples_v2`), uniendo documentos con `<|endoftext|>` y cortando en secuencias de 256 tokens, con 8 secuencias de cada subconjunto por paso. Se procesaron 10.002.432 tokens (1.221 pasos × 32 secuencias × 256 tokens) en una sola pasada sin repetir tokens. La receta fue AdamW (β 0,9 y 0,95), learning rate 3e-3 con 100 pasos de warm-up y decaimiento coseno hasta 3e-4, weight decay 0,1 sobre matrices, gradient clipping 1,0, batch 32, float32 y semilla 3. No se incluyó ningún dato de benchmarks en el entrenamiento y se realizó una comprobación de contaminación comparando 13-gramas de las cuatro evaluaciones con el texto decodificado de las 39.072 secuencias de entrenamiento, con 0 coincidencias en HellaSwag, ARC-Easy, ARC-Challenge y PIQA.

La selección del checkpoint se documentó de forma pre-registrada: se construyó un conjunto de desarrollo a partir de los splits de entrenamiento de los benchmarks, se puntuaron siete configuraciones (28K–112K parámetros, 7,5M–15M tokens) y se eligió la de mayor S/(P × T) con S de desarrollo ≥ 1,0, seguida de cinco semillas de las que se libera la mejor en desarrollo. En modelos diminutos anteriores del autor, el S de desarrollo no predijo el S de evaluación (Spearman 0,04 sobre 10 modelos), y de hecho la semilla seleccionada obtuvo la peor puntuación de las cinco en los conjuntos de evaluación.

## Capacidades

- Generación de texto autoregresiva básica: produce secuencias de texto a partir de un prompt, aunque el propio autor la describe como repetitiva y agramatical.
- No dispone de capacidades de razonamiento, código, matemáticas, visión, audio ni modo thinking.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento de múltiples pasos.
- Multilingüe: no; entrenado y etiquetado únicamente en inglés.
- Capacidad especial: ninguna más allá de servir como objeto de estudio para analizar métricas de eficiencia de modelos pequeños. Los resultados indican que el modelo no lee la pregunta: al puntuar cada pregunta con el contexto de otra distinta, elige la misma respuesta en el 96–98 % de los casos, reflejando fluidez de la opción aislada y no relación con la pregunta.

## Casos de uso

- Investigación sobre métricas de eficiencia de modelos pequeños: sirve como punto de referencia extremo para estudiar el comportamiento de la métrica E = S / (P × T) cuando P × T es mínimo y la puntuación S es indistinguible del azar.
- Estudio de la relación entre conjunto de desarrollo y conjunto de evaluación en modelos diminutos: el modelo y sus cuatro semillas alternativas permiten reproducir el experimento donde el S de desarrollo no predice el S de evaluación (Spearman 0,04).
- Análisis de líneas base triviales frente a redes neuronales: el modelo permite comparar su rendimiento con una tabla de bigramas con suavizado add-1 construida con los mismos tokens, que obtiene S = 1,48 frente al 0,46 del checkpoint.
- Educación y divulgación técnica: su tamaño (34.976 parámetros), coste de entrenamiento (73 segundos en 4 núcleos de CPU) y código reproducible lo hacen adecuado para explicar el ciclo completo de entrenamiento, tokenización BPE y evaluación con lm-evaluation-harness.
- Validación de pipelines de evaluación: permite verificar la configuración de `lm_eval` (por ejemplo, el uso de `acc_norm`, `num_fewshot 0` y `max_length=1024` en PIQA), dado que el autor documenta la invocación exacta.
- Estudios de contaminación de datos: la comprobación de 13-gramas documentada (0 coincidencias en 10.042 preguntas de HellaSwag, 2.376 de ARC-Easy, 1.172 de ARC-Challenge y 1.838 de PIQA) sirve como ejemplo reproducible de metodología de detección de contaminación.
- No se recomienda para generación de texto en producción, atención al cliente, código, resumen, traducción ni ninguna tarea que requiera comprensión del lenguaje.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-evaluation-harness 0.4.13, métrica `acc_norm` en porcentaje; HellaSwag y PIQA en splits de validación, ARC-Easy y ARC-Challenge en splits de test. S es la media corregida por azar: ((HS−25)/0,75 + ((ARC-E−25)/0,75 + (ARC-C−25)/0,75)/2 + (PIQA−50)/0,5) / 3.

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | S |
|---|---|---|---|---|---|
| Bitkiwolowe (checkpoint publicado, semilla 3) | 25,93 | 25,88 | 27,73 | 48,86 | 0,46 |
| Misma receta, semilla 1 | 25,83 | 27,99 | 25,77 | 50,38 | 1,46 |
| Misma receta, semilla 2 | 25,67 | 27,02 | 27,30 | 49,29 | 0,79 |
| Misma receta, semilla 4 | 26,03 | 25,59 | 26,71 | 50,05 | 1,00 |
| Misma receta, semilla 5 | 26,00 | 27,53 | 27,39 | 49,35 | 1,10 |
| Media de las cinco semillas | No disponible | No disponible | No disponible | No disponible | 0,96 |
| Tabla de bigramas con los mismos 10.002.432 tokens (suavizado add-1) | 25,16 | 27,23 | 27,47 | 50,54 | 1,48 |

Notas de incertidumbre y metodología indicadas por el autor: el error estándar de S en estos conjuntos es de aproximadamente ±0,88 y el intervalo bootstrap del 95 % para este checkpoint es [−1,29; 2,19], por lo que su puntuación no es distinguible del azar. En PIQA, 27 opciones de respuesta (en 15 preguntas) superan el contexto de 256 tokens del modelo y se evaluaron fuera del rango entrenado con `max_length=1024`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 34.976 parámetros en float32 los pesos ocupan del orden de 140 KB (0,14 MB), por lo que el modelo cabe en cualquier dispositivo, incluida CPU.
- GPU recomendadas: ninguna en particular; el autor entrenó en una CPU de 4 núcleos en 73 segundos. Cualquier GPU, incluso integrada, es sobrada.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en microcontroladores o entornos sin GPU.
- Opciones de despliegue: transformers es la librería de referencia (`AutoModelForCausalLM.from_pretrained("Szarywilk/Bitkiwolowe")`). El tag `text-generation-inference` y `endpoints_compatible` está presente en el Hub, lo que indica compatibilidad declarada con TGI y endpoints. llama.cpp, Ollama o vLLM no están documentados en la información disponible.
- Latencia y throughput: no disponibles; el único dato temporal es el entrenamiento completo en 73 segundos sobre 4 núcleos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bitkiwolowe (Szarywilk) | 34.976 | 256 tokens | S = 0,46; indistinguible del azar en HellaSwag, ARC-Easy, ARC-Challenge y PIQA | Apache-2.0 | Hugging Face |
| Tabla de bigramas (línea base del autor) | No aplica (tabla de conteos) | No aplica | S = 1,48 | No aplica | Reproducible con los mismos tokens |
| Otras semillas de la misma receta | 34.976 | 256 tokens | S entre 0,79 y 1,46 | Apache-2.0 | No publicadas como checkpoints independientes en la información disponible |
| Modelos pequeños de producción (p. ej. familia sub-1B) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas con modelos de la misma categoría (modelos de 35K parámetros) en la información proporcionada; la única referencia directa es la línea base de bigramas documentada por el propio autor.

## Limitaciones y advertencias

- El modelo está en el nivel del azar en las cuatro pruebas (HellaSwag, ARC-Easy, ARC-Challenge y PIQA); el intervalo bootstrap del 95 % de S es [−1,29; 2,19].
- Genera texto repetitivo y agramatical; el autor lo califica explícitamente como un juguete de investigación, no como un generador de texto útil.
- No lee la pregunta: al cambiar el contexto por el de otra pregunta, elige la misma respuesta en el 96–98 % de los casos, por lo que sus elecciones reflejan fluidez superficial de la opción, no comprensión.
- Una línea base trivial de bigramas con los mismos tokens de entrenamiento (S = 1,48) supera al modelo (S = 0,46), lo que evidencia la ausencia de capacidad aprendida relevante.
- Contexto muy limitado (256 tokens): en PIQA, 27 opciones de 15 preguntas exceden el contexto y se puntúan fuera del rango entrenado.
- Un solo idioma: inglés. No hay soporte multilingüe.
- Sesgos conocidos: no disponibles de forma específica en la información proporcionada; al entrenarse solo con Cosmopedia en inglés, hereda el sesgo de ese corpus.
- Riesgo de alucinación: alto en el sentido de que no comprende el texto; cualquier salida debe tratarse como ruido estadístico.
- Licencia Apache-2.0: permite uso comercial sin restricciones significativas, aunque el modelo no es apto para producción.
- Caveat de producción: no usar para ninguna tarea que requiera comprensión del lenguaje. Su valor es exclusivamente metodológico.
- El S de desarrollo no predijo el S de evaluación (Spearman 0,04 en 10 modelos anteriores del autor), y la semilla seleccionada por desarrollo fue la peor de las cinco en evaluación: advertencia metodológica sobre la selección de checkpoints en modelos diminutos.
- El autor declara que el código de entrenamiento, las evaluaciones y la model card se prepararon con asistencia de IA (Claude, Anthropic) bajo su dirección, siendo él responsable del lanzamiento.
- Corrección documentada: el 24 de diciembre de 2026 se corrigió la fila de la línea base de bigramas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Szarywilk/Bitkiwolowe
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Autor (Filip Majchrzak), ORCID: 0009-0007-3475-8900
- No se han proporcionado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
