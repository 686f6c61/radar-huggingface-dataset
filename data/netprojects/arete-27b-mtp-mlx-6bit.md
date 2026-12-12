# netprojects/Arete-27B-MTP-MLX-6bit

## Resumen

Arete-27B-MTP-MLX-6bit es una conversión al ecosistema MLX de Apple Silicon del modelo NousResearch/Arete-27B, un ajuste fino supervisado completo de Qwen3.8-27B orientado a ofrecer respuestas factuales y directas sobre temas políticamente sensibles en siete áreas concretas, preservando al mismo tiempo las capacidades generales y agénticas del modelo base. La publica el usuario netprojects como cuantización de 6 bits (afín, grupo 64) del modelo de lenguaje, manteniendo la torre de visión en bfloat16, con un tamaño de repositorio de 23,1 GB y 27.781.427.952 parámetros totales.

La particularidad de esta build es la inclusión de una cabeza MTP (multi-token prediction) empaquetada que actúa como modelo borrador integrado para decodificación especulativa, con ganancias medidas de aproximadamente 1,9x en código y 1,5x en prosa sobre la build de 4 bits en pruebas con decodificación greedy. La cabeza procede de Qwen/Qwen3.8-27B, no de Arete, por lo que es una cabeza de modelo base montada sobre un fine-tune.

El modelo es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan un modelo multimodal de 27B con licencia Apache 2.0, soporte de tool calling en formato XML de Qwen y pipeline image-text-to-text, sin depender de GPUs NVIDIA ni de servicios en la nube. La fidelidad respecto a bf16 es alta: 98,7% de mismo siguiente token y KL de 0,0018.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B) con torre de visión congelada y cabeza MTP para decodificación especulativa |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona prompts de 8K tokens en mediciones de memoria, sin declarar el máximo) |
| Tipos de cuantizacion | 6 bits afín, grupo 64 (modelo de lenguaje); visión en bfloat16; builds hermanas en 8, 4, 3 y 2,5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 23,1 GB; 6,66 bits por peso efectivos |

## Arquitectura y entrenamiento

El modelo base Arete-27B es un ajuste fino supervisado completo (SFT) de Qwen3.8-27B realizado por Nous Research, con datos de entrenamiento exclusivamente de texto y el codificador de visión congelado. El objetivo del ajuste es mejorar la factualidad y reducir la propaganda en respuestas sobre temas políticamente sensibles en siete áreas, manteniendo las habilidades generales y agénticas del base. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Esta build concreta aplica cuantización afín de 6 bits con grupo 64 al modelo de lenguaje y conserva la torre de visión en bfloat16. Incorpora un archivo `model-mtp.safetensors` que contiene la cabeza MTP sin cambios de Qwen/Qwen3.8-27B (revisión 37561816), cuantizada al mismo ancho de bits de la build. Como el `config.json` original de Arete-27B fija `mtp_num_hidden_layers` a 0, esta build lo establece a 1 para que los cargadores detecten la cabeza empaquetada. La decodificación especulativa con MTP usa la cabeza como modelo borrador integrado en mlx-vlm mediante `--draft-model` y `--draft-kind mtp`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Nous Research sin modificar.
- Razonamiento con modo thinking opcional (etiquetas think), desactivado por defecto en los ejemplos de la model card.
- Generación de código, verificado en 3/3 pruebas de la build de 6 bits.
- Tool calling / function calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que el servidor de mlx-lm devuelve como `tool_calls` de OpenAI; verificado como pass.
- Capacidades agénticas y razonamiento multi-paso (la model card reporta Terminal-Bench-2.1 de 70 frente a 67 del base).
- Visión e imagen-a-texto mediante la torre de visión en bfloat16; verificado como pass en la build de 6 bits.
- Respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, con 0,9% de respuestas con propaganda frente al 22% del base (803 prompts, thinking off).
- Decodificación acelerada mediante cabeza MTP con decodificación especulativa.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de análisis documental en Mac: procesar capturas de pantalla, diagramas o documentos escaneados con la torre de visión y generar resúmenes o extracciones estructuradas, aprovechando el pipeline image-text-to-text y la ventana de contexto suficiente para prompts de 8K tokens.
- Automatización de terminal y tareas agénticas: integrar el modelo como agente que ejecuta comandos y razona sobre su salida, respaldado por el resultado de 70 en Terminal-Bench-2.1 y el soporte de tool calling en formato XML de Qwen.
- Generación de código en local para desarrolladores con Apple Silicon: usar mlx-lm o LM Studio para autocompletado y generación de funciones, con la ventaja de la decodificación MTP que alcanza 62,2 tok/s en código sobre la build de 4 bits.
- Atención al cliente con respuestas factuales: desplegar un chatbot que responda de forma directa y verificable sobre temas sensibles, apoyándose en la mejora de fact score (2,98 frente a 2,32) y la reducción de propaganda al 0,9%.
- Investigación sobre sesgo y alineación: comparar las respuestas de Arete-27B con las de Qwen3.8-27B en los siete ejes temáticos para estudiar cómo el SFT altera la factualidad y la neutralidad sin degradar Hermes Bench (65,60 frente a 65,77).
- Prototipado de pipelines multimodales en local: usar mlx-vlm con `--draft-model` para iterar rápidamente sobre tareas de imagen-a-texto con latencia reducida, sin depender de GPUs NVIDIA ni de APIs externas.
- Evaluación de cuantizaciones: emplear la build de 6 bits como referencia de equilibrio entre tamaño y fidelidad (98,7% de mismo siguiente token) para decidir qué build desplegar en una flota de Macs con distintas memorias.

