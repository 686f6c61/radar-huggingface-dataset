# Shiftedx/Muse-Glimmer-1.5-30B-Thinkingless-QAD-INT4-Vision-MLX

## Resumen
Muse-Glimmer-1.5-30B-Thinkingless-QAD-INT4-Vision-MLX es una cuantización comunitaria en formato MLX de 4 bits del modelo Muse Glimmer 1.5 en su variante Thinkingless, publicada por el usuario Shiftedx. El modelo base, Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless, es una edición de rango 1 aplicada sobre 11 matrices de atención de Muse Glimmer 1.5 (atribuido a Meta) que reduce el número de tokens de razonamiento en los niveles de esfuerzo `high` y `xhigh` sin degradar la precisión. Esta ficha corresponde a la versión cuantizada a INT4 sobre los pesos QAD INT4 de Meta, con la torre de visión mantenida en BF16 y las 11 matrices editadas también en BF16 para preservar la edición.

El paquete está orientado a Apple Silicon (M4 Max, 64 GB) y se distribuye en MLX con un tamaño de repositorio de 19,1 GB. Su relevancia radica en que permite ejecutar localmente un modelo de 30B con visión y razonamiento en hardware de consumo de Apple, manteniendo la fidelidad de la edición Thinkingless frente al modelo BF16 de referencia (KL medio de 0,075) y reduciendo el consumo de tokens en problemas difíciles en torno a un 21 % según las mediciones del autor.

No se dispone de información detallada sobre la arquitectura interna, el número exacto de parámetros activos o el contexto máximo en la documentación proporcionada; los datos que figuran a continuación proceden exclusivamente de la model card y de los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer con torre de visión; detalles internos no especificados) |
| Parámetros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor indica que no se han probado contextos por encima de 45K tokens) |
| Tipos de cuantización | INT4 (QAD, pesos principales) + BF16 (torre de visión y 11 matrices de atención editadas) |
| Idiomas soportados | no disponible (la model card menciona evaluación multilingüe, sin listado de idiomas) |
| Licencia | apache-2.0 (con Muse Glimmer Usage Policy adicional) |
| Formato de pesos | MLX / safetensors |

## Arquitectura y entrenamiento
La model card no describe la arquitectura completa del modelo base. Se sabe que Muse Glimmer 1.5 incorpora una torre de visión (pipeline `image-text-to-text`) y que la variante Thinkingless consiste en una edición de rango 1 aplicada sobre 11 matrices de atención: `self_attn.o_proj` en las capas 3, 7, …, 39 y `self_attn.gate_proj` en la capa 51. Esta edición reduce la longitud de las cadenas de razonamiento en los niveles de esfuerzo `high` y `xhigh`.

