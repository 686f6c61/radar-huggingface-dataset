# RandyTW/Qwen4-35B-A3B-UD3.5-Abliterated-IQ4R-V4-DF2

## Resumen
Qwen4-35B-A3B-UD3.5-Abliterated-IQ4R-V4-DF2 es una build no oficial de Qwen4-35B-A3B, un modelo MoE multimodal (image-text-to-text) de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token. La publica el usuario RandyTW en Hugging Face en un único contenedor Radiance (`.rad`) de 43,20 GiB (46.388.150.272 bytes), que agrupa el trunk, los expertos enrutados, la tabla PLE n-gram, la torre de visión original y un drafter DFlash2 de RadixArk para decodificación especulativa.

La particularidad de esta ficha es que integra la abliteración P3 de SC117 (un LoRA de rango 2 aplicado sobre 78 pares A/B de los pesos del residual stream en las capas 8–33) y una cuantización GPTQ trellis propia de Radiance, IQR-V4, con anchos de 4, 5 y 6 bits fijados por capa según el plan de bits de Unsloth UD v3.5 `UD-Q4_K_XL`. El trunk se almacena en int8 y la tabla PLE en FP8 E4M3. No se usan pesos cuantizados de Unsloth ni de SC117: los pesos base son los BF16 oficiales de Qwen/Qwen4-35B-A3B y el LoRA de abliteración se fusiona una sola vez en tiempo de conversión.

Es relevante ahora porque combina tres tendencias de 2026: cuantización de precisión mixta agresiva sobre expertos MoE, eliminación de rechazos (uncensored) mediante abliteración de bajo rango y despliegue con decodificación especulativa nativa en el mismo contenedor. La licencia es Apache-2.0. El repo no registra descargas ni likes en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con atención lineal (SSM/linear-attention, módulo `ssm_out`), torre de visión y tabla PLE n-gram |
| Parámetros totales | 35B (Qwen4-35B-A3B) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQR-V4 GPTQ trellis (4, 5 y 6 bits por capa en expertos enrutados), trunk int8, tabla PLE FP8 E4M3 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance container (`.rad`), un solo archivo de 43,20 GiB; base en BF16 safetensors |

## Arquitectura y entrenamiento
El modelo base es un transformer Mixture-of-Experts de Qwen con 35B parámetros totales y 3B activos, que incorpora capas de atención lineal (SSM) además de atención estándar, una torre de visión para entrada image-text-to-text y una tabla PLE n-gram (probablemente un módulo de n-gramas con embedding learnable) almacenada en FP8 E4M3. El proceso de construcción de esta build se documenta paso a paso: primero se convierte el LoRA GGUF de SC117 a un adaptador PEFT (78 pares A/B, alpha 2, rango 2, escala 1), se reordena el `ssm_out` de orden GGUF a orden de columnas de Hugging Face y se fusiona una sola vez sobre los pesos BF16 oficiales; los expertos enrutados usan el layout apilado `[E·r, K]` / `[N, E·r]`.

La calibración se realizó en dominio BF16 sobre el modelo ya abliterado, con matrices Gram GPTQ registradas por `qwen4_35b_calibrate.py` (loader modificado con memory-map) sobre 16.384 tokens de HuggingFaceH4/no_robots, 64 conversaciones de 256 tokens. 489 expertos dispusieron de Gram propia para la down-projection; el resto usó la Gram agrupada de su capa. La cuantización emplea el cuantizador trellis GPTQ de Radiance (`tcq_code=mad`, rotación FWHT-128, act-order) y cada experto se ajustó contra su Gram sin caer a round-to-nearest. El contenedor final contiene 21.685 pesos y 43,11 GiB de datos de peso, incluido el drafter DFlash2. El modelo base no documenta en esta ficha datos de entrenamiento (tokens, composición del dataset, RLHF/DPO).

## Capacidades
- Generación de texto en inglés y chino.
- Comprensión de imágenes y texto multimodal (pipeline image-text-to-text, torre de visión original intacta).
- Razonamiento multi-step y conversación multi-turno.
- Razonamiento sobre código y matemáticas (capacidad esperada del base Qwen4-35B-A3B, no documentada en la model card).
- Comportamiento "uncensored" por la abliteración P3 de SC117, orientado a eliminar rechazos en temas sensibles.
- Decodificación especulativa nativa mediante el drafter DFlash2 de RadixArk incluido en el contenedor.
- Optimizado para GPU RDNA3 (tag `rdna3`, literatura de Radiance) y con etiquetas `qwen4`, `moe`, `vision`, `iq4r-v4`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Audio: no disponible.

