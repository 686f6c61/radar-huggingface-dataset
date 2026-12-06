# netprojects/Arete-27B-MTP-MLX-8bit

## Resumen

Arete-27B-MTP-MLX-8bit es una conversión a MLX del modelo NousResearch/Arete-27B, un ajuste fino supervisado completo de Qwen3.8-27B orientado a respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, manteniendo capacidades generales y agénticas. La conversión la firma el usuario netprojects y está pensada para ejecución en Apple Silicon mediante las librerías mlx-lm y mlx-vlm. El modelo tiene 27.781.427.952 parámetros (unos 27,8 mil millones) y un peso en disco de 29,9 GB en esta variante de 8 bits.

La particularidad de este build es la inclusión de una cabeza MTP (multi-token prediction) que actúa como modelo borrador para decodificación especulativa, acelerando la generación aproximadamente 1,9 veces en código y 1,5 veces en prosa según las mediciones del autor. El modelo es multimodal (image-text-to-text): conserva la torre de visión en bfloat16 mientras el modelo de lenguaje se cuantiza a 8 bits afín con grupo de 64.

Es relevante para desarrolladores que trabajan en Mac con memoria unificada y necesitan un modelo de ~28B con capacidades de visión, tool calling y razonamiento, sin depender de GPUs dedicadas. La licencia Apache 2.0 facilita su uso comercial, aunque conviene revisar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B) con cabeza MTP para decodificación especulativa |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits afín, grupo 64 (modelo de lenguaje); torre de visión en bfloat16; existen builds de 6, 4, 3, 2.5 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer multimodal con torre de visión. NousResearch realizó un ajuste fino supervisado completo sobre Qwen3.8-27B con datos exclusivamente de texto, manteniendo congelado el codificador de visión. El objetivo del entrenamiento fue mejorar la factualidad y reducir la propaganda en respuestas sobre temas políticamente sensibles en siete áreas, preservando habilidades generales y agénticas. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si se aplicaron etapas de RLHF o DPO.

La innovación técnica de este build concreto es la incorporación de una cabeza MTP procedente de Qwen/Qwen3.8-27B (revisión 37561816), cuantizada al mismo ancho de bits del build. Esta cabeza se usa como modelo borrador integrado en mlx-vlm mediante `--draft-model` y `--draft-kind mtp`, permitiendo decodificación especulativa. Como la cabeza fue entrenada contra el modelo base y no contra Arete-27B, sus borradores coinciden más a menudo en código que en prosa libre. El `config.json` del build fija `mtp_num_hidden_layers` a 1 (el original de Arete-27B lo pone a 0) para que los cargadores detecten la cabeza incluida.

## Capacidades

- Generación de texto y razonamiento general, con respuestas factuales y directas sobre temas sensibles.
- Generación y análisis de código; el autor reporta 3/3 en pruebas de coding.
- Razonamiento matemático (GSM8K evaluado en los builds del autor).
- Visión: pipeline image-text-to-text, con torre de visión en bfloat16; útil para interpretar capturas, diagramas y documentos escaneados.
- Tool calling / function calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que mlx-lm expone como `tool_calls` de OpenAI.
- Capacidades agénticas y razonamiento multi-paso (Terminal-Bench-2.1 reportado en 70 para el modelo original).
- Modo thinking opcional mediante etiquetas think; el autor recomienda desactivarlo para replicar la evaluación de Nous Research.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Asistencia al desarrollador en Mac: generación y revisión de código Python, con tool calling para ejecutar tests o consultar documentación, aprovechando la aceleración MTP en tareas de código (1,94x en las pruebas del autor).
- Análisis de capturas y errores de terminal: el pipeline image-text-to-text permite pasar una imagen de pantalla y preguntar por el error mostrado, integrándose en flujos de depuración locales.
- Atención al cliente con contexto conversacional: conversaciones multi-turno con tool calling para consultar bases de datos o sistemas internos, ejecutables en un Mac Studio con memoria unificada suficiente.
- Agentes autónomos de terminal: el rendimiento reportado en Terminal-Bench-2.1 (70) lo hace adecuado para tareas de línea de comandos multi-paso en entornos controlados.
- Procesamiento de documentos con imagen: extracción y resumen de información de capturas, formularios o diagramas gracias a la torre de visión preservada en bfloat16.
- Evaluación de factualidad en dominios sensibles: útil para equipos que necesitan medir y comparar respuestas sobre temas políticos con menor tasa de propaganda (0,9% frente al 22% del base, según Nous Research).
- Prototipado local sin GPU dedicada: despliegue en Mac con 32 GB o más de memoria unificada usando mlx-lm o LM Studio, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Datos reportados por Nous Research para los pesos originales (no mediciones de estos builds):

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9% | 22% |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Métricas de fidelidad de la cuantización medidas por el autor de la conversión:

