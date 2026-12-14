# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt

## Resumen

Qwen4-35B-A3B Pi-Agent v4 — Basalt NVFP4 Packs es un empaquetado en formato nativo `.basalt` del modelo Qwen4-35B-A3B (arquitectura Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos) afinado con la LoRA Pi-Agent de 0xSero y ediciones híbridas "uncensored" v4.2. Lo publica el usuario Yanyun233 y está diseñado específicamente para GPUs NVIDIA Blackwell (RTX 50 series y superiores) mediante el motor de inferencia Basalt.

El paquete integra en un único fichero de 32,02 GiB los expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en INT8, hyper-connections en FP8, la tabla PLE en IQ4_NL, el drafter especulativo DFlash 2 de RadixArk, MTP (multi-token prediction) y la torre de visión heredada del modelo base. El modelo base Qwen4-35B-A3B es Apache 2.0 y soporta inglés y chino.

Su relevancia radica en ser una distribución cuantizada de precisión mixta lista para servir en Blackwell con decodificación especulativa incluida, y en incorporar un ajuste "abliterated/uncensored" orientado a agentes y casos de uso sin restricciones de contenido. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card advierte de que el paquete Standard NVFP4 está aún pendiente de subirse.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con hyper-connections y MTP |
| Parametros totales | 35.000 millones (según nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), INT8 (densas y cabeza de salida), FP8 E4M3 (hyper-connections), IQ4_NL + Q8_0 (PLE), BF16 (escalas) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete único); también disponibles GGUF y MLX 4-bit en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. Sobre él se aplicó la LoRA Pi-Agent de 0xSero (revisión `08c9142`), que según la model card toca 310 sitios de proyección densa, y posteriormente una fusión híbrida "uncensored" v4.2 que combina `yanauto v2 ×0.45` y `OS-Software Heretic-v3 ×1.00`, con 44 sitios de edición densa.

La conversión a `.basalt` se realizó con el flujo oficial de cuatro pasos `tools/convert/convert.py` de Basalt, partiendo de un checkpoint fusionado en FP32 y luego BF16. Los expertos enrutados se cuantizan a NVFP4 (E2M1 con escalas UE4M3 por cada 16 valores y cola FP32), seleccionando las escalas UE4M3 por mínimos cuadrados en lugar de usar estadísticas de calibración Hessian de vLLM. Las proyecciones densas y la cabeza de salida se mantienen en INT8 con escalas FP32, las hyper-connections en FP8 E4M3 con escala BF16 por fila, y la tabla PLE en IQ4_NL con embeddings de tokens en Q8_0. El paquete incluye además dos drafters especulativos: DFlash 2 (bloques de drafting) y MTP, ambos embebidos en el mismo fichero.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el proceso de ajuste.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Capacidades de agente y razonamiento multi-paso (el ajuste se denomina Pi-Agent y el tag `harness-adapter` sugiere adaptación a arneses de agentes).
- Tool calling / function calling: no confirmado explícitamente en la model card, aunque el perfil de agente lo sugiere.
- Visión: la torre de visión (`vision/mmproj`) se preserva intacta del modelo base Qwen/Qwen4-35B-A3B.
- Decodificación especulativa nativa mediante DFlash 2 y MTP integrados en el paquete.
- Modo "uncensored/abliterated": el ajuste elimina o reduce los rechazos del modelo base, orientado a casos de uso sin filtros de contenido.
- Capacidades de código y matemáticas: no detalladas en la información disponible.

## Casos de uso

