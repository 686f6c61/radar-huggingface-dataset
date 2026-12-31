# netprojects/Arete-27B-MTP-MLX-4bit

## Resumen

Arete-27B-MTP-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo NousResearch/Arete-27B, un ajuste fino supervisado completo de Qwen3.8-27B orientado a respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, conservando capacidades generales y agénticas. Lo publica el usuario netprojects y está pensado para ejecutarse en Macs con memoria unificada mediante mlx-lm y mlx-vlm.

El build empaqueta el modelo de lenguaje cuantizado a 4 bits (afín, grupo 64) mientras la torre de visión permanece en bfloat16, con un tamaño total de repositorio de 16,3 GB. Incluye además una cabeza MTP (multi-token prediction) procedente de Qwen/Qwen3.8-27B que actúa como modelo borrador para decodificación especulativa, acelerando la generación aproximadamente 1,9x en código y 1,5x en prosa según las mediciones del autor.

Es relevante porque ofrece una alternativa ejecutable en hardware de consumo Apple (Mac de 24 GB o más) de un modelo de 27B con capacidades multimodales (image-text-to-text), tool calling y modo thinking, bajo licencia Apache 2.0. El propio autor advierte de que existe un build posterior (Arete-27B-LayerFit-MLX-4bit) con menor error de cuantización, por lo que este repositorio se mantiene principalmente por compatibilidad con configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con torre de visión; cuantización MLX afín grupo 64 para el LM, bfloat16 para la visión; cabeza MTP adicional |
| Parametros totales | No disponible (el autor indica que el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el autor menciona pruebas con prompts de 8K tokens y señala que contextos más largos requieren más memoria |
| Tipos de cuantizacion | 4-bit (afín, grupo 64) para el modelo de lenguaje; bfloat16 para la torre de visión; cabeza MTP cuantizada al mismo ancho de bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con archivo adicional `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base, NousResearch/Arete-27B, es un ajuste fino supervisado completo (SFT) de Qwen3.8-27B entrenado con datos exclusivamente de texto, manteniendo congelado el codificador de visión. El objetivo del entrenamiento es mejorar la factualidad y la franqueza en respuestas sobre temas políticamente sensibles en siete áreas, sin degradar habilidades generales ni agénticas. Nous Research reporta frente a Qwen3.8-27B una puntuación de factualidad media de 2,98 frente a 2,32, y una tasa de respuestas con propaganda del 0,9 % frente al 22 % en 803 prompts con thinking desactivado, mientras Hermes Bench se mantiene prácticamente igual (65,60 frente a 65,77) y Terminal-Bench-2.1 mejora (70 frente a 67).

Esta build concreta no reentrena el modelo: lo convierte a MLX y cuantiza el LM a 4 bits. La innovación técnica principal es la inclusión de una cabeza MTP tomada sin cambios de Qwen/Qwen3.8-27B (revisión `37561816`), cuantizada al ancho de bits del build. Como esa cabeza se entrenó contra el modelo base y no contra Arete-27B, funciona como borrador de un fine-tune y su tasa de aceptación es mayor en código (84 %) que en prosa libre (55 %). Para que los cargadores detecten la cabeza, el `config.json` del build fija `mtp_num_hidden_layers` a 1 (el original de Arete-27B lo fija a 0). El tokenizador y la plantilla de chat son los archivos originales de Nous Research, sin modificar.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo thinking opcional (etiquetas think), desactivado por defecto en los ejemplos del autor.
- Razonamiento y respuestas factuales directas, con especial énfasis en temas políticamente sensibles en siete áreas.
- Generación de código y resolución de problemas matemáticos (el autor reporta 47/50 en GSM8K con thinking desactivado y decodificación greedy).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`) mediante mlx-vlm, con la torre de visión en bfloat16.
- Tool calling / function calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que el servidor de mlx-lm expone como `tool_calls` de OpenAI.
- Capacidades agénticas y de razonamiento multi-paso (el modelo base reporta 70 en Terminal-Bench-2.1).
- Decodificación especulativa acelerada mediante la cabeza MTP incluida, usable como `--draft-model` con `--draft-kind mtp` en mlx-vlm.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con la plantilla de chat de Qwen y modo thinking opcional, ejecutándose íntegramente en memoria unificada de Apple Silicon con mlx-lm.
- Análisis de capturas de pantalla y documentos con imagen: mediante mlx-vlm se pueden enviar imágenes (por ejemplo, una captura de terminal) y pedir explicaciones de errores o extracción de información, gracias a la torre de visión en bfloat16.
- Generación de código asistida por decodificación especulativa: en tareas de programación la cabeza MTP alcanza una tasa de aceptación del 84 % y acelera la generación 1,94x (62,2 tok/s frente a 32,1 tok/s), lo que resulta adecuado para autocompletado y generación de funciones en local.
- Agentes con tool calling: el formato XML de Qwen se traduce a `tool_calls` de OpenAI en el servidor de mlx-lm, permitiendo integrar el modelo en flujos agénticos que invocan funciones externas.
- Evaluación de respuestas sobre temas sensibles: el ajuste fino de Arete-27B reduce la tasa de propaganda del 22 % al 0,9 % según Nous Research, lo que lo hace útil para prototipos de sistemas de preguntas y respuestas que requieran respuestas directas y factuales.
- Resolución de problemas matemáticos de nivel escolar: con 47/50 en GSM8K (thinking desactivado, greedy) es viable para tutores o validadores de ejercicios en local sin conexión.
- Despliegue en LM Studio o mlx-lm server: el build está etiquetado para LM Studio y mlx-lm, lo que facilita montar una API local compatible con OpenAI en un Mac de 24 GB o más.

