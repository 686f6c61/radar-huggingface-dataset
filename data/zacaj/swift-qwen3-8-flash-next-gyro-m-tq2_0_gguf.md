# zacaj/Swift-Qwen3.8-Flash-Next-Gyro-M-TQ2_0_GGUF

## Resumen

Swift-Qwen3.8-Flash-Next-Gyro-M-TQ2_0_GGUF es una cuantizacion GGUF experimental del modelo Qwen3.8-Flash-Next, publicada por el usuario zacaj en Hugging Face. Se construye combinando el ajuste fino Swift1.5-Qwen3.8-Flash-Next de ukisai con los expertos cuantizados Gyro-M de agentionai, y se distribuye en formato TQ2_0 con un peso total de aproximadamente 177 mil millones de parametros. El resultado es un modelo multimodal (image-text-to-text) orientado a razonamiento eficiente en tokens, salida estructurada y extraccion de documentos.

La relevancia de esta ficha radica en que se trata de un artefacto de cuantizacion agresiva (TQ2_0, del orden de 2 bits por peso) sobre una base de gran tamano, disenado para ejecutarse en sistemas con alrededor de 45 GB de RAM. El autor declara que funciona en el motor de inferencia Strata y que es compatible con cualquier sistema capaz de ejecutar la version Gyro-M de agentionai. Incluye variantes abliterated (parte 3), asi como conversiones Gyro-L y Gyro-S, aunque el propio autor solo recomienda la variante principal y la abliterated.

El modelo hereda la licencia qwen-community-1.0 del modelo base Qwen3.8-Flash-Next. La informacion disponible no detalla la arquitectura interna ni la composicion del dataset de entrenamiento, por lo que muchos apartados tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-Flash-Next; se infiere transformer multimodal, sin confirmar) |
| Parametros totales | 176.943.899.520 (dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ2_0 (GGUF); variantes Gyro-M, Gyro-L y Gyro-S; version abliterated |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | GGUF (multipartes; repo de 204,4 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. La model card identifica el pipeline como image-text-to-text, lo que implica capacidades multimodales de entrada imagen y texto, y la presencia de etiquetas como "reasoning", "efficient-thinking", "token-efficient" y "structured-output" sugiere un entrenamiento posterior orientado a reducir el consumo de tokens de razonamiento y a producir salidas estructuradas.

El proceso de construccion de esta publicacion consiste en combinar el ajuste fino Swift1.5-Qwen3.8-Flash-Next de ukisai con los expertos cuantizados Gyro-M de agentionai/Qwen3.8-Flash-Next-Gyro-GGUF, y aplicar despues una cuantizacion TQ2_0. El autor menciona tambien una base abliterated (agentionai/Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF). No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento, con enfasis en eficiencia de tokens ("efficient-thinking", "token-efficient").
- Capacidades multimodales imagen-texto (pipeline image-text-to-text).
- Salida estructurada ("structured-output") y extraccion de documentos ("document-extraction").
- Razonamiento multi-paso y uso en entornos de agente, segun las pruebas del autor con Claude Code sobre Terminal Bench 2.0 y Aider Polyglot.
- Variante abliterated que, segun el autor, reduce un 14 % el uso de tokens en esfuerzo bajo/medio y muestra entre un 3 y un 5 % menos de errores.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no confirmado en la informacion proporcionada.

## Casos de uso

- Evaluacion de agentes de terminal: el autor lo prueba sobre Terminal Bench 2.0 mediante Claude Code, por lo que encaja en flujos de agente que ejecutan comandos y resuelven tareas de shell de forma autonoma.
- Generacion y refactorizacion de codigo en multiples lenguajes: validado con Aider Polyglot, adecuado para pipelines de asistencia a la programacion con consumo de tokens controlado.
- Extraccion de documentos: la etiqueta "document-extraction" y el pipeline image-text-to-text permiten procesar documentos con contenido visual y devolver datos estructurados.
- Salida estructurada para integracion en APIs: la capacidad "structured-output" facilita generar JSON u otros formatos parseables en servicios backend.
- Despliegue en hardware con RAM limitada: con unos 45 GB de RAM segun el autor, permite ejecutar un modelo de gran tamano en estaciones de trabajo sin GPUs de gama alta dedicadas.
- Razonamiento con presupuesto de tokens ajustado: las variantes eficientes en tokens reducen el coste por consulta en tareas de razonamiento de varios pasos.
- Experimentacion e investigacion: al ser un modelo marcado como "experimental", sirve para estudiar el impacto de la cuantizacion agresiva y del abliteration en el rendimiento.

## Benchmarks y rendimiento

Los datos disponibles son comparaciones relativas del autor, no puntuaciones absolutas de benchmarks estandar.

| Comparacion | Metrica | Resultado |
|---|---|---|
| Frente a ISTA DASLab IQ3_XXS Swift-1.5 | RAM del sistema | ~5 GB menos |
| Frente a ISTA DASLab IQ3_XXS Swift-1.5 | Puntuacion | 4 % mejor |
| Frente a ISTA DASLab IQ3_XXS Swift-1.5 | Errores | 3 % menos |
| Frente a ISTA DASLab IQ3_XXS Swift-1.5 | "Cheats" | 5 % menos |
| Frente a agentionai Gyro-M | Tamano | igual |
| Frente a agentionai Gyro-M | Puntuacion | 2 % mejor |
| Frente a agentionai Gyro-M | Razonamiento | 25 % menos |
| Frente a agentionai Gyro-M | Tokens totales | 21 % menos |
| Frente a agentionai Gyro-M | Turnos | 15 % menos |
| Frente a agentionai Gyro-M | Errores | 2 % menos |
| Variante abliterated frente a Gyro-M principal | Tokens en esfuerzo bajo/medio | 14 % menos |
| Variante abliterated frente a Gyro-M principal | Errores | 3-5 % menos |

No se han publicado resultados absolutos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM estimada: aproximadamente 45 GB de RAM del sistema segun el autor (probado en Strata).
- VRAM estimada: no disponible; el modelo esta pensado para ejecucion con RAM del sistema.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el requisito de ~45 GB de RAM excede la VRAM de la mayoria de GPUs de consumo.
- Motores de despliegue: Strata (probado); compatible con cualquier motor que ejecute la version Gyro-M de agentionai. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen3.8-Flash-Next-Gyro-M-TQ2_0 (este) | ~177 B | no disponible | qwen-community-1.0 | TQ2_0 GGUF, ~45 GB RAM, experimental |
| agentionai/Qwen3.8-Flash-Next-Gyro-GGUF | no disponible | no disponible | no disponible | Mismo tamano; 2 % peor puntuacion y 25 % mas razonamiento segun el autor |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF (IQ3_XXS) | no disponible | no disponible | no disponible | ~5 GB mas de RAM, 4 % peor puntuacion segun el autor |

## Limitaciones y advertencias

- Modelo marcado como experimental; el autor no garantiza estabilidad fuera de su suite de evaluacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles; la variante abliterated puede alterar el comportamiento de rechazo y seguridad respecto al modelo original.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar cobertura multilingue.
- Licencia qwen-community-1.0: es necesario revisar sus terminos antes de cualquier uso comercial.
- Cuantizacion TQ2_0 muy agresiva: puede degradar la calidad frente a precisiones mayores; el autor solo recomienda las variantes principal y abliterated, y desaconseja Gyro-L por su tamano y menor rendimiento.
- Las variantes Gyro-L y Gyro-S requieren renombrar o enlazar partes de los ficheros; Gyro-S solo ha pasado una comprobacion basica de carga.
- Requiere ~45 GB de RAM, lo que limita su despliegue a estaciones de trabajo o servidores con memoria abundante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zacaj/Swift-Qwen3.8-Flash-Next-Gyro-M-TQ2_0_GGUF
- Modelo base Swift1.5: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Expertos Gyro-M: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Base abliterated: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF
- Comparativa IQ3_XXS Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/raw/main/LICENSE
