# tomas123123/Coder390-27B-Q4LynnStyle-Q4MTP-ninfer-v3

## Resumen

Coder390-27B-Q4LynnStyle-Q4MTP-ninfer-v3 es una cuantización mixta en formato NInfer v3 de un modelo derivado de Qwen3.8-27B, orientado a generación de código y razonamiento. El repositorio lo publica el usuario tomas123123 como espejo byte a byte del original de nerkyor, que es quien realizó la conversión, la cuantización y las evaluaciones. El modelo base es un fine-tune con SFT y SimPO sobre Qwen3.8-27B, que a su vez incorpora una cadena de destilaciones y ajustes de estilo (Opus, GPT, Grok, DSV) según la nomenclatura del autor.

La arquitectura subyacente es la de Qwen3.8-27B: un transformer híbrido de 64 capas (16 de atención completa y 48 de atención lineal GDN), con 27.780 millones de parámetros, vocabulario de 248.320 tokens y capacidad posicional de 262.144 tokens. El paquete incluye además una torre visual de 27 capas, aunque esta ficha se centra en el uso de texto.

La relevancia de esta pieza es doble: por un lado, demuestra una cuantización por matriz de importancia a 5,74 bits por parámetro que mantiene el modelo en 18,55 GiB, apto para GPUs de 24 GB con ventanas de 100K-131K tokens; por otro, introduce el motor NInfer v3 con decodificación especulativa mediante cabecera MTP integrada, alcanzando 100 tokens/s en decodificación sobre una RTX 3090 en las pruebas del espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B (Qwen3.5 hybrid: 64 capas, 16 de atención completa + 48 GDN lineal, hidden 5120, con torre visual de 27 capas) |
| Parametros totales | 27.781.434.096 (27,78 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 arquitectónico; 100K-131K probado en el espejo |
| Tipos de cuantizacion | Mixta por importancia (BPW 5,74): Q4_K, Q5_K, Q6_K, Q8_0, BF16 y grupos q4/q5/q6_g64 + q8_g32 para la torre visual |
| Idiomas soportados | Inglés (principal) y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer v3, payload GGUF con cuantización agrupada) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Qwen3.8-27B: 64 capas que combinan 16 capas de atención completa con 48 capas de atención lineal GDN (Gated DeltaNet), un hidden de 5120 y un vocabulario de 248.320 entradas. La torre visual de 27 capas (hidden 1152) está empaquetada dentro del contenedor, de modo que no se necesita un fichero mmproj externo. El total de 27,78 B de parámetros coincide con el campo `safetensors.total` del modelo base.

El entrenamiento del modelo base, según la cadena de repositorios del autor, parte de Qwen3.8-27B oficial y aplica SFT seguido de SimPO; la nomenclatura del repositorio indica además estilos de destilación (Opus, GPT, Grok, DSV). El paquete NInfer no añade datos, no reentrena y no reajusta: es una conversión de pesos con la receta `qwen3_8_27b_gguf` del conversor oficial, con la torre visual tomada de `vision-bf16.safetensors`. La cuantización LynnStyle asigna distintos tipos de bloque GGUF según la sensibilidad de cada capa: embedding en Q4_K, cabecera de salida en Q6_K, cabecera MTP en Q4_K, y Q8_0 en un subconjunto de capas de atención y MLP down. La decodificación especulativa se apoya en una cabecera MTP integrada de nivel Q4_0, con 3 tokens de borrador en la configuración probada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (EfficientThink): permite desactivar la cadena de razonamiento para respuestas directas o activarla con distintos niveles de esfuerzo.
- Generación de código y modificaciones a nivel de repositorio, con soporte para tareas de razonamiento tipo LiveCodeBench y GPQA según las evaluaciones del autor.
- Razonamiento matemático y de dominio científico, con longitudes de pensamiento adaptativas (percentiles P50/P90 muy variables según la tarea).
- Capacidad multimodal de entrada de imagen por la torre visual incluida en el contenedor, aunque no verificada en las pruebas del espejo.
- Soporte multilingüe limitado a inglés y chino, con el inglés como idioma principal para código y razonamiento.
- Compatibilidad con plantilla de chat (`chat_template.jinja`) y servidor compatible con API OpenAI (`/v1`).
- Soporte de tool calling y flujos de agente: el motor expone endpoints compatibles con OpenAI, aunque la model card no detalla un protocolo específico de function calling.
- Decodificación especulativa mediante cabecera MTP integrada (hasta 3 tokens de borrador).

