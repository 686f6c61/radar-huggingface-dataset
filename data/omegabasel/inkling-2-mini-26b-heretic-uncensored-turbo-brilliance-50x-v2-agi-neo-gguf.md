# omegabasel/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF es una cuantización GGUF publicada por el usuario omegabasel a partir del modelo de DavidAU `Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI`. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de aproximadamente 26.070 millones de parámetros totales, con 8 expertos activados de 128 por token, que el autor describe como un perfil 26B-A3B que, por el uso de un transformer con bucle (3 pasadas sobre 16 capas), se comporta como un 26B-A5.4B. La variante "Heretic" indica que ha sido sometida a un proceso de abliteración para eliminar restricciones de rechazo, y la etiqueta "Turbo Brilliance 50X-V2-AGI" hace referencia a un sistema de prompt engineering con múltiples modos de razonamiento e instrucción.

El modelo se presenta como un modelo multimodal de entrada imagen-texto a texto (pipeline image-text-to-text), con soporte declarado de inglés y chino, y con un conjunto muy extenso de etiquetas que describen modos de razonamiento (27 modos de razonamiento, 27 modos de instrucción, 9 modos xhigh), constructos de IA (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs) y capacidades de escritura creativa, rol y programación. La model card afirma una ventana de contexto de 1 millón de tokens, aunque este dato no se puede verificar con la información técnica disponible.

La relevancia de esta ficha radica en que documenta una publicación derivada de un modelo base de la comunidad, con licencia Apache 2.0, orientada a despliegue local mediante llama.cpp y con un tamaño de repositorio de 199,2 GB, lo que refleja múltiples cuantizaciones GGUF. Es importante señalar que gran parte de las afirmaciones de la model card (comparaciones con Qwen 3.8 27B o Gemma 26B-A4B, rendimiento "SOTA", sistemas de constructos) no están respaldadas por benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looping transformer), MoE con 8 de 128 expertos activados por token |
| Parámetros totales | 26.070.385.152 (aprox. 26,07 mil millones) |
| Parámetros activos | 8 de 128 expertos por token; perfil declarado 26B-A3B, efectivo 26B-A5.4B por bucle de 3 pasadas sobre 16 capas |
| Longitud de contexto | 1 millón de tokens (según model card; no verificado) |
| Tipos de cuantización | GGUF (múltiples cuantizaciones; se menciona Q4_K_M en la model card) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 199,2 GB); el modelo base en bfloat16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucle ("looping transformer") en el que se reutilizan capas para reducir el uso de VRAM manteniendo capacidad. Según la model card, el modelo tiene 16 capas que se recorren 3 veces, lo que da lugar a un perfil efectivo de 26B-A5.4B pese a un perfil nominal 26B-A3B. Es un modelo MoE con 128 expertos, de los cuales se activan 8 por token. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada de imagen, aunque no se detalla el codificador visual ni la composición del dataset multimodal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. La model card indica que la variante "Heretic" ha sido abliterada para eliminar comportamientos de rechazo, y que se ha combinado con el sistema "Turbo Brilliance 50X-V2-AGI", que consiste en modos de prompt preconfigurados (27 modos de razonamiento, 27 de instrucción, 9 xhigh) y constructos de IA que se activan mediante etiquetas en el chat. El autor menciona que el modelo base es de DavidAU y que esta publicación es una cuantización GGUF del mismo, no un entrenamiento nuevo.

## Capacidades

- Generación de texto conversacional y de razonamiento, con modos de razonamiento "high" por defecto y "xhigh" activables mediante el sistema Turbo Brilliance.
- Programación y tareas de código, con etiquetas que destacan "coder" y "coding" como capacidades fuertes.
- Matemáticas y ciencia, según las notas de pruebas del autor.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text), aunque no se detalla el alcance.
- Soporte de escritura creativa, ficción, rol y todos los géneros, con etiquetas específicas de "creative writing", "story", "fiction" y "roleplaying".
- Sistema de "constructos" de IA (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs) que se activan mediante etiquetas y modifican el comportamiento del modelo.
- Modos de instrucción y razonamiento configurables en caliente mediante prompts o cambios de palabra clave en API/VLLM.
- Soporte multilingüe limitado a inglés y chino.
- No se menciona explícitamente soporte de tool calling ni function calling en la información disponible.
- No se menciona explícitamente soporte de agentes multi-paso más allá de la etiqueta "Agent AI Construct".

## Casos de uso

