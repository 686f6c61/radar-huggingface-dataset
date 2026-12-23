# Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit

## Resumen

DeepSeek-R1-Distill-Qwen-14B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo DeepSeek-R1-Distill-Qwen-14B, publicada por Outlier-Ai para su ejecucion en Apple Silicon (M1, M2, M3 y M4) mediante la libreria mlx-lm. El modelo base es un destilado de DeepSeek-R1 sobre la arquitectura Qwen2 de 14B parametros, disenado para tareas de razonamiento con cadena de pensamiento (etiquetas think) y generacion de texto conversacional.

La relevancia de esta version radica en que permite ejecutar un modelo de razonamiento de 14B de forma completamente local y sin conexion en equipos Mac con memoria unificada, manteniendo el formato safetensors y una licencia MIT heredada del modelo original. El repositorio ocupa 8,3 GB y esta pensado para despliegues on-device, privados y de borde (edge-ai).

No se trata de un modelo propio de Outlier-Ai, sino de una reempaquetado del modelo original de DeepSeek: solo cambia el formato en disco (safetensors MLX 4-bit, plantilla de chat y tokenizer).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base DeepSeek-R1-Distill-Qwen-14B) |
| Parametros totales | 14B (segun nombre del modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (group size 64, simetrica) |
| Idiomas soportados | en, zh, fr, es, pt, de, ru, ja, ko, ar |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX 4-bit) |
| Tamano del repositorio | 8,3 GB |
| Libreria | mlx-lm (0.31.x compatible) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-14B |

## Arquitectura y entrenamiento

El modelo subyacente es un destilado de DeepSeek-R1 sobre la arquitectura Qwen2 de 14B parametros. DeepSeek-R1 es un modelo de razonamiento entrenado con refuerzo que produce cadenas de pensamiento extensas antes de responder; la version "Distill" transfiere esas capacidades de razonamiento a arquitecturas mas pequenas mediante destilacion. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la fase de destilado.

Esta publicacion concreta de Outlier-Ai no reentrena ni modifica los pesos: solo repaqueta el modelo en formato MLX 4-bit con group size 64 y cuantizacion simetrica, junto con la plantilla de chat (`chat_template.jinja`) y el tokenizer. La innovacion tecnica relevante es la propia cuantizacion MLX, que permite cargar el modelo en memoria unificada de Apple Silicon y ejecutarlo con el backend Metal a traves de mlx-lm.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento (etiquetas think), orientado a problemas matematicos, logicos y de sentido comun.
- Soporte de function calling / tool calling (segun los tags del repositorio).
- Capacidades conversacionales multi-turno (chat, conversational, instruct).
- Razonamiento multi-paso y resolucion de problemas tipo word problem, logic grid y matematicas (los ejemplos de la model card son de este tipo).
- Multilingue: 10 idiomas declarados (en, zh, fr, es, pt, de, ru, ja, ko, ar).
- Ejecucion local, offline y privada en Apple Silicon (sin nube).
- No se declaran capacidades de vision, audio ni modalidades adicionales.

## Casos de uso

- Razonamiento matematico local: resolver problemas aritmeticos y de logica paso a paso en un Mac sin conexion, aprovechando la cadena de pensamiento del modelo para mostrar el desarrollo antes de la respuesta.
- Asistente de programacion privado: integrar el modelo en editores o scripts locales mediante mlx-lm para autocompletado, explicacion de codigo y depuracion, sin enviar codigo a servicios externos.
- Automatizacion de agentes con tool calling: usar el soporte de function calling para construir agentes que invoquen herramientas locales (ficheros, APIs internas) en flujos multi-paso.
- Atencion al cliente o soporte interno en entornos air-gapped: desplegar un chatbot conversacional multilingue en equipos Mac de oficina donde no se permite salida a Internet.
- Analisis y resumen de documentos en varios idiomas: procesar textos en espanol, ingles, frances, aleman, etc., aprovechando los 10 idiomas declarados.
- Prototipado e investigacion de tecnicas de razonamiento: evaluar cadenas de pensamiento y comparar resultados con otras cuantizaciones o modelos en un entorno de desarrollo local.
- Educacion y tutoria: generar explicaciones paso a paso de problemas de matematicas y logica para estudiantes, ejecutandose en el propio portatil del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los numeros mencionados en otros apartados del ecosistema Outlier provienen de experimentos internos y no de pruebas de release de esta conversion; no se incluyen tablas de MMLU, HumanEval, GSM8K ni similares para este repositorio concreto.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 8,3 GB en disco; la inferencia en 4-bit requiere aproximadamente esa misma cifra de memoria unificada mas el overhead de contexto y runtime (no se proporciona una cifra oficial).
- GPU recomendadas: Apple Silicon con Metal (series M1, M2, M3 y M4), segun los tags del repositorio. No esta disenado para GPUs NVIDIA.
- Cabe en equipos consumer Apple: MacBook Air, MacBook Pro, Mac mini y Mac Studio con memoria unificada suficiente para cargar los pesos (no se especifica el minimo exacto).
- Opciones de despliegue: mlx-lm (0.31.x), con generacion via CLI (`python -m mlx_lm.generate`) o API de Python (`mlx_lm.load` / `mlx_lm.generate`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B-MLX-4bit (este) | 14B | No disponible | MLX 4-bit safetensors | MIT | Hugging Face (Outlier-Ai) |
| DeepSeek-R1-Distill-Qwen-14B (base) | 14B | No disponible | safetensors originales | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-R1-Distill-Qwen-7B-MLX-4bit | 7B | No disponible | MLX 4-bit safetensors | MIT | Hugging Face (Outlier-Ai) |
| DeepSeek-R1-Distill-Qwen-32B-MLX-4bit | 32B | No disponible | MLX 4-bit safetensors | MIT | Hugging Face (Outlier-Ai) |

Las versiones de 7B y 32B de la misma familia permiten ajustar el equilibrio entre calidad de razonamiento y consumo de memoria en Apple Silicon; la de 14B se situa en el punto intermedio. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una conversion cuantizada a 4 bits, puede haber una perdida de precision respecto al modelo base en tareas de razonamiento complejo; no se documenta la magnitud de esa degradacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en cadenas de pensamiento largas; conviene validar respuestas en dominios criticos.
- La longitud de contexto no esta documentada en esta ficha; no debe asumirse un valor concreto sin consultar el modelo base.
- El modelo esta orientado a Apple Silicon y mlx-lm; no es directamente utilizable en GPUs NVIDIA ni en stacks como vLLM o TGI sin reconversion.
- La licencia MIT se hereda del modelo base; deben revisarse las restricciones del modelo original de DeepSeek antes de uso comercial.
- La model card incluye contenido promocional de la aplicacion Outlier y enlaces con parametros de seguimiento; no afecta al modelo pero conviene tenerlo en cuenta al citar la fuente.
- El recuento de parametros no esta verificado en el repositorio; el tamano de 14B proviene del nombre del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Conversion 7B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Conversion 32B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit
- Conversion Llama 8B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit
- Outlier-Nano-4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier-Lite-9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier-Quick-26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier-Core-27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Aplicacion Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/data/
