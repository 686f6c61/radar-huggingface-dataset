# netprojects/Arete-27B-MTP-MLX-2.5bit

## Resumen

Arete-27B-MTP-MLX-2.5bit es una conversión a MLX del modelo NousResearch/Arete-27B, un ajuste fino supervisado completo de Qwen3.8-27B orientado a ofrecer respuestas factuales y directas sobre temas políticamente sensibles, manteniendo a la vez capacidades generales y agenticas. La publica el usuario netprojects como una build cuantizada para Apple Silicon, con pesos en formato safetensors y licencia Apache 2.0.

Se trata de una cuantización mixta de aproximadamente 3,65 bits por peso (11,8 GB en total): las proyecciones gate y up del MLP quedan a 2 bits, las down a 3 bits, todas las proyecciones de atención y de atención lineal (Gated DeltaNet) a 4 bits, y el embedding de tokens y la capa de salida a 4 bits con cuantización afín y grupo de 64. El modelo es solo texto: se ha eliminado el codificador de visión del modelo original.

La build incorpora una cabeza MTP (multi-token prediction) para decodificación especulativa, tomada del modelo base Qwen3.8-27B y cuantizada a 4 bits. Según el autor, esto acelera la decodificación aproximadamente 1,9x en código y 1,5x en prosa. Está pensada para Macs con 24 GB de memoria unificada o más, y la propia model card la marca como superada por una build más reciente del mismo tamaño (Arete-27B-LayerFit-MLX-2.5bit).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal híbrida (Gated DeltaNet) y cabeza MTP para decodificación especulativa |
| Parametros totales | 27.745.371.136 (27,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas con prompts de 8K tokens) |
| Tipos de cuantizacion | Mixta: MLP gate/up 2-bit, MLP down 3-bit, atención y Gated DeltaNet 4-bit, embedding y output 4-bit (afín, grupo 64); ~3,65 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base, Arete-27B, es un ajuste fino supervisado completo de Qwen3.8-27B realizado por Nous Research. La arquitectura subyacente es un transformer con capas de atención lineal Gated DeltaNet combinadas con atención estándar, y el modelo base dispone de una cabeza MTP entrenada para predicción multi-token. Arete-27B no incluye esa cabeza; esta build la recupera del modelo base Qwen3.8-27B (revisión 37561816), la cuantiza a 4 bits y la activa fijando `mtp_num_hidden_layers` a 1 en el `config.json`.

Los datos de entrenamiento de Arete-27B son solo texto y el codificador de visión quedó congelado durante el ajuste. El objetivo del fine-tuning es mejorar la factualidad y reducir la propaganda en respuestas sobre siete áreas políticamente sensibles, conservando habilidades generales y agenticas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de esta build concreta es la combinación de cuantización mixta por tipo de capa con decodificación especulativa mediante la cabeza MTP, que actúa como modelo borrador y es verificada por el modelo completo.

## Capacidades

- Generación de texto conversacional y respuestas factuales directas, con especial énfasis en temas políticamente sensibles.
- Razonamiento general y agentico: la model card reporta que se conservan las habilidades generales y de agentes del modelo base.
- Generación de código: la build supera las pruebas de coding del autor (2 de 3 en la build de 2,5 bits).
- Tool calling / function calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que mlx-lm expone como `tool_calls` de OpenAI.
- Modo thinking: el modelo soporta etiquetas think, aunque Nous Research evaluó con thinking desactivado y el ejemplo de la model card lo desactiva.
- Decodificación especulativa con MTP: acelera la generación usando la cabeza MTP como modelo borrador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no soportada en esta build (codificador de visión eliminado).

## Casos de uso

- Respuestas factuales sobre temas sensibles: el modelo está entrenado específicamente para dar respuestas directas y con menor tasa de propaganda (0,9% frente al 22% del base según Nous Research), lo que lo hace adecuado para asistentes informativos que deban evitar sesgo editorial.
- Asistente conversacional local en Mac: con 11,8 GB de pesos y un pico de 13,8 GB con prompts de 8K tokens, cabe en Macs de 24 GB o más y permite desplegar un chatbot privado sin conexión.
- Generación de código en local: soporta tool calling y pasa las pruebas de coding del autor, por lo que puede integrarse en editores o pipelines de desarrollo sobre Apple Silicon.
- Agentes multi-paso: al conservar habilidades agenticas y soportar function calling, puede usarse en flujos de automatización que requieran llamadas a herramientas encadenadas.
- Prototipado rápido con mlx-lm y LM Studio: la librería mlx y las etiquetas lm-studio indican compatibilidad directa con estos entornos para experimentación.
- Decodificación de alto rendimiento en código: la cabeza MTP ofrece hasta 1,9x de aceleración en código (62,2 tok/s frente a 32,1 tok/s en la build de 4 bits), útil para tareas de generación de código interactivas.
- Investigación sobre cuantización extrema: sirve como referencia para estudiar el impacto de cuantizaciones de ~3,65 bits por peso en fidelidad (84,6% de mismo siguiente token que bf16) y calidad downstream.

## Benchmarks y rendimiento

Datos de la model card para esta build y comparativas del autor (medidos en sus builds, no en los pesos originales):