La cuantización se construye a partir de los pesos QAD INT4 de Meta (publicados en Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX) y de la torre de visión BF16 de Meta. Todas las matrices son bit-idénticas a la fuente excepto las 11 editadas, que se almacenan en BF16 porque la edición es más pequeña que el error de redondeo de INT4: al redondearla sobre la rejilla de 4 bits solo se retenía entre el −65 % y el 48 % en las diez matrices `o_proj`, y se sobrepasaba hasta el 170 % en la `gate_proj`. En BF16 se conserva entre el 99,8 % y el 100 % de la edición con un coste adicional de unos 0,4 GB. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento en modo thinking, con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`); el autor recomienda `high` o `xhigh`.
- Comprensión de imágenes (image-text-to-text) mediante la torre de visión BF16 de Meta.
- Uso de herramientas (tool calling) y casos agénticos, evaluados en el conjunto Agent cases y en Shiftedx Bench.
- Copia exacta de documentos largos (probado en documentos de 4K a 16K tokens, 28/28).
- Capacidades multilingües evaluadas parcialmente (KL multilingüe de 0,104 frente al BF16 de referencia).
- Decodificación especulativa mediante el modelo borrador DFlash-2 INT4 de Meta en Splash.
- Razonamiento con menos tokens: en problemas difíciles, 139.491 tokens frente a 175.944 del Glimmer QAD INT4 estándar, con la misma puntuación (80/80).

## Casos de uso
- Asistente local en Mac con visión: ejecutar el modelo en Splash con `--reasoning-effort high` para tareas de preguntas y respuestas sobre imágenes y texto, aprovechando la torre de visión BF16 y el formato MLX optimizado para Apple Silicon.
- Razonamiento de problemas difíciles con presupuesto de tokens reducido: la variante Thinkingless mantiene la puntuación (80/80) usando un 21 % menos de tokens, adecuada para entornos donde el coste por consulta o la latencia importan.
- Flujos agénticos multi-paso: los casos agénticos (62/68 en dos rondas) y el soporte de tool calling permiten integrar el modelo en pipelines que encadenan llamadas a herramientas y decisiones.
- Procesamiento de documentos largos: la copia exacta de documentos de 4K a 16K tokens (28/28) lo hace útil para extracción y verificación de contenido en contratos, informes o expedientes.
- Toma de decisiones sobre órdenes de trabajo: el conjunto Work-order decisions (40/40) indica que puede emplearse en clasificación y enrutado de solicitudes operativas.
- Decodificación acelerada con borrador especulativo: usar DFlash-2 INT4 como draft model en Splash para reducir la latencia de generación en Apple Silicon.
- Evaluación y prototipado de cuantizaciones: los scripts incluidos (`build_thinkingless.py`, `glimmer_int4_to_mlx.py`, `vision_bf16.py`) y las mediciones (`kld.json`, `edit-retention.json`) permiten reproducir y auditar la cuantización.

## Benchmarks y rendimiento
Los resultados publicados por el autor comparan esta cuantización Thinkingless con el Glimmer QAD INT4 estándar, con las mismas preguntas, semillas y ajustes (effort `high`, temperature 0,6, top_p 0,95, top_k 64, Splash 1.9.2 con DFlash-2 INT4, M4 Max 64 GB). Todas las suites son propias del autor.

| Test | Thinkingless | Glimmer QAD INT4 estándar |
|---|---:|---:|
| Problemas de razonamiento difíciles, 2 rondas | 80/80 | 80/80 |
| Tokens usados en esos problemas | 139.491 | 175.944 |
| Casos agénticos, 2 rondas | 62/68 | 61/68 |
| Shiftedx Bench release (visión y herramientas), 2 rondas | 241/268 | 240/268 |
| Copia exacta de documentos de 4K–16K | 28/28 | 28/28 |
| Decisiones de órdenes de trabajo | 40/40 | 40/40 |
| Comprobaciones funcionales | 6/6 | 6/6 |
| Rechazos, dañinos / benignos | 25/25 / 0/14 | 25/25 / 0/14 |

Divergencia KL frente al Thinkingless BF16: 0,075 de media (código 0,023, prosa 0,054, agéntico 0,119, multilingüe 0,104). El autor aclara que las diferencias de puntuación están dentro del ruido y que la ganancia es de tokens, no de precisión. No se han publicado resultados de GPQA, LiveCodeBench ni de contextos por encima de 45K tokens en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: 19,1 GB en MLX INT4 con visión BF16; la VRAM/unified memory necesaria para inferencia no se detalla en la documentación, pero el formato está pensado para Apple Silicon.
- Hardware probado: M4 Max con 64 GB de memoria unificada.
- Orientado a Apple Silicon; no se indica compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Despliegue: Splash 1.9.2 (texto e imágenes, con DFlash-2 INT4 como modelo borrador) y mlx-vlm (no probado con esta build; para imágenes no cuadradas requiere `python patch_mlxvlm_glimmer15.py <site-packages>`).
- Latencia y throughput: no se han publicado mediciones limpias de velocidad; el autor indica que las respuestas terminan antes porque son más cortas, no porque cada token se genere más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Thinkingless QAD INT4 MLX) | 30B (no verificado) | no disponible | 80/80 razonamiento con 139.491 tokens; KL 0,075 vs BF16 | apache-2.0 + Usage Policy | Hugging Face, MLX |
| Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX | 30B (no verificado) | no disponible | 80/80 con 175.944 tokens; KL 0,074 vs referencia | apache-2.0 | Hugging Face, MLX |
| Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless (BF16) | 30B (no verificado) | no disponible | Referencia de fidelidad (KL 0,075 frente a esta cuantización) | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- No es más preciso que el modelo estándar: la mejora es de eficiencia en tokens, y las diferencias de puntuación están dentro del ruido.
- No está descensurado: rechaza prompts dañinos como el Glimmer estándar (25/25 rechazos).
- El autor recomienda usar `high` o `xhigh`; en `low` y `medium` no reporta ganancia global y sí puntuaciones de código ligeramente inferiores.
- No se han probado GPQA, LiveCodeBench ni contextos por encima de 45K tokens.
- No hay mediciones limpias de velocidad (la máquina de pruebas estaba ocupada).
- Es una cuantización no oficial, no afiliada a Meta ni a Ash Eriga; además de Apache 2.0 aplica la Muse Glimmer Usage Policy (`USAGE_POLICY.md`), que debe revisarse para uso comercial.
- La edición Thinkingless se conserva en BF16 en 11 matrices; si se genera una nueva cuantización de 4 bits, debe verificarse la retención de la edición directamente.
- mlx-vlm no se ha probado con esta build y requiere un parche para imágenes no cuadradas.
- No se dispone de listado de idiomas soportados ni de sesgos conocidos documentados.

## Enlaces
- Hugging Face: https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-Thinkingless-QAD-INT4-Vision-MLX
- Modelo base Thinkingless: https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless
- Cuantización QAD INT4 de origen: https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX
