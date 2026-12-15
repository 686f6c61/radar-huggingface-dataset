# Nitesh12p/Qwen3.6-12B-IQ-Ultra-Heretic-Uncensored-Thinking-V2-Hightop

## Resumen

Qwen3.6-12B-IQ-Ultra-Heretic-Uncensored-Thinking-V2-Hightop es un modelo derivado de la familia Qwen 3.6, publicado por el usuario Nitesh12p en Hugging Face. Se trata de un ajuste fino del modelo `trohrbaugh/Qwen3.6-27B-heretic-ara`, que a su vez es una versión "abliterated" (sin censura) del Qwen 3.6 de 27B. El modelo original de 27B fue reducido a 12B mediante una versión modificada de Mergekit, pasando de 64 a 24 capas, y posteriormente ajustado con Unsloth sobre seis conjuntos de datos en dos etapas.

El modelo está orientado a generación creativa, escritura de ficción, roleplaying y casos de uso generales, con soporte declarado para entrada de imagen y texto (`image-text-to-text`). Mantiene un contexto de 256k tokens y está disponible en precisión bfloat16 y cuantizaciones GGUF (Q4KS, IQ3_M Imatrix). Su relevancia radica en ofrecer una alternativa sin censura y de menor tamaño que el modelo base de 27B, con una velocidad de inferencia reportada de 150 tokens por segundo en una GPU RTX 5090 con cuantización Q4KS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.6, 24 capas tras reducción) |
| Parametros totales | 12.135.980.720 (12,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | bfloat16, GGUF (Q4KS, IQ3_M Imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `trohrbaugh/Qwen3.6-27B-heretic-ara`, una versión del Qwen 3.6 de 27B sometida a un proceso de "abliteration" mediante Heretic (herramienta de P-E-W) para eliminar mecanismos de rechazo. Posteriormente, el modelo fue reducido de 64 a 24 capas mediante una versión modificada de Mergekit, lo que explica que el número de parámetros totales (12,1B) no se corresponda con un modelo nativo de ese tamaño: conserva el ancho de capa del modelo de 27B original.

Tras la reducción, el modelo se ajustó con Unsloth sobre seis conjuntos de datos en dos etapas. La primera etapa buscó unificar la nueva estructura de capas; la segunda, denominada "Hightop", se ejecutó sobre una "plataforma Versión 2". El ajuste incluyó datos de matemáticas, código, escritura creativa y razonamiento. Los sistemas de imagen y vídeo se mantienen intactos y "levantados" del modelo de 27B original. El autor advierte que la compresión de capas puede causar pérdida de conocimiento y habilidades, y que el modelo requeriría entre 25.000 y 50.000 muestras adicionales de entrenamiento para alcanzar su "pleno potencial".

## Capacidades

- Generación de texto y escritura creativa: ficción, narrativa, generación de tramas y subtramas, continuación de escenas, storytelling en todos los géneros (ciencia ficción, romance, terror, etc.).
- Roleplaying y conversación multi-turno con contexto largo (hasta 256k tokens).
- Razonamiento con modo "thinking" (etiquetas think mencionadas en la model card).
- Capacidades de matemáticas y código, aunque de forma generalizada tras la reducción.
- Soporte de entrada de imagen y texto (`image-text-to-text`), heredado del modelo de 27B.
- Capacidades multilingües limitadas a inglés y chino.
- Sin censura (abliterated): el modelo no aplica mecanismos de rechazo típicos.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Escritura de ficción y narrativa creativa: el modelo está específicamente ajustado para generar prosa vívida, tramas y subtramas en múltiples géneros. Su contexto de 256k tokens permite mantener coherencia en novelas o relatos largos con múltiples personajes y arcos argumentales.
- Roleplaying y juegos de texto: la ausencia de censura y el soporte de conversaciones multi-turno lo hacen adecuado para sistemas de rol por texto donde se requieren respuestas sin filtros temáticos.
- Generación de guiones y diálogos: útil en preproducción de contenido audiovisual para generar escenas, diálogos y continuaciones de guion con un estilo consistente gracias a la ventana de contexto extendida.
- Asistente de escritura con memoria larga: para proyectos de escritura colaborativa donde el modelo debe recordar capítulos anteriores, personajes y tramas secundarias sin perder coherencia.
- Prototipado de aplicaciones multimodales: al soportar entrada de imagen y texto, puede emplearse en demos de descripción de imágenes o generación de narrativa a partir de contenido visual, aunque el autor no detalla el alcance exacto de estas capacidades.
- Experimentación con modelos sin censura en investigación: útil para estudiar el comportamiento de modelos abliterated y evaluar sesgos o riesgos en entornos controlados de investigación.

## Benchmarks y rendimiento

La model card incluye una tabla parcial de benchmarks atribuida a "Nightmedia", pero los datos están truncados e incompletos. Los únicos valores legibles son:

| Benchmark | Resultado (modo instruct, mxfp8) |
|---|---|
| arc-c | 0,314 |
| arc/e | 0,468 |
| boolq | 0,546 |
| hswag | no disponible (truncado) |
| obkqa | no disponible (truncado) |
| piqa | no disponible (truncado) |
| wino | no disponible (truncado) |

No se han publicado resultados completos de benchmarks en la información disponible. El autor indica que, en relación con Qwen 3.5 9B, este último superará al modelo hasta que se ajuste completamente.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que puede ajustarse (fine-tuning) con 12-16 GB de VRAM en Google Colab gratuito o hardware local mediante Unsloth. Para inferencia en bfloat16 se estiman aproximadamente 24-25 GB de VRAM (12,1B parámetros × 2 bytes); con cuantización Q4KS o IQ3_M el requisito baja a unos 7-9 GB.
- GPU recomendadas: el autor reporta 150 tokens por segundo en una RTX 5090 con cuantización Q4KS. Por tamaño, cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 5090 con cuantización; en bfloat16 requiere GPUs de 24 GB o más (A5000, RTX 4090) o profesionales (A100, H100).
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF (Q4KS, IQ3_M) en GPUs de 8-12 GB o superiores.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y Ollama para GGUF, vLLM y TGI para safetensors. El autor menciona compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: 150 t/s en RTX 5090 con Q4KS según el autor; no se proporcionan datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-12B-IQ-Ultra-Heretic-Uncensored-Thinking-V2-Hightop | 12,1B | 256k | Apache 2.0 | Hugging Face | Sin censura, derivado de 27B reducido a 24 capas |
| Qwen 3.5 9B | no disponible | no disponible | no disponible | no disponible | El autor indica que supera a este modelo hasta que se ajuste completamente |
| trohrbaugh/Qwen3.6-27B-heretic-ara | 27B | no disponible | no disponible | Hugging Face | Modelo base sin censura del que deriva este |
| Qwen 3.6 27B (original) | 27B | no disponible | no disponible | Hugging Face | Modelo original con censura, 64 capas |

No se dispone de datos comparativos de rendimiento detallados entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una reducción de un modelo de 27B a 12B mediante compresión de capas (de 64 a 24), lo que puede causar pérdida de conocimiento y habilidades. El autor advierte explícitamente que "no se pueden fusionar capas de Qwen 3.5/6 sin daño".
- Requiere ajuste adicional para casos de uso específicos y generales; el autor estima necesarias entre 25.000 y 50.000 muestras mínimas para alcanzar el "pleno potencial".
- El modelo es "abliterated" (sin censura), lo que implica que puede generar contenido sensible, ofensivo o inapropiado sin filtros. No es adecuado para aplicaciones de producción orientadas al público general sin capas de moderación adicionales.
- Sesgos conocidos: no disponibles; al derivar de Qwen 3.6 y aplicar abliteration, es probable que herede sesgos del modelo base y que la eliminación de rechazos aumente la probabilidad de respuestas sesgadas o dañinas.
- Riesgo de alucinación: no cuantificado; la compresión de capas puede incrementar errores factuales.
- Limitaciones de idioma: solo inglés y chino; no hay soporte declarado para español ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden estar sujetos a condiciones adicionales no detalladas.
- El autor recomienda configuraciones específicas de muestreo (temperatura 1, top-p 0,95, min-p 0,05, repetición 1,05) y contexto mínimo de 8k-16k tokens; los prompts cortos pueden requerir mayor penalización de repetición (1,05-1,11).
- Para fine-tuning se recomienda usar al menos rango 16 o 32/64/128 porque el modelo conserva capas del 27B original.
- Los benchmarks publicados están incompletos y no permiten una evaluación rigurosa del rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Nitesh12p/Qwen3.6-12B-IQ-Ultra-Heretic-Uncensored-Thinking-V2-Hightop
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.6-27B-heretic-ara
- Perfil del autor del modelo base (DavidAU): https://huggingface.co/DavidAU
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
