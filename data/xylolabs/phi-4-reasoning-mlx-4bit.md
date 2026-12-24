# Xylolabs/Phi-4-reasoning-MLX-4bit

## Resumen

Phi-4-reasoning-MLX-4bit es una cuantización de 4 bits en formato MLX de microsoft/Phi-4-reasoning, publicada por Xylolabs para ejecutar el modelo de razonamiento de Microsoft de forma nativa en Apple Silicon. El modelo original es un transformer de la familia Phi-4 orientado a tareas de razonamiento (matemáticas, código y problemas de varios pasos) y esta versión lo empaqueta como safetensors cuantizados para la librería mlx y ml-explore/mlx-lm.

La cuantización emplea una estrategia mixta (4 bits, 6 bits y 8 bits con escalas afines de grupo g=64 y normas, escalas y sesgos en BF16) que produce un repositorio de 8,57 GB y permite ejecutar el modelo en Macs con 16 GB de memoria unificada a 8K de contexto, o con 24 GB o más a 32K. Frente al modelo en BF16, el autor reporta una divergencia KL media de 0,0167 en WikiText-2 con un 93,70% de acuerdo top-1, y una KL de 0,0097 con un 95,21% en prosa apartada.

Su relevancia radica en que permite razonamiento de nivel Phi-4 en hardware de consumo de Apple sin GPU dedicada: el modelo se carga y ejecuta con un solo comando de mlx_lm.generate, lo que lo hace útil para prototipado local, agentes de escritorio y despliegue sin servidor en equipos Mac. La licencia MIT heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-4; el ID de Hugging Face declara tipo phi3). No se detalla configuración de capas ni dimensiones en la información disponible |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32K según la tabla de hardware del autor; 8K en equipos de 16 GB de memoria unificada |
| Tipos de cuantizacion | 4/6/8 bits mixto, escalas afines de grupo g=64, normas/escalas/sesgos en BF16 (variante 8 bits disponible aparte) |
| Idiomas soportados | No disponible (el campo de idiomas del repo está vacío; el modelo base Phi-4 es principalmente multilingüe, pero no se documenta aquí) |
| Licencia | MIT |
| Formato de pesos | Safetensors para MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (quantized, relación `base_model_relation: quantized`) de microsoft/Phi-4-reasoning, revisión `1de18ec9`, realizada con la técnica de cuantización mixta OBS descrita por Xylolabs. La configuración usa pesos de 4, 6 y 8 bits según la capa, cuantización por grupos de 64 con escalas afines, y mantiene normas, escalas y sesgos en BF16 para preservar precisión. El resultado son pesos en safetensors ejecutables con mlx-lm en Apple Silicon.

No se proporcionan en la información disponible datos sobre el entrenamiento del modelo base (composición del dataset, número de tokens, fases de RLHF/DPO o post-entrenamiento específico de razonamiento). Tampoco se detalla si Phi-4-reasoning emplea modos de "thinking" o cadenas de razonamiento en la model card de esta cuantización; si el modelo base los usa, el formato no se documenta aquí.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento de varios pasos: heredado de Phi-4-reasoning, un modelo específicamente optimizado para tareas de razonamiento (la model card de la cuantización no lista capacidades detalladas).
- Código y matemáticas: esperable por la línea Phi-4-Reasoning del modelo base; no documentado explícitamente en esta ficha.
- Tool calling / function calling: no disponible en la documentación del repo de cuantización.
- Soporte de agentes y razonamiento multi-paso: parcialmente implícito por la línea "reasoning"; no hay sección específica.
- Capacidades multilingües: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado local de razonamiento en Mac: ejecutar `mlx_lm.generate --model Xylolabs/Phi-4-reasoning-MLX-4bit` para probar prompts de razonamiento (matemáticas, lógica, descomposición de problemas) en un MacBook Air de 16 GB a 8K de contexto, sin dependencia de la nube.
- Asistente de desarrollo en escritorio: integrar el modelo en un flujo de programación local sobre Apple Silicon con 24 GB (32K de contexto) para explicar código, generar borradores y revisar fragmentos, aprovechando que no requiere GPU NVIDIA.
- Educación y tutoría automatizada: usar el modelo para descomponer problemas de matemáticas o ciencias paso a paso en un entorno local, útil en aulas o entornos con requisitos de privacidad de datos.
- Análisis de documentos largos en local: con 32K de contexto en equipos de 24 GB o más, resumir informes o contratos mediante MLX sin subir el contenido a servicios externos.
- Automatización de scripts de escritorio: integrar `mlx_lm` en herramientas macOS (AppleScript, CLIs) para tareas de generación y transformación de texto con una licencia MIT que permite redistribución en producto.
- Investigación sobre cuantización: usar el par 4-bit y 8-bit de Xylolabs (junto con BENCHMARKS.md) para evaluar el impacto de cuantización mixta en tareas de razonamiento, comparando las KL publicadas.
- Evaluación comparativa de modelos de razonamiento en Apple Silicon: desplegar el modelo junto a otros MLX en un mismo Mac Studio de 64/128 GB para benchmarks reproducibles con mlx-lm.

