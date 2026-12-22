# tak633b/qwen3.5-4b-inkling-kd-gguf

## Resumen

Qwen3.5-4B InklingKD v2 es un fine-tune experimental del modelo Qwen/Qwen3.5-4B, publicado por el usuario tak633b en Hugging Face. Se trata de una destilación a nivel de secuencia (teacher: Inkling-2-Mini; student: Qwen3.5-4B) mediante LoRA, fusionada de vuelta a BF16 y cuantizada a Q4_K_M en formato GGUF. El objetivo declarado es ofrecer inferencia práctica en japonés sobre portátiles Windows de 16 GB de RAM en modo CPU-only con llama.cpp sin modificaciones.

El modelo hereda del base la arquitectura multimodal image-text-to-text y un total de 4.205.751.296 parámetros. La especialización se centra en respuestas densas en japonés con cumplimiento estricto de formato y en evitar trazas de razonamiento en inglés (modo Think=OFF mediante `--reasoning-budget 0`). Se distribuye con licencia Apache 2.0 y scripts de arranque para Windows.

Su relevancia actual radica en que demuestra que un ajuste LoRA pequeño (2.061 pares de conversación japonés/código más 300 pasajes de Wikipedia en japonés como anclaje anti-olvido) puede mejorar de forma medible el cumplimiento de formato y la eficiencia de tokens sin degradar la perplejidad en Wikipedia (11,72 → 11,74).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de Qwen/Qwen3.5-4B; incluye tensores SSM (`ssm_alpha`/`ssm_beta`) según llama.cpp b8880 |
| Parametros totales | 4.205.751.296 (4,21 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (2,57 GiB); pesos base en BF16 antes de cuantizar |
| Idiomas soportados | ja, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (426 tensores, exportado con llama.cpp b8880) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en BF16 y aplica un LoRA de rango 16, alpha 32 y dropout 0,05 sobre las capas lineales de `language_model`, dejando intacta la torre de visión. El entrenamiento SFT se realizó en dos etapas en BF16 sobre una NVIDIA L4, con una evolución de `val_loss` de 1,1207 → 0,8313 → 0,8209. Posteriormente se fusionó a BF16 y se cuantizó a Q4_K_M con llama.cpp b8880.

El dataset de destilación consta de 2.061 pares de conversación japonés/código/instrucción generados por el teacher Inkling-2-Mini (con `reasoning_effort=low` y solo contenido de respuesta, sin trazas de pensamiento en inglés ni fugas de CJK no japonés), repartidos en seis categorías: explicación, resumen/redacción empresarial, extracción factual, lógica/matemáticas, programación y restricciones estrictas de formato. Se añadieron 300 pasajes de Wikipedia en japonés como anclaje anti-olvido, disjuntos de los conjuntos de evaluación. La destilación es a nivel de secuencia.

## Capacidades

- Generación de texto conversacional en japonés e inglés con alta densidad de información.
- Cumplimiento estricto de formatos (JSON y restricciones de formato): 8/9 en la categoría f frente a 2/9 del base.
- Razonamiento lógico y matemático básico (4/5 en categoría d).
- Programación y respuesta a instrucciones de código en japonés.
- Extracción factual y resumen/redacción empresarial.
- Capacidad multimodal heredada del base (pipeline image-text-to-text), aunque la torre de visión no fue ajustada.
- Modo Think=OFF recomendado (`--reasoning-budget 0`) para evitar trazas de razonamiento en inglés.
- Compatible con la API OpenAI de llama-server (`/v1/chat/completions`).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de agente multi-paso: no disponible explícitamente.

## Casos de uso

- Asistente conversacional en japonés sobre portátil Windows de 16 GB en CPU-only: el GGUF Q4_K_M ocupa 2,57 GiB y requiere ~3,2 GiB de RAM en funcionamiento, ejecutándose con llama.cpp sin kernels personalizados a ~11,7–14,6 t/s de decodificación en portátiles típicos.
- Generación de JSON y respuestas con formato estricto en pipelines locales: el modelo alcanza 8/9 en cumplimiento de formato frente a 2/9 del base, lo que lo hace adecuado para extracción estructurada en japonés sin post-procesado pesado.
- Redacción y resumen empresarial en japonés: entrenado específicamente en la categoría de resumen/redacción empresarial, con respuestas densas y menor consumo de tokens (182 tokens de media frente a 301 del base).
- Extracción factual de documentos en japonés: la categoría de extracción factual forma parte del dataset de destilación, útil para consultas sobre textos locales.
- Prototipado de asistentes de código en japonés: la categoría de programación está cubierta y el modelo responde a instrucciones de código sin trazas en inglés cuando se usa Think=OFF.
- Evaluación e investigación de técnicas de destilación con LoRA y cuantización GGUF: el modelo documenta métricas de perplejidad en Wikipedia (11,72 → 11,74) y de velocidad en CPU y Metal, útil como referencia reproducible.
- Despliegue en entornos con restricciones de memoria: al caber en 3,2 GiB de RAM, es viable en portátiles modestos y contenedores pequeños donde modelos de 7 B no entran.

## Benchmarks y rendimiento

Evaluado con llama.cpp b8880, Q4_K_M, temp=0,0, Think=OFF, en Apple M5 Max (decodificación greedy).

| Metrica | Base Qwen3.5-4B | InklingKD v2 (este modelo) | Gemma-4-E4B-it |
|---|---|---|---|
| Parametros / tamano GGUF | 4,21 B / 2,71 GB | 4,21 B / 2,71 GB | 7,52 B / 4,96 GB |
| Velocidad CPU (`-ngl 0 -t 8`, pp2048 / tg128) | 85,2 / 35,0 t/s | 83,8 / 34,1 t/s | 72,5 / 31,5 t/s |
| Velocidad Metal (pp2048 / tg128) | 3349 / 123 t/s | 3025 / 106 t/s | 2424 / 103 t/s |
| JCommonsenseQA (100q) | 90,0 % | 93,0 % | 92,0 % |
| MGSM-ja (100q, Think=OFF) | 14,0 % | 18,0 % (+4,0 pt) | 24,0 % |
| Perplejidad Wikipedia (`val_jawiki20`, 20 artículos) | 11,72 | 11,74 (+0,17 %) | — |
| Completado práctico held-out (50q) | 31/50 (62 %) | 46/50 (92 %) | 33/50 (66 %) |
| Cumplimiento estricto de formato (cat f) | 2/9 (22 %) | 8/9 (89 %) | 5/9 (56 %) |
| Lógica y matemáticas (cat d) | 3/5 | 4/5 | 4/5 |
| Fugas de CJK no japonés (50q) | 1 | 0 | 0 |
| Tokens medios de salida / latencia (Metal) | 301 tok / 3,1 s | 182 tok / 2,0 s | 283 tok / 3,2 s |

Referencia de velocidad en CPU Windows: Intel Core i7-13700F (`-ngl 0 -t 16`, CPU-only) alcanza 19,47 t/s de decodificación (tg128) y 125,2 t/s de prefill (pp512). Un portátil Windows típico de 16 GB (60–75 % de ancho de banda de memoria) rinde ~11,7–14,6 t/s de decodificación.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~3,2 GiB de conjunto de trabajo en RAM con Q4_K_M (2,57 GiB de pesos).
- GPU recomendadas: no se especifican GPU concretas en la model card; el entrenamiento se hizo en NVIDIA L4 y las pruebas de velocidad en Apple M5 Max (Metal) y en CPU Intel Core i7-13700F.
- Cabe en GPU de consumo: no se indica explícitamente, pero por tamaño (2,57 GiB) es compatible con cualquier GPU con ≥4 GB de VRAM; no se dan cifras de rendimiento en GPU de consumo.
- Opciones de despliegue: llama.cpp b8880 o superior (requerido por los tensores `ssm_alpha`/`ssm_beta`); llama-server con API compatible OpenAI; scripts `.bat`/`.ps1` incluidos en `dist/` para Windows CPU-only.
- Latencia y throughput: en Metal, 3025 t/s de prefill y 106 t/s de decodificación; en CPU Intel i7-13700F, 125,2 t/s de prefill y 19,47 t/s de decodificación; en portátiles Windows de 16 GB, ~11,7–14,6 t/s de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InklingKD v2 (este modelo) | 4,21 B | no disponible (ejemplo `-c 8192`) | JCommonsenseQA 93 %, formato 8/9, MGSM-ja 18 % | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | 4,21 B | no disponible | JCommonsenseQA 90 %, formato 2/9, MGSM-ja 14 % | no disponible en la información | HF |
| Gemma-4-E4B-it | 7,52 B | no disponible | JCommonsenseQA 92 %, formato 5/9, MGSM-ja 24 % | no disponible en la información | no disponible en la información |

El modelo supera al base en todas las métricas prácticas (formato, completado, JCommonsenseQA, MGSM-ja) manteniendo la perplejidad en Wikipedia. Frente a Gemma-4-E4B-it, gana en cumplimiento de formato y completado pero pierde en MGSM-ja (18 % frente a 24 %) y es más pequeño (4,21 B frente a 7,52 B).

## Limitaciones y advertencias

- Requiere Think=OFF (`--reasoning-budget 0`): con el pensamiento activado por defecto, el modelo puede volver a trazas de razonamiento largas en inglés heredadas del base.
- Requiere llama.cpp b8880 o superior: los 426 tensores con `ssm_alpha`/`ssm_beta` separados hacen fallar versiones antiguas que esperan `ssm_ba` combinado.
- Build experimental: el autor lo declara como test build para investigación personal y pruebas locales en CPU, no para despliegue en producción.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se cuantifica en la model card; el modelo es un fine-tune de 4 B, por lo que la alucinación en dominios fuera del dataset de destilación debe considerarse probable.
- Limitaciones de idioma: entrenado específicamente para japonés e inglés; no se garantiza rendimiento en otros idiomas.
- La torre de visión no fue ajustada en el LoRA, por lo que el rendimiento multimodal puede no estar optimizado aunque el pipeline sea image-text-to-text.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y la falta de garantías del autor desaconsejan producción sin validación propia.
- No se dispone de datos de tool calling, agentes ni contexto máximo verificado más allá del ejemplo `-c 8192`.

## Enlaces

- Hugging Face: https://huggingface.co/tak633b/qwen3.5-4b-inkling-kd-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación Windows incluida en el repo: `dist/README-windows.md`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