- Agentes autónomos en producción sobre Blackwell: el paquete incluye DFlash 2 y MTP, lo que permite servir el modelo con decodificación especulativa en un único fichero `.basalt` y reducir la latencia por token en flujos de agente multi-paso.
- Asistentes de programación sin filtros de contenido: el ajuste uncensored evita rechazos en tareas de seguridad ofensiva, análisis de malware o generación de exploits en entornos controlados de investigación.
- Procesamiento de documentos con visión: la torre de visión preservada permite tareas de OCR, comprensión de capturas o extracción de información de imágenes junto con texto en inglés y chino.
- Atención al cliente en inglés y chino: el modelo base soporta ambos idiomas y el MoE de 3.000 millones activos mantiene coste de inferencia bajo para conversaciones multi-turno (longitud de contexto no confirmada).
- Evaluación de modelos y benchmarks de refusal: el propio autor publica benchmarks de rechazo juzgados por LLM (243 ítems), por lo que el modelo sirve como referencia para estudiar el efecto de ediciones abliterated.
- Despliegue en estaciones de trabajo con RTX 50 series: el empaquetado NVFP4 de 32,02 GiB está pensado para caber en VRAM Blackwell de 16 GB o más junto con RAM del sistema, según la model card.
- Investigación sobre cuantización de precisión mixta: el paquete documenta la receta exacta (NVFP4 + INT8 + FP8 + IQ4_NL) y puede usarse para reproducir o comparar esquemas de cuantización.

## Benchmarks y rendimiento

La model card menciona resultados de benchmarks en GGUF (no en este paquete NVFP4) publicados en el repositorio de GitHub del autor:

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA-Diamond (2 semillas) | 82,58 % / 83,84 % | Recheck a 110K, sobre variante GGUF |
| BFCL v3 | no disponible | Mencionado sin cifra |
| HumanEval+ | no disponible | Mencionado sin cifra |
| Benchmarks de rechazo (243 ítems, juez LLM) | no disponible | Mencionado sin cifra |

No se han publicado resultados de benchmarks específicos para el paquete NVFP4 `.basalt` en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero `.basalt` ocupa 32,02 GiB; la model card indica que el paquete está pensado para GPUs Blackwell con 16 GB o más de VRAM más RAM del sistema (la tabla PLE en IQ4_NL y los expertos NVFP4 permiten ese reparto).
- GPU recomendadas: NVIDIA Blackwell (RTX 50 series y superiores); el motor Basalt está orientado a estas arquitecturas.
- Compatibilidad con GPU consumer: sí, en RTX 50 series Blackwell; no se indica soporte para RTX 40 series u otras arquitecturas en este formato.
- Opciones de despliegue: Basalt (`basalt serve`); para otras plataformas el autor publica variantes GGUF (llama.cpp, Strata, Ollama, LM Studio) y MLX 4-bit (Apple Silicon).
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash 2 y MTP debería reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Pi-Agent v4 Basalt NVFP4 (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | `.basalt` | Ajuste uncensored, visión, DFlash 2 + MTP |
| Qwen4-35B-A3B Pi-Agent v4 Mixed GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (IQ3_S a Q6_K) | Misma base y ajuste, para llama.cpp/Ollama |
| Qwen4-35B-A3B Pi-Agent v4 Standard MLX 4-bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX 4-bit | Misma base y ajuste, para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Sin ajuste Pi-Agent ni ediciones uncensored |

Los tres primeros son variantes del mismo modelo en distintos formatos; el cuarto es el modelo base sin ajuste.

## Limitaciones y advertencias

- El ajuste "abliterated/uncensored" reduce los rechazos del modelo base: no es adecuado para aplicaciones donde se requiera moderación de contenido por defecto.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo base es un LLM de 35B con 3B activos, con las limitaciones típicas de un MoE de ese tamaño.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en ventanas largas sin verificación.
- El formato `.basalt` está atado al motor Basalt y a GPUs Blackwell; fuera de ese entorno hay que recurrir a las variantes GGUF o MLX.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- La model card advierte de que el paquete Standard NVFP4 aún no está subido; solo está disponible la variante v4.2-Uncensored.
- Licencia Apache 2.0 permite uso comercial, pero las ediciones uncensored pueden entrar en conflicto con políticas de proveedores o requisitos regulatorios del despliegue.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt
- Variante GGUF: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Variante MLX 4-bit: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit
- Repositorio GitHub con benchmarks y recetas: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Motor Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent: https://huggingface.co/0xSero/Qwen4-35B-A3B-Pi-Agent-LoRA
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Fuente uncensored yanauto: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Fuente uncensored OS-Software: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
