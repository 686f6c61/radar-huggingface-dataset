# tardellirs/duumvir-decider

## Resumen

Duumvir Decider es un modelo de decisión desarrollado por el usuario tardellirs que no genera texto: recibe un estado textual (conversación, documento o catálogo de herramientas) junto con una o varias preguntas tipadas y devuelve una distribución de probabilidad sobre un conjunto cerrado de respuestas. Soporta tres tipos de pregunta: `choice` (elegir entre 2 y 255 opciones), `noul` (probabilidad sí/no) y `score` (puntuación de un candidato). Está pensado para los pasos de decisión dentro de pipelines de modelos de lenguaje, donde la respuesta debe ser calibrada, rápida y verificable mediante umbrales de confianza.

El modelo es un ensemble en cascada de dos fine-tunes de Gemma 4 31B: `MachinePulseAI/karpo-decision-31B` (que responde a todas las peticiones) y `PelaAI/KnowLine-31B-Gen2` (que actúa como segunda opinión cuando karpo tiene baja confianza o rechaza la petición). La innovación principal es que ambos modelos comparten una única copia de los pesos: KnowLine se sirve sobre los pesos de karpo más un adaptador de bajo rango de 4,41B parámetros almacenado en este repositorio, lo que da un total de 35,68B parámetros servidos. No se realizó entrenamiento nuevo; el adaptador se extrae mediante SVD ponderada por activaciones.

