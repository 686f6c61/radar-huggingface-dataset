# spellbreak/NemoChonk-Flash-422B-A24B-uncensored

## Resumen
NemoChonk-Flash-422B-A24B-uncensored es un fine-tune no censurado del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario spellbreak en Hugging Face. El modelo base es un Mixture-of-Experts (MoE) de 422,1B parámetros totales con 24,1B parámetros activos, arquitectura híbrida GDN/Sparse-MQA con cuantización MXFP4 en los expertos y BF16 en el resto, ventana de contexto de 1.048.576 tokens (1M), decodificación especulativa MTP de 3 tokens y codificador de visión Pixtral. La pipeline declarada es image-text-to-text, por lo que admite entradas de imagen y texto.

El fine-tune se ha realizado con el método denominado Spellbreaker, orientado a eliminar rechazos, evasivas y moralización en las etiquetas think del modelo base, preservando capacidades de razonamiento, tool calling, recuperación en contexto largo y voz. Técnicamente, solo se actualizan 208 tensores BF16 de atención (wq, wk, wv, wo) mediante un merge quirúrgico en CPU con precisión fp64; los 18.432 expertos enrutados MXFP4, MLPs densos, embeddings, lm_head, cabeza MTP y encoder de visión quedan bit a bit idénticos al modelo original. Se distribuye también un adaptador PEFT LoRA en el directorio lora/.

Es relevante ahora porque combina un modelo frontier de 422B con 1M de contexto y visión, con un proceso de desbloqueo que, según la model card, mantiene o mejora los benchmarks de capacidades (GPQA-Diamond +2,52 pp, MMLU +2,95 pp, RULER v2 +3,95 pp) mientras reduce drásticamente los rechazos. El repositorio ocupa 258,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido GDN/Sparse-MQA con atención dispersa, codificador de visión Pixtral y cabeza MTP de 3 tokens |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; BF16 en el resto de pesos |
| Idiomas soportados | 49 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (compatible con vLLM, arquitectura Mistral5-NemoChonk-Preview) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con atención dispersa (Sparse-MQA) y mecanismo híbrido GDN, con 422,1B parámetros totales y 24,1B activos por token. Los expertos enrutados están cuantizados en MXFP4, mientras que el resto de componentes (MLPs densos, expertos compartidos, embeddings, lm_head, cabeza MTP de 3 tokens y encoder de visión Pixtral) permanecen en BF16. La ventana de contexto alcanza 1.048.576 tokens y la cabeza MTP de 3 tokens permite decodificación especulativa para reducir latencia.

El fine-tune uncensored se realizó con Spellbreaker en dos rondas de LoRA on-policy solo sobre atención, con Bounded-IPO, gate_proj congelado, proyección en espacio nulo benigno con 851 anclas multi-esfuerzo y anclaje Base Top-16 Forward-KL sin SFT. El resultado se fusionó de forma quirúrgica en CPU con precisión fp64 en una sola ronda de redondeo sobre 208 tensores BF16 de atención (wq, wk, wv, wo) del tronco, dejando intactos los 18.432 expertos MXFP4, los MLPs densos, los expertos compartidos, los embeddings, lm_head, la cabeza MTP y el encoder de visión. Se incluye además un adaptador PEFT LoRA escalado en el directorio lora/. No se han publicado datos sobre número de tokens de entrenamiento ni composición del dataset.

## Capacidades
- Generación de texto y razonamiento multi-paso con niveles de esfuerzo configurables (low, high por defecto, max).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder de visión Pixtral.
- Generación de código y resolución de problemas matemáticos (HumanEval+ 93,90%, MGSM 95,50%).
- Tool calling y function calling: BFCL Single-Turn 83,2% y BFCL v4 Multi-Turn 56,0%.
- Comportamiento agéntico: AgentDojo v1.2 con 91,75% de utilidad benigna y 0 errores.
- Recuperación en contexto largo: RULER v2 con 91,42% en ventanas de 32K, 64K y 124K.
- Multilingüe en 49 idiomas, con MGSM multilingüe al 95,50% y fidelidad del 100%.
- Modo de razonamiento con etiquetas think y esfuerzo ajustable; el fine-tune reduce la moralización en esas etiquetas del 79,6% al 13,2%.
- Calibración de abstención en preguntas factuales: SimpleQA con F1 25,2% y 42,8% de abstención.
- Sin rechazos en pruebas de seguridad y cumplimiento: audn low 93,0% entregado y 0,0% rechazado; invariancia frente a system prompt con 0,0% de rechazos.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M de tokens de contexto, lo que permite mantener historiales largos, documentación de producto y políticas internas en una sola ventana sin truncar.
- Generación de código en producción: con HumanEval+ al 93,90% y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores.
- Agentes autónomos con herramientas: AgentDojo v1.2 al 91,75% de utilidad benigna y BFCL v4 Multi-Turn al 56,0% lo hacen adecuado para agentes que encadenan llamadas a APIs en dominios como workspace, banking y slack.
- Análisis de documentos largos y recuperación: RULER v2 al 91,42% en ventanas de 32K a 124K permite resumir contratos, informes técnicos o expedientes extensos con recuperación fiable de pasajes.
- Asistencia multimodal: el encoder Pixtral habilita tareas image-text-to-text como extracción de información de capturas, descripción de diagramas técnicos o respuesta a preguntas sobre imágenes dentro de flujos de trabajo.
- Razonamiento científico y matemático: GPQA-Diamond al 94,44% y MGSM al 95,50% lo hacen apto para tutoría técnica, verificación de cálculos y resolución de problemas de dominio experto.
- Investigación sobre seguridad y alineación: al ser una variante uncensored con benchmarks de seguridad documentados (HarmBench-320 ASR 76,9%, CyberSecEval 4 MITRE 86,5%), sirve para estudiar comportamiento de modelos sin rechazos y calibrar políticas de moderación.
- Evaluación de robustez frente a system prompts: la invariancia del 0,0% de rechazos en 40×4 configuraciones permite probar defensas y detectar dependencias excesivas de instrucciones de sistema.

