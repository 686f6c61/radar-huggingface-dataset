# omegathuns/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF es una cuantización GGUF del modelo DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI, publicada por el usuario omegathuns en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) de 26.070 millones de parámetros totales, con 8 de 128 expertos activados por token, que según la model card rinde a la altura de modelos como Qwen 3.8 27B, Gemma 26B-A4B y Gemma 31B. La variante "Heretic" indica que ha sido sometida a técnicas de abliteration para eliminar los mecanismos de rechazo, y "Turbo Brilliance" hace referencia a un sistema de modos de razonamiento e instrucción activables en tiempo de inferencia.

La arquitectura descrita es un transformer con "looping" (tres pasadas sobre 16 capas), lo que el autor presenta como una forma de reducir el uso de VRAM manteniendo la calidad. El perfil computacional resultante sería de 26B-A5,4B (5,4 mil millones de parámetros activos efectivos por token). La model card afirma una longitud de contexto de un millón de tokens, aunque este dato no se ha verificado de forma independiente en la información disponible.

El modelo está orientado a usos conversacionales, razonamiento, generación de código, matemáticas y escritura creativa, con soporte declarado de inglés y chino. La licencia es Apache 2.0. El repositorio GGUF ocupa 199,2 GB y, en el momento de la consulta, no registraba descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con looping (3 pasadas sobre 16 capas), 8 de 128 expertos activos por token |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | 26B-A5,4B segun la model card (8 expertos de 128 por token, con efecto del looping) |
| Longitud de contexto | 1.000.000 tokens (declarado en la model card, no verificado) |
| Tipos de cuantizacion | GGUF (multiples niveles; el autor menciona Q4_K_M como referencia de rendimiento) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 199,2 GB); el modelo base en safetensors |
| Pipeline | image-text-to-text (declarado en Hugging Face) |
| Modelo base | DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 128 expertos por capa, de los cuales se activan 8 por token. La innovación principal declarada es el uso de un "looping transformer": el modelo aplica tres pasadas sobre un bloque de 16 capas, lo que según el autor reduce el coste de VRAM frente a un modelo denso equivalente y da un perfil efectivo de 26B-A5,4B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo original.

