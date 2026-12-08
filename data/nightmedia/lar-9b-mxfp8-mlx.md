# nightmedia/LAR-9B-mxfp8-mlx

## Resumen

LAR-9B-mxfp8-mlx es una conversión al formato MLX del modelo amazon/LAR-9B, realizada por el usuario nightmedia. Se trata de una cuantización de 8 bits en formato mxfp8 (microscaling floating point de 8 bits) pensada específicamente para ejecutarse sobre el framework MLX de Apple, lo que permite su despliegue en hardware de Apple Silicon (chips M-series) con un consumo de memoria contenido. El modelo base, amazon/LAR-9B, es un modelo multimodal de tipo image-text-to-text con arquitectura de la familia Qwen3.5, según la etiqueta `qwen3_5` del repositorio.

El modelo cuenta con 8.953.803.264 parámetros totales (aproximadamente 8,95 mil millones) y se distribuye bajo licencia Apache 2.0. La conversión conserva la pipeline image-text-to-text del modelo original, por lo que mantiene capacidades de procesamiento conjunto de imagen y texto, además de las tareas puramente conversacionales y de generación de texto. El repositorio ocupa 9,2 GB, coherente con una cuantización de 8 bits de un modelo de casi 9B de parámetros.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo multimodal de tamaño medio en equipos Apple sin GPU dedicada, con un rendimiento medido de 688 tokens por segundo y un pico de memoria de 16,02 GB según los datos aportados por el autor. No obstante, la información pública disponible sobre el modelo base es limitada, por lo que muchos campos técnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5, segun tag del repositorio); detalles no disponibles |
| Parametros totales | 8.953.803.264 (aprox. 8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8 (8 bits); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base amazon/LAR-9B pertenece a la familia arquitectónica qwen3_5, lo que sugiere un transformer con componentes multimodales para entrada image-text-to-text. No se detallan en la información proporcionada el número de capas, la dimensión oculta, el mecanismo de atención (si es atención completa, lineal o híbrida) ni la composición exacta del codificador visual. Tampoco se especifica si emplea mezcla de expertos; el recuento de parámetros totales coincide con un modelo denso de aproximadamente 9B.

En cuanto al entrenamiento, la model card cita el dataset nebius/SWE-rebench, lo que apunta a un entrenamiento o ajuste orientado a tareas de ingeniería de software y resolución de problemas de código. No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF, DPO o ajuste por preferencias. La conversión a MLX se realizó con mlx-lm versión 0.32.2, y la cuantización mxfp8 es una técnica de microscaling que agrupa bloques de pesos y comparte un exponente por bloque, reduciendo el error de cuantización respecto a una cuantización int8 uniforme.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con `tokenizer.apply_chat_template`.
- Procesamiento image-text-to-text: acepta entradas de imagen junto con texto, según la pipeline declarada.
- Razonamiento y resolución de problemas de código, dado el uso del dataset SWE-rebench en el modelo base.
- Capacidades multilingües limitadas al inglés según el campo `language: en`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede integrarse en editores o terminales mediante mlx-lm para autocompletar, explicar y refactorizar código, aprovechando el rendimiento de 688 tokens/s y el consumo de 16 GB de memoria en Apple Silicon.
- Revisión de pull requests asistida: dado su entrenamiento sobre SWE-rebench, puede analizar diffs y sugerir correcciones en un flujo de integración continua ejecutado en un runner macOS con chip M-series.
- Prototipado de aplicaciones multimodales: al ser image-text-to-text, permite construir demos que combinen capturas de pantalla con preguntas en lenguaje natural, por ejemplo para documentación técnica ilustrada.
- Chatbot de soporte técnico en inglés: su ventana conversacional y plantilla de chat permiten gestionar diálogos multi-turno en inglés; la longitud exacta de contexto no está disponible, por lo que conviene validarla antes de producción.
- Análisis de diagramas y esquemas de arquitectura: el modelo puede recibir una imagen de un diagrama y responder preguntas sobre sus componentes, útil en documentación de sistemas.
- Inferencia privada en el dispositivo: al ejecutarse localmente con MLX, permite procesar código o capturas sensibles sin enviar datos a servicios en la nube, relevante para equipos con requisitos de confidencialidad.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de mxfp8 frente a otras cuantizaciones del mismo modelo base en tareas de razonamiento y código.

## Benchmarks y rendimiento

Los datos aportados por el autor en la model card son los siguientes (formato original, valores normalizados entre 0 y 1):

| Benchmark | mxfp8 |
|---|---|
| ARC | 0,558 |
| ARC/e | 0,711 |
| BoolQ | 0,893 |
| HSWAG | 0,689 |
| OBKQA | 0,440 |
| PIQA | 0,768 |
| Wino | 0,681 |

Métricas de eficiencia declaradas:

| Metrica | Valor |
|---|---|
| Perplejidad | 4,365 ± 0,029 |
| Memoria pico | 16,02 GB |
| Tokens por segundo | 688 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones directas con otros modelos en esos conjuntos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,02 GB de pico según el autor, lo que exige un equipo Apple con al menos 24 GB de memoria unificada para dejar margen al sistema; 32 GB o más es recomendable.
- GPU compatibles: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No está pensado para GPU NVIDIA o AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple con memoria unificada suficiente; no aplica a GPU de consumo tipo RTX 4090 por incompatibilidad de formato.
- Opciones de despliegue: mlx-lm (versión 0.32.2 o superior) como vía principal; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta conversión.
- Latencia y throughput: 688 tokens/s medidos por el autor; la latencia por token no se detalla, pero a ese throughput el tiempo por token es de aproximadamente 1,45 ms en las condiciones de la medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LAR-9B-mxfp8-mlx | 8,95B | no disponible | MLX mxfp8 | Apache 2.0 | Conversion para Apple Silicon |
| amazon/LAR-9B | 8,95B | no disponible | safetensors | Apache 2.0 | Modelo base multimodal original |
| Alternativas de ~9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información suficiente para comparar rendimiento con modelos de la misma categoría; se indica como no disponible.

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés; el rendimiento en castellano no está garantizado ni documentado.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada, pero al ser un modelo entrenado con datos web y de código es probable que herede sesgos de esas fuentes.
- Alucinación: no hay evaluaciones publicadas sobre tasas de alucinación; en tareas de código conviene validar las sugerencias con tests automáticos.
- Contexto: la longitud de contexto no está disponible, lo que impide garantizar conversaciones largas o análisis de repositorios extensos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base amazon/LAR-9B y de los datasets empleados.
- Formato: al ser una conversión MLX, no es portable a otros frameworks sin reconversión; el soporte de herramientas de terceros es limitado.
- Madurez: el repositorio tiene 50 descargas y 0 likes, y fue creado en diciembre de 2026; es una conversión reciente y poco validada por la comunidad.
- Precisión: la cuantización mxfp8 introduce una pérdida de precisión respecto al modelo en punto flotante completo; la perplejidad de 4,365 debe compararse con la del modelo base antes de usarla en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nightmedia/LAR-9B-mxfp8-mlx
- Modelo base: https://huggingface.co/amazon/LAR-9B
- Dataset citado: https://huggingface.co/datasets/nebius/SWE-rebench
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