## Casos de uso

- Revisión de código en repositorios grandes: con 100K-131K tokens de contexto efectivo se pueden cargar módulos completos, historiales de commits y documentación en una sola pasada para detectar inconsistencias o proponer refactorizaciones.
- Asistente de programación en IDE o CLI: el modelo responde en modo directo (sin cadena de pensamiento) con latencias de 294-380 ms hasta el primer token, adecuado para autocompletado y explicaciones cortas.
- Generación de parches y migraciones: su entrenamiento orientado a código y su ventana larga permiten generar diffs coherentes sobre varios ficheros a la vez, con la cabecera MTP acelerando la salida.
- Backend de agentes multi-paso: el servidor NInfer expone una API compatible con OpenAI, lo que permite integrarlo en orquestadores de agentes que necesiten razonamiento encadenado y llamadas a herramientas.
- Análisis de documentación técnica y bases de código heredadas: la ventana de 100K permite resumir y responder preguntas sobre manuales extensos o código legado sin trocear en exceso.
- Evaluación de razonamiento científico y matemático: útil como modelo de referencia en pipelines de evaluación con GPQA o MMLU, activando el modo de pensamiento para tareas que lo requieran.
- Prototipado en estaciones de trabajo con una sola GPU de 24 GB: el peso de 18,3 GiB permite ejecutar el modelo completo en una RTX 3090 o 4090 con ventanas de 100K, sin necesidad de clústeres.

## Benchmarks y rendimiento

Datos publicados por el autor (protocolo 100K, medidos antes de integrar la cabecera MTP, con un draft externo Q8):

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA | 175 / 198 | Longitud de razonamiento P50/P70/P90: 2.951 / 8.159 / 25.649 tokens |
| MMLU | 448 / 500 | P50/P70/P90: 164 / 312,9 / 1.077,7 tokens |
| LiveCodeBench | 89 / 100 | P50/P70/P90: 3.669,5 / 14.810,5 / 38.182,1 tokens |
| Velocidad (autor, C8 agregado) | 436,4 tok/s | Límite de 512 tokens, ejecución corta, RTX PRO 6000 Blackwell |

Mediciones del espejo en una RTX 3090 (24 GB, ventana 100K, KV rk8v4, MTP draft 3):

| Métrica | Valor |
|---|---|
| Carga de pesos | 18,3 GiB en 6,4 s (2,84 GiB/s) |
| Arranque total del motor | 10,1 s |
| TTFT (petición de 50 tokens de contexto) | 294 ms |
| Prefill | 170,4 tok/s |
| Decodificación | 100,2 tok/s |
| Tasa de aceptación MTP | 559/742 = 75,3 % |
| TTFT (petición de 71 tokens de contexto) | 380 ms |
| Decodificación (segunda petición) | 87,3 tok/s |
| Tasa de aceptación MTP (segunda petición) | 61,9 % |

El propio autor advierte que las cifras de velocidad no son comparables entre sí: su medición es agregada en ráfaga corta con límite de 512 tokens, mientras que las del espejo son de flujo único con salidas de 800 tokens.

## Requisitos de hardware