- Asistencia conversacional local con contexto largo: el modelo declara 1 millón de tokens de ventana, lo que permitiría gestionar conversaciones multi-turno extensas o documentos largos en un solo contexto, aunque este dato no está verificado.
- Generación de código en entornos de desarrollo: las etiquetas "coder" y las notas del autor sobre fortaleza en programación lo hacen adecuado para autocompletado, revisión y generación de fragmentos en pipelines de CI/CD, aunque sin soporte confirmado de tool calling.
- Escritura creativa y ficción: los modos de escritura creativa y rol, junto con los constructos de personaje, permiten generar narrativa, diálogos y roleplay con control fino mediante etiquetas de activación.
- Razonamiento matemático y científico: el autor reporta buen rendimiento en matemáticas y ciencia, por lo que podría usarse en resolución de problemas paso a paso con el modo de razonamiento xhigh activado.
- Despliegue en local con llama.cpp: al ser GGUF y soportar cuantizaciones bajas, es viable en equipos de consumo; el autor reporta 80-85 tokens/s en una RTX 5090 con Q4_K_M y 20K de generación.
- Experimentación con sistemas de prompt avanzados: los 27 modos de razonamiento y los constructos de IA permiten probar configuraciones de prompting para tareas específicas sin reentrenar.
- Análisis de imágenes en texto: al declarar pipeline image-text-to-text, podría usarse para descripción de imágenes o respuesta a preguntas visuales, aunque no se detalla la calidad ni el codificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card afirma que el modelo está "a la par de Qwen 3.8 27B, Gemma 26B-A4B, Gemma 31B y otros", pero no se aportan números de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación. El único dato de rendimiento es la velocidad de generación reportada por el autor: 80-85 tokens/s en una RTX 5090 con cuantización Q4_K_M y 20K de generación, usando llama.cpp (versión de noviembre de 2026 o posterior).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 26B en Q4_K_M se puede estimar en torno a 16-20 GB, pero es una estimación no confirmada por el autor.
- GPU recomendadas: el autor menciona una RTX 5090 para Q4_K_M; por tamaño, cabría en GPUs consumer de 24 GB o más (RTX 4090, RTX 3090) con cuantizaciones bajas, y en A100/H100 para cuantizaciones mayores o contexto largo.
- Cabe en GPU consumer: sí, según el autor, con cuantizaciones bajas como Q4_K_M en una RTX 5090.
- Opciones de despliegue: llama.cpp (versión B12600+ o posterior a noviembre de 2026), LM Studio (mencionado por el autor), y potencialmente vLLM según la model card, aunque no se detalla compatibilidad.
- Latencia y throughput: 80-85 tokens/s en RTX 5090 con Q4_K_M y 20K de generación; el autor indica que la velocidad es rápida pero no "blazing" debido al sistema de bucle.
- Nota: MTP (multi-token prediction) no parece estar soportado todavía según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B (este) | 26,07B totales, MoE 8/128 | 1M (declarado) | Apache 2.0 | GGUF en HF | Modelo comunitario con abliteración y sistema de constructos |
| Qwen 3.8 27B | no disponible | no disponible | no disponible | no disponible | Mencionado por el autor como comparable, sin datos verificables |
| Gemma 26B-A4B | no disponible | no disponible | no disponible | no disponible | Mencionado por el autor como comparable, sin datos verificables |
| Gemma 31B | no disponible | no disponible | no disponible | no disponible | Mencionado por el autor como comparable, sin datos verificables |

No se dispone de datos técnicos verificables de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a las menciones cualitativas del autor.

## Limitaciones y advertencias

- La model card contiene afirmaciones de rendimiento ("SOTA", "a la par de Qwen 3.8 27B") sin benchmarks que las respalden; deben tratarse como no verificadas.
- El proceso de abliteración ("Heretic") elimina mecanismos de rechazo, lo que puede aumentar el riesgo de generar contenido inapropiado, sesgado o dañino; requiere filtros adicionales en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Soporte de idiomas limitado a inglés y chino; no se declara español.
- La ventana de contexto de 1 millón de tokens no está verificada y puede no ser efectiva en la práctica.
- El sistema Turbo Brilliance y los constructos son mecanismos de prompting, no capacidades entrenadas; su eficacia depende de la implementación.
- Requiere llama.cpp muy reciente (posterior a noviembre de 2026) y no soporta MTP según el autor.
- El repositorio es una cuantización GGUF de un modelo base de terceros; la licencia Apache 2.0 se hereda, pero conviene verificar las condiciones del modelo base.
- El tamaño del repo (199,2 GB) implica un coste de almacenamiento y descarga considerable.
- No se dispone de información sobre sesgos específicos ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/omegabasel/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
- Colecciones del autor del modelo base: https://huggingface.co/DavidAU/collections
- FAQs del autor del modelo base: https://huggingface.co/DavidAU/support
- Apoyo al autor del modelo base: https://buymeacoffee.com/davidbelton
