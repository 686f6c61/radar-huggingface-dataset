# Outlier-Ai/Outlier-Lite-9B-MLX-4bit

## Resumen

Outlier-Lite-9B-MLX-4bit es una conversión a MLX de 4 bits del modelo Qwen3.5-9B, publicada por Outlier-Ai como el nivel "Lite" de su aplicación de escritorio para macOS. No se trata de un fine-tune ni de una fusión de modelos: el autor declara explícitamente que solo se han reconvertido los pesos originales al formato MLX cuantizado, manteniendo intactas las capacidades del modelo base. Con 8.953.803.264 parámetros (aproximadamente 9B) y un tamaño de repositorio de 5,1 GB, está diseñado para ejecutarse en Apple Silicon con un mínimo de 12 GB de memoria unificada.

El modelo hereda la arquitectura Qwen3.5 (tag `qwen3_5`) y la licencia Apache 2.0 del modelo base. Soporta 15 idiomas, incluyendo castellano, y está orientado a generación de texto, razonamiento con etiquetas think, conversación multi-turno y uso de herramientas (function calling). Su relevancia radica en que permite ejecutar un modelo de 9B completamente en local y sin conexión en equipos Mac de gama consumer, un segmento donde las opciones de modelos de este tamaño en formato nativo MLX aún son limitadas.

La ficha se basa en la información publicada en Hugging Face y en la model card del autor. Los datos de benchmarks son escasos: solo se declara un resultado de MMLU sobre una muestra de 200 preguntas, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX 4-bit); no se detallan otras variantes en este repo |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); no se distribuye GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo es una conversión directa de Qwen3.5-9B a MLX 4-bit. La model card es explícita: "Nothing else is changed: no fine-tune, no merge". Por tanto, la arquitectura subyacente corresponde a la del modelo base Qwen3.5-9B, un transformer de aproximadamente 9B parámetros. No se proporcionan en la información disponible detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención ni innovaciones específicas (atención lineal, decodificación especulativa, etc.).

