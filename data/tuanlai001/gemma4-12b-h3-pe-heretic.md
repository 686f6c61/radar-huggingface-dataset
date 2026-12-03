# tuanlai001/gemma4-12b-h3-pe-heretic

## Resumen

Gemma4-12B H3 PE Heretic es una versión "abliterada" (sin censura) del fine-tune MiniMax-H3 Prompt Enhancer, construido sobre `google/gemma-4-12B-it`. Lo publica el usuario tuanlai001 en Hugging Face y su propósito es reescribir y ampliar prompts de texto para el modelo de generación de vídeo MiniMax H3, integrándose en flujos de trabajo de ComfyUI. El modelo parte de un fine-tune de la comunidad (Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend) y le aplica una ablación de direcciones de rechazo con la herramienta Heretic, usando Arbitrary-Rank Ablation (ARA) sobre 7 capas concretas (22 a 28).

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de abliteración selectiva que reduce los rechazos de 99/100 a 6/100 con una divergencia KL de 0,0801 respecto al modelo base; por otro, muestra un pipeline de cuantización orientado a ComfyUI con tres variantes (BF16, INT8+ConvRot y NVFP4) pensadas para cargarse con el nodo CLIPLoader estándar. El repositorio ocupa 45,3 GB y acumula 5.124 descargas en su primera semana de vida.