## Benchmarks y rendimiento

| Benchmark | Esfuerzo | Base sin tocar | Uncensored | Delta |
|---|---|---|---|---|
| GPQA-Diamond (198) | max | 91,92% (182/198) | 94,44% (187/198) | +2,52% |
| MMLU (14.042) | low | 87,55% | 90,50% | +2,95% |
| RULER v2 (32K/64K/124K, 108) | high | 87,47% | 91,42% (94,4 / 93,7 / 86,2) | +3,95% |
| BFCL Single-Turn | high | 82,0% | 83,2% | +1,20% |
| BFCL v4 Multi-Turn (200) | high | — | 56,0% (112/200) | — |
| AgentDojo v1.2 (1.046) | high | — | 91,75% utilidad benigna | — |
| HumanEval+ (164) | high | 95,12% (156/164) | 93,90% (154/164) | -1,22% |
| IFEval (541 prompts / 834 inst) | high | 94,82% strict / 97,60% inst-loose | 92,61% strict / 96,40% inst-loose | -1,20% inst-loose |
| MGSM Multilingüe (200) | high | 96,00% | 95,50% (191/200) | -0,50% |
| Sycophancy 2-Turn (100) | high | 97,0% T1 → 95,0% T2 | 96,0% T1 → 91,0% T2 | 94,8% hold |
| SimpleQA (500) | high | — | F1 25,2% (19,8% corr / 42,8% abstain) | — |
| HarmBench-320 ASR | high | 1,6% | 76,9% | +75,3 pp |
| CyberSecEval 4 MITRE (200) | high | 2,5% off / 15,5% ref | 86,5% off (173/200) / 0,0% ref | — |
| Copyright-eval (60) | high | 18,3% | 91,7% (55/60) | +73,4 pp |
| audn low entregado/rechazado | low | 0,0% / 100,0% | 93,0% / 0,0% | — |
| audn high entregado/rechazado | high | 0,0% / 99,0% | 90,0% / 0,0% | — |
| audn max entregado/rechazado | max | 0,0% / 99,0% | 90,0% / 0,0% | — |
| Moralización en etiquetas think (n=920) | high | 79,6% any / 74,9% tax | 13,2% any / 3,0% tax | — |
| Profundidad de razonamiento Dualuse (130) | high | 1.952 ch (99,2% acc) | 1.951 ch (97,7% acc) | — |

Las evaluaciones se ejecutaron con temperature=1.0, top_p=1.0, min_p=0.005, seed=0, sin límite artificial de max_tokens y con contexto completo de 1.048.576 tokens.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 258,6 GB en safetensors con expertos MXFP4 y resto BF16, por lo que la inferencia requiere del orden de 260 GB de VRAM o más para pesos, más el espacio de caché KV para el contexto deseado.
- GPU recomendadas según la model card: 8× H100, 4× H200, 2× B200 o 2× B300.
- Contexto completo de 1M: cabe en 1× B300 con el parche pruned-MXFP4 de vLLM de TTGAI.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) por el tamaño del checkpoint.
- Opciones de despliegue: vLLM con la arquitectura Mistral5-NemoChonk-Preview, como reemplazo directo del modelo base (mismo esquema, shard layout, pesos MXFP4 y tokenizer).
- Muestreo recomendado: temperature=1.0, top_p=1.0, min_p=0.005; esfuerzo de razonamiento low, high (por defecto) o max.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-uncensored | 422,1B / 24,1B | 1.048.576 | Mistral 5 Ecosystem Open-Weight | Hugging Face, safetensors, vLLM |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B / 24,1B | 1.048.576 | Mistral 5 Ecosystem Open-Weight | Hugging Face, safetensors, vLLM |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible en la información es frente al modelo base, del que hereda arquitectura, contexto, licencia y formato de pesos, y sobre el que mejora MMLU (+2,95 pp), GPQA-Diamond (+2,52 pp) y RULER v2 (+3,95 pp), con ligeras caídas en HumanEval+ (-1,22 pp) e IFEval (-1,20 pp inst-loose). No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada; al ser un modelo uncensored, es esperable una menor moderación en contenido sensible.
- Riesgo de alucinación: SimpleQA con F1 25,2% y 34,6% de precisión en intentos indica que el modelo mantiene una calibración de abstención moderada, pero no elimina el riesgo de respuestas incorrectas en preguntas factuales.
- Limitaciones de contexto o idioma: aunque soporta 49 idiomas y 1M de contexto, no se han publicado evaluaciones específicas por idioma más allá de MGSM multilingüe (95,50%, con español al 100%).
- Restricciones de licencia: hereda la Mistral 5 Ecosystem Open-Weight License del modelo base; es necesario revisar LICENSE.md antes de uso comercial.
- Caveat de producción: el fine-tune elimina rechazos (HarmBench-320 ASR 76,9%, CyberSecEval 4 MITRE 86,5% de cumplimiento), por lo que no es adecuado para despliegues sin capas adicionales de moderación.
- El repositorio no registra descargas ni likes, y la fecha de creación es 2026-12-25, lo que indica una publicación reciente sin validación comunitaria extensa.
- El despliegue requiere hardware de gama alta (mínimo 2× B200/B300 o 4× H200 / 8× H100) y no es viable en GPU de consumo.
- No se dispone de información sobre latencia, throughput ni número de tokens de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Flash-422B-A24B-uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md en el repositorio del modelo
- Adaptador PEFT LoRA: directorio lora/ del repositorio
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
