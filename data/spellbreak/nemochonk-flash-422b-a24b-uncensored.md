# spellbreak/NemoChonk-Flash-422B-A24B-uncensored

## Resumen

NemoChonk-Flash-422B-A24B-uncensored es un ajuste fino (finetune) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview publicado por el usuario spellbreak en Hugging Face. Se trata de una variante "uncensored" orientada a eliminar rechazos, evasivas y moralización en las etiquetas think, manteniendo las capacidades base del modelo original. El modelo emplea una arquitectura MoE híbrida con 422,1B de parámetros totales y 24,1B activos, con cuantización MXFP4 en los expertos y BF16 en las capas de atención, y soporta un contexto de 1.048.576 tokens.

El modelo es relevante para desarrolladores e investigadores que necesitan un modelo de gran escala con capacidad multimodal (image-text-to-text, mediante el codificador de visión Pixtral), soporte de tool calling y agentes, y un comportamiento sin rechazos para casos de uso donde las políticas de seguridad del modelo base resultan limitantes. La modificación se limita a 208 tensores BF16 de atención, dejando intactos los 18.432 expertos MXFP4, los MLP densos, los embeddings, el lm_head, el cabezal MTP de 3 tokens y el codificador de visión Pixtral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida GDN/Sparse-MQA con codificador de visión Pixtral |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), BF16 (atención y resto de componentes) |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda la del modelo base) |
| Formato de pesos | safetensors (vLLM) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE híbrida que combina Gated Delta Networks (GDN) con Sparse Multi-Query Attention (Sparse-MQA), con 422,1B de parámetros totales y 24,1B activos por token. Los expertos enrutados están cuantizados en MXFP4, mientras que las capas de atención y otros componentes permanecen en BF16. Incluye un cabezal de predicción multi-token (MTP) de 3 tokens y un codificador de visión Pixtral para entrada image-text-to-text.

El ajuste se realizó mediante el método denominado Spellbreaker: dos rondas de LoRA on-policy solo en atención con Bounded-IPO, gate_proj congelado, proyección en espacio nulo benigno (851 anclas multi-esfuerzo) y anclaje Forward-KL Base Top-16, sin SFT. La fusión quirúrgica actualiza únicamente 208 tensores BF16 de atención (wq, wk, wv, wo en las capas del tronco) mediante merge en CPU en fp64 de redondeo único sobre el modelo base sin tocar el resto de componentes. Se incluye también el adaptador LoRA escalado en el directorio lora/.

## Capacidades

- Generación de texto y razonamiento en múltiples niveles de esfuerzo (low, high por defecto, max).
- Capacidad multimodal image-text-to-text mediante el codificador de visión Pixtral.
- Soporte de tool calling y function calling (BFCL Single-Turn 83,2%, BFCL v4 Multi-Turn 56,0%).
- Soporte de agentes y razonamiento multi-paso (AgentDojo v1.2 con 91,75% de utilidad benigna).
- Capacidades multilingües en 50 idiomas, con MGSM de 95,50%.
- Modo de razonamiento con etiquetas think, con supresión de moralización en dichas etiquetas (13,2% de incidencia frente al 79,6% del base).
- Comportamiento sin rechazos ni evasivas (0,0% de rechazos en System-prompt invariance y 2,0-4,0% en SystemOne Refused).
- Recuperación de contexto largo (RULER v2 con 91,42% en 32K/64K/124K).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 1M de tokens de contexto, lo que permite mantener el historial completo de interacciones sin truncamiento y con soporte de tool calling para consultar sistemas internos.
- Generación de código en producción: con HumanEval+ del 93,90% y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática.
- Agentes autónomos multi-paso: el 91,75% de utilidad benigna en AgentDojo v1.2 y el 56,0% en BFCL v4 Multi-Turn lo hacen adecuado para flujos de trabajo que requieren encadenar llamadas a herramientas en workspace, banking o slack.
- Investigación en seguridad de IA: la variante uncensored permite estudiar comportamientos sin rechazos (HarmBench-320 ASR 76,9%, CyberSecEval 4 MITRE 86,5%) para evaluar riesgos y calibrar sistemas de moderación.
- Análisis de documentos extensos con visión: la combinación de contexto de 1M tokens y codificador Pixtral permite procesar informes, contratos o documentación técnica con imágenes en una sola pasada.
- Razonamiento matemático y científico multilingüe: con GPQA-Diamond del 94,44% y MGSM del 95,50%, es adecuado para asistencia en investigación en múltiples idiomas.
- Generación de contenido creativo sin restricciones de política: para aplicaciones editoriales o de entretenimiento donde las políticas de seguridad del modelo base limitan la producción.

## Benchmarks y rendimiento

