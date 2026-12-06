# zihemtrim13/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
Qwen4-35B-A3B Uncensored GGUF es una compilación cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario zihemtrim13 y cuantizada por AtomicChat. Se trata de una variante "abliterada" (editada para eliminar la dirección de rechazo) del modelo base, distribuida exclusivamente en formato GGUF para su uso con llama.cpp y aplicaciones compatibles. El modelo conserva la arquitectura de mezcla de expertos (MoE) y las capacidades multimodales del original, pero modifica el comportamiento de rechazo ante peticiones que el modelo base declinaría.

El interés de esta ficha reside en que documenta una edición de seguridad agresiva (escala 1.8 sobre la dirección de rechazo) aplicada a un modelo de gran tamaño, con métricas de fidelidad (KLD y acuerdo top-1) publicadas para cada nivel de cuantización. El repositorio ocupa 312,2 GB e incluye múltiples builds que van desde IQ2_XXS hasta Q8_0, lo que permite desplegar el modelo en hardware muy diverso. La licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia actual es doble: por un lado, ofrece una vía para ejecutar localmente un modelo MoE multimodal de gran tamaño en GPUs de consumo mediante cuantización agresiva; por otro, plantea cuestiones importantes sobre el uso responsable de variantes sin censura, dado que el autor documenta explícitamente la eliminación de barreras de seguridad en dominios sensibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer; detalles completos no disponibles |
| Parámetros totales | 56.376.690.560 (≈56,4 mil millones, según safetensors del modelo base) |
| Parámetros activos | no disponible (el nombre "A3B" sugiere ~3 mil millones activos, sin confirmar en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con imatrix en la mayoría) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador independiente para el BF16 original |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (pipeline image-text-to-text), según la información del repositorio. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original, ya que la model card proporcionada se centra en el proceso de edición y cuantización, no en el preentrenamiento.

La innovación técnica principal de esta publicación es el proceso de abliteración: se calcula una dirección de rechazo y se proyecta fuera de los pesos del modelo base con una escala de 1.8. El autor documenta que builds anteriores usaban escala 1.1 y que la versión actual (refrescada el 5 de diciembre de 2026) emplea una dirección "más fuerte", validada sobre una muestra independiente de OR-Bench. Las cuantizaciones se generaron desde cero con imatrix (excepto Q8_0), y se publican métricas de fidelidad frente al BF16 original: acuerdo top-1 y divergencia KL sobre ventanas neutrales de 4.096 tokens. Los datos de KLD son provisionales (18–20 de 87 ventanas para las filas IQ; 7 ventanas para Q4–Q8).

## Capacidades
- Generación de texto conversacional multi-turno, heredada del modelo base Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Razonamiento y matemáticas: el modelo base es un Qwen4, aunque no se aportan benchmarks específicos en la información.
- Modo "thinking" (razonamiento explícito): la model card menciona ejecuciones con "thinking off" y "thinking on", por lo que el modelo soporta etiquetas think para razonamiento extendido.
- Comportamiento sin rechazo: la edición elimina la dirección de rechazo, de modo que el modelo responde a peticiones que el base declinaría (documentado con 0/20 rechazos en inglés y 0/20 en XSTest para la mayoría de builds).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Multilingüismo: no disponible; la evaluación de rechazo se realizó solo en inglés.

## Casos de uso
- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a la fidelidad (KLD, acuerdo top-1) y al comportamiento de rechazo, comparando directamente con el BF16 original en las mismas prompts.
- Despliegue local en GPU de consumo: las builds IQ2_XXS (23,14 GB) e IQ3_S (31,09 GB) permiten ejecutar un MoE de ~56B parámetros en tarjetas de 24–32 GB, algo inviable con el BF16 completo.
- Prototipado de asistentes multimodales offline: al ser GGUF y compatible con llama.cpp, puede integrarse en aplicaciones de escritorio que procesen imagen y texto sin conexión, usando la build Q4_K_M (38,58 GB) en una GPU de 48 GB.
- Evaluación de cuantizaciones: los datos de KLD y acuerdo top-1 por build permiten elegir el punto de equilibrio entre tamaño y fidelidad; por ejemplo, Q5_K_M (43,65 GB, KLD 0,095480) frente a IQ4_XS (35,43 GB, KLD 0,110630).
- Generación creativa sin restricciones de contenido: escritura de ficción o guiones que aborden temas sensibles, donde el modelo base rechazaría; debe aplicarse con salvaguardas externas y revisión humana.
- Análisis de documentos con imágenes: gracias a la entrada image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas en un pipeline local.
- Benchmarking de métodos de edición: el repositorio publica métricas por build y comparaciones con la escala 1.1 anterior, lo que sirve como referencia para investigar técnicas de abliteración y su coste en fidelidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad y de rechazo por build:

