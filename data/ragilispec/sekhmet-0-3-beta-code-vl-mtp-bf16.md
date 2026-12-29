# ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16

## Resumen

Sekhmet-0.3-beta-Code-VL-MTP-BF16 es un ajuste fino multimodal orientado a generación de código del modelo base `ornith-ai/Ornith-1.5-9B`, creado por el usuario `ragilispec`. Emplea una arquitectura Qwen3.5 híbrida (atención lineal Gated DeltaNet combinada con capas de atención estándar y componentes de múltiples tokens de predicción, MTP) y cuenta con 9.653.104.368 parámetros totales distribuidos en 775 tensores: 427 de texto, 333 de imagen y 15 de MTP nativo.

El modelo está pensado como padre del adaptador `Sekhmet-0.4-beta-LoRA` y como checkpoint autónomo en BF16 (safetensors, 18,00 GiB repartidos en cuatro ficheros). Se entrenó mediante Rejection Fine-Tuning sobre respuestas que superan pruebas de ejecución, con tres semillas independientes cuyos deltas se promedian y se combinan con un delta de dominio especializado. El resultado, medido en Q8_0 según la model card, mejora al base en GenCode (58 a 66 sobre 100), GSM8K (84,91 % a 91,13 %), MMLU-Pro CS (68,54 % a 74,39 %) e IFEval (67,84 % a 70,61 %).

Su relevancia radica en que integra visión, tool calling XML y predicción ortogonal de múltiples tokens en un único checkpoint de 9B utilizable en GPU de 16 GB con cuantización Q8_0 en llama.cpp, lo que reduce la barrera de despliegue para tareas de asistencia al código con soporte de imagen. La licencia es propietaria (`ornith-openfrontier-beta-notice`) y el soporte idiomático declarado es japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida (atención lineal Gated DeltaNet + atención estándar) con cabeceado multimodal y MTP nativo |
| Parametros totales | 9.653.104.368 (775 tensores: 427 texto, 333 imagen, 15 MTP) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); Q8_0 y F16 documentados en la model card para conversiones GGUF |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | `ornith-openfrontier-beta-notice` (propietaria, etiqueta `other`) |
| Formato de pesos | safetensors (4 ficheros), GGUF (equivalente en `Sekhmet-0.3-beta-Code-GGUF` y en la familia 0.3/0.4) |

Otras especificaciones destacables: pipeline `image-text-to-text`, librería `transformers`, plantilla de chat `chat_template.jinja`, procesador multimodal con ficheros de preprocesado de vídeo e imagen, y pesos compatibles con conversión a MLX mediante `mlx_vlm.convert`.

## Arquitectura y entrenamiento

La arquitectura es la de `qwen3_5` con atención híbrida: intercala capas de atención lineal Gated DeltaNet (en concreto los módulos `linear_attn.in_proj_qkv` y `linear_attn.out_proj`, cuyos cabezales V se reordenan en las versiones GGUF para alinear el layout) con capas de atención densa convencional. Sobre esta base se añaden 333 tensores de proyección visual y 15 tensores de MTP nativo (multi-token prediction), preservados intactos durante el ajuste fino. El checkpoint almacena todos los pesos en BF16.

El entrenamiento sigue un procedimiento en fases documentado en la model card:

1. Rejection Fine-Tuning (P325a) sobre respuestas que superan pruebas de ejecución de código, con tres semillas independientes (s42, s43, s44).
2. Ajuste fino de dominio (P295a-s42) que actúa como delta especializado.
3. Combinación FP32 de los deltas con la fórmula `ΔW = α × ΔW(P295a-s42) + β × mean(ΔW(P325a seeds))`, con α = 0,3 y β = 1,0 para la variante Code (frente a α = 0,7 y β = 1,5 para Unified).

Las fases posteriores descritas en la model card (ampliación de LoRA de r=8 a r=32 sobre 168 proyecciones lineales, incluyendo MLP; preferencia con SimPO β=2,0 y γ=0,5; SFT supervisado con 154 pares profesor-alumno) caracterizan la evolución hacia 0.4-beta y no el checkpoint actual. El checkpoint publicado corresponde a la fase de tres semillas con MTP nativo y proyecciones visuales intactas.

## Capacidades