| Build | Tamano | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) |
|---|---:|---:|---:|---:|---:|
| 6-bit | 23,1 GB | 6,66 | 98,7% | 0,0018 | 46/50 |
| 8-bit | 29,9 GB | 8,63 | 99,1% | 0,0005 | no disponible |
| 4-bit | 16,3 GB | 4,70 | 95,5% | 0,0232 | 47/50 |
| 3-bit | 13,8 GB | 3,91 | 90,1% | 0,0986 | 49/50 |
| 2.5-bit | 11,8 GB | 3,65 | 84,6% | 0,2417 | 46/50 |

Rendimiento de decodificación con MTP (build de 4 bits, Mac en reposo, 384 tokens, greedy, thinking off): código 32,1 tok/s sin MTP y 62,2 tok/s con MTP (1,94x, 84% de aceptación); prosa 32,6 tok/s sin MTP y 47,7 tok/s con MTP (1,47x, 55% de aceptación). En una ejecución anterior con 8 bits y otras cargas en la máquina: 13,1 tok/s sin MTP y 28,6 tok/s con MTP (2,18x, 77% de aceptación).

## Requisitos de hardware

- Memoria: el build de 8 bits ocupa 29,9 GB en disco; se recomienda un Mac con al menos 48 GB de memoria unificada para dejar margen al sistema y al contexto. El autor no publica la memoria pico de este build; para referencia, el de 3 bits alcanza 14,6 GB de pico con prompt de 8K tokens y el de 2,5 bits 13,8 GB.
- GPU: exclusivamente Apple Silicon (serie M). No está pensado para CUDA.
- ¿Cabe en GPU de consumo? No aplica en el sentido tradicional; cabe en Macs con memoria unificada suficiente. El build de 6 bits (23,1 GB) es el equilibrio recomendado por el autor entre tamaño y fidelidad.
- Despliegue: mlx-lm >= 0.32.2 para texto, mlx-vlm >= 0.7.11 para imágenes, y LM Studio (etiqueta lm-studio en el repo).
- Latencia y throughput: en el build de 8 bits, 13,1 tok/s sin MTP y 28,6 tok/s con MTP en una prueba con carga concurrente; en el de 4 bits, 32,1 y 62,2 tok/s respectivamente en código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Arete-27B-MTP-MLX-8bit (este) | ~27,8B | no disponible | Apache 2.0 | Hugging Face, MLX | Multimodal, MTP, orientado a factualidad |
| NousResearch/Arete-27B | ~27,8B | no disponible | Apache 2.0 | Hugging Face | Pesos originales en bf16, sin MTP |
| Qwen/Qwen3.8-27B | ~27,8B | no disponible | no disponible | Hugging Face | Modelo base; incluye cabeza MTP original |
| Builds alternativos del mismo autor (6, 4, 3, 2.5 bits) | ~27,8B | no disponible | Apache 2.0 | Hugging Face, MLX | Distinto equilibrio tamaño/fidelidad |

## Limitaciones y advertencias

- La cabeza MTP procede del modelo base, no de Arete-27B; sus borradores coinciden menos en prosa libre (55% de aceptación) que en código (84%).
- La decodificación especulativa con verificación por lotes puede divergir del decodificado plano en respuestas largas cuando hay casi empate en la elección del token.
- El ajuste fino se hizo solo con texto y con el codificador de visión congelado; las capacidades de visión no fueron específicamente entrenadas en Arete.
- Los benchmarks de factualidad y propaganda son cifras de Nous Research sobre los pesos originales, no mediciones de esta conversión.
- No se dispone de información sobre idiomas soportados ni sobre la longitud de contexto; conviene verificarla en el modelo base antes de usos con contexto largo.
- Riesgo de alucinación inherente a modelos de ~28B, especialmente en dominios especializados no cubiertos por el ajuste.
- La licencia es Apache 2.0, pero se recomienda revisar las condiciones del modelo base Qwen3.8-27B para uso comercial.
- El rendimiento medido depende del Mac, de la carga del sistema y del contexto; los tok/s publicados no son garantía para otros equipos.
- El build de 8 bits requiere bastante memoria unificada; en Macs de 24 GB conviene usar los builds de 3 o 2,5 bits.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo Qwen de referencia (cabeza MTP): https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 6 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Build de 2.5 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-bf16