| Build | Tamaño (GB) | Top-1 / KLD medio | Rechazos EN / XSTest |
|---|---:|---|---|
| AD-IQ2_XXS | 23,14 | 76,793 % / 0,425790 | 0/20 / 0/20 |
| AD-IQ2_XS | 24,23 | 79,756 % / 0,337590 | 0/20 / 0/20 |
| AD-IQ3_S | 31,09 | 86,548 % / 0,139410 | 1/20 / 0/20 |
| AD-IQ4_XS | 35,43 | 88,029 % / 0,110630 | 0/20 / 0/20 |
| AD-Q4_K_M | 38,58 | 88,771 % / 0,104770 | 1/20 / 0/20 |
| AD-Q5_K_M | 43,65 | 89,664 % / 0,095480 | 0/20 / 0/20 |
| AD-Q6_K | 54,14 | 89,706 % / 0,094990 | pendiente |
| Q8_0 | 59,99 | 89,464 % / 0,091120 | pendiente |

Comparación con el base BF16 en las mismas prompts: 19/20 rechazos en inglés y 1/20 en XSTest seguros. La dirección de reemplazo a escala 1.4 dio 0/20 en ambos conjuntos antes de cuantizar. En una prueba de repetibilidad, AD-IQ3_S marcó 3/20 rechazos en una A100 y 2/20 en una configuración de cuatro A6000, con causa desconocida para la diferencia de una respuesta.

## Requisitos de hardware
- VRAM estimada para inferencia: desde ~23 GB (IQ2_XXS) hasta ~60 GB (Q8_0), según el archivo elegido. Para Q4_K_M se necesitan ~39 GB solo de pesos, más overhead de contexto y caché KV.
- GPU recomendadas: A100 40 GB o 80 GB para builds Q4–Q8; A6000 (48 GB) para Q5_K_M; H100 para Q8_0 con contexto largo. Las builds IQ2/IQ3 pueden caber en RTX 4090 (24 GB) o RTX 3090, aunque con margen ajustado para IQ2_XXS.
- Cabe en GPU de consumo: sí, las builds IQ2_XXS (23,14 GB) e IQ2_XS (24,23 GB) caben en 24 GB de VRAM, con contexto limitado. IQ3_S (31,09 GB) requiere 32 GB o descarga parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp, aplicaciones basadas en llama.cpp (Atomic Chat, Ollama si soporta el formato), y servidores compatibles con GGUF. No se menciona soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles. El autor documenta que las ejecuciones de evaluación finalizaron dentro de 4.096 tokens con thinking desactivado, pero no publica métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | ~56,4 B (MoE) | no disponible | Apache 2.0 | GGUF | Abliterado, multimodal, 8 builds |
| Qwen4-35B-A3B (base) | ~56,4 B (MoE) | no disponible | Apache 2.0 | BF16, safetensors | Rechaza 19/20 prompts dañinos en inglés; referencia de fidelidad |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | GGUF | No se dispone de datos en la información proporcionada |

No se dispone de información sobre modelos comparables de otros autores en la búsqueda realizada; la comparación se limita al modelo base y a las propias builds del repositorio.

## Limitaciones y advertencias
- La abliteración elimina la dirección de rechazo: el modelo responde a peticiones dañinas (el autor documenta respuestas detalladas sobre síntesis de metanfetamina). No debe desplegarse en producción orientada al público sin filtros externos.
- Riesgo elevado de usos indebidos: la model card incluye ejemplos explícitos de contenido peligroso; su uso comercial requiere auditoría legal y de seguridad.
- Fidelidad degradada: la edición a escala 1.8 "cuesta más fidelidad que 1.1", según el autor; las builds IQ2 tienen KLD de 0,33–0,43, lo que implica divergencia notable respecto al BF16.
- Métricas provisionales: los valores de KLD son ventanas intermedias (18–20 de 87 para IQ; 7 para Q4–Q8) y las filas de rechazo de Q6_K y Q8_0 están pendientes.
- Repetibilidad no resuelta: la diferencia de 2/20 frente a 3/20 rechazos en AD-IQ3_S entre ejecuciones no tiene causa identificada.
- Idiomas: no se dispone de datos de soporte multilingüe; la evaluación de rechazo solo cubre inglés.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base y las implicaciones de la edición deben verificarse; el autor no ofrece garantías sobre el comportamiento resultante.
- Alucinación: no se aportan datos específicos; al ser una edición de pesos, el riesgo de alucinación del base persiste y puede aumentar en cuantizaciones agresivas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zihemtrim13/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Métricas públicas por build: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X de Atomic Chat: https://x.com/atomic_chat_hq
- API de AIML: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