## Benchmarks y rendimiento

El autor reporta métricas de fidelidad frente al BF16 de referencia (divergencia KL media y acuerdo top-1) sobre WikiText-2 y prosa apartada. No hay benchmarks de tareas (MMLU, GSM8K, HumanEval) publicados en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,57 GB | 0,016709 | 93,70% | 0,009729 | 95,21% |
| Xylolabs MLX 8-bit | 15,58 GB | 0,0005181 | 98,29% | 0,0004093 | 98,58% |

No se han publicado resultados de benchmarks de rendimiento (MMLU, GSM8K, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 8,57 GB de pesos; encaja en Apple Silicon con 16 GB de memoria unificada a 8K de contexto.
- Memoria recomendada: 24 GB o más para 32K de contexto (MacBook Pro, Mac mini, Mac Studio).
- GPUs equivalentes fuera de Apple: no se documentan; esta cuantización está orientada a MLX y Apple Silicon.
- Equipos de consumo compatibles: MacBook Air (16 GB), MacBook Pro (24-64 GB), Mac mini (16-48 GB), Mac Studio (64-256 GB).
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`), integración vía el repositorio ml-explore/mlx-lm y guía de Model Zoo de Xylolabs. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en esta cuantización.
- Latencia y throughput: no disponibles en la información proporcionada.
- Memoria para la variante 8-bit: 15,58 GB de pesos, lo que exige al menos 24 GB de memoria unificada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Phi-4-reasoning-MLX-4bit | 8,57 GB (pesos) | Hasta 32K (8K en 16 GB) | KL 0,0167 / top-1 93,70% en WikiText-2 | MIT | Disponible en Hugging Face (272 descargas) |
| Xylolabs/Phi-4-reasoning-MLX-8bit | 15,58 GB (pesos) | No indicado | KL 0,000518 / top-1 98,29% en WikiText-2 | MIT | Disponible en Hugging Face |
| microsoft/Phi-4-reasoning (BF16 de referencia) | No disponible en la información | No disponible | Referencia (0 KL por definición) | MIT | Disponible en Hugging Face |

Los modelos comparables de otras familias y tamaños equivalentes (por ejemplo, cuantizaciones GGUF de Phi-4 para llama.cpp) no se documentan en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card de esta cuantización; los sesgos del modelo base Phi-4-reasoning no se detallan aquí.
- Alucinación: la cuantización 4-bit introduce degradación medible (KL 0,0167, top-1 93,70% en WikiText-2); en tareas sensibles sigue siendo recomendable validar salidas o usar la variante 8-bit (98,29% top-1).
- Contexto: en equipos de 16 GB de memoria unificada el contexto útil se reduce a 8K; para 32K se requieren 24 GB o más.
- Idioma: el campo de idiomas está vacío; no hay garantía documentada de rendimiento más allá del inglés.
- Licencia: MIT, permisiva para uso comercial y redistribución; las obligaciones son atribución y conservación del aviso de copyright.
- Advertencia de producción: la cuantización está atada a MLX y Apple Silicon; no es portable a CUDA directamente. El recuento de parámetros del repo no está verificado y no se ha de inferir tamaño o VRAM a partir de él.
- Despliegue: limitado a mlx_lm; no hay soporte documentado para servidores de inferencia estándar (vLLM, TGI, Ollama).
- Madurez: modelo con 272 descargas y 0 likes en el momento de la consulta; conviene verificar la reproducibilidad con `mlx_lm` frente al BF16 antes de adoptarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: BENCHMARKS.md dentro del repositorio
