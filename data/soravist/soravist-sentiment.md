# soravist/soravist-sentiment

## Resumen

soravist-sentiment es un modelo de clasificación de sentimiento en indonesio derivado de w11wo/indonesian-roberta-base-sentiment-classifier mediante ajuste fino y posterior cuantización a int8. Lo desarrolla el equipo de Soravist para uso interno en su plataforma, y se publica en Hugging Face con licencia MIT. Su tarea concreta es etiquetar la actitud del autor de un texto hacia una campaña, marca o programa en tres clases: positivo, neutro o negativo.

El modelo parte de una arquitectura RoBERTa base (transformer encoder) adaptada al indonesio y se ha ajustado con aproximadamente 3.200 publicaciones de X (Twitter) recogidas de hashtags de campañas. La innovación práctica no está en la arquitectura, sino en el empaquetado: se distribuye como ONNX cuantizado dinámicamente a int8 (AVX2, por canal), pensado para ejecutarse con Transformers.js en el navegador o en Node.js, lo que permite clasificar sentimiento en el cliente sin enviar texto a un servidor.

Es relevante para desarrolladores que necesitan un clasificador de sentimiento ligero, multilingüe en indonesio y desplegable en entornos web con un repositorio de apenas 0,1 GB. No es un modelo generativo ni un LLM: es un clasificador discriminativo de tres etiquetas con una ventana fija de 128 tokens, por lo que su ámbito de aplicación es acotado y bien definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (transformer encoder), exportado a ONNX |
| Parametros totales | no disponible (modelo base RoBERTa base, ~125 M típicamente; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (máximo de entrada en entrenamiento e inferencia) |
| Tipos de cuantizacion | int8 dinámica, por canal (AVX2) en `onnx/model_quantized.onnx` |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | ONNX (transformers.js); el modelo base original en safetensors no se incluye en este repo |
| Etiquetas de salida | 0 positivo, 1 neutro, 2 negativo |
| Tamano del repositorio | 0,1 GB |
| Libreria | transformers.js |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

La arquitectura es un encoder RoBERTa base adaptado al indonesio por w11wo, sobre el que soravist realiza un ajuste fino supervisado para clasificación de sentimiento en tres clases. No se documenta el uso de RLHF, DPO ni técnicas de alineación; se trata de un ajuste supervisado clásico con cabeza de clasificación. El preprocesado es parte integral del contrato del modelo: se eliminan URLs, las menciones se normalizan a `@user`, los hashtags se escriben sin `#` y la tokenización se hace **sin** los tokens especiales `<s>`/`</s>`, replicando exactamente el formato con el que se entrenó el modelo base.

El conjunto de entrenamiento son unas 3.200 publicaciones de X recogidas de hashtags de campañas, etiquetadas manualmente según una guía de etiquetado propia. El autor advierte de un sesgo de composición: las quejas reales son escasas en datos de campaña, por lo que la mayoría de ejemplos negativos del conjunto de entrenamiento fueron redactados expresamente para cubrir esa clase. La innovación técnica destacable es el empaquetado: exportación a ONNX con cuantización dinámica int8 por canal y optimización AVX2, lo que reduce el peso y acelera la inferencia en CPU, y permite su uso con Transformers.js en el navegador.

## Capacidades

- Clasificación de sentimiento en indonesio en tres clases: positivo, neutro y negativo.
- Distingue actitud hacia una campaña, marca o programa, no solo emoción superficial: "nyesel ketinggalan kuis 😭" se etiqueta como positivo y "promo zonk, gak dapet apa-apa" como negativo.
- Detección de quejas escritas: en la muestra de validación identificó 20 de 20 quejas redactadas.
- Preprocesado integrado en el contrato: eliminación de URLs, normalización de menciones y hashtags, tokenización sin tokens especiales.
- Ejecución en navegador y Node.js mediante Transformers.js y ONNX Runtime Web.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador discriminativo.
- No es un modelo generativo: no produce texto, solo distribuciones de probabilidad sobre tres etiquetas.

## Casos de uso

- Monitorización de campañas en redes sociales: clasificar en tiempo real publicaciones de X que mencionan un hashtag de campaña y agregar el porcentaje de sentimiento positivo, neutro y negativo por marca o programa, usando el modelo en el cliente para evitar enviar texto a un servidor.
- Moderación y triaje de comentarios: detectar quejas negativas en comentarios de usuarios y enrutarlas a atención al cliente, aprovechando la capacidad demostrada de identificar quejas escritas (20 de 20 en la muestra de validación).
- Análisis de opinión en encuestas abiertas: procesar respuestas de texto libre en indonesio y etiquetar la actitud hacia un producto o servicio, con la ventaja de que el modelo corre en el navegador del encuestado y reduce la latencia y el coste de infraestructura.
- Clasificación por lotes de reseñas: ejecutar el modelo ONNX int8 sobre ficheros de reseñas o tuits para generar un dataset etiquetado de sentimiento, con un throughput alto en CPU gracias a la cuantización AVX2.
- Filtrado previo en pipelines de análisis: usar el clasificador como primera etapa para descartar texto neutro y concentrar modelos más costosos (LLM, análisis de aspectos) solo en los positivos y negativos.
- Aplicaciones web sin backend de IA: integrar el modelo con Transformers.js en una extensión o web app que clasifique texto pegado por el usuario sin conexión a un servicio externo, dado el tamaño de 0,1 GB del repositorio.
- Investigación en PLN indonesio: servir como línea base ligera y reproducible para comparar con clasificadores más grandes en tareas de sentimiento de campaña.

## Benchmarks y rendimiento

El autor reporta una única evaluación sobre una muestra reservada de 170 publicaciones de campaña, con etiquetas manuales siguiendo la misma guía que los datos de entrenamiento:

| Metrica | Resultado |
|---|---|
| Concordancia con etiquetas manuales | 97,6 % |
| Posts positivos o neutros clasificados como negativos | 0 |
| Quejas escritas detectadas | 20 de 20 |
| Tamano de la muestra de evaluacion | 170 posts |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; además, al ser un clasificador de tres clases, esos benchmarks no serían aplicables. La métrica de 97,6 % procede de una muestra pequeña y del mismo dominio que el entrenamiento, por lo que no debe interpretarse como rendimiento general en indonesio.

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el modelo cuantizado int8 ocupa del orden de decenas de MB y puede ejecutarse en CPU.
- GPU recomendadas: no necesarias; cualquier CPU con AVX2 es suficiente. En GPU, cualquier tarjeta moderna (RTX 4090, A100, H100) ejecutaría el modelo con latencia muy baja, pero no aporta ventaja frente a CPU para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en el navegador mediante WebAssembly/WebGPU con ONNX Runtime Web.
- Opciones de despliegue: Transformers.js (navegador y Node.js), ONNX Runtime (CPU con AVX2), y conversión a otros runtimes ONNX si se necesita. No se distribuyen pesos GGUF ni safetensors en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; la cuantización dinámica int8 por canal con AVX2 está pensada para reducir latencia en CPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| soravist/soravist-sentiment | no disponible (~125 M por el base) | 128 tokens | id | MIT | ONNX int8 | Clasificador de 3 clases, ajustado a campañas, ejecutable en navegador |
| w11wo/indonesian-roberta-base-sentiment-classifier | no disponible (~125 M) | 128 tokens | id | no disponible en la informacion | safetensors | Modelo base del que deriva; ajuste fino general de sentimiento en indonesio |
| Clasificadores de sentimiento multilingües tipo XLM-R | ~278 M (base) | 512 tokens | multilingüe | variable | safetensors, ONNX | Mayor cobertura de idiomas y contexto, pero más pesados y sin empaquetado para navegador |

La comparativa se limita a estos modelos porque la información proporcionada no incluye resultados de benchmarks de alternativas. El principal diferenciador de soravist-sentiment es el empaquetado ONNX int8 listo para Transformers.js y su ajuste específico a lenguaje de campañas, no una mejora de arquitectura.

## Limitaciones y advertencias

- Dominio estrecho: entrenado con publicaciones de X sobre campañas; el rendimiento puede degradarse en otros registros (reseñas formales, prensa, atención al cliente).
- Sesgo de composición en la clase negativa: la mayoría de ejemplos negativos fueron redactados expresamente, porque las quejas reales eran escasas en los datos de campaña; esto puede inflar la detección de quejas en la evaluación.
- Evaluación limitada: la métrica de 97,6 % proviene de 170 ejemplos del mismo dominio y misma guía de etiquetado que el entrenamiento; no hay validación cruzada ni benchmarks independientes publicados.
- Ventana de contexto de 128 tokens: textos más largos se truncan, lo que puede perder la parte final del mensaje donde suele aparecer la conclusión.
- Sensible al preprocesado: si no se eliminan URLs, no se normalizan menciones y hashtags, o se tokeniza con `<s>`/`</s>`, los resultados pueden desviarse del comportamiento esperado.
- Solo indonesio: no soporta castellano ni otros idiomas; usarlo con texto en otro idioma produce etiquetas sin significado.
- Riesgo de falsos negativos en sarcasmo e ironía: no se documenta evaluación específica de estos fenómenos.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base w11wo/indonesian-roberta-base-sentiment-classifier tiene su propia licencia, que conviene verificar antes de redistribuir derivados.
- Modelo de 34 descargas y 0 likes: ecosistema mínimo, sin garantías de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soravist/soravist-sentiment
- Modelo base: https://huggingface.co/w11wo/indonesian-roberta-base-sentiment-classifier
- Plataforma Soravist: https://soravist.com
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai
