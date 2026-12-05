# netprojects/Arete-27B-MTP-MLX-4bit

## Resumen

Arete-27B-MTP-MLX-4bit es una conversión a formato MLX, cuantizada a 4 bits, del modelo NousResearch/Arete-27B, un ajuste fino supervisado completo de Qwen3.8-27B realizado por Nous Research. El objetivo del modelo base es ofrecer respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, manteniendo las capacidades generales y agénticas del modelo original. Esta build concreta la publica el usuario netprojects y está pensada para ejecutarse en Apple Silicon mediante mlx-lm y mlx-vlm.

La arquitectura subyacente es la de Qwen3.8-27B, un transformer multimodal de tipo image-text-to-text con 27.781.427.952 parámetros totales. En esta build el modelo de lenguaje se cuantiza a 4 bits con cuantización afín de grupo 64, mientras que la torre de visión se mantiene en bfloat16. El repositorio ocupa 16,3 GB e incluye una cabeza MTP (multi-token prediction) que acelera la decodificación.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un ajuste fino orientado a reducir propaganda y mejorar la factualidad, una cuantización agresiva a 4 bits con pérdida de fidelidad medida (95,5 % de mismo siguiente token que bf16, KL de 0,0232) y una cabeza MTP prestada del modelo base Qwen3.8-27B que aporta hasta 1,9x de velocidad en código. El autor advierte de que existe una build más reciente, Arete-27B-LayerFit-MLX-4bit, por lo que esta se mantiene por compatibilidad con instalaciones existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.8-27B con cabeza MTP |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afín, grupo 64 (modelo de lenguaje); bfloat16 en la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Arete-27B es un ajuste fino supervisado completo de Qwen3.8-27B realizado por Nous Research, orientado a respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, conservando las habilidades generales y agénticas. Los datos de entrenamiento son solo de texto y el codificador de visión se congeló durante el ajuste. No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO adicionales.

Esta build concreta aplica cuantización afín de 4 bits con grupo 64 al modelo de lenguaje y conserva la torre de visión en bfloat16. Incluye una cabeza MTP en `model-mtp.safetensors` que, según el autor, es la cabeza MTP sin cambios de Qwen/Qwen3.8-27B (revisión `37561816`), cuantizada al ancho de bits de la build. Dicha cabeza se entrenó contra el modelo base y no contra Arete-27B, por lo que actúa como modelo borrador integrado cuando se pasa el mismo repositorio como `--draft-model` con `--draft-kind mtp`. El `config.json` de esta build fija `mtp_num_hidden_layers` a 1 para que los cargadores detecten la cabeza incluida, ya que el config original de Arete-27B lo fija a 0.

## Capacidades

- Generación de texto conversacional multi-turno.
- Respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, con menor tasa de propaganda según las cifras de Nous Research.
- Razonamiento y modo thinking (desactivado por defecto en los ejemplos de la model card; se controla con `enable_thinking` en la plantilla de chat).
- Generación de código y tareas de terminal, con soporte de tool calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que mlx-lm expone como `tool_calls` de OpenAI.
- Capacidades de agente y razonamiento multi-paso, heredadas del modelo base.
- Visión: pipeline image-text-to-text, con la torre de visión en bfloat16 y uso mediante mlx-vlm.
- Decodificación especulativa mediante la cabeza MTP incluida, con aceleración de hasta 1,94x en código y 1,47x en prosa.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia en terminal y automatización de operaciones: el modelo obtiene 70 en Terminal-Bench-2.1 según Nous Research, y el soporte de tool calling en formato XML permite integrarlo en flujos de shell y agentes de sistema.
- Generación de código en local sobre Mac: con la cabeza MTP se alcanzan 62,2 tok/s en código (frente a 32,1 tok/s sin ella) en un Mac silencioso, lo que lo hace viable para autocompletado y generación de funciones en un portátil Apple Silicon.
- Análisis de capturas y pantallas: mediante mlx-vlm se pueden enviar imágenes y preguntar, por ejemplo, qué error muestra un terminal, gracias a la torre de visión conservada en bfloat16.
- Respuestas sobre temas sensibles con menor sesgo propagandístico: la model card reporta un 0,9 % de respuestas con propaganda frente al 22 % del base en 803 prompts con thinking desactivado, lo que resulta adecuado para asistentes de divulgación que requieran neutralidad.
- Resumen y redacción de prosa en local: con 47,7 tok/s en prosa usando MTP, es utilizable para resúmenes de documentos y borradores en equipos con memoria limitada (16,3 GB de pesos).
- Despliegue en LM Studio y mlx-lm: la build está etiquetada para LM Studio y mlx-lm, lo que facilita su uso en entornos de escritorio sin infraestructura de servidor.
- Evaluación de fidelidad de cuantización: con métricas publicadas de mismo siguiente token (95,5 %) y KL frente a bf16 (0,0232), sirve como referencia para comparar estrategias de cuantización en Apple Silicon.

## Benchmarks y rendimiento

Cifras de Nous Research para los pesos originales (no medidas de esta build):

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9 % | 22 % |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Métricas de fidelidad de las builds de netprojects:

| Build | Tamaño | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) |
|---|---:|---:|---:|---:|---:|
| 6-bit | 23,1 GB | 6,66 | 98,7 % | 0,0018 | 46/50 |
| 8-bit | 29,9 GB | 8,63 | 99,1 % | 0,0005 | no disponible |
| 4-bit (esta) | 16,3 GB | 4,70 | 95,5 % | 0,0232 | 47/50 |
| 3-bit | 13,8 GB | 3,91 | 90,1 % | 0,0986 | 49/50 |
| 2,5-bit | 11,8 GB | 3,65 | 84,6 % | 0,2417 | 46/50 |
| bf16 | 55,6 GB | 16 | referencia | no disponible | no disponible |

Rendimiento de decodificación medido en la build 4-bit (Mac silencioso, servidores principales pausados, 8 prompts de código y 8 de prosa, 384 tokens, greedy, thinking off):

| Tipo | Sin MTP | Con MTP | Aceleración | Tokens aceptados |
|---|---:|---:|---:|---:|
| Código | 32,1 tok/s | 62,2 tok/s | 1,94x | 84 % |
| Prosa | 32,6 tok/s | 47,7 tok/s | 1,47x | 55 % |

Ejecución anterior con otras tareas en la máquina (5 prompts mixtos, 256 tokens): 4-bit 20,5 tok/s sin MTP y 39,8 tok/s con MTP (1,95x, aceptación 75 %); 8-bit 13,1 tok/s (dato truncado en la información disponible).

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 16,3 GB. La memoria pico medida para un prompt de 8K tokens solo se publica para la build de 3 bits (14,6 GB) y la de 2,5 bits (13,8 GB); para la de 4 bits no está disponible.
- Mac recomendado: el autor indica "24 GB+" como recomendación general para las builds de 3 y 2,5 bits; para la de 4 bits no se especifica en la tabla, pero por tamaño de pesos se necesita un Mac con al menos 24 GB de memoria unificada y preferiblemente 32 GB o más.
- GPU dedicadas: no se documentan requisitos para A100, H100 ni RTX 4090, ya que la build es específica de Apple Silicon (MLX).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensada para GPU NVIDIA.
- Despliegue: mlx-lm (>= 0.32.2) para texto, mlx-vlm (>= 0.7.11) para imágenes, LM Studio y el servidor de mlx-lm con soporte de tool calls en formato OpenAI.
- Latencia y throughput: 32,1 tok/s en código y 32,6 tok/s en prosa sin MTP; 62,2 y 47,7 tok/s respectivamente con MTP, en un Mac silencioso con decodificación greedy y thinking off.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Arete-27B-MTP-MLX-4bit (esta build) | 27,78 B | no disponible | Apache 2.0 | Hugging Face, MLX | Cuantización 4 bits, 16,3 GB, cabeza MTP incluida |
| Arete-27B-MTP-MLX-6bit | 27,78 B | no disponible | Apache 2.0 | Hugging Face, MLX | 23,1 GB, 98,7 % de mismo siguiente token, recomendada por el autor |
| Arete-27B-LayerFit-MLX-4bit | 27,78 B | no disponible | Apache 2.0 | Hugging Face, MLX | Build más reciente del mismo autor, bits elegidos por capa |
| NousResearch/Arete-27B (original) | 27,78 B | no disponible | Apache 2.0 | Hugging Face | Pesos sin cuantizar, referencia de calidad |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | no disponible | Hugging Face | Modelo base; peor fact score y mayor tasa de propaganda según Nous Research |

## Limitaciones y advertencias

- La cabeza MTP proviene del modelo base Qwen3.8-27B y se entrenó contra ese base, no contra Arete-27B; por ello los borradores aciertan más en código (84 % de aceptación) que en prosa libre (55 %).
- La cuantización a 4 bits pierde fidelidad: solo el 95,5 % de los siguientes tokens coinciden con bf16 y el KL frente a bf16 es de 0,0232, superior al de las builds de 6 y 8 bits.
- El autor marca esta build como superada por Arete-27B-LayerFit-MLX-4bit, que recomienda para nuevos despliegues; esta se mantiene solo por compatibilidad.
- El modelo base se ajustó solo con datos de texto y con el codificador de visión congelado, por lo que las capacidades de visión no se mejoraron durante el ajuste fino.
- Las cifras de fact score, propaganda, Hermes Bench y Terminal-Bench-2.1 son de Nous Research sobre los pesos originales, no mediciones de esta build cuantizada.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos específicos más allá del objetivo declarado de reducir propaganda en siete áreas políticas.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias del modelo base Qwen3.8-27B y de los archivos de tokenizer y plantilla de chat de Nous Research.
- Riesgo de alucinación inherente a los modelos de 27B, no cuantificado en la información disponible.
- Requiere hardware Apple Silicon; no es desplegable en GPU NVIDIA sin conversión adicional.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 6 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-bf16
- Build más reciente LayerFit: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-4bit