- Generación de código en C++17 y Python, con énfasis en corrección sintáctica (0 errores de formato en la evaluación C++17 con 24/40 aciertos).
- Razonamiento matemático, medido en GSM8K con 91,13 % sobre N=1.319.
- Conocimiento de ciencias de la computación (MMLU-Pro CS con 74,39 % sobre N=410).
- Seguimiento de instrucciones estrictas (IFEval con 70,61 % en N=541).
- Comprensión de imagen: la model card reporta 3/4 aciertos en problemas visuales con cuantización Q8_0 y proyector F16.
- Tool calling en formato XML: 6/6 argumentos coincidentes en intención semántica.
- Predicción de múltiples tokens (Native MTP), lo que habilita decodificación especulativa.
- Conversación multi-turno con plantilla de chat propia.
- Soporte declarado de japonés e inglés.

## Casos de uso

- Asistencia de programación C++17 en producción: el modelo fue ajustado específicamente con respuestas que superan pruebas de ejecución en C++17 (24/40 aciertos, 0 errores de formato), lo que lo hace adecuado para completar código de sistemas con requisitos sintácticos estrictos sin que el consumidor tenga que validar el formato de salida.
- Generación y reparación de scripts Python en pipelines de CI/CD: con 44 pares de entrenamiento en Python y soporte de tool calling XML, puede integrarse como agente que ejecuta y corrige scripts a partir de mensajes estructurados.
- Automatización de tareas con reasoning matemático: con un 91,13 % en GSM8K, sirve como motor de cálculo simbólico y numérico en asistentes de contabilidad, finanzas cuantitativas o problemas académicos de paso a paso.
- Análisis de diagramas y capturas técnicas: con 333 tensores de proyección visual y 3/4 aciertos en problemas de imagen, es viable para extraer información de diagramas de arquitectura, UML o trazas de error en pantalla.
- Agentes de automatización con múltiples pasos: la combinación de tool calling XML, decodificación especulativa mediante MTP y plantilla de chat permite orquestar cadenas de llamadas a herramientas donde la latencia importa.
- Asistente bilingüe japonés-inglés para soporte técnico: los dos únicos idiomas declarados cubren contextos de desarrollo mixtos, y el modelo puede mantener conversaciones técnicas en ambos sin cambio de peso.
- Generación de código embebido con restricciones de memoria: el tamaño de 9B en Q8_0 permite desplegarlo en una GPU de 16 GB, escenario habitual del autor en el showcase con llama.cpp.

## Benchmarks y rendimiento

Datos reportados en la model card, medidos en Q8_0 frente al modelo base `ornith-ai/Ornith-1.5-9B` (BF16 no medido):

| Benchmark | N | Ornith-1.5-9B | Sekhmet-0.3-beta-Code | Diferencia |
|---|---:|---:|---:|---:|
| GenCode (interno) | 100 ítems | 58/100 | 66/100 | +8 |
| GenCode C++17 | 40 ítems | 21/40 | 24/40 | +3 |
| GSM8K | 1.319 | 84,91 % | 91,13 % | +6,22 pp |
| MMLU-Pro CS | 410 | 68,54 % | 74,39 % | +5,85 pp |
| IFEval (estricto) | 541 | 67,84 % | 70,61 % | +2,77 pp |
| Problemas de imagen | 4 | No disponible | 3/4 | — |
| XML tool call (semántica) | 6 | No disponible | 6/6 | — |

No se han publicado resultados de benchmarks en BF16 para este checkpoint. En evaluaciones intermedias (no comparables con el resultado final) la model card cita GSM8K de 78,00 % y 91,00 % sobre subconjuntos reducidos con distintas condiciones de evaluación; esas cifras no son extrapolables al checkpoint publicado.

## Requisitos de hardware