Su relevancia radica en que ofrece una alternativa determinista y sin generación de texto para decisiones críticas en producción (enrutamiento de herramientas, clasificación de intenciones, verificación de alucinaciones) con calibración medida (ECE 0,039) y una puntuación de 74,31 en el Jev Decision Index privado, segundo puesto de 363 modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 31B) con adaptador de bajo rango para el segundo modelo del ensemble |
| Parametros totales | 35,68B servidos (31,27B de karpo + 4,41B del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (límite de entrada de karpo; por encima se delega en KnowLine) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers; tamaño del repo 8,8 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4 31B, un transformer decoder-only. Sobre esa base, karpo-decision-31B y KnowLine-31B-Gen2 son dos fine-tunes independientes. El repositorio no almacena los pesos completos de ninguno de los dos, sino un adaptador que permite reconstruir KnowLine a partir de los pesos de karpo. Para cada una de las 410 capas lineales del decoder se almacenan dos piezas de bajo rango: `B_corr · A_corr ≈ D_karpo` (3,92B parámetros, extraída con SVD ponderada por la covarianza de entrada y asignación de rangos por ganancia relativa de salida) y `B_kl · A_kl ≈ D_knowline` (rango 64 por capa). La inferencia de KnowLine calcula `y = W_karpo·x − B_corr(A_corr·x) + B_kl(A_kl·x)`, leyendo los tensores de karpo in situ. La norma final de KnowLine, que transporta su temperatura, también se guarda en el adaptador. Todo lo que queda fuera de las 410 lineales es bit-idéntico entre ambos modelos y se comparte.

No se realizó entrenamiento nuevo para este modelo: el adaptador se extrae de los modelos existentes. La fidelidad del ensemble servido frente al ensemble original de dos modelos completos se midió sobre 600 peticiones de la suite pública: 99,77% de coincidencia en la respuesta argmax y KL media de 0,00017. La cascada funciona así: karpo responde siempre; KnowLine se consulta además cuando la confianza mínima de karpo sobre las preguntas de la petición es inferior a 0,9 y la petición tiene como máximo 4 preguntas y 4.000 caracteres (estado más preguntas en JSON), o cuando karpo rechaza la petición por superar su límite de 32k tokens. Cuando ambos responden, las probabilidades se promedian con pesos 0,6 karpo / 0,4 KnowLine.

## Capacidades

- Clasificación de decisiones tipadas: `choice` (selección entre 2 y 255 opciones), `noul` (probabilidad sí/no) y `score` (puntuación de candidatos).
- Salida como distribución de probabilidad sobre el conjunto cerrado de respuestas, sin generación de texto libre; nunca responde fuera del conjunto permitido.
- Respuesta a múltiples preguntas sobre el mismo estado en una sola llamada.
- Calibración explotable mediante umbrales de confianza: actuar solo por encima de un umbral o escalar a otro sistema.
- Selección de herramientas (`tool calling`) mediante preguntas `choice` sobre un catálogo de herramientas.
- Enrutamiento de peticiones entre agentes o rutas.
- Clasificación de intenciones en conversaciones.
- Juicio de afirmaciones (verificación de soporte de una afirmación en un pasaje, detección de alucinaciones, detección de phishing) mediante preguntas `noul`.
- Evaluación de candidatos mediante preguntas `score`.
- Capacidad multilingüe: no disponible (solo inglés).
- Visión: no soportada (las imágenes no están soportadas).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Enrutamiento de herramientas en agentes: el modelo recibe el catálogo de herramientas y la petición del usuario y devuelve la probabilidad de cada herramienta como pregunta `choice` de hasta 255 opciones. Es adecuado porque la salida es una distribución calibrada que permite activar umbrales de confianza y escalar a un humano o a otro agente cuando la confianza es baja.
- Clasificación de intenciones en atención al cliente: con el historial de conversación como estado, se formula una pregunta `choice` sobre las intenciones posibles. La ventana de 32k tokens permite incluir conversaciones multi-turno largas, y la calibración (ECE 0,039) permite derivar a un operador las consultas ambiguas.
- Verificación de alucinaciones en pipelines RAG: se formula una pregunta `noul` sobre si el pasaje recuperado respalda la afirmación generada. El modelo devuelve una probabilidad que puede compararse con un umbral antes de mostrar la respuesta al usuario.
- Detección de phishing y spam: pregunta `noul` sobre si un mensaje es un intento de phishing, con la probabilidad como señal para un filtro previo. La latencia mediana de 156 ms en RTX PRO 6000 permite su uso en línea.
- Selección de la mejor respuesta entre candidatos: dado un estado y varias respuestas candidatas, se formulan preguntas `score` o `choice` para ordenarlas. Es útil en pipelines de generación con múltiples muestras donde no se quiere invocar un modelo generador adicional.
- Evaluación de calidad en CI/CD de prompts: el modelo puede actuar como juez determinista en pruebas automáticas, ya que la salida es una probabilidad reproducible y no texto libre, lo que facilita establecer aserciones numéricas.
- Enrutamiento de peticiones entre modelos o agentes: pregunta `choice` sobre qué ruta debe tomar una petición según su contenido, con escalado automático cuando la confianza mínima cae por debajo de 0,9 (caso en que entra la segunda opinión de KnowLine).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Decision Index 0.4, tests privados (mantenidos por el maintainer) | Full score (0,6 mismas habilidades + 0,4 dominios nuevos, mapeado) | 74,31 |
| Decision Index 0.4, tests privados | Same-skill score privado | 71,25 |
| Decision Index 0.4, tests privados | New-domain score privado | 62,01 |
| Decision Index 0.3, suite pública (140.620 peticiones, todas respondidas) | Public index (ejecución propia del kit oficial, adoptada por los maintainers) | 75,42 |

Datos adicionales declarados en la model card: calibración ECE de 0,039 en la suite pública; latencia medida por los maintainers del leaderboard en RTX PRO 6000 (una petición a la vez): mediana 156 ms, media 341 ms, p95 964 ms. En el Jev Decision Index privado ocupa el segundo puesto de 363 modelos y el primer grupo de rango, con la puntuación same-skill más alta del tablero (71,25). Fidelidad del adaptador frente al ensemble original: 99,77% de coincidencia en argmax y KL media de 0,00017 sobre 600 peticiones.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo servido ocupa 35,68B parámetros; la model card indica que requiere una GPU con al menos 80 GB para servir los pesos sin cuantizar.
- GPU recomendadas: A100 80GB, H100 80GB, RTX PRO 6000 (usada por los maintainers para medir latencia).
- Cabe en GPU de consumo: no disponible con los datos proporcionados; con 35,68B parámetros en precisión completa no cabe en GPUs de consumo. No se documentan opciones de cuantización.
- Opciones de despliegue: librería transformers (pipeline `text-classification`); endpoints compatibles según los tags del repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia medida en RTX PRO 6000 con una petición a la vez: mediana 156 ms, media 341 ms, p95 964 ms. Throughput no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia, el propio modelo se posiciona en el Jev Decision Index privado en el segundo puesto de 363 modelos, con una puntuación full de 74,31 y la mejor puntuación same-skill del tablero (71,25), pero no se dispone de las cifras de los modelos que lo rodean en ese ranking.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No soporta imágenes: las entradas deben ser texto.
- La salida es una distribución sobre un conjunto cerrado de respuestas; no puede generar texto libre ni responder fuera de las opciones permitidas.
- El límite de contexto de karpo es de 32k tokens; las peticiones que lo superan se delegan en KnowLine, cuya ventana efectiva no está documentada.
- La segunda opinión de KnowLine solo se consulta en peticiones con confianza mínima de karpo inferior a 0,9, con como máximo 4 preguntas y 4.000 caracteres, o cuando karpo rechaza la petición. En el resto de casos, la decisión depende únicamente de karpo.
- La aproximación de bajo rango introduce error únicamente en la segunda opinión (KnowLine); karpo se usa exactamente. La fidelidad medida es del 99,77% en argmax, pero existe un 0,23% de discrepancias frente al ensemble original.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El modelo tiene 0 descargas y 3 likes en el momento de la consulta; es un modelo reciente (creado el 26 de noviembre de 2026) sin adopción documentada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los modelos base (`MachinePulseAI/karpo-decision-31B` y `PelaAI/KnowLine-31B-Gen2`) y de Gemma 4 31B, que pueden imponer condiciones adicionales.
- Riesgo de alucinación: al no generar texto, el riesgo se traslada a la calibración de las probabilidades; la ECE de 0,039 es un dato agregado de la suite pública y puede degradarse en dominios nuevos (new-domain score de 62,01 frente a 71,25 en same-skill).
- No se documentan sesgos conocidos ni opciones de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tardellirs/duumvir-decider
- Modelo base karpo: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo base KnowLine: https://huggingface.co/PelaAI/KnowLine-31B-Gen2
- Leaderboard Jev Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Dataset de la suite pública: https://huggingface.co/datasets/tardellirs/duumvir-decider-decision-index