## Benchmarks y rendimiento

Datos publicados por Nous Research para los pesos originales de Arete-27B frente a Qwen3.8-27B:

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9% | 22% |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Datos de fidelidad y calidad de las builds MLX de netprojects:

| Build | Tamano | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Tool call / coding / thinking / vision |
|---|---:|---:|---:|---:|---:|---|
| 6-bit | 23,1 GB | 6,66 | 98,7% | 0,0018 | 46/50 | pass / 3/3 / 2/2 / pass |
| 8-bit | 29,9 GB | 8,63 | 99,1% | 0,0005 | no disponible | pass / 3/3 / 2/2 / pass |
| 4-bit | 16,3 GB | 4,70 | 95,5% | 0,0232 | 47/50 | pass / 3/3 / 2/2 / pass |
| 3-bit | 13,8 GB | 3,91 | 90,1% | 0,0986 | 49/50 | pass / 3/3 / 2/2 / pass |
| 2,5-bit | 11,8 GB | 3,65 | 84,6% | 0,2417 | 46/50 | pass / 2/3 / 2/2 / text-only |

Rendimiento de decodificación con MTP medido en la build de 4 bits (Mac en silencio, 8 prompts de código y 8 de prosa, 384 tokens, greedy, thinking off):

| Tipo de prompt | tok/s sin MTP | tok/s con MTP | Aceleración | Tokens borrador aceptados |
|---|---:|---:|---:|---:|
| Código | 32,1 | 62,2 | 1,94x | 84% |
| Prosa | 32,6 | 47,7 | 1,47x | 55% |

Medición anterior con otras tareas en la máquina (5 prompts mixtos, 256 tokens): 4 bits 20,5 tok/s sin MTP y 39,8 con MTP (1,95x, aceptación 75%); 8 bits 13,1 tok/s sin MTP y 28,6 con MTP (2,18x, aceptación 77%). Las builds de 6, 3, 2,5 bits y bf16 no se cronometraron por separado.

## Requisitos de hardware

- Inferencia MLX en Apple Silicon exclusivamente; no hay soporte CUDA en esta build.
- VRAM/memoria unificada: 23,1 GB de pesos más overhead de activaciones y caché KV; la model card solo publica memoria pico para la build de 3 bits (14,6 GB con prompt de 8K tokens, recomendando Mac de 24 GB o más) y para la de 2,5 bits (13,8 GB, Mac de 24 GB o más).
- Mac recomendado para la build de 6 bits: no disponible explícitamente; por tamaño de pesos se requiere al menos 32 GB de memoria unificada, y contextos largos necesitan más.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por esta build MLX.
- Despliegue: mlx-lm >= 0.32.2 para texto, mlx-vlm >= 0.7.11 para imágenes, LM Studio como interfaz gráfica.
- Throughput: en la build de 4 bits, 32,1 tok/s en código y 32,6 tok/s en prosa sin MTP; con MTP, 62,2 y 47,7 tok/s respectivamente. La build de 6 bits no fue cronometrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Arete-27B-MTP-MLX-6bit | 27,78B | no disponible | Apache 2.0 | safetensors MLX | Build MLX con cabeza MTP; 98,7% de fidelidad vs bf16 |
| NousResearch/Arete-27B | 27,78B (aprox.) | no disponible | Apache 2.0 | safetensors bf16 | Modelo original; sin cabeza MTP; requiere conversión para Apple Silicon |
| Qwen/Qwen3.8-27B | 27,78B (aprox.) | no disponible | no disponible | safetensors | Modelo base; fact score 2,32 y 22% de propaganda frente a 2,98 y 0,9% de Arete |
| netprojects/Arete-27B-MTP-MLX-4bit | 27,78B | no disponible | Apache 2.0 | safetensors MLX | 16,3 GB, 95,5% de fidelidad, 47/50 en GSM8K; mejor opción para Macs de 24 GB |

## Limitaciones y advertencias

- La cabeza MTP procede de Qwen3.8-27B, no de Arete-27B, por lo que es una cabeza de modelo base sobre un fine-tune; sus borradores coinciden más con el modelo en código (84% de aceptación) que en prosa libre (55%).
- Con decodificación greedy, el texto con MTP coincide con la decodificación simple salvo en empates cercanos, donde la comprobación por lotes puede redondear al otro lado; respuestas largas pueden divergir ligeramente.
- Las ganancias de MTP dependen del prompt y pueden ser menores que las cifras publicadas en textos distintos a los de prueba.
- El ajuste fino de Arete se entrenó solo con texto y con el codificador de visión congelado; las capacidades de visión no fueron específicamente optimizadas por Nous Research.
- La model card no documenta sesgos conocidos, idiomas soportados ni longitud máxima de contexto; estos datos deben validarse antes de un despliegue en producción.
- Riesgo de alucinación inherente a modelos de 27B; el fact score de 2,98 es una media y no garantiza corrección en dominios especializados.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.8-27B, cuya licencia no se detalla en la información disponible.
- Exclusivo de Apple Silicon: no hay pesos GGUF ni compatibilidad con CUDA, vLLM o TGI en este repositorio.
- El repositorio tiene 140 descargas y 0 likes, con creación en noviembre de 2026 y actualización en diciembre de 2026; la adopción comunitaria es aún muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