- VRAM en BF16: pesos de 18,00 GiB, más KV cache y memoria de trabajo. No cabe en GPU de consumo de menos de 24 GB sin offloading.
- VRAM en Q8_0: aproximadamente 11-12 GiB de pesos; cabe con margen en una RTX 4090 (24 GB), RTX 5090 (32 GB), L40S (48 GB) y A100/H100 (40/80 GB).
- GPU de consumo: cabe en RTX 4090 y GPUs de 24 GB en Q8_0; requiere offload a CPU en GPU de 16 GB si se usa BF16 o F16 (el autor menciona ejecución en 16 GB con llama.cpp).
- Opciones de despliegue documentadas: `vllm serve . --served-model-name sekhmet`, carga directa con `transformers` (`AutoProcessor` + `Qwen3_5ForConditionalGeneration`), conversión a MLX con `python -m mlx_vlm.convert --hf-path . --mlx-path ../sekhmet-mlx` y, para cuantización Q8_0/F16, los ficheros GGUF de la familia (`Sekhmet-0.3-beta-Code-GGUF`, `Sekhmet-0.3-beta-Unified-GGUF`).
- Latencia y throughput: no disponibles. La MTP nativa (15 tensores) habilita decodificación especulativa y debería mejorar el throughput en generación multi-token, pero no se reportan cifras concretas.
- Requisitos adicionales: versión de `transformers` compatible con Qwen3.5 (`Qwen3_5ForConditionalGeneration`); KV cache con arquitectura híbrida (Gated DeltaNet) puede tener comportamiento de memoria distinto al de atención densa pura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Visión | MTP | Disponibilidad |
|---|---|---:|---|---|---|---|
| Sekhmet-0.3-beta-Code-VL-MTP-BF16 | 9,65 B | No disponible | `ornith-openfrontier-beta-notice` | Sí | Sí | Hugging Face, repo safetensors 18 GiB |
| Ornith-1.5-9B (base) | 9 B | No disponible | No disponible en la información | No disponible | No disponible | Hugging Face |
| Sekhmet-0.3-beta-Unified-VL-MTP-BF16 | 9 B | No disponible | `ornith-openfrontier-beta-notice` | Sí | Sí | Hugging Face, repo 18 GiB |
| Sekhmet-0.4-beta-Code-GGUF | 9 B (Q8_0) | No disponible | `ornith-openfrontier-beta-notice` | Sí (GGUF F16) | Sí (`blk.32.nextn.*`) | Hugging Face, repo 9,97 GiB |

No hay modelos alternativos de terceros con datos en la información proporcionada. Los tres comparables son variantes del mismo linaje; el presente es el checkpoint BF16 de tres semillas, mientras que 0.3-beta-Unified añade cinco semillas y 0.4-beta-Code aplica el LoRA posterior sobre el padre actual.

## Limitaciones y advertencias

- Checkpoint `beta`: la información describe mejoras en fase beta, sin evaluación de robustez a largo plazo ni pruebas adversariales.
- Licencia propietaria `ornith-openfrontier-beta-notice`: no es Apache 2.0 ni MIT; es necesario revisar el fichero `LICENSE` antes de uso comercial, y se adivina un régimen de permiso de uso más que de redistribución libre.
- Idiomas soportados declarados: solo inglés y japonés; no hay evidencia de calidad en castellano ni otros idiomas.
- Unidades numéricas de rendimiento medidas en Q8_0, no en BF16: la deployment en BF16 puede comportarse de manera distinta; la model card reconoce explícitamente que el rendimiento en BF16 está "sin medir".
- Riesgo de alucinación: no se han publicado tasas de alucinación en texto o código; con un modelo de 9B es esperable, en tareas de código, la generación de APIs o firmas inexistentes.
- El procedimiento de ajuste depende de pruebas de ejecución, lo que puede sesgar el comportamiento hacia problemas con solución verificable y degradar tareas sin oráculo de ejecución.
- En la evolución 0.3 a 0.4 la model card documenta que la combinación 2:1 "acertó 24/24 y un problema nuevo" pero "perdió un problema de Python", indicando que el ajuste fino puede degradar capacidades previamente adquiridas.
- El repo no incluye el GGUF `Sekhmet-0.3-Code-Q8_0.gguf` sin modificar (SHA-256 `bf06e997`), que la model card identifica como necesario para reproducir las recetas; hay que obtenerlo de un repo separado.
- No se ha publicado la longitud de contexto efectiva; con arquitectura híbrida Gated DeltaNet, el comportamiento a contextos largos no está documentado.
- El modelo se publicó el 2026-12-29 con 0 descargas y 0 likes, sin evidencia de comunidad ni de validación independiente.
- El pipeline `image-text-to-text` en `transformers` requiere versión compatible con Qwen3.5; versiones anteriores fallarán al cargar `Qwen3_5ForConditionalGeneration`.
- El modelo base `ornith-ai/Ornith-1.5-9B` no tiene licencia explícita documentada en la información, y la cadena de derivaciones debe cumplirse para el uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante LoRA: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-LoRA
- Variante GGUF de código: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-Code-GGUF
- Variante GGUF unificada: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Unified-GGUF
- Variante BF16 unificada: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Unified-VL-MTP-BF16
- Fichero LICENSE del repositorio: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16/blob/main/LICENSE
- Fichero de configuracion: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16/blob/main/config.json