La variante "Heretic" implica un proceso de abliteration orientado a eliminar los rechazos del modelo base. Sobre esa base se aplica el sistema "Turbo Brilliance 50X-V2-AGI", que la model card describe como un conjunto de 27 modos de razonamiento, 27 modos de instrucción y 9 modos de razonamiento "xhigh", junto con 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs" que se activan mediante etiquetas en el prompt. Estos constructos son bloques de texto de 2.000 a 4.000 tokens que condicionan el comportamiento del modelo antes de que empiece a razonar. No se aportan detalles técnicos verificables sobre el entrenamiento de estos sistemas.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modos "high" por defecto y "xhigh" activables mediante etiquetas del sistema Turbo Brilliance.
- Generación de código y tareas de programación, descritas en la model card como "muy fuertes".
- Matemáticas y razonamiento científico, también señalados como puntos fuertes.
- Escritura creativa, narrativa, ficción y roleplaying, con soporte declarado para "todos los géneros".
- Modo de pensamiento (etiquetas think) con 27 modos de razonamiento y 9 modos "xhigh".
- "AI Constructs" y "AGI Constructs": perfiles de comportamiento activables en el prompt para tareas concretas (docencia, negocio, agente, coder, etc.).
- Soporte declarado de inglés y chino.
- Capacidad image-text-to-text según el pipeline declarado en Hugging Face (no detallada en la model card).
- No se menciona soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Generación de código en producción: el modelo declara un rendimiento fuerte en programación y puede integrarse en pipelines de revisión o generación de parches, con la ventaja de que al ser MoE mantiene calidad incluso en cuantizaciones bajas.
- Asistencia técnica y atención al cliente: la ventana de contexto declarada de un millón de tokens permite mantener conversaciones largas con historial extenso o documentación adjunta.
- Escritura creativa y narrativa: los modos de instrucción y los constructos de escritura permiten generar ficción, guiones o roleplaying con control explícito del tono y el género.
- Razonamiento matemático y científico: los modos "xhigh" están pensados para problemas que requieren cadenas de razonamiento largas, como demostraciones o análisis de datos.
- Docencia y explicación de conceptos: el constructo "Universal Teacher" está diseñado para adaptar explicaciones a distintos niveles, útil en plataformas educativas.
- Análisis de documentos largos: con contexto de hasta un millón de tokens, puede resumir o extraer información de contratos, informes o bases de código extensas.
- Agentes multi-paso: el constructo "Agent" y los modos de razonamiento permiten encadenar pasos, aunque no se documenta soporte nativo de tool calling.
- Experimentación en investigación: al ser un modelo abliterated y con múltiples modos activables, sirve para estudiar el efecto de las técnicas de alineación y de los prompts de sistema largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente afirma que el modelo está "a la altura de Qwen 3.8 27B, Gemma 26B-A4B, Gemma 31B y otros", sin aportar cifras de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo GGUF ocupa 199,2 GB en total, por lo que una cuantización Q4_K_M de un modelo de 26B MoE requeriría aproximadamente 15-18 GB, aunque el dato no se confirma en la información.
- GPU recomendadas: el autor menciona una RTX 5090 para Q4_K_M con 80-85 tokens por segundo en LM Studio con generación de 20K tokens.
- Cabe en GPU de consumo: sí, según la referencia del autor a la RTX 5090; en cuantizaciones bajas un MoE mantiene buen rendimiento según la model card.
- Opciones de despliegue: llama.cpp (se requiere versión de noviembre de 2026 o posterior, build B12600+), LM Studio. No se mencionan vLLM, TGI ni Ollama de forma explícita, aunque la model card alude a "VLLM standard keyword changes protocols".
- Latencia y throughput: 80-85 T/s en RTX 5090 con Q4_K_M y generación de 20K tokens; el autor indica que la velocidad es rápida pero no "blazing" debido al sistema de looping.
- MTP (multi-token prediction) no está soportado todavía según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-26B (este) | 26,07 B (MoE, 8/128 expertos, ~5,4 B activos) | 1M (declarado) | Apache 2.0 | Abliterated, Turbo Brilliance, GGUF |
| Qwen 3.8 27B | ~27 B | no disponible | no disponible | Referencia de comparación citada por el autor |
| Gemma 26B-A4B | 26 B (MoE, ~4 B activos) | no disponible | no disponible | Referencia de comparación citada por el autor |
| Gemma 31B | ~31 B | no disponible | no disponible | Referencia de comparación citada por el autor |

No se dispone de datos de rendimiento comparativos verificables; la comparación se basa únicamente en la afirmación cualitativa de la model card.

## Limitaciones y advertencias

- Modelo abliterated y "uncensored": se ha eliminado deliberadamente el comportamiento de rechazo, lo que implica riesgo de generar contenido dañino, ofensivo o ilegal sin filtros. No es apto para aplicaciones comerciales sin moderación adicional.
- Riesgo de alucinación no evaluado: no hay benchmarks ni estudios independientes sobre la fiabilidad factual.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La longitud de contexto de un millón de tokens es una afirmación de la model card sin verificación independiente.
- El sistema Turbo Brilliance y los "AI Constructs" son mecanismos propietarios del autor, sin documentación técnica detallada ni evaluación externa.
- Requiere versiones muy recientes de llama.cpp (noviembre de 2026 o posterior); la compatibilidad con otras herramientas no está garantizada.
- El repositorio no registra descargas ni likes, lo que impide validar su uso en la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin alineación puede acarrear responsabilidades legales para el desplegador.
- El pipeline declarado es image-text-to-text, pero la model card no detalla capacidades de visión; conviene tratarlo con cautela.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/omegathuns/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Página de soporte del autor: https://huggingface.co/DavidAU/support