- VRAM estimada: 18,3 GiB de pesos más 4,22 GiB de runtime KV para 131.072 tokens con KV rk8v4; en una RTX 3090 de 24 GB quedan unos 512 MiB libres a esa ventana.
- GPU recomendadas: RTX 3090 (sm_86, probada), RTX 4090, A100, H100 y RTX PRO 6000 Blackwell (usada por el autor para sus cifras de velocidad). El motor está compilado para arquitecturas 70/75/80/86/89.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB con ventanas de 100K-131K. Para acercarse a los 262.144 tokens arquitectónicos hay que bajar a las variantes Q3 o Q2 LynnStyle del autor.
- Opciones de despliegue: exclusivamente el motor NInfer v3 (`ninfer-serve.exe`, build 2026-11-13.2+40d913d). No hay soporte documentado para llama.cpp, vLLM, TGI ni Ollama con este formato.
- Latencia y throughput estimados: TTFT de 294-380 ms, prefill de 170-187 tok/s y decodificación de 87-100 tok/s en RTX 3090 con MTP draft 3. El autor reporta 436,4 tok/s en agregado C8 sobre RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Coder390-27B Q4LynnStyle Q4MTP (este) | 27,78 B | 262.144 (100K probado) | Apache 2.0 | NInfer v3, solo `ninfer-serve` | Cuantización mixta a 5,74 BPW, torre visual incluida, MTP integrado |
| Qwen3.8-27B (base oficial) | 27,78 B | 262.144 | Apache 2.0 | Safetensors, ecosistema amplio (vLLM, TGI, llama.cpp) | Sin ajuste de código ni de razonamiento; pesos BF16 |
| Variantes Q6_K / Q8_0 del mismo autor | 27,78 B | 262.144 | Apache 2.0 | NInfer / GGUF | Mayor precisión a costa de más VRAM; el Q8 no cabe en 24 GB con contexto largo |
| Q3 / Q2 LynnStyle del mismo autor | 27,78 B | 262.144 | Apache 2.0 | NInfer / GGUF | Menor huella para acercarse a la ventana completa en 24 GB, con pérdida de calidad |

No se dispone de comparaciones con modelos de otros linajes (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un espejo: la calidad de la conversión, la receta de cuantización y los criterios de evaluación son responsabilidad del autor original (nerkyor); el espejo solo verifica integridad del fichero y arranque en sm_86.
- La torre visual está incluida en el contenedor, pero las pruebas del espejo se hicieron solo con texto; la entrada de imágenes no está verificada.
- Es un modelo de razonamiento: si no se desactiva el modo de pensamiento, los tokens de razonamiento consumen la salida y las tareas largas requieren `max_tokens` generosos. Las longitudes P90 en LiveCodeBench superan los 38.000 tokens.
- Solo se ha probado en sm_86 (RTX 3090); las cifras de velocidad del autor provienen de otras GPUs (RTX PRO 6000 Blackwell) y no son directamente trasladables.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin mitigaciones específicas documentadas en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la cadena de modelos base y los datos de ajuste pueden arrastrar condiciones adicionales; la model card no detalla el origen de los datos de SFT/SimPO.
- El formato `.ninfer` solo es compatible con el motor NInfer v3; no hay ruta de despliegue con herramientas estándar (llama.cpp, vLLM, TGI, Ollama).
- La nomenclatura del modelo (Opus5.5, GPT6Astra, Grok4.7, DSV4Pro, K3) sugiere ajustes de estilo sobre salidas de otros modelos; no hay documentación sobre la legalidad o condiciones de esos datos de destilación.
- Las cifras de benchmarks del autor corresponden a un draft MTP externo Q8, no a la cabecera MTP Q4 integrada en este paquete.

## Enlaces

- Repositorio del espejo: https://huggingface.co/tomas123123/Coder390-27B-Q4LynnStyle-Q4MTP-ninfer-v3
- Repositorio original del autor (NInfer/GGUF): https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-GGUF-NInfer
- Repositorio BF16/FP8/NVFP4 del autor: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Modelo padre (SFT + SimPO): https://huggingface.co/nerkyor/Qwen3.8-27B-EfficientThink-Uncensored-K3-Opus5-Grok4.6-GPT5.6Sol-SFT-SimPO-DFlash2
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Checksum SHA256 del fichero: `e445a0a970ea10975858c6ee679741be0a119fc763c9d7fa23c3999094aa032b`
