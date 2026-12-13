# trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-GGUF

## Resumen

El modelo `trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-GGUF` es una versión afinada y cuantizada en formato GGUF de Qwen2.5-3B-Instruct, orientada a la enseñanza de ciberseguridad y hacking ético en entornos de laboratorio. Lo desarrolla trashman136, instructor de redes y ciberseguridad en un community college, con el objetivo de ofrecer a sus estudiantes un asistente local que funcione sin conexión en equipos de aula, portátiles de estudiante o laboratorios aislados.

El modelo parte de la arquitectura transformer de Qwen2.5-3B-Instruct (3.085.938.688 parámetros) y se ha afinado sobre material estructurado de redes y seguridad informática para explicar conceptos, sintaxis de comandos, análisis de tráfico y remediación defensiva paso a paso. Su relevancia actual reside en que permite desplegar un asistente especializado en hardware modesto (incluso CPU) mediante llama.cpp, Ollama, LM Studio o KoboldCpp, sin depender de servicios en la nube.

El repositorio incluye tres cuantizaciones (Q4_K_M, Q8_0 y f16) y el autor recomienda Q4_K_M para la mayoría de los casos. Existe una versión V2 con dataset limpiado y menos repetición en conversaciones multiturno, publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Qwen2.5-3B-Instruct soporta 32K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (4-bit, ~2,0 GB), Q8_0 (8-bit, ~3,3 GB), f16 (16-bit, ~6,2 GB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 11,4 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Hardware de entrenamiento | NVIDIA Tesla M10 (4x8 GB VRAM) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,09 mil millones de parámetros. El autor no detalla en la model card la composición exacta del dataset de afinado, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO adicionales; únicamente indica que el ajuste se realizó sobre material estructurado de redes y ciberseguridad para estudiantes de CompTIA Ethical Hacker Pro y laboratorios de Cengage.

La versión publicada en este repositorio corresponde a los pesos fusionados del modelo afinado, convertidos a GGUF. El autor menciona una V2 con dataset limpiado, reducción de repetición multiturno y pesos de la época 2 seleccionados por validación (`eval_loss = 0.8746`), lo que sugiere que el entrenamiento se hizo por épocas con seguimiento de la pérdida de validación. No se documentan innovaciones arquitectónicas propias; las capacidades técnicas heredan las del Qwen2.5-3B-Instruct base.

## Capacidades

- Generación de texto conversacional orientada a explicaciones técnicas de redes y ciberseguridad.
- Explicación de conceptos de seguridad: filtrado de paquetes con estado frente a proxy firewall, análisis de tráfico, enumeración y remediación defensiva.
- Soporte de sintaxis de comandos y procedimientos de laboratorio paso a paso (con advertencia explícita de verificar flags y pasos contra la guía oficial).
- Asistencia en ejercicios de hacking ético en entornos autorizados de aula y laboratorio.
- Conversación multiturno con contexto de sistema configurable mediante prompt de sistema.
- Capacidades heredadas del modelo base Qwen2.5-3B-Instruct (generación de texto general, razonamiento básico), aunque no se documentan explícitamente en la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente de laboratorio de ciberseguridad en el aula: el modelo se ejecuta localmente en portátiles de estudiante con la cuantización Q4_K_M (~2 GB) y responde dudas sobre comandos y conceptos sin conexión a internet, lo que encaja en laboratorios aislados.
- Explicación de conceptos de redes y firewalls: el prompt de sistema y la temperatura baja (0,1-0,2) permiten obtener explicaciones concisas y reproducibles sobre diferencias entre filtros de paquetes y proxies, útil para repaso previo a certificaciones.
- Análisis de tráfico de red guiado: el modelo puede orientar al estudiante sobre qué mirar en una captura y cómo interpretar resultados, recordando verificar contra la guía oficial.
- Preparación de laboratorios de hacking ético: sirve como compañero de estudio para repasar sintaxis de herramientas y procedimientos de enumeración dentro de entornos autorizados.
- Formación de instructores: permite generar borradores de explicaciones y puntos clave para material de clase, con revisión humana posterior.
- Despliegue en estaciones de trabajo sin GPU: al ser GGUF y funcionar en llama.cpp u Ollama, puede ejecutarse en CPU en equipos de aula con RAM limitada usando Q4_K_M.
- Evaluación de cuantizaciones en docencia: las tres variantes (Q4_K_M, Q8_0, f16) permiten comparar el impacto de la cuantización en la calidad de las respuestas como ejercicio práctico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la pérdida de validación de la versión V2 (`eval_loss = 0.8746`), que no es comparable con métricas estándar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ~2,0 GB; Q8_0 ~3,3 GB; f16 ~6,2 GB (según tamaños de archivo indicados por el autor).
- GPU recomendadas: no se especifican; el autor entrenó e infirió en una NVIDIA Tesla M10 (4x8 GB VRAM). Cualquier GPU consumer con 4 GB o más de VRAM puede ejecutar Q4_K_M.
- Cabe en GPU consumer: sí, en tarjetas con al menos 4 GB de VRAM para Q4_K_M; para f16 se recomienda 8 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, LM Studio y KoboldCpp, según la model card.
- Latencia y throughput: no disponibles en la información proporcionada. El autor advierte que f16 es aproximadamente tres veces más grande que Q4_K_M y más lento en CPU de consumo.
- Configuración recomendada: temperatura 0,1-0,2 y repeat penalty 1,1-1,15.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-GGUF | 3,09 B | No disponible | No disponible | GGUF | Fine-tuning especializado en ciberseguridad educativa |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32K (según modelo base) | No disponible en esta ficha | Safetensors, GGUF | Modelo base generalista; sin especialización en seguridad |
| trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF | 3,09 B | No disponible | No disponible | GGUF | Versión V2 del mismo autor con dataset limpiado y menos repetición |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas.

## Limitaciones y advertencias

- El propio autor advierte que los modelos de lenguaje afinados pueden equivocarse en flags de CLI, sintaxis o instrucciones de laboratorio; hay que verificar siempre contra la guía oficial y el temario.
- Uso restringido a entornos autorizados de aula y laboratorio; el modelo está pensado para prácticas de hacking ético, no para actividades no autorizadas.
- Riesgo de repetición en conversaciones multiturno en esta versión; el autor recomienda la V2, que reduce este problema.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen2.5-3B-Instruct antes de usos productivos.
- Idiomas soportados no documentados; el material de entrenamiento parece orientado a inglés (CompTIA, Cengage), por lo que el rendimiento en castellano no está garantizado.
- Longitud de contexto no confirmada en esta ficha; aunque el modelo base soporta 32K, el fine-tuning podría no preservar ese rendimiento en contextos largos.
- Sesgos conocidos: no documentados en la información disponible; al heredar del modelo base, pueden persistir sesgos del Qwen2.5-3B-Instruct.
- Riesgo de alucinación en detalles técnicos (puertos, flags, procedimientos), especialmente relevante en un dominio donde un error puede tener consecuencias prácticas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-GGUF
- Modelo fusionado (no GGUF): https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab
- Versión V2 GGUF: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF
- Adaptador LoRA (incluye carpeta v2): https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora/tree/main/v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
