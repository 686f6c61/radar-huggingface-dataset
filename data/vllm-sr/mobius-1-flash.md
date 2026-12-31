# vllm-sr/mobius-1-flash

## Resumen

MOBIUS-1 Flash es un modelo de decisión multimodales desarrollado por vllm-sr, publicado en Hugging Face bajo licencia Apache 2.0. Su propuesta principal es un Loop Transformer: las doce capas centrales de la red se ejecutan dos veces con los mismos pesos sobre la representación ya procesada, de modo que un modelo de 32 capas alcanza una profundidad efectiva de 44 capas antes de emitir su respuesta. El modelo acepta texto, imágenes, vídeo y PDF, y devuelve una respuesta acompañada de una probabilidad calibrada (error de calibración de 0,02 en su propio benchmark Decision Bench).

El caso de uso central es la clasificación y extracción cero-disparo en nueve modalidades de pregunta: Choice, Yes/No, Score, Extract, Span, Verify, Relation, Box y Track. La model card reporta 93,1 % en Decision Bench (ejecución propia en BF16) y capacidad de responder 64 preguntas sobre un mismo texto de 2.000 tokens en 222 ms con una sola lectura del contexto, hasta 4.096 preguntas en una petición. Según el autor, requiere 6,4 GiB en INT4, lo que lo sitúa dentro de una GPU de 12 GB.

La relevancia inmediata es doble: por un lado, demuestra que el bucle de capas compartidas puede mejorar el razonamiento sin aumentar parámetros; por otro, empaqueta esa arquitectura en un modelo pequeño orientado a tareas de decisión estructurada (detección de PII, verificación de alucinaciones, seguridad de contenido, document AI) con API de transformers y pesos safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (transformer con bucle de capas compartidas); codificador de visión y vídeo integrado; 32 capas nominales, las 12 centrales (loops A, B y C de 4 capas cada una) se ejecutan dos veces, profundidad efectiva 44 capas |
| Parametros totales | No disponible en la información proporcionada; la model card menciona "MOBIUS-1 Flash 9B" en las gráficas de benchmarks. El recuento de parámetros del repositorio no está verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; la model card cita un ejemplo con textos de 2.000 tokens y hasta 4.096 preguntas por petición |
| Tipos de cuantizacion | BF16, FP8 e INT4 (el autor reporta 6,4 GiB en INT4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, código personalizado con flag `custom_code`); pipeline declarado: zero-shot-classification |

## Arquitectura y entrenamiento

La arquitectura MOBIUS-1 es un Loop Transformer. Tras el embedding y el codificador de visión, la red tiene un preludio de 4 capas, tres bloques de bucle (A, B y C, de 4 capas cada uno) que se recorren dos veces reutilizando los mismos pesos, y una coda de 16 capas hasta el readout. En cada bucle, las dos pasadas avanzan cada una "la mitad del camino" sobre la representación, de modo que el modelo reconsidera lo que acaba de entender antes de decidir. Sobre el núcleo congelado se acoplan seis extensiones de tarea, lo que permite derivar cabezales especializados para cada uno de los nueve tipos de pregunta (Choice, Yes/No, Score, Extract, Span, Verify, Relation, Box, Track) sin reentrenar la base.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineación. Sí se indica que la salida incluye una probabilidad calibrada por pregunta y que, en Decision Bench, el modelo declara un 92 % de confianza cuando acierta el 93 % de las veces (error de calibración 0,02). El modelo se distribuye con `custom_code`, por lo que la ejecución requiere confiar en el código remoto del repositorio.

## Capacidades

- Clasificación cero-disparo en nueve formatos: elección entre hasta 255 opciones con probabilidad por opción, pregunta sí/no con probabilidad, puntuación en hasta 10 niveles, extracción de valores limpios (texto, número, fecha) con su posición, etiquetado de menciones mediante span, verificación de si una fuente respalda una afirmación, relación entre dos entidades de entre 96 relaciones posibles, detección de objetos con caja y seguimiento de objetos en vídeo.
- Multimodalidad de entrada: texto, imagen, vídeo y PDF.
- Salida con probabilidad calibrada por pregunta, que permite fijar un umbral de confianza y enrutar manualmente los casos por debajo.
- Preguntas en lote sobre una misma entrada: hasta 256 preguntas comparten una lectura del contexto, y una petición admite hasta 4.096 preguntas, cada una con su respuesta.
- Tareas especializadas declaradas en los tags: detección de objetos, extracción de información, clasificación de tokens, extracción de relaciones, detección de PII, detección de alucinaciones y seguridad de contenido.
- No se documentan capacidades conversacionales generales, generación libre extensa, tool calling ni uso de agentes en la información disponible; el modelo está orientado a decisión estructurada, no a chat abierto.