## Benchmarks y rendimiento

Datos publicados por el autor para este build y sus variantes (mediciones propias del autor, no del modelo original):

| Metrica | 4-bit (este build) | 6-bit | 8-bit | 3-bit | 2.5-bit |
|---|---:|---:|---:|---:|---:|
| Tamano | 16,3 GB | 23,1 GB | 29,9 GB | 13,8 GB | 11,8 GB |
| Bits por peso | 4,70 | 6,66 | 8,63 | 3,91 | 3,65 |
| Mismo siguiente token que bf16 | 95,5 % | 98,7 % | 99,1 % | 90,1 % | 84,6 % |
| KL frente a bf16 | 0,0232 | 0,0018 | 0,0005 | 0,0986 | 0,2417 |
| GSM8K (50 preguntas) | 47/50 | 46/50 | – | 49/50 | 46/50 |
| Memoria pico, prompt de 8K tokens | – | – | – | 14,6 GB | 13,8 GB |
| Tool call / coding / thinking / vision | pass / 3/3 / 2/2 / pass | pass / 3/3 / 2/2 / pass | pass / 3/3 / 2/2 / pass | pass / 3/3 / 2/2 / pass | pass / 2/3 / 2/2 / solo texto |

Rendimiento de decodificación con MTP en el build de 4 bits (Mac en silencio, 20 de noviembre de 2026, 8 prompts de código y 8 de prosa, 384 tokens, greedy, thinking desactivado):

| Tarea | Sin MTP | Con MTP | Aceleración | Tokens aceptados |
|---|---:|---:|---:|---:|
| Código | 32,1 tok/s | 62,2 tok/s | 1,94x | 84 % |
| Prosa | 32,6 tok/s | 47,7 tok/s | 1,47x | 55 % |

Cifras del modelo original reportadas por Nous Research (no medidas sobre estos builds):

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9 % | 22 % |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 16,3 GB en disco; el autor recomienda Macs de 24 GB o más para los builds de 3 y 2,5 bits (memoria pico de 14,6 GB y 13,8 GB con prompt de 8K tokens). Para el build de 4 bits no se publica memoria pico, pero por tamaño de pesos se sitúa entre ambos y el autor indica que contextos más largos necesitan más memoria.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX); el autor no especifica modelos concretos de Mac, solo el umbral de 24 GB de RAM unificada.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 24 GB o superior; no es ejecutable en GPU NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: mlx-lm (>=0.32.2) para texto, mlx-vlm (>=0.7.11) para imágenes, servidor de mlx-lm con salida compatible con OpenAI, y LM Studio (etiquetado en el repositorio).
- Latencia y throughput: 32,1 tok/s en código y 32,6 tok/s en prosa sin MTP; 62,2 tok/s y 47,7 tok/s con MTP en un Mac en silencio con el build de 4 bits (greedy, thinking desactivado). En una ejecución anterior con otras tareas en la máquina: 20,5 tok/s sin MTP y 39,8 tok/s con MTP (aceptación del 75 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-MTP-MLX-4bit (este) | No disponible (base 27B) | No disponible | GSM8K 47/50; 95,5 % mismo token que bf16; KL 0,0232 | Apache 2.0 | Hugging Face, formato MLX |
| Arete-27B-LayerFit-MLX-4bit | No disponible (base 27B) | No disponible | Error KL un 32 % menor que 4-bit estándar según el autor | Apache 2.0 | Hugging Face, formato MLX |
| Arete-27B-MTP-MLX-6bit | No disponible (base 27B) | No disponible | GSM8K 46/50; 98,7 % mismo token que bf16; KL 0,0018 | Apache 2.0 | Hugging Face, formato MLX |
| NousResearch/Arete-27B (bf16) | No disponible (base 27B) | No disponible | Fact score 2,98; Hermes Bench 65,60; Terminal-Bench-2.1 70 | Apache 2.0 | Hugging Face, safetensors |

## Limitaciones y advertencias

- El propio autor marca este repositorio como superado por Arete-27B-LayerFit-MLX-4bit, que tiene un error KL un 32 % menor con un tamaño similar; este build se mantiene solo por compatibilidad.
- La cabeza MTP procede de Qwen3.8-27B y se entrenó contra el modelo base, no contra Arete-27B; su tasa de aceptación cae en prosa libre (55 % frente al 84 % en código), por lo que la aceleración es menor fuera de código.
- El modelo base es un ajuste fino sobre temas políticamente sensibles; aunque reduce la propaganda según Nous Research, puede presentar sesgos derivados de los datos de entrenamiento y de Qwen3.8-27B. No se dispone de análisis independiente de sesgos.
- Riesgo de alucinación inherente a modelos de 27B; no se han publicado evaluaciones de factualidad sobre este build cuantizado concreto.
- La cuantización a 4 bits degrada la fidelidad respecto a bf16 (95,5 % de coincidencia en el siguiente token, KL 0,0232), lo que puede afectar a tareas sensibles a la precisión.
- Restricción de plataforma: formato MLX, solo ejecutable en Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPU NVIDIA/AMD en este repositorio.
- El recuento de parámetros no está verificado y el autor advierte explícitamente de que no debe inferirse del tamaño de pesos.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe homogéneo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cabeza MTP provienen de Qwen3.8-27B y conviene revisar sus condiciones adicionales.
- Los benchmarks de GSM8K y de decodificación son mediciones del autor con muestras pequeñas (50 preguntas, 8-16 prompts) y no constituyen una evaluación exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Build recomendado por el autor: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
- Modelo Qwen de origen de la cabeza MTP: https://huggingface.co/Qwen/Qwen3.8-27B