## Casos de uso
- Asistente multimodal en producción: el modelo acepta imágenes y texto (pipeline image-text-to-text) y puede atender consultas que mezclan capturas, diagramas o fotografías con instrucciones en inglés o chino, gracias a la torre de visión preservada íntegra.
- Despliegue en GPU consumer de gama alta: con 43,20 GiB de contenedor cuantizado a 4/5/6 bits en expertos y trunk int8, cabe en tarjetas de 48 GB y, según la cuantización de activaciones, en GPUs consumer como RTX 6000 Ada o Radeon RX 7900 XTX (RDNA3 está explícitamente soportado por el runtime Radiance).
- Inferencia de baja latencia con decodificación especulativa: el drafter DFlash2 va incluido en el mismo archivo `.rad`, de modo que pipelines de autocompletado o generación interactiva pueden aprovechar velocidad especulativa sin descargar un segundo modelo.
- Agentes de visión sobre documentos técnicos: para tareas de extracción de información de capturas, planos o páginas escaneadas en un pipeline interno, el modelo puede consumir imagen + prompt y devolver texto estructurado en inglés o chino.
- Investigación sobre abliteración y seguridad en modelos MoE: al ser un único contenedor que combina abliteración P3, cuantización IQR-V4 y drafter en un solo artefacto con SHA-256 verificable, es un objeto de estudio reproducible para medir efectos de la abliteración sobre benchmarks y rechazos.
- Base para fine-tuning y destilación en entornos con licencia Apache-2.0: la licencia permisiva permite derivados comerciales, y el formato Radiance se puede usar como punto de partida para conversiones a GGUF/GGUF I-quants mediante las herramientas de Radiance.
- Servicio de chat conversacional en chino e inglés con requisitos de bajos rechazos: el modelo "uncensored" es adecuado para dominios legítimos donde los modelos alineados rechazan peticiones válidas (ficción, redacción creativa, seguridad ofensiva autorizada), aunque requiere filtros de contenido propios en el pipeline.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente compara el plan de bits por capa con Unsloth UD v3.5 `UD-Q4_K_XL` (gate/up de expertos en 4/5 bits, down en 5/6 bits), sin cifras de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware
- VRAM estimada para inferencia: 43,20 GiB de pesos (43,11 GiB de datos de peso) más overhead de activaciones y KV cache; reservar al menos 48 GB de VRAM para una ventana de contexto moderada.
- GPU recomendadas: tarjetas de 48 GB o más (A6000, L40S, A100 80 GB, H100 80 GB) para holgura; en consumer, RTX 6000 Ada (48 GB) o Radeon RX 7900 XTX (24 GB) no son suficientes para el contenedor completo —sería necesaria una cuantización adicional a ~4 bits totales o descarga parcial de capas.
- ¿Cabe en consumer GPU? No en el formato `.rad` actual (43,20 GiB). Sí sería posible si se convierte a GGUF Q4 y se reparte entre 2 × 24 GB o se usa una GPU de 48 GB.
- Opciones de despliegue: Radiance 2.13.0 (runtime nativo del formato, con soporte explícito de RDNA3), conversión a GGUF mediante `rad-convert` para usar llama.cpp, Ollama, vLLM o TGI. La model card no documenta soporte directo de llama.cpp/vLLM sobre `.rad`.
- Latencia y throughput: no disponibles. La decodificación especulativa con DFlash2 debería mejorar la latencia por token frente a decodificación auto-regresiva pura, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandyTW/Qwen4-35B-A3B-UD3.5-Abliterated-IQ4R-V4-DF2 | 35B totales / 3B activos | no disponible | IQR-V4 (4/5/6 bits), trunk int8, PLE FP8 | Apache-2.0 | Hugging Face, contenedor `.rad` 43,20 GiB |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | GGUF UD (Unsloth) + LoRA P3 F16 | Apache-2.0 | Hugging Face; release oficial de abliteración |
| Unsloth/Qwen4-35B-A3B-GGUF (UD v3.5 Q4_K_XL) | 35B totales / 3B activos | no disponible | GGUF K-quants Q4_K_XL | Apache-2.0 | Hugging Face; cuantización oficial no abliterada |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 safetensors | Apache-2.0 | Hugging Face; pesos base oficiales |

La build de RandyTW no es un release oficial de SC117 ni de Unsloth: usa los mismos pesos base Qwen y la abliteración P3 de SC117, pero sustituye la cuantización GGUF K-quant de Unsloth por códigos IQR-V4 y añade el drafter DFlash2 en el mismo contenedor.

## Limitaciones y advertencias
- Comportamiento "aucensored" por diseño: la abliteración P3 elimina parte de los mecanismos de rechazo, lo que implica mayor riesgo de generar contenido sensible o inapropiado; no es adecuada para despliegues externos sin filtros propios.
- La abliteración puede degradar tareas que dependen del alineamiento (seguimiento de instrucciones estrictas, negativas de seguridad, formatos estructurados).
- Riesgo de alucinación propio de modelos de 3B parámetros activos: la ventana de contexto efectiva y la precisión en datos factuales no están verificadas en esta build.
- Solo idiomas inglés y chino; no hay cobertura explícita del español ni de otros europeos.
- La cuantización IQR-V4 es una técnica propietaria de Radiance con runtime propio; el contenedor `.rad` no es compatible con llama.cpp, vLLM ni Ollama sin conversión previa.
- La calibración se hizo con solo 16.384 tokens de `no_robots` en 64 conversaciones: es un corpus pequeño que puede dejar deriva en dominios técnicos (código, matemáticas, chino).
- Los expertos enrutados usan mezcla de 4, 5 y 6 bits: no se garantiza que la precisión resultante iguale a la del BF16 original.
- No hay benchmarks publicados: es arriesgado desplegarla en producción sin evaluaciones propias.
- La licencia Apache-2.0 es permisiva (uso comercial permitido), pero no debe confundirse con un soporte o respaldo oficial de Qwen, Unsloth, SC117, RadixArk o los autores de Radiance.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de comunidad que valide la build.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RandyTW/Qwen4-35B-A3B-UD3.5-Abliterated-IQ4R-V4-DF2
- Pesos base oficiales: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA / abliteración de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- LoRA P3 F16 directo: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime y conversor Radiance: https://codeberg.org/StillDeadcode/radiance
- Dataset de calibración (HuggingFaceH4/no_robots): https://huggingface.co/datasets/HuggingFaceH4/no_robots
