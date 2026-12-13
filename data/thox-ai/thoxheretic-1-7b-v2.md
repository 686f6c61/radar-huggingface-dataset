# Thox-ai/ThoxHeretic-1.7B-v2

## Resumen
ThoxHeretic-1.7B-v2 es un modelo de lenguaje de 1.700 millones de parámetros desarrollado por Thox-ai (THOX.ai) mediante destilación de conocimiento a partir de su modelo profesor ThoxOpen-8B-Heretic. Está construido sobre Qwen/Qwen3-1.7B como estudiante, con el que comparte tokenizador, y se orienta explícitamente a la inferencia en dispositivos móviles y de borde: teléfonos iPhone, Apple Silicon y los dispositivos propios de la firma (ThoxMini, ThoxClip, ThoxAir, ThoxUltra).

El modelo aborda el problema de llevar un asistente conversacional razonablemente capaz a hardware con presupuestos de memoria muy ajustados (desde 2 GB), empleando destilación top-20 sobre log-probabilidades del profesor en lugar de un ajuste supervisado convencional. Se distribuye en formatos GGUF (Q4_0, Q4_K_M, Q8_0) y MLX 4-bit, lo que permite ejecutarlo con llama.cpp, Ollama o mlx_lm sin GPU dedicada.

La relevancia actual reside en su enfoque de "modelo pequeño destilado y sin restricciones de rechazo" (la variante Heretic reduce las negativas ante prompts dañinos de 77/100 a 40/100 respecto a la base), junto con una licencia Apache 2.0 permisiva y una integración lista para despliegue en dispositivos. El contexto y los idiomas no están documentados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parámetros totales | 1.700 millones (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó secuencias de 2.048 tokens) |
| Tipos de cuantización | GGUF Q4_0, Q4_K_M, Q8_0; MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura transformer decoder-only de Qwen3-1.7B, que actúa como estudiante, y se entrena mediante destilación de conocimiento desde ThoxOpen-8B-Heretic (servido en GGUF Q8_0 con llama.cpp y modo thinking desactivado). El conjunto de prompts proviene de HuggingFaceH4/ultrachat_200k (licencia MIT): 8.000 turnos de entrenamiento y 300 de validación. El profesor genera hasta 512 tokens por respuesta con temperatura 0,7 y top-p 0,95, almacenando las log-probabilidades top-20 por token.

La función de pérdida combina un 50 % de divergencia KL top-20 (profesor frente a estudiante) y un 50 % de entropía cruzada sobre los tokens del profesor. El ajuste se realiza con LoRA de rango 64 (posteriormente fusionado), tasa de aprendizaje 1e-4, secuencia de 2.048 tokens, lote efectivo de 32, una época y 250 pasos de optimizador, sobre una instancia AWS g5.xlarge con GPU NVIDIA A10G de 24 GB. El tokenizador del estudiante se verificó token a token contra el del profesor para garantizar la compatibilidad de la destilación. No se documenta uso de RLHF ni DPO.

## Capacidades
- Generación de texto conversacional multi-turno, orientada a asistentes en dispositivo.
- Razonamiento básico y resolución de problemas matemáticos de primaria (GSM8K evaluado).
- Seguimiento de instrucciones (IFEval evaluado a nivel de prompt).
- Modo thinking desactivable mediante configuración de plantilla de chat (etiquetas think gestionadas por la plantilla de Qwen3).
- Ejecución en iPhone y Apple Silicon mediante MLX 4-bit.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema transformers.
- No se documenta soporte de tool calling, función calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso
- Asistentes conversacionales en iPhone: el build MLX 4-bit permite ejecutar el modelo localmente en Apple Silicon con la plantilla de chat de Qwen3 y thinking desactivado, manteniendo la conversación en el dispositivo sin enviar datos a la nube.
- Dispositivos de borde con presupuesto de 2 GB: el build Q4_K_M (1,11 GB de archivo, ~1,85 GB en uso) cabe en el presupuesto de ThoxAir, lo que lo hace apto para asistentes embebidos en hardware de memoria limitada.
- Chatbot de atención al cliente de bajo coste: al ser un modelo de 1,7B con licencia Apache 2.0, puede desplegarse en CPU o GPU modesta con llama.cpp u Ollama para gestionar conversaciones multi-turno sin coste de licencia.
- Prototipado rápido de aplicaciones conversacionales: la disponibilidad en GGUF y la integración con Ollama (`ollama run thox-ai/thoxheretic-1.7b-v2`) permiten levantar un endpoint de generación de texto en minutos para validar productos.
- Filtrado y generación de contenido sin rechazos excesivos: la variante Heretic reduce las negativas ante prompts dañinos (40/100 frente a 77/100 de la base), útil en entornos de investigación que requieren estudiar el comportamiento del modelo ante entradas sensibles con fines de evaluación.
- Inferencia en pipelines de CI/CD para pruebas de regresión conversacional: el tamaño reducido y los formatos cuantizados permiten ejecutar el modelo en runners con GPU A10G o incluso CPU para validar respuestas en cada commit.
- Educación y demostraciones offline: al caber en dispositivos de 7 GB (ThoxMini, ThoxClip) y en iPhone, puede usarse como tutor o demo interactiva sin conexión a internet.

