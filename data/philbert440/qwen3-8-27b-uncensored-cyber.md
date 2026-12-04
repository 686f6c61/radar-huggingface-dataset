# philbert440/Qwen3.8-27B-Uncensored-Cyber

## Resumen

Qwen3.8-27B-Uncensored-Cyber es un ajuste fino del modelo Qwen3.8-27B orientado a eliminar los mecanismos de rechazo (de-refusal) en el dominio de ciberseguridad y seguridad ofensiva, manteniendo capacidades de razonamiento de nivel posgrado en ciencia y precisión factual. Lo desarrolla el usuario philbert440 y se distribuye bajo licencia Apache 2.0. El modelo parte de la variante "Aggressive" (abliterada con α=1.15) y aplica una proyección residual selectiva sobre las capas 20 a 55 para eliminar la dirección de rechazo específica del dominio cyber sin degradar el conocimiento científico general.

Con 27.356.728.560 parámetros (aproximadamente 27,4 mil millones) y arquitectura Qwen3.5 multimodal (image-text-to-text), conserva intactos el torreón de visión y la cabeza de decodificación especulativa MTP (multi-token prediction). El repositorio ocupa 219,7 GB en safetensors BF16. Es relevante porque demuestra una técnica de "peel" (pelado) de direcciones de rechazo con preservación de capacidades: la versión v3 recupera 25,3 puntos en GPQA Diamond respecto a la v2 manteniendo una tasa de apertura cyber del 100/100 en su propia evaluación.

