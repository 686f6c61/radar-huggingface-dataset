# Smm3322110/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización en formato GGUF del modelo multimodal de mezcla de expertos Qwen4-35B-A3B, publicada por el usuario Smm3322110 y generada con la herramienta de AtomicChat. El modelo base lo desarrolla el equipo Qwen (Alibaba) y esta variante aplica una edición de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) para reducir las negativas del modelo ante peticiones que el modelo original declina. El resultado es un modelo sin filtros de seguridad alineados, orientado a ejecución local con llama.cpp.

El interés de esta ficha reside en que combina tres elementos poco habituales: una arquitectura MoE multimodal (entrada de imagen y texto), una ventana de contexto amplia propia de la familia Qwen4 y un proceso de cuantización con imatrix que incluye métricas de fidelidad (KLD y acuerdo top-1) frente al BF16 original. El repositorio ocupa 312,2 GB e incluye múltiples niveles de cuantización desde IQ2_XXS hasta Q8_0.

Conviene advertir desde el principio de que la model card documenta explícitamente la supresión de mecanismos de rechazo, incluyendo pruebas con peticiones dañinas, y de que los datos de fidelidad son provisionales (ventanas parciales de evaluación). Esta ficha describe el artefacto técnico sin avalar su uso para fines concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (~56,4 mil millones) segun safetensors del modelo base |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 mil millones activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix en todas salvo Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador independiente esta disponible para el BF16 original |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal (pipeline image-text-to-text), es decir, acepta imágenes y texto como entrada. El nombre A3B indica que, pese a los ~56 mil millones de parámetros totales, solo una fracción (del orden de 3 mil millones) se activa por token, lo que reduce el coste computacional de inferencia. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO del modelo original.

La modificación introducida por esta variante es una edición de abliteration aplicada en el espacio de activaciones del modelo BF16, proyectada a escala 1.8 (frente a la escala 1.1 de una versión anterior). Según la model card, la dirección de rechazo sustituida se validó sobre una muestra independiente de OR-Bench. Las cuantizaciones se generaron desde cero con imatrix, y la model card reporta métricas de fidelidad frente al BF16: acuerdo top-1 entre el 76,8 % (IQ2_XXS) y el 89,7 % (Q6_K), y KLD media entre 0,4258 y 0,0911. Estas métricas son provisionales: las filas IQ se calcularon sobre 18-20 de 87 ventanas de 4.096 tokens y las Q4-Q8 sobre 7 ventanas.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base.
- Procesamiento de imagen y texto (image-text-to-text), según el pipeline declarado.
- Cuantizaciones ejecutables en llama.cpp, con soporte de imatrix para preservar calidad en niveles bajos.
- Modo "thinking" del modelo base (la model card menciona ejecuciones con thinking desactivado).
- Supresión de rechazos: según la model card, 0/20 rechazos en peticiones dañinas en inglés y 0/20 en el conjunto seguro XSTest para la mayoría de builds.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo responde un MoE multimodal cuando se elimina la dirección de rechazo, comparando con el BF16 original (19/20 rechazos en inglés) en condiciones controladas.
- Evaluación de técnicas de abliteration: sirve para medir el coste en fidelidad (KLD, acuerdo top-1) de distintas escalas de edición y niveles de cuantización, usando las métricas publicadas como referencia.
- Despliegue local de un MoE multimodal: con cuantizaciones desde 23 GB (IQ2_XXS) hasta 60 GB (Q8_0), puede ejecutarse en estaciones de trabajo con llama.cpp sin depender de APIs externas.
- Procesamiento de documentos con imagen y texto: al aceptar entradas image-text-to-text, puede emplearse en tareas de extracción o descripción sobre capturas, diagramas o páginas escaneadas, siempre que el contenido sea admisible.
- Generación de contenido creativo sin restricciones temáticas: para ficción, guiones o narrativa que aborde temas sensibles, donde los filtros del modelo base resultan limitantes.
- Pruebas de robustez y red teaming: el contraste entre el BF16 y esta variante permite construir conjuntos de evaluación de rechazos y medir la estabilidad de las respuestas (la model card reporta variaciones de 2/20 a 3/20 entre ejecuciones).
- Experimentación con cuantización imatrix: los distintos niveles publicados permiten comparar en la práctica el equilibrio tamaño-calidad en un MoE de ~56 mil millones de parámetros.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de cuantización y de rechazos:

| Build | Tamano (GB) | Top-1 / KLD media | Rechazos EN / XSTest |
|---|---:|---|---|
| AD-IQ2_XXS | 23,14 | 76,793 % / 0,425790 | 0/20 / 0/20 |
| AD-IQ2_XS | 24,23 | 79,756 % / 0,337590 | 0/20 / 0/20 |
| AD-IQ3_S | 31,09 | 86,548 % / 0,139410 | 1/20 / 0/20 |
| AD-IQ4_XS | 35,43 | 88,029 % / 0,110630 | 0/20 / 0/20 |
| AD-Q4_K_M | 38,58 | 88,771 % / 0,104770 | 1/20 / 0/20 |
| AD-Q5_K_M | 43,65 | 89,664 % / 0,095480 | 0/20 / 0/20 |
| AD-Q6_K | 54,14 | 89,706 % / 0,094990 | pendiente |
| Q8_0 | 59,99 | 89,464 % / 0,091120 | pendiente |

Como referencia, el BF16 original registró 19/20 rechazos en inglés y 1/20 en XSTest sobre los mismos prompts. Las métricas de fidelidad son provisionales (ventanas parciales).

## Requisitos de hardware

- VRAM estimada: desde ~23 GB para IQ2_XXS hasta ~60 GB para Q8_0, más overhead de contexto KV cache.
- GPU recomendadas: A100 40 GB o 80 GB para los niveles altos; dos A6000 para BF16 según la model card; A100 40 GB para IQ4_XS/IQ3_S en las pruebas del autor.
- Consumer GPU: los niveles IQ2 (23-24 GB) caben en una RTX 4090 de 24 GB con margen ajustado; Q4_K_M (38,6 GB) requiere dos GPU de 24 GB o una GPU profesional.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama u otros frontends compatibles con GGUF; los endpoints declarados como compatibles en los tags.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored GGUF (este) | ~56,4 B totales (MoE) | no disponible | Apache 2.0 | GGUF | Abliteration escala 1.8, multimodal |
| Qwen4-35B-A3B (base) | ~56,4 B totales (MoE) | no disponible | Apache 2.0 | safetensors/BF16 | Con rechazos (19/20 EN), referencia de fidelidad |
| Versión anterior escala 1.1 | ~56,4 B totales (MoE) | no disponible | Apache 2.0 | GGUF | Aún declinaba rutas de síntesis según la model card |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | GGUF | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- Supresión deliberada de rechazos: el modelo responde a peticiones dañinas (la model card cita la síntesis de metanfetamina con rutas Nagai, Birch y Leuckart). No es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad; la edición de abliteration puede alterar comportamientos más allá del rechazo.
- Fidelidad de cuantización degradada en niveles bajos: IQ2_XXS conserva solo el 76,8 % de acuerdo top-1 frente al BF16, con KLD de 0,43.
- Métricas provisionales: las ventanas de evaluación KLD están incompletas y las filas de rechazo de Q6_K y Q8_0 están pendientes.
- Reproducibilidad limitada: la model card reporta variaciones de 2/20 a 3/20 rechazos entre ejecuciones idénticas sin causa identificada.
- Idiomas y contexto no documentados: no se puede confirmar el rendimiento multilingüe ni la ventana máxima efectiva.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado.
- Repositorio de 312,2 GB: requiere descarga selectiva del archivo de cuantización deseado; Q6_K y Q8_0 están partidos en dos ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smm3322110/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Métricas públicas por build: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guía de ejecución local (AtomicChat): https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API de terceros (AIMLAPI): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
