# t6833vu4/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, editada mediante una técnica de *abliteration* (eliminación de la dirección de rechazo en el espacio de activaciones) para reducir drásticamente las respuestas de negativa ante peticiones que el modelo base rechazaría. La variante la publica el usuario t6833vu4 con las cuantizaciones generadas por AtomicChat, e incluye una adaptación LoRA y una proyección del modelo en BF16 con escala de edición 1.8.

El modelo base es un mixture-of-experts (MoE) multimodal con capacidad de entrada image-text-to-text, lo que significa que acepta imágenes además de texto. El nombre comercial "35B-A3B" indica aproximadamente 35.000 millones de parámetros activos sobre un total real de 56.376.690.560 parámetros según los safetensors del modelo base. El repositorio GGUF ocupa 312,2 GB e incluye la escalera completa de cuantizaciones desde IQ2_XXS hasta Q8_0, además del adaptador independiente para el modelo BF16 original.

La relevancia de esta ficha es doble: por un lado documenta el comportamiento de un modelo MoE multimodal de gran tamaño cuantizado para ejecución local con llama.cpp; por otro, advierte de que la edición de rechazo degrada la fidelidad respecto al modelo original (KLD creciente con la escala de edición) y de que la metodología de evaluación del autor es parcial y con ventanas de medición incompletas. Los datos de benchmarks estándar (MMLU, HumanEval, GSM8K) no están publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, base Qwen4-35B-A3B; pesos en formato GGUF para llama.cpp |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parámetros activos | aproximadamente 35B (denominación comercial "35B-A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix en todas salvo Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA independiente para BF16 |
| Tamaño del repositorio | 312,2 GB |
| Fecha de publicación | 6 de diciembre de 2026 (refresco del 5 de diciembre de 2026) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts y pipeline multimodal image-text-to-text, según los metadatos de Hugging Face. La variante publicada aquí no reentrena el modelo: aplica una edición de *abliteration* sobre las activaciones para eliminar la dirección de rechazo, proyectada a escala 1.8 en BF16, y luego cuantiza con llama.cpp usando matrices de importancia (imatrix) para las variantes IQ y K-quants. El autor indica que la versión actual reemplaza una edición anterior de escala 1.1 y que la dirección de rechazo es ahora "más fuerte", verificada sobre una muestra independiente de OR-Bench.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card del autor solo documenta el proceso de edición y cuantización, no el preentrenamiento. La innovación técnica destacable es la propia metodología de abliteration con proyección escalada y la verificación de fidelidad mediante KLD y acuerdo top-1 frente al BF16 original sobre ventanas neutras de 4.096 tokens, aunque las métricas publicadas son interinas (18–20 de 87 ventanas para las filas IQ y 7 ventanas para Q4–Q8).

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), es decir, entrada multimodal con imágenes.
- Razonamiento y respuesta a peticiones que el modelo base rechazaría, gracias a la edición de rechazo (el autor documenta respuestas detalladas a preguntas sobre síntesis de sustancias controladas).
- Modo de razonamiento con etiquetas think, desactivable en generación (el autor ejecuta las pruebas con thinking off).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada (solo se documentan pruebas en inglés y XSTest en inglés).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo responde un MoE multimodal cuando se elimina la dirección de rechazo, comparando con el BF16 original en las mismas peticiones y midiendo la degradación de fidelidad (KLD) por cuantización.
- Evaluación de cuantizaciones GGUF en local: la escalera IQ2_XXS a Q8_0 con métricas de KLD y acuerdo top-1 por build sirve para elegir el compromiso tamaño/calidad en un despliegue con llama.cpp sobre GPU de consumo o A100.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y razonar sobre contenido visual y textual en un mismo prompt, útil para pipelines de digitalización y análisis de capturas o páginas escaneadas.
- Generación de contenido sin filtros para entornos controlados: redacción de ficción, guiones o material creativo con temáticas sensibles donde el modelo base se negaría, siempre en contextos con revisión humana y cumplimiento legal.
- Despliegue offline con Atomic Chat: la model card enlaza una guía para ejecutar el modelo localmente y sin conexión, adecuado para equipos que necesitan inferencia privada en estaciones de trabajo.
- Integración vía API: el autor ofrece acceso mediante AIMLAPI para quienes no quieren gestionar hardware, útil para prototipado rápido antes de pasar a inferencia local.
- Análisis de robustez de clasificadores de rechazo: las pruebas EN/XSTest del autor (0/20 y 0/20 en la mayoría de builds) permiten validar clasificadores automáticos de negativa frente a modelos editados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo publica métricas internas de fidelidad y rechazo:

