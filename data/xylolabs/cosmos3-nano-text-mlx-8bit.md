# Xylolabs/Cosmos3-Nano-Text-MLX-8bit

## Resumen

Cosmos3-Nano-Text-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo nvidia/Cosmos3-Nano, publicada por Xylolabs para su ejecución en Apple Silicon. El modelo base procede de NVIDIA y, por las etiquetas del repositorio (qwen3), está construido sobre una arquitectura transformer de la familia Qwen 3, con 8.190.735.360 parámetros totales según los pesos en safetensors. La cuantización emplea aritmética afín de 8 bits con grupo de tamaño 64, manteniendo normas, escalas y sesgos en BF16.

El interés de esta ficha radica en que permite ejecutar un modelo de aproximadamente 8.200 millones de parámetros en memoria unificada de equipos Apple, desde 16 GB en adelante, con una degradación muy contenida frente a la referencia BF16: una divergencia KL media de 0,001394 y un 98,08% de acuerdo top-1 en WikiText-2, y 0,001197 de KL con 98,31% top-1 en prosa reservada. Es, por tanto, una opción práctica para inferencia local en Mac con calidad casi equivalente al modelo original sin cuantizar.

El repositorio se publicó el 3 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni valoraciones. La licencia es "other", heredada del modelo base, por lo que las condiciones de uso comercial deben consultarse en la ficha de nvidia/Cosmos3-Nano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3, segun etiquetas del repo); detalles no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens segun la tabla de hardware del autor (8K en equipos de 16 GB); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | 8 bits afín con grupo de 64, normas/escalas/sesgos en BF16; existe variante hermana de 4 bits OBS mixta (4/6/8 bits) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de nvidia/Cosmos3-Nano) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base nvidia/Cosmos3-Nano pertenece, segun las etiquetas del repositorio, a la familia Qwen 3, lo que implica un transformer decoder-only con atención por grupos (GQA) y, previsiblemente, mecanismos de atención lineal o híbrida propios de esa generación; no obstante, la información proporcionada no detalla la configuración exacta de capas, cabezas ni dimensiones ocultas. Tampoco se especifican el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron fases de RLHF o DPO.

La aportación técnica de esta publicación es la cuantización: Xylolabs aplica cuantización afín de 8 bits con tamaño de grupo 64 sobre los pesos del modelo, dejando normas, escalas y sesgos en BF16 para preservar estabilidad numérica. El proceso se valida con divergencia KL y acuerdo top-1 frente a la referencia BF16, y se complementa con una calibración OBS basada en Hessiana para la variante de 4 bits. El resultado es un checkpoint de 8,70 GB en disco que conserva el 98% de acuerdo top-1 con el original.

## Capacidades

- Generación de texto conversacional y continuación de texto, con pipeline declarado text-generation.
- Razonamiento y respuesta multi-turno, al estar etiquetado como conversational.
- Ejecución nativa en Apple Silicon mediante la librería MLX y el comando mlx_lm.generate.
- Cuantización de 8 bits con calidad casi idéntica al modelo BF16 (98,08% top-1 en WikiText-2), lo que permite mantener tareas sensibles a la precisión.
- Soporte de contexto largo de hasta 32K tokens en equipos con 24 GB o más de memoria unificada.
- Capacidades de tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 8,70 GB de pesos y 16 GB de memoria unificada, el modelo cabe en un MacBook Air o Mac mini y permite mantener conversaciones multi-turno sin conexión a servicios externos, lo que resulta útil para prototipado y uso personal con datos sensibles.
- Generación y revisión de texto en flujos editoriales: la ventana de 32K tokens permite procesar documentos largos completos (informes, artículos, contratos) y generar resúmenes o reescrituras en una sola pasada en equipos de 24 GB o más.
- Chatbot de soporte interno en empresas con parque Mac: al ejecutarse con MLX de forma local, se puede desplegar en estaciones de trabajo sin GPU dedicada, reduciendo costes de infraestructura y manteniendo la confidencialidad de las consultas.
- Prototipado rápido de aplicaciones de IA generativa: el comando mlx_lm.generate y el formato safetensors MLX simplifican la integración en scripts Python y herramientas de línea de comandos para validar ideas antes de escalar a infraestructura mayor.
- Análisis de documentos extensos en investigación: con 32K tokens de contexto se pueden cargar artículos o transcripciones completas y formular preguntas sobre ellos, aprovechando el 98% de acuerdo top-1 con el modelo BF16 para tareas que exigen fidelidad.
- Evaluación comparativa de cuantizaciones: al existir una variante hermana de 4 bits (4,72 GB, 92,75% top-1 en WikiText-2), el par 8 bits/4 bits permite medir en producción el compromiso entre memoria, velocidad y calidad en hardware Apple.
- Base para fine-tuning o destilación en local: al conservar la estructura del modelo original en safetensors MLX, sirve como punto de partida para adaptaciones ligeras en entornos con memoria unificada limitada.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), que no están disponibles en la información proporcionada.

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afín g=64, BF16 en normas/escalas/sesgos) | 8,70 GB | 0,001394 | 98,08% | 0,001197 | 98,31% |
| MLX 4-bit OBS (mixta 4/6/8 bits, g=64) | 4,72 GB | 0,023283 | 92,75% | 0,019598 | 93,70% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 8,70 GB de pesos; el autor indica que cabe con 16 GB de memoria unificada (contexto de 8K) y con 24 GB o más (contexto de 32K).
- Equipos recomendados por el autor: MacBook Air y Mac mini con 16 GB (8K de contexto); MacBook Pro y Mac mini con 24, 36 o 48 GB (32K); MacBook Pro y Mac Studio con 64 GB (32K); Mac Studio con 128 GB y Mac Studio Ultra con 256 GB (32K).
- GPU dedicadas (A100, H100, RTX 4090): no aplicables, ya que el formato es MLX y está pensado para Apple Silicon; no se documenta soporte en CUDA.
- Despliegue: librería MLX con el comando mlx_lm.generate; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Calidad frente a BF16 |
|---|---:|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-MLX-8bit | 8.190.735.360 | 32K (8K con 16 GB) | safetensors MLX 8 bits | other | 98,08% top-1 en WikiText-2 |
| Xylolabs/Cosmos3-Nano-Text-MLX-4bit | no disponible | 32K (segun tabla del autor) | safetensors MLX 4 bits mixta | other | 92,75% top-1 en WikiText-2 |
| nvidia/Cosmos3-Nano (BF16) | 8.190.735.360 (segun pesos del derivado) | no disponible | safetensors | other | referencia |

No se dispone de datos de benchmarks de tareas ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia "other" heredada del modelo base puede imponer restricciones al uso comercial; es imprescindible revisar los términos de nvidia/Cosmos3-Nano antes de desplegar en producción.
- No se documentan los idiomas soportados ni el rendimiento en castellano; la cobertura multilingüe es incierta.
- Riesgo de alucinación inherente a los modelos generativos: no se han publicado evaluaciones de veracidad ni de sesgos.
- El contexto se limita a 8K tokens en equipos de 16 GB de memoria unificada, lo que reduce su utilidad para documentos largos en ese hardware.
- El checkpoint está atado al ecosistema MLX y Apple Silicon; no es directamente utilizable en CUDA, vLLM o llama.cpp sin conversión adicional.
- Repositorio sin descargas ni valoraciones en el momento de la ficha: no hay evidencia de uso en producción ni validación independiente de las métricas declaradas.
- No se especifican datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio del proyecto de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