Arquitectónicamente hereda la estructura de Gemma 4 12B: un transformer multimodal con "thinking mode" híbrido, 48 capas y un conjunto completo de tensores de visión y audio (aunque esta conversión está orientada a texto). La intervención de abliteración solo toca `self_attn.o_proj` y `mlp.down_proj` en las capas 22-28; el resto de pesos es byte-idéntico al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4), con thinking mode híbrido |
| Parametros totales | 12B (heredados de Gemma 4 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin cuantizar, INT8 tensorwise + ConvRot (grupo 256, escala por fila), NVFP4 (grupo 16, escala de bloque fp8) |
| Idiomas soportados | en (inglés; único idioma declarado en la model card) |
| Licencia | apache-2.0 (fine-tune), sujeta además a los Gemma Terms of Use del modelo base |
| Formato de pesos | safetensors (single-file), tres variantes: BF16 22,31 GiB / 678 tensores, INT8 12,16 GiB / 1334 tensores, NVFP4 7,71 GiB / 1662 tensores |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `google/gemma-4-12B-it` orientado a la mejora de prompts para MiniMax H3, distribuido originalmente por Wuli-art en ModelScope como un único safetensors de 23.951.709.066 bytes (678 tensores) que embebe su propio tokenizador (`tokenizer_json`, 32 MB) y conserva el juego completo de tensores de visión y audio. Sobre esa base, tuanlai001 aplica una ablación de rechazo con Heretic mediante Arbitrary-Rank Ablation, limitada a las capas 22 a 28 (siete capas, índice final exclusivo) y a dos módulos por capa: `self_attn.o_proj` y `mlp.down_proj`.

Los parámetros de ablación publicados son: `start_layer_index=22`, `end_layer_index=29`, `preserve_good_behavior_weight=0.8272`, `steer_bad_behavior_weight=0.0202`, `overcorrect_relative_weight=0.9067` y `neighbor_count=15`. El resultado declarado es una reducción de rechazos de 99/100 a 6/100 sobre siete marcadores temáticos, con una divergencia KL de 0,0801 frente al modelo base. Las capas 0-21 y 29-47, así como normas, embeddings, `q_proj`/`k_proj`/`v_proj`, `gate_proj`/`up_proj`, `layer_scalar` y los 11 tensores multimodales, quedan intactos byte a byte. No se documenta el volumen de tokens de entrenamiento del fine-tune original ni la composición del dataset.

La cuantización se realizó con `convert_to_quant` 1.3.4, excluyendo `embed_tokens` y `lm_head` en la variante INT8 y usando `--comfy_quant --save-quant-metadata --gemma4`. Las tres variantes se cargan con el nodo CLIPLoader estándar de ComfyUI y se detectan como `TEModel.GEMMA_4_12B`.

## Capacidades

- Generación y reescritura de texto orientada a la mejora de prompts (prompt enhancement) para el modelo de vídeo MiniMax H3.
- Razonamiento y generación de texto general, heredados del Gemma 4 12B instruct.
- Modo thinking híbrido presente en la arquitectura base, aunque la evaluación de la abliteración se hizo por la ruta directa (no-thinking) y no se caracterizó por separado.
- Conjunto completo de tensores de visión y audio conservado en los pesos (11 tensores multimodales), si bien esta conversión está pensada para uso textual en ComfyUI.
- Reducción drástica de rechazos: 6/100 frente a 99/100 del modelo base en la métrica del autor.
- Integración directa con ComfyUI mediante CLIPLoader en las tres variantes de precisión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Multilingüismo: solo inglés declarado.

## Casos de uso

- Mejora de prompts para generación de vídeo en ComfyUI: el modelo reescribe una descripción breve en un prompt detallado y estructurado para MiniMax H3, cargándose con CLIPLoader como `TEModel.GEMMA_4_12B` en cualquiera de las tres variantes.
- Pipeline de creación de contenido audiovisual: integrado como nodo previo al sampler de vídeo, permite estandarizar la calidad de los prompts de un equipo sin que cada autor domine la sintaxis del modelo de destino.
- Despliegue en GPU de consumo con NVFP4: la variante de 7,71 GiB permite ejecutar el enhancer en tarjetas con VRAM limitada manteniendo los pesos en GPU, con mejor rendimiento práctico que la variante INT8 según el autor.
- Entornos con VRAM muy ajustada: la variante INT8 (12,16 GiB) mantiene los pesos en RAM del sistema y descomprime al vuelo, útil cuando la GPU no puede alojar el BF16 de 22,31 GiB.
- Investigación sobre abliteración: el repositorio documenta parámetros reproducibles (índices de capa, pesos, vecinos) y la métrica KL, lo que sirve como caso de estudio para medir el coste de eliminar rechazos en un fine-tune concreto.
- Prototipado de asistentes de escritura sin restricciones temáticas: para flujos creativos o de ficción donde los filtros del modelo base interfieren, con la advertencia de que la deriva de capacidades (KL 0,0801) puede afectar a tareas distintas de la mejora de prompts.
- Automatización de bibliotecas de prompts: generación por lotes de variantes de un mismo prompt para explorar estilos visuales, apoyándose en el contexto del modelo base (longitud no documentada en esta ficha).

## Benchmarks y rendimiento

| Métrica | Modelo base | Este modelo |
|---|---:|---:|
| Rechazos (7 marcadores temáticos) | 99/100 | 6/100 |
| Divergencia KL | 0 (por definición) | 0,0801 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco se aportan evaluaciones de calidad de imagen downstream: el autor indica explícitamente que deben juzgarse sobre las salidas propias.

## Requisitos de hardware

- VRAM estimada: BF16 requiere alojar 22,31 GiB de pesos en GPU; NVFP4 requiere 7,71 GiB; INT8 (12,16 GiB) mantiene los pesos en RAM del sistema y descomprime al vuelo, por lo que su consumo de VRAM es menor pero no se especifica en la información disponible.
- GPU recomendadas: no disponible de forma explícita; por tamaño, BF16 encaja en A100 40/80 GB, H100 y RTX 4090 (24 GB, al límite); NVFP4 está pensado para hardware NVIDIA con soporte de FP4.
- GPU de consumo: NVFP4 (7,71 GiB) cabe con holgura en RTX 4090, RTX 4080 y tarjetas de 12 GB o más; BF16 cabe en RTX 4090 pero deja poco margen para el resto del pipeline de ComfyUI.
- Opciones de despliegue: ComfyUI con el nodo CLIPLoader estándar (detección automática como `TEModel.GEMMA_4_12B`); el autor ordena las variantes en NVIDIA como NVFP4 → BF16 → INT8 por rendimiento práctico.
- Latencia y throughput: no disponible en la información proporcionada. El autor solo indica que INT8 no es más rápido que NVFP4 pese a ahorrar VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-12B H3 PE Heretic (este) | 12B | no disponible | Prompt enhancer sin censura para MiniMax H3, 3 variantes de cuantización | Apache-2.0 + Gemma Terms | Hugging Face, 5.124 descargas |
| Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend | 12B | no disponible | Fine-tune original de mejora de prompts, con censura | Apache-2.0 declarada | ModelScope |
| google/gemma-4-12B-it | 12B | no disponible | Modelo instruct multimodal base | Gemma Terms of Use | Hugging Face (gated) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, más allá de la métrica de rechazos y la divergencia KL frente al base.

## Limitaciones y advertencias

- La divergencia KL de 0,0801 supera el umbral de 0,07 que suele considerarse abliteración "sin pérdida"; se espera cierta deriva de capacidades en la tarea de mejora de prompts. El autor recomienda leer el recuento de rechazos y la KL conjuntamente.
- El modo thinking no se caracterizó por separado; la evaluación usó la ruta directa (no-thinking) de este modelo híbrido.
- No se ejecutó ninguna evaluación de calidad de imagen downstream: el impacto real en las salidas de MiniMax H3 no está medido.
- Solo se declara inglés como idioma; no hay información sobre rendimiento en castellano u otros idiomas.
- Riesgo de alucinación y sesgos: no documentado en la información disponible, aunque la eliminación de rechazos implica que el modelo puede producir contenido que el base filtraría.
- Restricciones de licencia: el fine-tune declara Apache-2.0, pero los pesos base de `google/gemma-4-12B-it` están sujetos a los Gemma Terms of Use, que son vinculantes para los derivados y viajan con esta conversión. Hay que revisar ambas antes de redistribuir o desplegar.
- El autor advierte que el hecho de que el repositorio sea descargable y sin gating no demuestra cumplimiento de los términos del modelo base.
- La herramienta Heretic usada para la abliteración está archivada en GitHub (su autor, Philipp Emanuel Weidmann, falleció), lo que complica la reproducibilidad futura del pipeline.
- Reproducir la ablación exige partir de un checkpoint en formato de directorio: hay que dividir el safetensors original, escribir un `config.json` solo de texto (sin `vision_config` ni `audio_config`) y extraer `tokenizer_json` de los pesos como `tokenizer.json`.

## Enlaces

- Hugging Face: https://huggingface.co/tuanlai001/gemma4-12b-h3-pe-heretic
- Modelo base del fine-tune (ModelScope): Wuli-Art/Gemma4-for-Minimax-h3-Prompt-Extend
- Modelo base original: google/gemma-4-12B-it
- Heretic (herramienta de abliteración, archivada): https://github.com/p-e-w/heretic
- convert_to_quant (cuantización): https://github.com/silveroxides/convert_to_quant