## Casos de uso

- Detección de PII en documentos: el modelo puede ejecutar la tarea Span sobre textos y PDFs para marcar personas, teléfonos y direcciones de correo, dada su cabecera dedicada y su capacidad de entrada documental.
- Verificación de respuestas de otros LLM (anti-alucinación): usando la tarea Verify con umbral de confianza, se puede comprobar si una fuente respalda la afirmación generada y señalar las partes no respaldadas antes de publicar la respuesta.
- Clasificación de tickets y correos en atención al cliente: con Choice o Score puede asignar el equipo, detectar plazos y medir urgencia en una sola petición sobre varios campos, gracias al formato de preguntas en lote con hasta 255 opciones y 10 niveles.
- Automatización de formularios y document AI: la tarea Extract recupera valores limpios de campos concretos y la tarea Box localiza elementos en escaneos, integrándose en un pipeline de extracción de PDFs con salida estructurada y confianza por campo.
- Moderación de contenido y seguridad: con Choice, Yes/No o Score se pueden aplicar políticas de contenido por categorías y umbrales, aprobando automáticamente lo que supera el umbral y revisando el resto.
- Análisis de vídeo y vigilancia: usando Box y Track, el modelo localiza y sigue objetos a lo largo de un clip, útil para inventario, conteo o detección de eventos en escenas.
- Extracción de relaciones en bases de conocimiento: la tarea Relation, con 96 relaciones posibles, permite poblar grafos de conocimiento a partir de texto o documentos.
- Enrutado en tiempo real de entradas de usuario: con 222 ms para 64 preguntas sobre un texto de 2.000 tokens (FP8, MI325X), es adecuado para clasificación de intención en línea sin esperar a un LLM generativo.

## Benchmarks y rendimiento

La información proporcionada incluye posiciones relativas en gráficas, pero no valores numéricos para todas las comparaciones. Los datos citados de forma explícita en la model card son los siguientes:

| Metrica | Valor | Notas |
|---|---|---|
| Decision Bench | 93,1 % | BF16, ejecución propia del autor con las herramientas del board |
| Decision Bench | 92,8 % | FP8 |
| Decision Bench | 92,3 % | INT4 |
| Error de calibracion | 0,02 | En Decision Bench |
| Confianza declarada vs acierto | 92 % declarado, 93 % real | En Decision Bench |
| 64 preguntas sobre 2.000 tokens | 222 ms | FP8, una AMD Instinct MI325X; 4,5 s si se preguntan una a una |
| 4.096 preguntas en una peticion | 8,3 s | FP8, AMD Instinct MI325X |

Posición en los boards (según las gráficas de la model card, orden de mayor a menor puntuación): en el Jev Decision Index aparece MOBIUS-1 30B, Bespoke Nimble 27B, GLiDE 27B, MOBIUS-1 Flash 9B, Strands Decider 31B, H2O Lightning 27B, Nemotron 8B, Meteor 9B, z3-flash 9B, Jina Decision 26B, Perplexity Decider 27B, Piccolo 27B, Jev 1.16 y NTele-Hybrid 27B. En Decision Bench, MOBIUS-1 30B encabeza y MOBIUS-1 Flash 9B queda por delante de DeepSeek V4.1 Flash 552B, Claude Sonnet 5, Clef 2 57B, GPT-5.6 Luna y GLM-5.3-Flash 320B, según el autor. No se desvelan los valores pasteados de esas gráficas en la información disponible. El repositorio remite a EVALUATION.md para los 37 benchmarks completos.

Benchmarks estándar de la categoría (MMLU, HumanEval, GSM8K, MMLU-Pro, etc.): no se han publicado resultados de benchmarks en la informacion disponible; el autor evalúa sobre boards específicos de decisión.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,4 GiB en INT4 según la model card. En FP8 y BF16 no se publica la cifra, pero el repositorio completo ocupa 17,7 GB, lo que da una cota superior para el conjunto de pesos en alta precisión.
- GPU recomendadas: el autor reporta ejecuciones de referencia en una AMD Instinct MI325X (FP8). No se listan GPU NVIDIA concretas en la información disponible.
- Uso en GPU de consumo: el autor afirma que cabe en una tarjeta de 12 GB con todo activado.
- Opciones de despliegue: librería transformers con `custom_code` de forma nativa; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada (el ID de organización es vllm-sr, pero no hay confirmación explícita). El pipeline declarado es zero-shot-classification.
- Latencia y throughput: 64 preguntas sobre 2.000 tokens en 222 ms (frente a 4,5 s preguntándolas una a una) y 4.096 preguntas en 8,3 s, ambos en FP8 sobre MI325X; hasta 256 preguntas comparten una lectura del contexto.

