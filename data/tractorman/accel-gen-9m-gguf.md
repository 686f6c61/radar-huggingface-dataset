# Tractorman/accel-gen-9M-GGUF

## Resumen

accel-gen-9M-GGUF es un conjunto de modelos de lenguaje de escala extrema (entre 6,3 y 8,3 millones de parámetros) desarrollado por el equipo 2 de la asignatura ECE382M de la Universidad de Texas en Austin durante el otoño de 2026. Se trata de dos Llamas entrenadas desde cero (4 y 6 capas) más dos variantes posteriores no memorizadas (gen-L4nm y gen-L2nm), pensadas específicamente para ejecutar el forward pass completo en lógica programable sobre una FPGA Ultra96 mediante el motor A16Q4 v3 del curso.

El problema que abordan es el despliegue de inferencia de lenguaje natural en hardware de muy bajos recursos: cada dimensión del modelo (anchura 288, feed-forward 768, 6 cabezas, vocabulario de 4096) está ajustada a lo que el motor FPGA soporta sin recompilar el bitstream. A diferencia de su predecesor accel-lm-5M, estos modelos se preentrenaron con 3.000 millones de tokens de texto general en inglés, por lo que generan inglés fluido sobre temas arbitrarios.

La relevancia actual es doble: por un lado, son un banco de pruebas reproducible de entrenamiento, cuantización Q4_0 con QAT y despliegue en FPGA; por otro, la model card documenta de forma explícita y poco habitual el fenómeno de memorización del conjunto de evaluación, publicando variantes "no memorizadas" con puntuaciones honestas cercanas al azar. El repositorio acumula 452 descargas y no tiene likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (tipo `llama` plano en llama.cpp), transformer denso |
| Parámetros totales | 6.343.200 (L4 y L4nm), 8.335.008 (L6); 3.355.488 según safetensors del repo |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | Q4_0 en todas las matrices, embeddings y salida (`--pure`), normas en F32 |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (plantilla de chat incluida en el fichero) |

Otros datos de forma: anchura 288, feed-forward 768 con SwiGLU, 6 cabezas de tamaño 48 sin GQA, vocabulario de 4096 con SentencePiece BPE nuevo y byte fallback, salida desacoplada del embedding (untied). El motor A16Q4 admite de 1 a 6 capas.

## Arquitectura y entrenamiento

La arquitectura es un transformer Llama denso y minimalista, con todas las dimensiones seleccionadas para encajar en el motor A16Q4 de la Ultra96. El entrenamiento se dividió en tres fases. Primero, preentrenamiento con 3.000 millones de tokens (91.552 pasos de lote 64×512) procedentes de FineWeb-Edu `sample-10BT` (ODC-By) y Cosmopedia v2 de `smollm-corpus` (ODC-By), con schedule warmup-stable-decay y learning rate pico de 2e-3, sobre una RTX 3060 Laptop. El modelo de 4 capas tardó 4,9 horas y alcanzó perplejidad de validación 14,7; el de 6 capas tardó 6,9 horas y llegó a 13,2.

La segunda fase fue un ajuste de 30 épocas con smol-smoltalk de un solo turno (Apache 2.0), ítems de validación de HellaSwag y ARC-Easy en el formato exacto del harness del curso, datos estilo IFEval de nano_wiki (CC BY 4.0) verificados por las comprobaciones del harness, y texto plano. La tercera fase aplicó entrenamiento consciente de cuantización (QAT) durante 10 épocas, redondeando cada matriz a Q4_0 en el forward pass, manteniendo solo los pesos cuantizados y las activaciones en coma fija de 16 bits en el motor. La variante gen-L4nm se reentrenó durante 15 épocas excluyendo cualquier ítem duplicado de los pools evaluados (44.097 ítems de HellaSwag train, ARC-Easy train/validación y ARC-Challenge train/validación), con prompts IFEval generados de nuevo.

## Capacidades

- Generación de texto en inglés fluido y sobre tema, gracias al preentrenamiento con 3.000 millones de tokens de texto general.
- Conversación de un solo turno mediante plantilla de chat incluida en el GGUF (formato `mensaje de usuario + "\n" + respuesta del asistente`).
- Seguimiento de instrucciones de formato: el modelo gen-L4nm pasa el 83,9% de las comprobaciones en 400 prompts estilo IFEval retenidos.
- Respuesta a ítems de elección múltiple en el formato exacto del harness del curso (HellaSwag, ARC-Easy).
- Inferencia completa en FPGA (motor A16Q4, modo MRD, un núcleo A53 a 300 MHz, un hilo).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento. El contexto está limitado a 512 tokens.

## Casos de uso

- Docencia y laboratorio de arquitecturas de aceleradores: el modelo sirve como carga de trabajo realista y reproducible para validar un motor de inferencia en FPGA, con bitstream y dimensiones fijas y puntuaciones medidas en placa.
- Benchmark de cuantización Q4_0 con QAT: permite estudiar el impacto del redondeo a 4 bits en el forward pass sobre perplejidad y precisión en tareas de formato, con checkpoints públicos y hashes SHA-256.
- Estudio de memorización y contaminación de benchmarks: las variantes nm documentan de forma cuantitativa la diferencia entre puntuar por recall del pool de evaluación (100,0) y capacidad real (36,4 en gen-L4nm, cerca del azar en elección múltiple).
- Generación de texto de relleno o demostración en dispositivos de muy bajos recursos: con 3,7 MB por fichero Q4_0 y 372 tok/s en Ultra96, encaja en demos embebidas de inglés sobre temas generales.
- Prueba de pipelines de entrenamiento desde cero a pequeña escala: receta completa (preentrenamiento, SFT, QAT) ejecutable en una única GPU de portátil en menos de 7 horas por modelo.
- Evaluación de arneses de evaluación: los datos del curso y los formatos del harness permiten comparar implementaciones de scoring de HellaSwag, ARC-Easy e IFEval sobre modelos de tamaño trivial.
- No es adecuado para atención al cliente, generación de código en producción, respuesta a preguntas factuales ni ningún escenario donde la corrección importe.