Tampoco se detallan los datos de entrenamiento del modelo base: número de tokens, composición del dataset, ni si hubo fases de RLHF, DPO u otros ajustes de alineación. La model card únicamente menciona que el modelo soporta razonamiento con etiquetas think y function calling, lo que sugiere que el modelo base fue entrenado con capacidades de razonamiento y uso de herramientas, pero no se aportan cifras. El proceso de conversión a MLX 4-bit es el único paso documentado por Outlier-Ai.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a chat e instrucciones.
- Razonamiento explícito mediante etiquetas think (modo thinking), según los tags de la model card.
- Soporte de function calling / tool use, indicado en los tags (`function-calling`, `tool-use`).
- Capacidades multilingües en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y offline en Apple Silicon (tags `no-cloud`, `offline`, `on-device`), sin envío de datos a servidores externos.
- Integración con la aplicación Outlier para macOS, que descarga estos archivos con un clic.
- No se declaran capacidades de visión ni de audio; la model card indica "text-only".

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno en castellano y otros 14 idiomas directamente en el dispositivo, sin conexión, lo que lo hace adecuado para usuarios que manejan información sensible y no quieren enviarla a la nube.
- Automatización de tareas con function calling: al soportar tool use, puede integrarse en flujos donde el modelo decide qué herramienta invocar (consultas a APIs locales, lectura de archivos, cálculos), útil para scripts de productividad en macOS.
- Razonamiento asistido en modo thinking: para tareas que requieren descomposición paso a paso (planificación, análisis de problemas), el modelo puede activar etiquetas think y exponer su cadena de razonamiento.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que quieran validar un pipeline con `mlx-lm` antes de escalar a modelos mayores pueden usar este checkpoint de 5,1 GB como base ligera.
- Procesamiento de texto multilingüe en local: traducción, resumen o reescritura en los 15 idiomas soportados, sin depender de servicios externos, adecuado para equipos con requisitos de privacidad.
- Educación y experimentación: investigadores que necesiten un modelo de ~9B ejecutable en un MacBook con 12 GB de memoria unificada para experimentos de prompting, evaluación de razonamiento o estudio de cuantización 4-bit.
- Atención al cliente en entornos air-gapped: despliegue en Mac mini o Mac Studio dentro de redes aisladas, donde el modelo gestiona conversaciones sin conexión a internet.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Resultado | Metodología |
|---|---|---|
| MMLU | 77,0% (154/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 |
| HumanEval | No medido | — |
| SWE-bench Verified (agentic) | No medido | — |
| Velocidad de decodificación en M1 Ultra | 53,4 tok/s | Medido el 2026-04-29 |

El propio autor advierte que, con n=200, el resultado de MMLU puede desviarse hasta 7 puntos en cualquier dirección. Además, la aplicación distribuida es una build posterior a la medida y las cifras no se han vuelto a ejecutar sobre ella. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 12 GB (según la model card); el tag `16gb-mac` sugiere que 16 GB es el objetivo recomendado.
- Tamaño de descarga: 5,04 GB (repositorio de 5,1 GB).
- Plataforma: exclusivamente Apple Silicon (M1, M2, M3, M4), con Metal y MLX.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX está pensado para Apple Silicon, no para CUDA.
- Cabe en MacBook Air, MacBook Pro, Mac mini y Mac Studio con al menos 12 GB de memoria unificada.
- Despliegue: `mlx-lm` (comando `python -m mlx_lm.generate`) o la aplicación Outlier para macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento medido: 53,4 tok/s de decodificación en M1 Ultra (fecha de medición 2026-04-29). No se dispone de datos de latencia ni throughput para otros chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Lite-9B-MLX-4bit | ~9B | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face (137 descargas) |
| Qwen3.5-9B (base) | ~9B | no disponible | Pesos completos (presumiblemente BF16) | Apache 2.0 | Hugging Face (modelo base) |
| Outlier-Nano-4B-MLX-4bit | ~4B | no disponible | MLX 4-bit | no disponible en la información | Hugging Face (mismo autor) |
| Outlier-Quick-26B-MLX-4bit (MoE) | ~26B | no disponible | MLX 4-bit | no disponible en la información | Hugging Face (mismo autor, tier Pro) |

La comparación con alternativas de otros autores (por ejemplo, otros modelos de ~9B en MLX) no está disponible en la información proporcionada. Los datos de rendimiento del modelo base Qwen3.5-9B tampoco se detallan en la model card.

## Limitaciones y advertencias

- El único benchmark declarado (MMLU 77,0%) procede de una muestra de 200 preguntas, con un margen de error de hasta ±7 puntos según el propio autor; no es una evaluación completa ni verificada.
- No hay mediciones de HumanEval, SWE-bench ni de tareas agénticas, por lo que el rendimiento en código y agentes no está cuantificado.
- La model card no documenta sesgos conocidos del modelo base; al ser una conversión directa de Qwen3.5-9B, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinación inherente a los modelos de lenguaje de ~9B; no se aportan datos específicos de mitigación.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con documentos largos.
- El modelo es text-only; no soporta visión ni audio.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el autor recalca que el trabajo es del equipo de Qwen y que Outlier solo realizó la conversión; conviene revisar los términos del modelo base.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA o AMD sin reconversión.
- Las cifras de velocidad y benchmarks corresponden a builds anteriores a la aplicación distribuida y no se han revalidado.
- El modelo está pensado para el tier gratuito de la app Outlier; no se documenta soporte oficial fuera de ese ecosistema más allá de `mlx-lm`.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Aplicación Outlier: https://outlier.host/
- Benchmarks de la app: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Quick 26B (MoE): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Plus 397B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Instalación vía Homebrew: `brew install --cask outlier-host/tap/outlier`