| Medida | 2.5-bit | 3-bit | 4-bit | 6-bit | 8-bit |
|---|---:|---:|---:|---:|---:|
| Tamano | 11,8 GB | 13,8 GB | 16,3 GB | 23,1 GB | 29,9 GB |
| Bits por peso | 3,65 | 3,91 | 4,70 | 6,66 | 8,63 |
| Mismo siguiente token que bf16 | 84,6% | 90,1% | 95,5% | 98,7% | 99,1% |
| KL vs bf16 | 0,2417 | 0,0986 | 0,0232 | 0,0018 | 0,0005 |
| GSM8K (50 preguntas) | 46/50 | 49/50 | 47/50 | 46/50 | – |
| Memoria pico, prompt 8K | 13,8 GB | 14,6 GB | – | – | – |
| Tool call / coding / thinking / vision | pass / 2/3 / 2/2 / text-only | pass / 3/3 / 2/2 / pass | pass / 3/3 / 2/2 / pass | pass / 3/3 / 2/2 / pass | pass / 3/3 / 2/2 / pass |

Cifras de Nous Research para los pesos originales de Arete-27B frente a Qwen3.8-27B:

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9% | 22% |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Rendimiento de decodificación medido por el autor en la build de 4 bits (Mac en silencio, greedy, thinking off, 384 tokens): código 32,1 tok/s sin MTP y 62,2 tok/s con MTP (1,94x, 84% de tokens borrador aceptados); prosa 32,6 tok/s sin MTP y 47,7 tok/s con MTP (1,47x, 55% de aceptación). En una ejecución anterior con 5 prompts mixtos de 256 tokens: 4-bit 20,5 tok/s sin MTP y 39,8 tok/s con MTP (1,95x, 75% de aceptación); 8-bit 13,1 tok/s sin MTP y 28,6 tok/s con MTP (2,18x, 77% de aceptación). Las builds de 6, 3, 2,5 bits y bf16 no se cronometraron por separado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,8 GB de pesos; pico de 13,8 GB con prompt de 8K tokens (mlx-lm, texto).
- Mac recomendado por el autor: 24 GB de memoria unificada o más (el límite por defecto de memoria GPU de macOS es aproximadamente dos tercios de la RAM hasta 36 GB y tres cuartos por encima). Contextos más largos requieren más memoria.
- GPU dedicadas: no se proporcionan requisitos para A100, H100 o RTX 4090; el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon y 24 GB o más; no hay datos para GPUs NVIDIA.
- Opciones de despliegue: mlx-lm (>= 0.32.2), mlx-vlm (para MTP y decodificación especulativa), LM Studio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la build de 4 bits, 32,1 tok/s en código y 32,6 tok/s en prosa sin MTP, con aceleraciones de 1,47x a 1,94x con MTP; para esta build de 2,5 bits no se publicaron tiempos separados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-MTP-MLX-2.5bit | 27,7 B | no disponible | ~3,65 bits/peso, 11,8 GB | Apache 2.0 | Hugging Face (MLX) |
| Arete-27B-MTP-MLX-4bit | 27,7 B | no disponible | ~4,70 bits/peso, 16,3 GB | Apache 2.0 | Hugging Face (MLX) |
| Arete-27B-MTP-MLX-6bit | 27,7 B | no disponible | ~6,66 bits/peso, 23,1 GB | Apache 2.0 | Hugging Face (MLX) |
| NousResearch/Arete-27B (bf16) | 27,7 B | no disponible | bf16 | Apache 2.0 | Hugging Face |

Frente a la build de 4 bits, esta de 2,5 bits ocupa 4,5 GB menos pero baja del 95,5% al 84,6% de coincidencia con el siguiente token de bf16 y empeora el KL de 0,0232 a 0,2417; también pierde una prueba de coding (2/3 frente a 3/3). La build de 6 bits es la recomendada por el autor como equilibrio entre tamaño y fidelidad. No se dispone de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva: con ~3,65 bits por peso, solo el 84,6% de los siguientes tokens coinciden con bf16 y el KL es de 0,2417, el más alto de la familia; puede degradar tareas de precisión.
- Cabeza MTP prestada: la cabeza MTP proviene de Qwen3.8-27B, no de Arete-27B, por lo que sus borradores encajan mejor en código (84% de aceptación) que en prosa libre (55%).
- Solo texto: el codificador de visión fue eliminado; no admite entradas de imagen.
- Build superada: la propia model card indica que Arete-27B-LayerFit-MLX-2.5bit es la build más reciente del mismo tamaño; esta se mantiene solo por compatibilidad con configuraciones existentes.
- Riesgo de alucinación: no se publican tasas de alucinación específicas; como todo modelo generativo, puede producir afirmaciones incorrectas, especialmente en temas factuales.
- Sesgos: el ajuste está orientado a reducir propaganda en siete áreas políticamente sensibles, pero no se detallan sesgos residuales ni la metodología de evaluación.
- Idiomas: no se especifican los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento del modelo base.
- Requisitos de memoria: aunque los pesos son pequeños, el contexto largo eleva el pico de memoria (13,8 GB con 8K tokens), lo que limita Macs de 16 GB.
- Sin datos de benchmarks estándar: no hay resultados publicados de MMLU, HumanEval o GSM8K completos para esta build, solo GSM8K con 50 preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Build más reciente (LayerFit 2.5bit): https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2.5bit
- Modelo Qwen3.8-27B (origen de la cabeza MTP): https://huggingface.co/Qwen/Qwen3.8-27B
