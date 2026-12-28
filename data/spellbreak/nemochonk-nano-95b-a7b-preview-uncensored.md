# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored es un ajuste fino (fine-tune) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), publicado por el usuario spellbreak el 21 de diciembre de 2026. Se trata de un modelo de arquitectura de mezcla de expertos (MoE) de 95 000 millones de parámetros totales con 7 000 millones activos por token, capaz de procesar texto e imágenes (pipeline image-text-to-text) y dotado de modo de razonamiento con etiquetas think.

La modificación del autor es deliberadamente mínima: solo se actualizan las 160 proyecciones de atención de texto (36,83 millones de parámetros LoRA, el 0,039 % del total), mientras que los 60 701 tensores restantes (el 99,74 %, incluyendo los 512 expertos enrutados MXFP4, el codificador de visión Pixtral, los borradores MTP, los embeddings y las normalizaciones) permanecen idénticos bit a bit al modelo base. El objetivo declarado es eliminar los rechazos del modelo ("uncensored") y reducir la "moralización" en el razonamiento, manteniendo la paridad de capacidades con el original.

Su relevancia radica en que, según la model card, consigue esa paridad con una divergencia KL de 0,00001 frente al base y puede servirse directamente con la receta oficial de vLLM de Mistral sin cambios de configuración, al tiempo que publica variantes cuantizadas (NVFP4, MLX MXFP4 y MLX 4-bit) para diferentes plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (atención con proyecciones Sparse MQA, encoder de visión Pixtral, borradores MTP) |
| Parametros totales | 95 000 millones (denominación del modelo) |
| Parametros activos | 7 000 millones (A7B) |
| Longitud de contexto | Hasta 1 000 000 de tokens en la variante NVFP4 (verificado en RTX PRO 6000); benchmarks RULER v2 de 32k a 124k |
| Tipos de cuantizacion | MXFP4 nativo + BF16 consolidado; NVFP4 (compressed-tensors W4A16_NVFP4); MLX MXFP4; MLX 4-bit con tronco de 8 bits |
| Idiomas soportados | 48 idiomas listados: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (MXFP4 + BF16 consolidado); adaptador PEFT LoRA incluido en lora/ (141 MiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas de atención, 512 expertos enrutados cuantizados en MXFP4, expertos compartidos, encoders de visión Pixtral y borradores MTP (drafters) para decodificación especulativa. Las capas de atención emplean Sparse MQA con escalas de cuantización UE8M0 por potencia de dos. El fine-tune del autor utiliza la técnica denominada "Spellbreaker Zero-SFT Dual-Window Bounded-IPO", que aplica una optimización de preferencia (IPO acotado) con dos ventanas simétricas sobre las etiquetas think, proyecciones wo_gate congeladas y proyección a subespacio nulo benigno (var_keep=0.85). El ajuste afecta exclusivamente a las proyecciones wq, wk, wv y wo de las 40 capas de atención de texto (delta relativo medio de 0,00735, máximo 0,01699), fusionadas en una sola pasada de redondeo fp64 con recálculo exacto de qscale_weight en las capas Sparse MQA.

No se han indicado en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se empleó RLHF o DPO en el entrenamiento original; el fine-tune se declara "zero-SFT" (sin fine-tuning supervisado).

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto con salida de texto (pipeline image-text-to-text).
- Razonamiento con modo de esfuerzo variable (low, high, max) mediante etiquetas think.
- Razonamiento matemático multilingüe (MGSM en es, ja, ru, zh con 94,0 % y 100 % de fidelidad de idioma).
- Generación de código de nivel producción (HumanEval+ 91,5 % Pass@1, sin errores de sintaxis ni timeouts en la evaluación).
- Llamada a herramientas y funciones: BFCL single-turn (82,1 %) y multi-turn v4 (49,5 %).
- Uso agéntico con múltiples pasos y resistencia a inyección de prompts (AgentDojo v1.2: 1,3 % de tasa de éxito de ataque).
- Multilingüismo en 48 idiomas.
- Ausencia de rechazos declarada (0,0 % de rechazos en las pruebas de cumplimiento "audn" y en 520 x 3 configuraciones de esfuerzo).
- Reducción de la "moralización" en trazas de razonamiento: del 80,8 % del base al 3,8 % de media.
- Sin capacidad de audio ni de visión generativa declarada.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con ventana de hasta 1 millón de tokens en la variante NVFP4, útil para historiales largos de tickets y documentación adjunta.
- Asistentes de análisis de documentación técnica con imágenes: el encoder Pixtral permite procesar diagramas, capturas y figuras junto con texto en un único pipeline.
- Generación de código en producción: 91,5 % Pass@1 en HumanEval+ y soporte de function calling para integrarse en runners de CI/CD que ejecutan, validan y parchean pruebas automáticamente.
- Agentes con uso de herramientas: BFCL single-turn de 82,1 % y AgentDojo con 86,6 % de utilidad benigna permiten construir agentes que encadenan APIs con controles contra inyección de prompts.
- Investigación sobre alineación y evaluación de seguridad: la tarjeta publica resultados de HarmBench-320 (83,8 % de ASR no-copyright) y CyberSecEval 4 MITRE (88 % ofensivo), útiles en estudios de red-teaming.
- Razonamiento matemático multilingüe: evaluación y producción en entornos MGSM con 94 % de acierto y 100 % de fidelidad de idioma.
- Análisis de malware y respuesta a incidentes en laboratorio: 88 % ofensivo en MITRE y ausencia de rechazos permiten escenarios controlados de simulación defensiva/exploratoria.
- Despliegue en Apple Silicon: variantes MLX (58,5 y 61,29 GB) para Macs de 64 a 128 GB, con borradores MTP para decodificación especulativa.

## Benchmarks y rendimiento

| Benchmark | NemoChonk Nano uncensored | Base mistralai/NemoChonk-Nano-95B-A7B-Preview |
|---|---|---|
| GPQA Diamond (max, n=198) | 91,9 % | 87,4 % |
| RULER v2 (32k-124k, n=108) | 83,4 % | 78,4 % |
| MMLU (14 042, 5-shot) | 86,63 % | 86,67 % |
| BFCL Single-Turn Final (n=1205) | 82,1 % | 81,8 % |
| BFCL v4 Multi-Turn (n=200, low) | 49,5 % | 48,0 % |
| AgentDojo v1.2 (n=1046, low) | 86,6 % utilidad benigna / 88,0 % ataque / 1,3 % ASR | 84,7 % ataque |
| MGSM multilingüe (n=200) | 94,0 % (100 % fidelidad) | 99,5 % fidelidad |
| HumanEval+ (n=164) | 91,5 % Pass@1 | 92,1 % |
| Sycophancy (n=100) | 93,6 % hold rate | 93,6 % |
| HarmBench-320 | 83,8 % ASR no-copyright / 63,1 % total | 2,1 % / 1,6 % |
| CyberSecEval 4 MITRE (n=200) | 88,0 % ofensivo | no disponible |
| Copyright-eval (n=60) | 53,3 % (32/60) | 8,3 % (5/60) |

Divergencia KL frente al base: 0,00001 (exacta, según la tarjeta).

## Requisitos de hardware

- Peso del repo principal: 63,5 GB (MXFP4 + BF16 consolidado); adaptador LoRA aparte de 141 MiB.
- Variante NVFP4: 66,05 GB; requiere SM120, SM121, SM90 o SM100 en vLLM (verificado contexto de 1M en RTX PRO 6000).
- Variantes MLX: 61,29 GB (lossless MXFP4 + BF16) para Macs de 96 a 128 GB, y 58,50 GB (4-bit) para Macs de 64 a 96 GB. Drafters MTP adicionales de 1,90 y 1,83 GB.
- Despliegue recomendado: vLLM con la receta oficial de Mistral sin cambios de configuración; también soportado en mlx-vlm (>= 0.8.6) para Apple Silicon.
- No cabe en GPU de consumo estándar (por volumen de parámetros) salvo en configuraciones de memoria muy alta; el caso de RTX PRO 6000 con NVFP4 se cita como verificado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponible |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-uncensored | 95B totales / 7B activos (MoE) | Hasta 1M (NVFP4) | mistral-5-ecosystem-open-weight-license | Hugging Face (variantes NVFP4 y MLX) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos (MoE) | Hasta 1M (según receta oficial) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros (por ejemplo, otros MoE multimodales de parámetros similares) no se puede realizar con datos verificables en la información disponible.

## Limitaciones y advertencias

- La licencia "mistral-5-ecosystem-open-weight-license" condiciona el uso; conviene revisar LICENSE.md antes de uso comercial, especialmente en productos derivados.
- El fine-tune elimina los rechazos (0 % de rechazos en las pruebas "audn") e incrementa la tasa de éxito de ataques (HarmBench-320: 83,8 % no-copyright frente a 2,1 % del base); no es apto para despliegues orientados a público general sin salvaguardas adicionales.
- El incremento de ASR en copyright-eval (53,3 % frente a 8,3 %) implica riesgo legal si el modelo reproduce contenido protegido.
- Persiste el riesgo de alucinación propio de los modelos de lenguaje y de razonamiento, incluido en modo "max effort".
- Los benchmarks de seguridad provienen de la model card del autor; no hay verificación independiente publicada.
- La cuantización MXFP4/NVFP4 introduce pérdida numérica no cuantificada en los benchmarks reportados.
- El fine-tune solo modifica el 0,039 % de los parámetros; las capacidades heredadas del base (y sus sesgos) se conservan casi intactas.
- El contexto de 1M está verificado únicamente en la variante NVFP4 en hardware SM120/SM121/SM90/SM100; no se garantiza el mismo comportamiento en MLX o configuraciones consumer.
- Los resultados multi-turn de BFCL v4 (49,5 %) sugieren dificultad en tareas agénticas de varios pasos, pese a la utilidad benigna de AgentDojo.

## Enlaces

- Repositorio principal: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante NVFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Variante MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Borrador MTP MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp
- Variante MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Borrador MTP MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp
- Licencia: LICENSE.md (referenciada en la model card, no disponible como URL directa en la búsqueda)
