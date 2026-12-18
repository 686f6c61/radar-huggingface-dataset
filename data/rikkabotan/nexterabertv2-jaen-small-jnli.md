# RikkaBotan/NexteraBERTv2-JaEn-small-jnli

## Resumen

NexteraBERTv2-JaEn-small-jnli es un modelo encoder de clasificación de texto para japonés e inglés, desarrollado por el investigador independiente RikkaBotan. Se trata de un fine-tuning de NexteraBERTv2-JaEn-small (85,8 millones de parámetros) sobre la tarea JNLI del benchmark JGLUE, que consiste en determinar la relación lógica (entailment, contradiction o neutral) entre dos frases en japonés.

El modelo resuelve un problema clásico de PLN japonés: la inferencia de lenguaje natural (NLI), tarea fundamental para sistemas de búsqueda semántica, detección de contradicciones y evaluación de respuestas. Es relevante porque ofrece un encoder compacto (0,3 GB en el repositorio) con resultados competitivos en JNLI (91,25 de accuracy en test), publica su receta de fine-tuning completa y distribuye código de inferencia y cuantizaciones GGUF para despliegue en CPU.

El modelo se distribuye en formato safetensors con código personalizado (`trust_remote_code=True`) y dispone de una versión GGUF derivada del proyecto NexteraBERTv2.cpp, orientado a inferencia eficiente en CPU mediante ggml.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (NexteraBERT v2, con mezclador BGM2S) |
| Parametros totales | 85.825.043 (85,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en fine-tuning) |
| Tipos de cuantizacion | GGUF (disponible en repositorio separado; cuantizaciones concretas no disponibles) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); código del modelo MIT |
| Formato de pesos | safetensors (principal); GGUF (repositorio derivado) |

## Arquitectura y entrenamiento

El modelo parte del encoder preentrenado NexteraBERTv2-JaEn-small, una arquitectura transformer encoder de 85,8 M de parámetros con un componente denominado BGM2S mixer (incluye un kernel opcional de CPU en `bgm_kernels.py`). Los detalles completos del preentrenamiento del encoder base (número de tokens, composición del corpus, objetivos de entrenamiento) no están disponibles en la información proporcionada.

El fine-tuning se realizó sobre JNLI (JGLUE) con los siguientes hiperparámetros: learning rate 5e-5, 2 épocas, batch size 64, weight decay 0,01, optimizador AdamW con β = (0,9, 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud máxima de 128 tokens y semilla 19. La selección de modelo se hizo por mejor puntuación media de validación, conservando la última época. El repositorio contiene un modelo entrenado una vez sobre los 20.073 ejemplos de entrenamiento completos, mientras que la tabla JGLUE del modelo base reporta 90,69 como media de accuracy en test de los cinco modelos de una validación cruzada de 5 folds.

## Capacidades

- Clasificación de pares de frases en japonés: inferencia de lenguaje natural (entailment, contradicción, neutral) mediante `AutoModelForSequenceClassification`.
- Clasificación de texto general en japonés e inglés (encoder bilingüe ja-en).
- Inferencia sobre pares de oraciones o sobre una sola oración (el tokenizador admite omitir la segunda frase).
- Ejecución con código incluido en el repositorio (`trust_remote_code=True`).
- Despliegue en CPU mediante GGUF y el proyecto NexteraBERTv2.cpp basado en ggml.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un modelo exclusivamente de clasificación.

## Casos de uso

- Detección de contradicciones en sistemas de preguntas y respuestas: dado un par pregunta-respuesta candidata, el modelo clasifica si la respuesta es coherente, contradictoria o neutral, útil para filtrar respuestas generadas por LLM en japonés.
- Búsqueda semántica y reranking de pares de frases: el encoder puede puntuar la relación entre una consulta y documentos candidatos en japonés para reordenar resultados de recuperación.
- Moderación de contenido y verificación de afirmaciones: comparar una afirmación con una fuente de referencia para detectar inconsistencias en pipelines de fact-checking en japonés.
- Sistemas de evaluación automática de resúmenes o traducciones: comprobar si una frase generada implica o contradice el texto fuente, como componente de métricas de calidad.
- Clasificación de duplicados y paráfrasis en catálogos de datos: al ser un modelo NLI, puede adaptarse a la detección de equivalencia semántica entre registros en japonés e inglés.
- Inferencia en entornos sin GPU: gracias a sus 85,8 M de parámetros y a las cuantizaciones GGUF con kernel CPU, puede ejecutarse en servidores modestos o dispositivos edge para tareas de clasificación de bajo coste.
- Procesamiento de formularios y atención al cliente en japonés: clasificar pares de mensajes (queja-respuesta, consulta-documentación) para enrutamiento automático con latencia baja.

## Benchmarks y rendimiento

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 91,25 |
| test | MCC | 84,84 |

Las puntuaciones están multiplicadas por 100. Como referencia, la tabla JGLUE del modelo base NexteraBERTv2-JaEn-small reporta 90,69 de accuracy media en JNLI (media de los cinco modelos de la validación cruzada de 5 folds). No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB para los pesos (85,8 M de parámetros); en fp16/bf16 alrededor de 0,17 GB, más el overhead de activaciones para secuencias de hasta 128 tokens.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con más de 1 GB de VRAM es suficiente. Para lotes grandes, una RTX 4090 o A100/H100 aporta margen sobrado.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), GGUF mediante NexteraBERTv2.cpp (ggml) para CPU, y el kernel opcional de CPU BGM2S incluido en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia de milisegundos por par en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JNLI (accuracy test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jnli | 85,8 M | 128 tokens | 91,25 | CC BY-SA 4.0 | HF + GGUF |
| NexteraBERTv2-JaEn-small (base) | 85,8 M | no disponible | 90,69 (media 5-fold) | MIT (código) / CC BY-SA 4.0 (pesos) | HF |
| Otros modelos JGLUE/JNLI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa con otros encoders japoneses (como variantes de BERT japonés o modelos JGLUE de otros autores).

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación de pares de frases; no genera texto ni soporta tareas generativas.
- Ventana de contexto limitada a 128 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado únicamente sobre JNLI en japonés; el rendimiento en inglés u otras tareas de clasificación no está validado.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí puede producir clasificaciones erróneas en pares ambiguos o fuera de dominio.
- Sesgos: no se documentan análisis de sesgo; el corpus JGLUE puede reflejar sesgos del japonés escrito en fuentes web.
- Licencia CC BY-SA 4.0 en los pesos: el uso comercial está permitido, pero obliga a compartir obras derivadas bajo la misma licencia y a dar atribución; el código del modelo es MIT.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio; conviene auditar los archivos antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente del rendimiento reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jnli
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Versión GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jnli-gguf
- Repositorio GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