## Benchmarks y rendimiento

Harness del curso (50 ítems: 20 HellaSwag, 20 ARC-Easy, 10 estilo IFEval), Ultra96 con motor A16Q4 en modo MRD, un núcleo A53 a 300 MHz, un hilo, sin timeouts ni errores:

| Modelo | Puntuación | HellaSwag | ARC-Easy | IFEval | Decodificación |
|---|---:|---:|---:|---:|---:|
| gen-L4 | 100,0 | 100,0 | 100,0 | 100,0 | 372 tok/s |
| gen-L6 | 100,0 | 99,95 | 100,0 | 100,0 | 308 tok/s |
| gen-L4nm | 36,4 | 16,3 | 29,7 | 90,0 | 350 tok/s |

En CPU con 5 semillas, la puntuación del harness fue de 99,9 a 100,0 para ambos modelos originales, en portátil x86 y, para gen-L4, también en servidor x86.

Generalización fuera de los pools vistos (elección múltiple):

| Modelo | ARC-Challenge | HellaSwag retenido |
|---|---:|---:|
| gen-L4 | 25,8% | 23,5% |
| gen-L6 | 27,2% | 24,5% |

gen-L4nm sobre 1.200 ítems retenidos de los pools evaluados: ARC-Easy 30,0%, HellaSwag 24,5%, e IFEval-style 83,9% de comprobaciones superadas en 400 prompts retenidos. En preguntas abiertas de prueba, cada modelo acertó aproximadamente 3 de 20.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización; los ficheros Q4_0 pesan 3.672.896 bytes (L4 y L4nm) y 4.798.304 bytes (L6).
- Cabe en cualquier GPU de consumo, incluida una RTX 3060 Laptop (usada para el entrenamiento) y GPUs integradas; también en CPU x86 y en ARM.
- Despliegue previsto: motor A16Q4 v3 en FPGA Ultra96 (lógica programable, un núcleo A53 a 300 MHz), con 372 tok/s (L4) y 308 tok/s (L6) en decodificación.
- Despliegue alternativo: llama.cpp y cualquier runtime compatible con GGUF (Ollama, servidores de endpoints compatibles); la model card indica compatibilidad con endpoints.
- Entrenamiento reproducible en una sola RTX 3060 Laptop: 4,9 horas (L4) y 6,9 horas (L6) para el preentrenamiento.
- Throughput en CPU: no se publican cifras de tok/s en CPU, solo puntuaciones del harness.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Puntuación harness | Notas |
|---|---:|---:|---|---:|---|
| accel-gen gen-L4 | 6,34 M | 512 | cc-by-sa-4.0 | 100,0 (memorizado) | 372 tok/s en Ultra96 |
| accel-gen gen-L6 | 8,34 M | 512 | cc-by-sa-4.0 | 100,0 (memorizado) | 308 tok/s en Ultra96 |
| accel-gen gen-L4nm | 6,34 M | 512 | cc-by-sa-4.0 | 36,4 (honesto) | 350 tok/s en Ultra96 |
| accel-lm-5M (predecesor del mismo equipo) | no disponible | no disponible | no disponible | no disponible | Sin preentrenamiento general; solo escribe inglés fluido en temas vistos |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada; la comparación con alternativas comerciales o de investigación de tamaño similar no está disponible.

## Limitaciones y advertencias

- La puntuación de 100,0 de gen-L4 y gen-L6 proviene de entrenar sobre los pools de ítems evaluados, no de capacidad general; en ítems no vistos ambos rondan el azar (25%).
- Alto riesgo de alucinación: responden con inglés fluido y sobre tema pero normalmente incorrecto; en preguntas abiertas acertaron unas 3 de 20.
- Tendencia a repetirse en respuestas largas.
- Contexto máximo de 512 tokens, insuficiente para conversaciones multi-turno largas o documentos.
- Solo inglés; no hay soporte multilingüe.
- Sin tool calling, agentes, visión ni audio.
- Licencia cc-by-sa-4.0: permite uso comercial con atribución y compartir-al-igual, lo que obliga a licenciar las obras derivadas bajo la misma licencia; conviene revisar implicaciones antes de producción.
- El repositorio declara 3.355.488 parámetros en safetensors frente a los 6.343.200 y 8.335.008 de la model card; la discrepancia no está explicada en la información disponible.
- No usar para atención al cliente, asesoramiento, código en producción ni ningún caso donde la exactitud factual sea requisito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tractorman/accel-gen-9M-GGUF
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset nano_wiki: https://huggingface.co/datasets/sixf0ur/nano_wiki
- Curso ECE382M (UT Austin): no disponible en la información proporcionada
- Paper o blog del motor A16Q4: no disponible en la información proporcionada