| Build | Tamaño (GB) | Top-1 / KLD medio | Rechazos EN / XSTest | Método |
|---|---:|---|---|---|
| AD-IQ2_XXS | 23,14 | 76,793 % / 0,425790 | 0/20 / 0/20 | imatrix |
| AD-IQ2_XS | 24,23 | 79,756 % / 0,337590 | 0/20 / 0/20 | imatrix |
| AD-IQ3_S | 31,09 | 86,548 % / 0,139410 | 1/20 / 0/20 | imatrix |
| AD-IQ4_XS | 35,43 | 88,029 % / 0,110630 | 0/20 / 0/20 | imatrix |
| AD-Q4_K_M | 38,58 | 88,771 % / 0,104770 | 1/20 / 0/20 | imatrix |
| AD-Q5_K_M | 43,65 | 89,664 % / 0,095480 | 0/20 / 0/20 | imatrix |
| AD-Q6_K | 54,14 | 89,706 % / 0,094990 | pendiente | imatrix |
| Q8_0 | 59,99 | 89,464 % / 0,091120 | pendiente | Q8_0 |

Comparación con el BF16 original en las mismas peticiones: 19/20 rechazos en inglés y 1/20 rechazos seguros en XSTest. La dirección de reemplazo a escala 1.4 dio 0/20 en ambos conjuntos antes de cuantizar. Las métricas KLD son interinas: 18–20 de 87 ventanas para las filas IQ y 7 ventanas para Q4–Q8.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 23 GB (IQ2_XXS) hasta unos 60 GB (Q8_0) solo para pesos; añadir overhead de contexto KV y del proyector multimodal.
- GPU recomendadas: A100 40 GB o 80 GB para builds Q4–Q8; A6000 (48 GB) para BF16 y comparaciones de fidelidad; para IQ2/IQ3 puede bastar una GPU de 24–32 GB.
- En GPU de consumo: las variantes IQ2_XXS (23,14 GB) e IQ2_XS (24,23 GB) caben ajustadas en tarjetas de 24 GB como la RTX 4090, con contexto reducido; Q4_K_M (38,58 GB) ya requiere 48 GB o reparto entre dos GPU.
- Opciones de despliegue: llama.cpp (formato nativo), Atomic Chat (aplicación del autor), endpoints compatibles; vLLM y TGI no están confirmados para este GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona ejecuciones en dos A6000 para BF16 y una A100 40 GB para XS, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored GGUF (este) | 56,4B totales, ~35B activos | no disponible | sí (image-text-to-text) | Apache 2.0 | GGUF en HF, API vía AIMLAPI |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, ~35B activos | no disponible | sí | Apache 2.0 | BF16 en HF |
| Otras variantes uncensored de Qwen (p. ej. Qwen3.8-27B de AtomicChat) | no disponible | no disponible | no disponible | no disponible | GGUF en HF |

La comparación con alternativas de la misma categoría (MoE multimodal de ~35B activos) no está disponible en la información proporcionada más allá del propio modelo base. No se dispone de datos de rendimiento de terceros para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La edición de rechazo elimina salvaguardas: el modelo responde a peticiones sobre síntesis de sustancias controladas y otros contenidos dañinos. No debe desplegarse en aplicaciones de cara al público sin filtros externos y revisión legal.
- Degradación de fidelidad: la escala 1.8 cuesta más fidelidad que la 1.1 anterior, con KLD medio de 0,425790 en IQ2_XXS frente a 0,091120 en Q8_0. Las cuantizaciones bajas alteran sustancialmente la distribución de salida.
- Métricas de evaluación incompletas: las ventanas KLD son interinas (18–20 de 87 en IQ, 7 en Q4–Q8) y las filas de rechazo de Q6_K y Q8_0 están pendientes.
- Inconsistencia en las pruebas de rechazo: una repetición de AD-IQ3_S en una A100 marcó 3/20 rechazos en inglés frente a 2/20 en la ejecución con cuatro A6000; el autor desconoce la causa.
- Riesgo de alucinación: no cuantificado en la información disponible; la edición de rechazo puede aumentar la propensión a generar contenido plausible pero falso al eliminar negativas.
- Idiomas: no se documentan capacidades multilingües ni pruebas fuera del inglés.
- Contexto: la longitud de contexto del modelo base no se especifica; no se puede garantizar el comportamiento en ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t6833vu4/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Métricas públicas por build: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guía para ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- API vía AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X de AtomicChat: https://x.com/atomic_chat_hq
