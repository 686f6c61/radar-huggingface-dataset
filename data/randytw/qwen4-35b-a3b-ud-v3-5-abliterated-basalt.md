# RandyTW/Qwen4-35B-A3B-UD-v3.5-Abliterated-Basalt

## Resumen

Qwen4-35B-A3B UD v3.5 Abliterated Basalt es una reconstrucción del modelo Qwen4-35B-A3B de la familia Qwen, publicada por el usuario RandyTW en formato Basalt v2: un único archivo de 38,26 GB que integra todos los pesos del modelo, la torre de visión, la cabeza MTP nativa y el drafter DFlash2 para decodificación especulativa. Se construye a partir de la cuantización Unsloth Dynamic v3.5 `UD-Q4_K_XL` y aplica una abliteración P3, es decir, una eliminación de la dirección de rechazo del modelo para reducir sus negativas a peticiones.

Al tratarse de una arquitectura Mixture of Experts con 35.000 millones de parámetros y 3.000 millones activos por token, el modelo está pensado para ejecutarse en GPUs de consumo y de gama alta con una huella de memoria cercana a los 38 GB en disco. Los motores objetivo no son los habituales: Basalt para NVIDIA CUDA y Caldera para AMD HIP, ambos disponibles en GitHub.

El interés de la ficha radica en que documenta una variante no oficial, con resultados propios de accuracy y velocidad medidos por el autor, no benchmarks estándar, en tarjetas RTX 5060 Ti 16 GB y RX 7900 XTX, y una licencia Apache 2.0 que permite uso comercial. Las etiquetas del repositorio incluyen además las etiquetas think implícitas en la configuración de razonamiento, aunque la model card no las detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen4-35B-A3B; incluye torre de vision, cabeza MTP nativa y drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 35B (según el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | 3B (según el nombre del modelo; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q5_K, Q6_K (expertos enrutados), INT8 (capas densas y output head), FP8 (mezcladores hyper-connection), IQ4_NL (tabla PLE), BF16 (torre de vision) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt v2 (fichero único `Qwen4-35B-A3B-UD-v3.5-Abliterated.basalt`, 38,26 GB) |

## Arquitectura y entrenamiento

El modelo conserva íntegros los 10.240 expertos enrutados de la cuantización Unsloth Dynamic v3.5 `UD-Q4_K_XL` del Qwen4-35B-A3B original; los pesos no expertos se han reoptimizado. La distribución de precisión por componente se detalla en la model card: Q4_K y Q5_K para Gate/Up de los expertos, Q5_K y Q6_K para Down, INT8 para capas densas y output head, FP8 para los mezcladores hyper-connection, IQ4_NL para la tabla PLE y BF16 para la torre de visión.

La abliteración P3 procede del proyecto SC117/Qwen4-35B-A3B-abliterated-UD-GGUF y elimina la dirección de rechazo en el modelo, de modo que el modelo responde con mucha menor frecuencia con negativas predefinidas. El paquete incluye la cabeza MTP nativa (predicción multi-token) y el drafter DFlash2 de RadixArk, ambos orientados a la decodificación especulativa, más la torre de visión necesaria para tareas image-text-to-text. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni procesos RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (Thinking Max en las pruebas del autor).
- Generación de código, matemáticas y lógica, con resultados propios documentados en 30 preguntas de evaluación.
- Capacidades de visión: comprensión de imágenes para color, forma, conteo y entradas de múltiples imágenes, además de OCR de texto denso con posibles errores.
- Decodificación especulativa mediante DFlash2 y MTP, orientada a acelerar la generación en los motores Basalt y Caldera.
- Soporte multilingüe limitado a inglés y chino (en, zh) según las etiquetas del repo.
- Respuestas sin moderación por haberse aplicado abliteración P3.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente técnico en inglés o chino con razonamiento: el modelo puede resolver problemas de lógica, matemáticas e informática activando el modo de pensamiento, con una media de 35.251 tokens de razonamiento en el conjunto de prueba del autor.
- Generación y revisión de código en entornos de desarrollo local: la configuración Q4_K_XL mantiene los expertos y reduce el uso de memoria; el paquete incluye DFlash2 y MTP para acelerar la autocompletación y la generación de parches.
- Análisis de imágenes en pipelines de documentos: la torre de visión BF16 permite clasificar color, forma, conteo y múltiples imágenes; conviene evitar folios densos por los errores de OCR.
- Experimentación con inferencia especulativa en GPUs AMD y NVIDIA: el archivo Basalt v2 es un caso de prueba directo de los motores Basalt (CUDA) y Caldera (HIP), útil para medir throughput de decodificación.
- Prototipado de aplicaciones con requisitos de memoria ajustados: 38,26 GB en disco permiten cargar el modelo completo en una GPU de 48 GB o repartido; el tamaño reducido de expertos activos (3B) mantiene la generación rápida en tarjetas de 16 GB.
- Evaluación de modelos sin filtros de rechazo: el P3 abliteration reduce las respuestas negativas del modelo, útil para investigación sobre seguridad o para tareas que requieren cumplimiento literal de instrucciones.
- Generación de JSON estructurado y tareas de extracción: las pruebas del autor muestran 422,5 tok/s en Structured JSON sobre RX 7900 XTX con Caldera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc.). El autor sí documenta mediciones propias en hardware concreto:

Accuracy (RTX 5060 Ti 16GB, Basalt v0.12.0, 4 peticiones en paralelo, Thinking Max, 30 preguntas single-turn):

| Metrica | NVFP4 Basalt | UD v3.5 Basalt |
|---|---|---|
| Math | 10/10 | 10/10 |
| Logic | 9/10 | 10/10 |
| Code | 9/10 | 10/10 |
| Accuracy | 93,33 % | 100 % |
| Thinking tokens | 45.196 | 35.251 |
| Total output tokens | 57.799 | 48.096 |
| Batch time | 122,7 s | 124,3 s |

Speed (AMD RX 7900 XTX, Caldera, ROCm SDK 10.2, DFlash2 spec 8):

| Prueba (tok/s) | NVFP4 Basalt | UD v3.5 Basalt |
|---|---|---|
| Conversation | 186,8 | 208,0 |
| Numbers 1–300 | 460,4 | 549,9 |
| Task 001–200 | 456,8 | 558,9 |
| Structured JSON | 358,6 | 422,5 |
| Prefill 4096 | 4.623,0 | 6.291,9 |

Vision: prueba cualitativa de color, forma, conteo y entrada de múltiples imágenes; no hay métricas numéricas.

## Requisitos de hardware

- Huella en disco de 38,26 GB para el archivo único; la VRAM necesaria durante la inferencia no está detallada en la información disponible.
- Con 35B totales y 3B activos, el modelo cabe en GPUs consumer de 16 GB en formato cuantizado (el autor lo prueba en RTX 5060 Ti 16 GB), pero con descarga desde disco o memoria unificada, lo que conviene tener en cuenta.
- GPU de gama alta recomendadas: RTX 4090 (24 GB), A100 40/80 GB, H100; en AMD, RX 7900 XTX (24 GB) es el hardware probado por el autor.
- Motores soportados: Basalt (NVIDIA CUDA) y Caldera (AMD HIP). Opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este formato Basalt v2.
- Latencia y throughput medidos en RX 7900 XTX: entre 208 y 559 tok/s según la tarea, con prefill de 6.291,9 tok/s a 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandyTW/Qwen4-35B-A3B-UD-v3.5-Abliterated-Basalt | 35B (3B activos) | no disponible | 208–559 tok/s en RX 7900 XTX; 100 % en eval propia de 30 preguntas | Apache-2.0 | Hugging Face, formato Basalt v2 |
| SC117/Qwen4-35B-A3B-abliterated-Basalt (NVFP4) | 35B (3B activos) | no disponible | 186,8–460,4 tok/s en RX 7900 XTX; 93,33 % en eval propia | no disponible | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD v3.5 Q4_K_XL) | 35B (3B activos) | no disponible | no disponible | no disponible | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Abliteración P3: el modelo elimina la dirección de rechazo y reduce las negativas, con el riesgo asociado de generar contenido sensible o no deseado en producción.
- Alucinaciones: la evaluación del autor es de 30 preguntas propias y sin benchmarks estándar; el riesgo de alucinación en tareas fuera de dominio no está cuantificado.
- Idiomas: solo inglés y chino (en, zh); no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- OCR de texto denso puede contener errores, según la model card.
- Hardware: el formato Basalt v2 solo se ha probado en Basalt (CUDA) y Caldera (HIP); no se documenta compatibilidad con llama.cpp, Ollama o vLLM.
- Licencia Apache-2.0 declarada, aunque las obligaciones reales se desconocen para los pesos derivados de la abliteración; el modelo base no está documentado con su licencia en esta ficha.
- Política de razonamiento: las etiquetas think aparecen en el flujo de razonamiento con modo Thinking Max (35.251 tokens en el conjunto de prueba); conviene limitar el presupuesto de razonamiento en producción.
- Validación independiente: los datos provienen del autor; no hay reproducibilidad por terceros en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RandyTW/Qwen4-35B-A3B-UD-v3.5-Abliterated-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Unsloth Dynamic v3.5: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente GGUF y abliteración P3: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Comparativa NVFP4 Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (NVIDIA CUDA): https://github.com/jesdga95/basalt
- Motor Caldera (AMD HIP): https://github.com/yassinsolim/caldera
