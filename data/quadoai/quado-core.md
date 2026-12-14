# QuadoAI/quado-core

## Resumen

Quado Core es un modelo de lenguaje de 1B parámetros derivado de google/gemma-3-1b-it (instruction tuned, quantization aware trained) y afinado por Dubsar LLC para Quado, una aplicación de planificación personal que se ejecuta localmente en el dispositivo del usuario. Su función es convertir lenguaje natural en tareas, eventos y notas (por ejemplo, "rent friday, essay due tomorrow 9am, call mom sunday at 6"), responder preguntas sobre los planes del usuario y redactar el resumen diario de la aplicación. El modelo se distribuye exclusivamente en formato GGUF cuantizado, pensado para inferencia on-device con llama.cpp.

La relevancia del modelo es acotada pero clara: demuestra el patrón de especializar un modelo pequeño de Gemma 3 mediante fine-tuning sobre datos propios de dominio y publicarlo en cuantizaciones ligeras (720 MB en q4_0 para móviles, 1,07 GB en q8_0 para ordenadores) para que la inferencia ocurra sin enviar datos a ningún servidor. No es un modelo de propósito general ni compite en benchmarks abiertos; es un componente de producto.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo solo declara soporte de inglés. La información pública disponible es la model card del autor, que no incluye datos de entrenamiento detallados, hiperparámetros, benchmarks ni evaluación cuantitativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 1B; detalles específicos no disponibles) |
| Parámetros totales | 999.885.952 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de ejecución de la model card; máximo nativo de Gemma 3 1B no confirmado en la información disponible |
| Tipos de cuantización | q4_0 (720 MB) y q8_0 (1,07 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Gemma Terms of Use + Gemma Prohibited Use Policy |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it, un transformer decoder-only de aproximadamente 1B parámetros que Google entrenó con quantization aware training, lo que facilita la conversión a cuantizaciones de 4 y 8 bits con pérdida controlada. Dubsar LLC realizó un fine-tuning sobre ejemplos propios de Quado orientados a tres tareas: extracción de tareas, eventos y notas a partir de texto libre; respuesta a preguntas sobre la agenda del usuario; y generación del resumen diario de la aplicación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales.

El modelo conserva la plantilla de chat de Gemma y está diseñado para recibir, junto a cada mensaje, la fecha actual y los planes del usuario como contexto inyectado por la aplicación. Sin ese contexto externo, el autor lo describe como un modelo general pequeño con hábitos de planificador. La distribución es únicamente GGUF, sin pesos en safetensors, lo que limita su uso a runtimes compatibles con llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Gemma.
- Extracción estructurada de entidades de planificación: tareas, eventos con fecha y hora, y notas a partir de lenguaje natural coloquial.
- Respuesta a preguntas sobre los planes del usuario cuando la aplicación le inyecta la agenda como contexto.
- Redacción del resumen diario ("Brief") de la aplicación Quado.
- Ejecución on-device en móvil y ordenador mediante llama.cpp, LM Studio, Jan u Ollama.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible; solo se declara inglés.

## Casos de uso

- Planificación personal on-device: la aplicación envía al modelo el texto libre del usuario junto con la fecha y la agenda existente, y el modelo devuelve tareas y eventos estructurados. Es adecuado porque el fine-tuning se hizo exactamente sobre ese formato y el modelo cabe en 720 MB en un teléfono.
- Asistente de agenda con privacidad estricta: al ejecutarse con llama.cpp en el propio dispositivo, los datos del usuario no salen del terminal, lo que encaja en escenarios con requisitos de confidencialidad (salud personal, asuntos laborales sensibles).
- Generación de resúmenes diarios: el modelo redacta el Brief matutino a partir de los planes inyectados como contexto, una tarea de generación corta que no exige un modelo grande.
- Prototipado de asistentes de productividad: desarrolladores que quieran evaluar el patrón "modelo pequeño + contexto inyectado" pueden desplegarlo con `llama-server -m quado-core-2026.12.1-q8_0.gguf -c 4096` y comparar con alternativas.
- Aplicaciones de escritorio sin conexión: la variante q8_0 (1,07 GB) permite integrar un planificador local en herramientas de escritorio donde no hay GPU dedicada ni acceso a red.
- Base para fine-tuning de dominio: al ser un derivado de Gemma 3 1B con licencia Gemma, sirve como punto de partida para equipos que quieran replicar el enfoque de especialización en otro idioma o vertical, respetando los términos de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones propias del fine-tuning, y no se aportan métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8-1,2 GB para q4_0 y 1,2-1,6 GB para q8_0, incluyendo overhead del runtime y la ventana de contexto de 4096 tokens.
- Cabe en cualquier GPU consumer con al menos 2 GB de VRAM libre; también funciona en CPU pura mediante llama.cpp.
- En móviles, la variante q4_0 de 720 MB es la indicada según el autor; la q8_0 de 1,07 GB está pensada para ordenadores.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), LM Studio, Jan, Ollama y cualquier aplicación basada en llama.cpp.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU moderna (RTX 3060 en adelante, Apple Silicon, iGPU recientes) es suficiente. No requiere A100 ni H100.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Quado Core | ~1B | 4096 en el ejemplo de uso | en | Gemma Terms | GGUF q4_0/q8_0 | Planificación personal on-device |
| google/gemma-3-1b-it | ~1B | no disponible en esta ficha | multilingüe (según Google) | Gemma Terms | safetensors, GGUF (comunidad) | Modelo general instruction tuned |
| Llama 3.2 1B Instruct | ~1,2B | 128K (según Meta) | multilingüe | Llama 3.2 Community License | safetensors, GGUF | Modelo general on-device |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (según Alibaba) | multilingüe | Apache 2.0 | safetensors, GGUF | Modelo general, buen rendimiento en código y matemáticas |

La comparación es orientativa: Quado Core es un derivado especializado de Gemma 3 1B, no un modelo general, y no publica métricas que permitan situarlo frente a estas alternativas en tareas abiertas.

## Limitaciones y advertencias

- Es un modelo de 1B parámetros: el propio autor advierte que puede equivocarse en fechas, hechos y nombres, y que el usuario debe verificar las salidas.
- El autor desaconseja explícitamente su uso para decisiones médicas, legales o financieras.
- Solo declara inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación en fechas y entidades, especialmente relevante porque la tarea principal es crear eventos con hora.
- Depende de que la aplicación inyecte la fecha y los planes como contexto; sin ese contexto su comportamiento como planificador se degrada.
- Licencia Gemma Terms of Use y Gemma Prohibited Use Policy: el uso comercial está sujeto a dichos términos, y cualquier redistribución debe incluir y transmitir las condiciones.
- Solo se distribuye en GGUF; no hay pesos en safetensors para fine-tuning con frameworks estándar.
- Sin benchmarks publicados ni evaluación independiente; 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que limita la evidencia de uso en producción.
- El código de la aplicación Quado es source available, pero el modelo en sí es un derivado modificado de Gemma y no código abierto en sentido estricto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuadoAI/quado-core
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Sitio de Quado: https://quadoai.com
- Código de la aplicación: https://github.com/quadoai/quado
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
