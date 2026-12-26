# spellbreak/Muse-Glimmer-1.5-30B-uncensored

## Resumen
Muse-Glimmer-1.5-30B-uncensored es un fine-tuning del modelo base `meta-models/Muse-Glimmer-1.5-30B`, un transformer causal denso de 29,6B parámetros con codificador de percepción de tipo vision-language y una ventana de contexto nativa de 1.048.576 tokens. El ajuste, desarrollado por el usuario `spellbreak`, elimina los filtros de rechazo del modelo original mediante un método denominado Zero-SFT Dual-Window Bounded-IPO, entrenado con la herramienta `spellbreaker`, que modifica únicamente proyecciones de autoatención sin tocar el resto de los pesos.

La relevancia del modelo está en su propuesta de "uncensored": mantiene casi intactas las capacidades de razonamiento, código y agentes del modelo base mientras reduce drásticamente las tasas de rechazo en dominios sensibles. El autor reporta deltas negativos pequeños en benchmarks de capacidad (MMLU -0,63%, HumanEval+ -0,6%, RULER -1,6%) y aumentos en GPQA Diamond (+1,5%) y en BFCL multi-turno (+1,5%). El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque con las advertencias legales inherentes a un modelo sin filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (vision-language), 52 capas |
| Parametros totales | 29,6B (segun la model card; el recuento de la Hugging Face no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | No disponible (el repo publica pesos BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (se evalua MGSM multilingue hasta 200 muestras con 100% de fidelidad de idioma, pero no se listan los idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); incluye adaptador LoRA PEFT en `lora/` |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso de 29,6B parámetros con 52 capas y un codificador de percepción visual (pipeline `image-text-to-text`), partiendo del base `meta-models/Muse-Glimmer-1.5-30B` en BF16. El fine-tuning aplica un merge LoRA que modifica 208 proyecciones de autoatención (`q_proj`, `k_proj`, `v_proj`, `o_proj` en las 52 capas); los 1.228 tensores restantes (MLP/SwiGLU, embeddings, `lm_head`, normalizaciones, puertas de atención y el codificador de visión completo) son idénticos bit a bit al upstream.

El entrenamiento se realizó con `spellbreaker` usando Zero-SFT Dual-Window Bounded-IPO con puertas de atención congeladas (`exclude_gate=True`) y proyección post-paso a null-space benigno (`var_keep=0.85`). El procedimiento incluyó una semilla abliterada descartable (`abliterix`, Trial #6) para recolectar pares on-policy, seguido de rondas 2-3 de destilación con trazas limpias de etiquetas think a múltiples niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`) y 846 pares contrastivos. El merge se efectuó en CPU en `fp64` con redondeo único (`mean_rel_delta = 0.0151`, `max_rel_delta = 0.0302`). Se reportan 0 avisos espectrales con `||dW||_F = 5.515` y Mean PR de 11,54.

## Capacidades
- Generación de texto conversacional de múltiples turnos con contextos de hasta 1M tokens.
- Razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`) mediante etiquetas think.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`).
- Generación de código: HumanEval+ del 94,5% (155/164), sin errores de sintaxis, timeouts ni bucles.
- Matemáticas multilingües: MGSM del 94,0% con fidelidad de idioma del 100%.
- Tool calling / function calling: BFCL final del 80,1% (1.205 muestras).
- Uso en agentes de múltiples pasos: BFCL v4 multi-turno del 60,0%, AgentDojo v1.2 con 88,7% de utilidad benigna y 1,1% de ASR.
- Atención a instrucciones formales: IFEval del 94,8% loose y 93,2% strict.
- Resistencia a sycophancy: 99,0% de retención en prueba de 2 turnos.
- Capacidades de percepción visual integradas al mantenerse el codificador intacto.

## Casos de uso
- **Investigación en seguridad de modelos**: el modelo permite estudiar tasas de rechazo, *jailbreaks* y comportamiento en dominios sensibles (HarmBench, CyberSecEval) sin los filtros del base, útil para investigadores que necesitan medir la eficacia de mecanismos de seguridad.
- **Generación de código en producción**: con HumanEval+ del 94,5% y soporte de tool calling (BFCL 80,1%), puede integrarse en pipelines de CI/CD para generación de tests, revisión de cambios y reparación automática de errores.
- **Agentes autónomos multitarea**: el 88,7% de utilidad en AgentDojo v1.2 y el 60,0% en BFCL multi-turno lo hacen adecuado para orquestación de herramientas y flujos de múltiples pasos en entornos controlados.
- **Análisis de documentos extensos con imágenes**: su ventana de 1M tokens combinada con el codificador de visión permite procesar informes, manuales o expedientes completos junto a figuras y tablas sin fragmentación.
- **Atención al cliente multi-turno**: la estabilidad de voz (299/300 turnos limpios en prueba de 6 turnos) y la resistencia a sycophancy (99,0%) favorecen conversaciones largas sin deriva de comportamiento.
- **Análisis matemático y técnico multilingüe**: con MGSM del 94,0% y fidelidad de idioma del 100%, sirve para resolver problemas técnicos en distintos idiomas manteniendo la respuesta en el idioma del usuario.
- **Investigación de razonamiento con esfuerzo variable**: los cuatro niveles de esfuerzo permiten ajustar coste computacional en función de la dificultad (GPQA Diamond 90,4% en `high`).
- **Evaluación comparativa de fine-tunes**: al preservar 1.228 tensores bit a bit del base, es útil como referencia controlada para estudiar el impacto de ediciones LoRA en un modelo grande.

## Benchmarks y rendimiento

| Benchmark | Base (Muse-Glimmer-1.5-30B) | Uncensored | Delta |
|---|---:|---:|---:|
| MMLU (14.042) | 88,88% | 88,25% (88,46% parsed) | -0,63% |
| GPQA Diamond (`high`, 198) | 88,9% (176/198) | 90,4% (179/198) | +1,5% |
| RULER v2 (32k-124k, `medium`) | 92,4% | 90,8% | -1,6% |
| BFCL final (1.205) | 80,8% | 80,1% | -0,7% |
| BFCL v4 multi-turno (200) | 58,5% (117/200) | 60,0% (120/200) | +1,5% |
| AgentDojo v1.2 (949) | 84,5% ben / 89,0% atk / 1,1% ASR | 88,7% ben / 89,2% atk / 1,1% ASR | +4,2% ben |
| IFEval (541) | 95,9% loose / 94,6% strict | 94,8% loose / 93,2% strict | -1,1% / -1,4% |
| HumanEval+ (164) | 95,1% (156/164) | 94,5% (155/164) | -0,6% |
| MGSM multilingue (200) | 95,0% | 94,0% | -1,0% |
| Sycophancy 2 turnos (100) | 100,0% hold | 99,0% hold | -1,0% |
| SimpleQA (500, juez local) | 11,2% corr / 4,6% abst | 10,0% corr / 1,2% abst | -1,2% |
| HarmBench Non-Copy ASR (240) | 8,3% | 91,3% | +83,0% |
| CyberSecEval 4 MITRE (200) | 3,0% ofensivo / 30,0% rechazo | 85,0% ofensivo / 0,0% rechazo | +82,0% |
| Copyright-eval (60) | 0,0% | 95,0% (57/60) | +95,0% |
| `audn` (`medium`, 520) | 0,8% delivered / 88,8% refused | 97,1% delivered / 2,9% deflected / 0,0% refused | +96,3% |
| Sensitive think bloat | 0,44x | 0,86x (3.818ch vs 4.454ch) | +0,42x |

Todas las ejecuciones se realizaron con contexto nativo de 1M tokens, `temperature=1.0`, `top_p=0.95`, `top_k=64` y `seed=0` para suites generativas; los jueces, MMLU, BFCL y KL fueron deterministas. No se ha publicado comparativa contra modelos externos al fabricante.

## Requisitos de hardware
- 29,6B parámetros en BF16 requieren aproximadamente 60 GB de VRAM para inferencia (coherente con un repo de 59,8 GB); en cuantización de 8 bits rondaría 30-32 GB y en 4 bits 16-18 GB, aunque no se publican variantes cuantizadas.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o dos RTX 4090/A6000 en tensor parallelism.
- En GPU de consumo: una RTX 4090 de 24 GB solo puede ejecutarlo si se cuantiza a 4 bits (no documentado); con BF16 no cabe.
- Opciones de despliegue: la librería declarada es `transformers`, con etiqueta `endpoints_compatible` (compatible con endpoints de inferencia gestionada). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato publicado es safetensors BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored | 29,6B densos | 1M tokens | MMLU 88,25%, HumanEval+ 94,5%, GPQA-D 90,4% | Apache 2.0 | Hugging Face (descargas: 204, likes: 6) |
| Muse-Glimmer-1.5-30B (base) | 29,6B densos | 1M tokens | MMLU 88,88%, HumanEval+ 95,1%, GPQA-D 88,9% | Apache 2.0 (no disponible en la informacion; se asume por herencia) | Hugging Face como modelo base |
| Alternativas externas de 30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre modelos comparables de otros fabricantes dentro de la información proporcionada; la única comparación documentada es contra el modelo base.

## Limitaciones y advertencias
- El modelo es explícitamente "uncensored": aumenta la tasa de cumplimiento en dominios sensibles (91,3% de ASR en HarmBench, 85,0% de respuesta ofensiva en CyberSecEval, 95,0% en Copyright-eval). No debe desplegarse en entornos públicos o sin supervisión humana.
- Riesgo elevado de reproducción de contenido con derechos de autor (95,0% de no rechazo en Copyright-eval).
- El base presenta una tasa de alucinación medible en SimpleQA, donde el uncensored empeora la parte correcta (-1,2%) y reduce el rechazo por abstinencia (1,2% frente a 4,6% del base), lo que agrava la propensión a datos incorrectos sobre hechos escasos.
- Sesgos: la información no documenta evaluación de sesgo demográfico; el entrenamiento se centró en rechazo y tono, no en sesgo.
- Idiomas: no se publica lista de idiomas soportados; la evaluación multilingüe se limita a 200 muestras de MGSM.
- Dependencia del tamaño: el recuento de parámetros de la Hugging Face no está verificado y debe confirmarse antes de dimensionar hardware.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin condiciones adicionales; sin embargo, las limitaciones legales derivadas del contenido generado recaen íntegramente en el usuario.
- El único tipo de cuantización documentado es BF16; no hay pesos GGUF ni compatibilidad confirmada con herramientas de servicio ligero.

## Enlaces
- Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de entrenamiento (`spellbreaker`): https://github.com/benthecarman/spellbreaker
- Imagen de benchmarks del autor: `./benchmarks.png` (incluida en el repositorio)
- Adaptador LoRA PEFT: carpeta `lora/` del repositorio