## Comparativa con modelos similares

La model card no ofrece números exactos de los competidores, solo su ordenación en dos boards. La comparación cualitativa disponible es:

| Modelo | Parametros | Contexto | Decision Bench (posicion segun el autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOBIUS-1 Flash | 9B (segun la model card) | No disponible | 4a posicion de 14 en el grafico; 93,1 % en su ejecucion | Apache 2.0 | Hugging Face y Space oficial |
| DeepSeek V4.1 Flash | 552B | No disponible | Por detras de MOBIUS-1 Flash | No disponible | No disponible |
| Claude Sonnet 5 | No disponible | No disponible | Por detras de MOBIUS-1 Flash | Propietaria | Servicio comercial |
| GPT-5.6 Luna | No disponible | No disponible | Por detras de MOBIUS-1 Flash | Propietaria | Servicio comercial |
| GLM-5.3-Flash | 320B | No disponible | Por detras de MOBIUS-1 Flash | No disponible | No disponible |

La ventaja declarada es de eficiencia: un modelo de 9B que compite con modelos de 320B a 552B en tareas de decisión. La comparación con modelos de tamaño similar (Nemotron 8B, Meteor 9B, z3-flash 9B, GLiDE 9B) solo se da como ordenación en gráfica, sin valores numéricos publicados en la información disponible. Conviene señalar que todos los datos comparativos proceden del propio autor y de sus ejecuciones, sin validación independiente.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la información proporcionada; al no declarar idiomas soportados, el comportamiento fuera del inglés (o del idioma de entrenamiento) no está garantizado.
- Alucinación: el modelo es principalmente un decisor con salida acotada (opciones, etiquetas, spans, cajas), lo que reduce el riesgo de texto libre inventado, pero las tareas Extract y Verify requieren un umbral de confianza para filtrar casos dudosos; el propio autor recomienda revisar manualmente lo que caiga por debajo.
- Evaluación sesgada al propio autor: todos los benchmarks son boards propios (Decision Bench, Jev Decision Index) con ejecuciones del autor; no hay resultados independientes ni benchmarks estándar de la categoría en la información disponible.
- Código personalizado: el modelo requiere `custom_code`, lo que implica ejecutar código remoto del repositorio y revisar la confianza en el editor antes de desplegar.
- Licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no obstante, al no publicarse idiomas ni detalles del dataset, el cumplimiento de restricciones de datos de origen no puede verificarse.
- Tamaño no verificado: la cifra de 9B proviene de las gráficas de la model card y no de un recuento verificado de parámetros; la VRAM de 6,4 GiB en INT4 es también una afirmación del autor.
- Rendimiento en producción: los tiempos citados (222 ms, 8,3 s) se midieron en una AMD Instinct MI325X en FP8; en GPU de consumo deberes esperar latencias mayores y no hay cifras publicadas al respecto.
- Longitud de contexto: no se declara; no usar el modelo con documentos mucho mayores que los 2.000 tokens del ejemplo sin validar.
- Uso fuera de alcance: no está documentado como modelo de chat, generación libre ni agentes; emplearlo como LLM generalista no es su diseño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vllm-sr/mobius-1-flash
- Space de demostración: https://huggingface.co/spaces/vllm-sr/mobius-1-flash
- Colección MOBIUS (∞ MOBIUS): https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Evaluación detallada (EVALUATION.md, 37 benchmarks): https://huggingface.co/vllm-sr/mobius-1-flash/blob/main/EVALUATION.md
- Imagen de portada: https://huggingface.co/vllm-sr/mobius-1-flash/resolve/main/assets/social.jpg
- Diagrama de arquitectura: https://huggingface.co/vllm-sr/mobius-1-flash/resolve/main/assets/architecture.webp
- Gráficas de benchmarks: https://huggingface.co/vllm-sr/mobius-1-flash/resolve/main/assets/benchmarks.webp
- Calibración: https://huggingface.co/vllm-sr/mobius-1-flash/resolve/main/assets/calibration.webp
