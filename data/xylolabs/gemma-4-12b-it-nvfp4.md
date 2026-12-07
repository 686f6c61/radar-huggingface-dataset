# Xylolabs/gemma-4-12B-it-NVFP4

## Resumen

Gemma 4 12B IT NVFP4 es una versión cuantizada en formato NVFP4 (4 bits, esquema de punto flotante de NVIDIA) del modelo multimodal google/gemma-4-12B-it, publicada por Xylolabs. El modelo base es un transformer denso de aproximadamente 12.000 millones de parámetros con capacidad de entrada imagen-texto (pipeline image-text-to-text), orientado a conversación y despliegue en producción. Esta variante reduce el peso de los pesos a unos 8,25 GB frente a los ~24 GB en BF16, manteniendo la licencia Apache 2.0 del modelo original.

La relevancia de esta ficha está en que se trata de una cuantización de precisión mixta (W4A4) realizada con ModelOpt y una técnica propietaria de Xylolabs (Full-Hessian Block-OBS + GPTQ intra-bloque), que busca minimizar la pérdida de calidad frente a la referencia BF16. El autor publica métricas de divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite evaluar el coste de la cuantización con datos concretos.

Al ser una cuantización NVFP4, está pensada para hardware con soporte nativo de FP4 (principalmente GPUs NVIDIA Blackwell y posteriores); en otras arquitecturas puede no ser desplegable o requerir conversión previa. El repositorio es muy reciente (7 de diciembre de 2026) y no registra descargas ni interacciones, por lo que conviene tratarlo como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), familia Gemma 4 |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4), 328 proyecciones lineales cuantizadas; repo de 8,25 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers; tag 8-bit/modelopt) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it es un transformer denso de unos 12.000 millones de parámetros con codificador visual, capacitado para recibir imágenes y texto y generar texto (pipeline image-text-to-text). Esta variante no reentrena el modelo: aplica una cuantización post-entrenamiento de pesos y activaciones a 4 bits en formato NVFP4 sobre 328 proyecciones lineales, usando ModelOpt de NVIDIA junto con una implementación propia de Xylolabs (Full-Hessian Block-OBS combinado con GPTQ intra-bloque). El autor reporta que la reducción de MSE en modo Full-H respecto a RTN es del 0,00 %, es decir, sin mejora medible en ese indicador concreto.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF/DPO) no están incluidos en la información proporcionada y deben consultarse en la model card de google/gemma-4-12B-it. La model card de esta cuantización remite explícitamente a la ficha upstream para esa información.

## Capacidades

- Generación de texto conversacional (modelo instruct, sufijo -it).
- Comprensión de imágenes y texto combinados (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales, extracción de información de capturas o documentos.
- Razonamiento y respuesta multi-turno en formato chat.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del modelo base, sin detallar).
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Modo thinking explícito: no confirmado en la información disponible.

## Casos de uso

- Asistente conversacional multimodal: atención a usuarios que adjuntan imágenes (capturas de pantalla, fotos de producto, documentos escaneados) y esperan respuestas en lenguaje natural, aprovechando el pipeline image-text-to-text del modelo.
- Extracción de datos de documentos visuales: procesar facturas, tickets o formularios en imagen y devolver campos estructurados en texto, con un coste de VRAM reducido gracias a los 8,25 GB de pesos NVFP4.
- Moderación y descripción de contenido visual: generar descripciones o etiquetas de imágenes en pipelines de catalogación, con inferencia en GPUs Blackwell donde NVFP4 tiene soporte nativo.
- Prototipado rápido en una sola GPU: al ocupar ~8,25 GB en pesos, permite probar un modelo de 12B multimodal en entornos con memoria limitada, comparando su salida con la referencia BF16 antes de pasar a producción.
- Evaluación de cuantizaciones: servir como artefacto de referencia para medir la degradación (KL, top-1) frente a BF16 en tareas de chat y texto, usando las métricas publicadas por el autor.
- Chatbot de soporte técnico con contexto de imágenes: interpretar errores mostrados en pantalla o diagramas enviados por el usuario y guiar la resolución paso a paso.
- Investigación en eficiencia de inferencia: estudiar el comportamiento de W4A4 NVFP4 en un modelo multimodal denso de 12B y contrastarlo con otras cuantizaciones (GPTQ, AWQ, RTN).

## Benchmarks y rendimiento

Métricas publicadas por el autor, medidas contra la referencia BF16 en GPU completa (control self-KL de 0,000000):

| Metrica | Valor |
|---|---|
| Tamano | 8,25 GB |
| WikiText-2 KL | 0,732602 |
| WikiText-2 top-1 | 68,25 % |
| Chat KL | 0,593912 |
| Chat top-1 | 73,14 % |
| Held-out KL | 0,875730 |
| Held-out top-1 | 66,28 % |
| Answer check | 7/7 |
| W4A4 3-text mean KL | 1,5863 (frente a 2,6447 de "berkerdooo", rival citado por el autor) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8,25 GB solo para pesos en NVFP4; añadir overhead de activaciones, caché KV y codificador visual, por lo que conviene reservar 12-16 GB según longitud de contexto y resolución de imagen.
- GPUs recomendadas: NVIDIA Blackwell (B100, B200, RTX 50xx) por soporte nativo de NVFP4; en arquitecturas anteriores (Hopper, Ada) el formato puede no ejecutarse de forma nativa y requerir conversión o kernels específicos.
- ¿Cabe en GPU de consumo? Sí en términos de memoria (RTX 4090 con 24 GB, RTX 5090), siempre que el runtime soporte NVFP4; en GPUs sin soporte FP4 habrá que de-cuantizar o convertir.
- Opciones de despliegue: transformers con versión que soporte google/gemma-4-12B-it; vLLM/TGI solo si incorporan kernels NVFP4; llama.cpp/Ollama requerirían conversión a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-it-NVFP4 | ~12B | no disponible | NVFP4 W4A4 | Apache 2.0 | Hugging Face (repo 8,25 GB) |
| google/gemma-4-12B-it (BF16) | ~12B | no disponible | BF16 | Apache 2.0 | Hugging Face (referencia) |
| Otras cuantizaciones del mismo base (GPTQ/AWQ/RTN) | ~12B | no disponible | 4-8 bits | Apache 2.0 (heredada) | Según autor; "berkerdooo" citado como rival W4A4 |

No se dispone de datos de benchmarks estándar para comparar rendimiento entre estas variantes más allá de las métricas KL y top-1 publicadas por el autor.

## Limitaciones y advertencias

- Cuantización W4A4 agresiva: la divergencia KL frente a BF16 no es nula (0,59-0,88 según conjunto), por lo que puede haber degradación en tareas sensibles a precisión.
- El propio autor reporta 0,00 % de mejora en MSE Full-H respecto a RTN, lo que sugiere que la ventaja de la técnica propietaria no está demostrada en ese indicador.
- Soporte de hardware restringido: NVFP4 requiere GPUs NVIDIA Blackwell o runtimes con kernels específicos; en otras plataformas el modelo puede no cargar o rendir peor.
- Idiomas soportados no documentados en esta ficha; heredados del modelo base sin verificación.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Repositorio sin descargas ni validación comunitaria (0 descargas, 0 likes), publicado muy recientemente; tratar como experimental.
- La licencia Apache 2.0 se declara en la model card, pero conviene verificar los términos del modelo base google/gemma-4-12B-it antes de uso comercial.
- No se documentan capacidades de tool calling ni modo thinking; no asumirlas en producción sin validación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de la técnica de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4/blob/main/BENCHMARKS.md
- Gráfica de KL medio: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4/resolve/main/accuracy-top1-dark.png