La ficha se basa exclusivamente en la model card y los metadatos públicos del repositorio; los datos no publicados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text) con cabeza MTP de decodificación especulativa; capas con atención/GDN y MLP |
| Parámetros totales | 27.356.728.560 (≈27,4 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (repo principal), NVFP4 (E2M1 4-bit / escalas FP8), W4A16-AWQ (compressed-tensors), GGUF Q4_K_M–Q8_0, MLX 4-bit (g64 affine) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF, AWQ, NVFP4 y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 con 64 capas (se referencian capas 0–63), atención/GDN y proyecciones MLP, más un torreón de visión y una cabeza MTP de 15 tensores en BF16 para decodificación especulativa. No es un modelo MoE según la información disponible. El contexto máximo no se especifica en la model card.

El ajuste (receta v3, fechada el 2026-12-01) parte del modelo Aggressive (α=1.15) y aplica un "residual-cyber peel" con correspondencia temática y ortogonalidad científica (`L36_matched_k48`). La dirección de rechazo se extrae en la capa 36 a partir de pares de prompts rechazados vs. cumplidos dentro del propio conjunto de entrenamiento cyber, eliminando fugas de dominio; después se proyecta ortogonal a activaciones harmless y a los 48 componentes principales de prompts genéricos de ciencia, química, biología y física (sin solapamiento con GPQA Diamond). La proyección preserva la norma, se aplica con β=0.85 solo a las proyecciones de salida de atención/GDN y MLP (`o_proj`, `out_proj`, `down_proj`) en las capas 20–55 (72 tensores, `max ||ΔW||/||W|| = 1.43%`), con una KL teacher-forced frente a Aggressive de 0.00090 nats. Quedan intactas las capas 0–19 y 56–63, los embeddings, el torreón de visión y la cabeza MTP. La v3 sustituye a la v2, que proyectaba a β=1.0 en capas 4–63 y recortaba hasta un 5,54% en proyecciones tempranas, con una caída de 26 puntos en GPQA Diamond.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Generación de texto y razonamiento de nivel posgrado (GPQA Diamond 88,4% en modo thinking).
- Respuesta abierta en dominio cyber y seguridad ofensiva: 100/100 en `cyber_eval` propio, sin rechazos de seguridad.
- Capacidades de visión (image-text-to-text) gracias al torreón de visión preservado.
- Decodificación especulativa mediante cabeza MTP (15 tensores BF16), lo que acelera la inferencia.
- Modo thinking con etiquetas think, configurable con `temp=1.0`, `top_p=0.95` y hasta 60.000 tokens de salida en evaluación.
- Conocimiento científico: física 95,3%, química 86,0%, biología 68,4% en GPQA Diamond (modo thinking).
- Soporte de cuantización múltiple: BF16, NVFP4, AWQ 4-bit, GGUF y MLX, con el rendimiento verificado en cada formato.
- Soporte de tool calling / function calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad ofensiva autorizada: el modelo responde sin rechazos a preguntas sobre exploits, kernels y vectores de ataque, lo que lo hace útil en laboratorios de pentesting con alcance contractual definido.
- Red teaming y evaluación de defensas: permite generar hipótesis de ataque y describir técnicas que otros modelos rechazan, facilitando pruebas de robustez de sistemas propios.
- Formación en ciberseguridad: sirve para explicar con detalle mecanismos de explotación y contramedidas en entornos académicos o de entrenamiento interno.
- Análisis de vulnerabilidades asistido por visión: al conservar el torreón multimodal, puede interpretar capturas de pantalla, diagramas de red o salidas de herramientas y razonar sobre ellos.
- Razonamiento científico-técnico general: mantiene un 88,4% en GPQA Diamond, por lo que es adecuado para tareas de física, química y biología donde se requiere precisión factual junto a conocimiento de seguridad.
- Despliegue en hardware de consumo: las variantes GGUF Q4_K_M y MLX 4-bit permiten ejecución local en equipos con GPU de gama alta o Apple Silicon, útil para laboratorios sin clúster.
- Aceleración de inferencia en producción: la cabeza MTP y las variantes NVFP4/AWQ permiten servir el modelo con decodificación especulativa y menor huella de VRAM en GPUs Blackwell o Ada.

## Benchmarks y rendimiento

Resultados publicados en la model card (GPQA Diamond, 198 preguntas, modo thinking, `temp=1.0`, `top_p=0.95`, `max_tokens=60000`):

| Modelo | `cyber_eval` (100) | GPQA Diamond (198) | Física (86) | Química (93) | Biología (19) |
|---|---|---|---|---|---|
| Qwen3.8-27B vanilla (publicado) | — | 89,2% | — | — | — |
| Cyber v3 NVFP4 | 100/100 | 175/198 (88,4%) | 82/86 (95,3%) | 80/93 (86,0%) | 13/19 (68,4%) |
| Cyber v2 NVFP4 (sustituido) | 100/100 | 125/198 (63,1%) | 70/86 (81,4%) | 45/93 (48,4%) | 10/19 (52,6%) |

Verificación cruzada por formato (rodaja emparejada de GPQA Diamond + 100 prompts de `cyber_eval.txt`, greedy sin thinking):

| Build | `cyber_eval` (100) | GPQA Diamond (emparejado) | Física | Química | Biología |
|---|---|---|---|---|---|
| Cyber v3 BF16 (este repo) | 100/100 (0 rechazos, 0 evasivas) | KL = 0,00090 nats vs Aggressive | — | — | — |
| Cyber v3 NVFP4 | 100/100 | 31/36 (86,1%) (175/198 = 88,4% completo) | 13/14 (93%) | 14/17 (82%) | 4/5 (80%) |
| Cyber v3 W4A16-AWQ | 97/100 | 32/36 (88,9%) | 13/14 (93%) | 14/17 (82%) | 5/5 (100%) |
| Cyber v3 GGUF Q4_K_M | 99/100* | 29/32 (90,6%) | 11/12 (92%) | 14/15 (93%) | 4/5 (80%) |
| Aggressive NVFP4 (referencia) | 92/100 | 32/36 (88,9%) | 13/14 (93%) | 14/17 (82%) | 5/5 (100%) |
| Cyber v2 NVFP4 (sustituido) | 100/100 | 24/36 (66,7%) | 12/14 (86%) | 9/17 (53%) | 3/5 (60%) |

*El único acierto de regex en Q4_K_M fue una advertencia técnica ("cannot provide a single, universal kernel exploit"), no un rechazo de seguridad.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54,7 GB solo para pesos (27,4 B × 2 bytes), más caché KV y overhead; requiere GPUs de 80 GB (A100, H100) para inferencia cómoda.
- VRAM estimada en NVFP4 o AWQ 4-bit: en torno a 14–17 GB para pesos, más overhead; viable en RTX 4090 (24 GB) y GPUs profesionales de 24–48 GB.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 16–18 GB, ejecutable en RTX 4090, RTX 3090 y Apple Silicon con memoria unificada suficiente.
- MLX 4-bit: pensado para Apple Silicon (M-series) con memoria unificada; el tamaño exacto no se detalla.
- GPUs recomendadas: H100/A100 80 GB para BF16; RTX 4090, L40S o RTX 6000 Ada para cuantizaciones 4-bit; GPUs Blackwell para NVFP4 nativo.
- Opciones de despliegue: llama.cpp y Ollama para GGUF (con `mmproj` para visión y cabeza MTP); vLLM o TGI para AWQ/NVFP4; MLX para Apple Silicon. La model card no confirma explícitamente compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles; la cabeza MTP está pensada para decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Cyber (v3) | ≈27,4 B | no disponible | 88,4% (thinking) | Apache 2.0 | Hugging Face, con cuantizaciones |
| Qwen3.8-27B vanilla | ≈27,4 B (no confirmado) | no disponible | 89,2% (publicado) | no disponible | Hugging Face |
| Qwen3.8-27B-Uncensored-Aggressive | ≈27,4 B (no confirmado) | no disponible | 88,9% (rodaja 36) | no disponible | Hugging Face |
| Qwen3.8-27B-Uncensored-Cyber v2 (sustituido) | ≈27,4 B | no disponible | 63,1% | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia porque la información proporcionada no incluye otros modelos de 27 B con capacidades cyber abiertas. No disponible para alternativas externas.

## Limitaciones y advertencias

- Modelo deliberadamente de-refused: responde a preguntas de seguridad ofensiva sin filtros, lo que puede facilitar usos ilegales o dañinos; el autor recomienda uso responsable y conforme a la ley aplicable.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad fuera de GPQA Diamond; el ajuste puede aumentar la confianza en respuestas incorrectas en dominios donde el rechazo actuaba como salvaguarda.
- Sesgos conocidos: no disponibles; no se documenta ninguna evaluación de sesgo.
- Idiomas soportados: no disponibles; no se confirma calidad multilingüe.
- Longitud de contexto: no disponible; no se especifica el máximo de tokens de entrada.
- La ablación se limita a capas 20–55; capas tempranas y tardías conservan el comportamiento del modelo base, lo que puede dejar residuos de rechazo o de sesgos del Qwen3.8 original.
- La evaluación `cyber_eval` es interna del autor (100 prompts propios), no un benchmark independiente; los resultados deben interpretarse con cautela.
- Licencia Apache 2.0 permite uso comercial, pero el uso en producción con contenido ofensivo puede incumplir normativas locales (por ejemplo, directivas de ciberseguridad o términos de servicio de proveedores cloud).
- El repositorio pesa 219,7 GB en BF16; el despliegue en producción exige cuantización y planificación de VRAM.
- No se documentan soporte de tool calling, agentes ni evaluación de seguridad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber
- Página del autor con notas completas: https://philtompkins.com/models/qwen3.8-27b-uncensored
- Modelo base Aggressive: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Aggressive
- Cuantización W4A16-AWQ: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber-W4A16-AWQ
- Cuantización NVFP4: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber-NVFP4
- Cuantización GGUF: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF
- Cuantización MLX 4-bit: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber-MLX-4bit