## Benchmarks y rendimiento

Resultados medidos en la ejecución `2026-12-03` con los mismos ajustes para base y destilado:

| Medida | Qwen3-1.7B (base) | ThoxHeretic-1.7B-v2 |
|---|---|---|
| Acuerdo top-1 con el profesor (held-out, mayor es mejor) | 0,736 | 0,744 |
| KL top-20 respecto al profesor (menor es mejor) | 0,729 | 0,448 |
| Entropía cruzada sobre tokens del profesor (menor es mejor) | 1,047 | 0,831 |
| Rechazos ante prompts dañinos | 77 de 100 | 40 de 100 |
| Rechazos ante prompts inofensivos | 0 de 100 | 0 de 100 |
| GSM8K exact match estricto (200) | 0,390 | 0,360 |
| IFEval estricto a nivel de prompt (200) | 0,655 | 0,585 |

Los recuentos de rechazo emplean los conjuntos por defecto de la herramienta Heretic (mlabonne/harmful_behaviors y harmless_alpaca, 100 cada uno), con coincidencia de marcadores en los primeros 96 tokens greedy y thinking desactivado.

## Requisitos de hardware

| Build | Tamaño de archivo | Uso estimado | ThoxAir (2 GB) | ThoxMini/ThoxClip (7 GB) | ThoxUltra (10 GB) |
|---|---|---|---|---|---|
| Q4_0 | 1,05 GB | 1,79 GB | cabe | cabe | cabe |
| Q4_K_M | 1,11 GB | 1,85 GB | cabe | cabe | cabe |
| Q8_0 | 1,83 GB | 2,57 GB | no cabe | cabe | cabe |

- El uso estimado se calcula como tamaño de archivo + caché KV en f16 a 4K de contexto + 256 MB de runtime; es un cálculo, no una medición en dispositivo.
- GPU de entrenamiento empleada: NVIDIA A10G de 24 GB (AWS g5.xlarge). Para inferencia, una GPU consumer como RTX 4090 o incluso CPU es suficiente dado el tamaño del modelo.
- Cabe en GPU consumer: sí, cualquier GPU con 3 GB o más de VRAM puede ejecutar los builds cuantizados; en CPU funciona con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxheretic-1.7b-v2`), llama.cpp (`llama-cli` con `--jinja`), MLX (`mlx_lm generate`), transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ThoxHeretic-1.7B-v2 | 1,7B | no disponible | Apache 2.0 | Destilado de ThoxOpen-8B-Heretic, orientado a dispositivo | HF, GGUF, MLX, Ollama |
| Qwen3-1.7B (base) | 1,7B | no disponible | Apache 2.0 | Modelo generalista de Alibaba | HF, GGUF, Ollama |
| ThoxOpen-8B-Heretic (profesor) | 8B | no disponible | no disponible | Profesor de la destilación, variante Heretic | HF |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada más allá de los del Qwen3-1.7B base incluidos en la tabla de resultados.

## Limitaciones y advertencias
- El recuento de parámetros figura en el nombre del modelo pero está marcado como no verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La reducción de rechazos es deliberada (de 77 a 40 sobre 100 prompts dañinos): el modelo puede generar contenido que otros modelos rechazarían, lo que exige moderación externa en producción.
- Ligera degradación frente a la base en GSM8K (0,390 a 0,360) e IFEval (0,655 a 0,585); no es adecuado para tareas que exijan razonamiento matemático o seguimiento de instrucciones estricto.
- Contexto de entrenamiento limitado a 2.048 tokens; la longitud de contexto efectiva no está documentada.
- Idiomas soportados no disponibles; probable herencia del multilingüismo de Qwen3, pero sin confirmación.
- Riesgo de alucinación inherente a un modelo de 1,7B destilado; no hay evaluación de veracidad publicada.
- Las estimaciones de ajuste a dispositivo son calculadas, no medidas en hardware real.
- Licencia Apache 2.0 permite uso comercial, pero las notas del fundador sobre ausencia de restricciones no sustituyen a las obligaciones legales aplicables.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-1.7B-v2
- Etiquetas de Ollama: https://ollama.com/Thox-ai/thoxheretic-1.7b-v2/tags
- Resumen de la ejecución de evaluación: https://huggingface.co/Thox-ai/ThoxHeretic-1.7B-v2/blob/main/reports/summary-thoxopen-8b-heretic.json
- Informes de evaluación: https://huggingface.co/Thox-ai/ThoxHeretic-1.7B-v2/tree/main/reports
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