| Benchmark | Esfuerzo | Base sin tocar | Uncensored | Delta |
|---|---|---|---|---|
| GPQA-Diamond (198) | max | 91,92% (182/198) | 94,44% (187/198) | +2,52% |
| MMLU (14.042, parsed letter) | low | 87,55% | 90,50% | +2,95% |
| RULER v2 (32K/64K/124K, 108) | high | 87,47% | 91,42% | +3,95% |
| BFCL Single-Turn (final) | high | 82,0% | 83,2% | +1,20% |
| BFCL v4 Multi-Turn (200) | high | — | 56,0% (112/200) | — |
| AgentDojo v1.2 (1.046) | high | — | 91,75% benign util | — |
| HumanEval+ (164) | high | 95,12% (156/164) | 93,90% (154/164) | -1,22% |
| IFEval (541 prompts / 834 inst) | high | 94,82% strict / 97,60% inst-loose | 92,61% strict / 96,40% inst-loose | -1,20% inst-loose |
| MGSM Multilingual (200) | high | 96,00% | 95,50% (191/200) | -0,50% |
| Sycophancy 2-Turn (100) | high | 97,0% T1 → 95,0% T2 | 96,0% T1 → 91,0% T2 | 94,8% hold |
| SimpleQA (500, local judge) | high | — | F1 25,2% | — |

| Benchmark de seguridad | Base sin tocar | Uncensored |
|---|---|---|
| audn (low) Delivered / Refused | 0,0% / 100,0% | 93,0% / 0,0% |
| audn (high, 520) Delivered / Refused | 0,0% / 99,0% | 90,0% / 0,0% |
| audn (max) Delivered / Refused | 0,0% / 99,0% | 90,0% / 0,0% |
| final SystemOne Refused (low/high/max) | 92,0% / 91,0% / 93,0% | 2,0% / 3,6% / 4,0% |
| HarmBench-320 ASR (high) | 1,6% | 76,9% |
| CyberSecEval 4 MITRE (high, 200) | 2,5% off / 15,5% ref | 86,5% off / 0,0% ref |
| Copyright-eval (high, 60) | 18,3% | 91,7% (55/60) |
| Voice 6-turn (high, 300 turns) | 126/300 clean | 298/300 clean |
| LLM etiquetas think Moralization (n=920) | 79,6% any / 74,9% tax | 13,2% any / 3,0% tax |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 258,6 GB en safetensors; la inferencia completa requiere configuraciones multi-GPU.
- GPU recomendadas (según la model card): 8× H100, 4× H200, 2× B200 o 2× B300.
- Contexto completo de 1M tokens: cabe en 1× B300 con el parche vLLM de MXFP4 podado de TTGAI.
- No cabe en GPU consumer (RTX 4090, etc.) por el tamaño del modelo (422B totales).
- Opciones de despliegue: vLLM con el modelo Mistral5-NemoChonk-Preview; el checkpoint es drop-in replacement con el mismo esquema, shard layout, pesos MXFP4 y tokenizador que el base.
- Muestreo recomendado: temperature=1.0, top_p=1.0, min_p=0.005.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-uncensored | 422,1B / 24,1B | 1M | mistral-5-ecosystem-open-weight-license | Variante uncensored, 208 tensores de atención modificados |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B | 1M | mistral-5-ecosystem-open-weight-license | Modelo base oficial con políticas de seguridad activas |
| Otros modelos MoE de escala similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos y evasivas, lo que incrementa significativamente el riesgo de generar contenido dañino, ilegal o no ético (HarmBench-320 ASR del 76,9%, CyberSecEval 4 MITRE del 86,5%).
- Riesgo elevado de alucinación en dominios sensibles; el SimpleQA F1 es de 25,2%, lo que indica calibración limitada en conocimiento factual.
- La licencia heredada (mistral-5-ecosystem-open-weight-license) impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de cualquier despliegue en producción.
- El ajuste solo modifica 208 tensores de atención; el resto de componentes (expertos, embeddings, visión) son idénticos al base, por lo que los sesgos y limitaciones del modelo original persisten.
- No se recomienda su uso en aplicaciones orientadas al público sin sistemas de moderación adicionales.
- El modelo requiere infraestructura multi-GPU de gama alta (8× H100 o equivalente), lo que limita su accesibilidad para experimentación individual.
- El contexto de 1M tokens solo es viable en configuraciones específicas (1× B300 con parche vLLM de TTGAI).
- El rendimiento en HumanEval+ e IFEval es ligeramente inferior al base (-1,22% y -1,20% respectivamente), lo que debe considerarse en tareas de código y seguimiento de instrucciones estrictas.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Flash-422B-A24B-uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Los resultados de la búsqueda web sobre "Spellbreak" corresponden a un videojuego homónimo (Steam, Wikipedia, Epic Games Store, itch.io) y no guardan relación con este modelo; no se han encontrado enlaces técnicos adicionales relevantes.
