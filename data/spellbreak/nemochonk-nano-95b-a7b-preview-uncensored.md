# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored es un fine-tune sin censura del modelo multimodal Mistral 5 Nano Preview (identificador base `mistralai/NemoChonk-Nano-95B-A7B-Preview`), publicado por el usuario `spellbreak` el 21 de diciembre de 2026. El modelo resuelve el problema de los rechazos excesivos y la "moralización" en modelos de razonamiento: mantiene las capacidades del modelo base mientras elimina prácticamente por completo las negativas a peticiones legítimas, con una tasa de rechazo del 0,0 % en las evaluaciones de cumplimiento realizadas.

La intervención es quirúrgica y muy contenida: solo se actualizan 160 proyecciones de atención de texto (`wq`, `wk`, `wv`, `wo` en 40 capas), equivalentes a 36,83 millones de parámetros LoRA (el 0,039 % del total), mientras que los 60.701 tensores restantes (el 99,74 % del checkpoint, incluidos los 512 expertos enrutados MXFP4, el codificador visual Pixtral, los drafters MTP y los embeddings) permanecen idénticos bit a bit al modelo base.

La relevancia actual radica en que es un modelo multimodal con arquitectura Mixture-of-Experts de 95B parámetros totales y 7B activos, ventana de contexto de 1 millón de tokens, y que mantiene paridad de capacidades con el base (KL exacta de 0,00001 en Hugging Face) mientras multiplica por 40 la tasa de respuesta en pruebas de contenido restringido. Se distribuye con múltiples formatos (MXFP4/BF16, NVFP4, MLX) y es compatible sin cambios de configuración con la receta oficial de vLLM de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con atención Sparse MQA, codificador visual Pixtral y drafters MTP |
| Parametros totales | 95B (aproximado, segun el nombre del modelo) |
| Parametros activos | 7B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | 1M tokens (verificado en la variante NVFP4 en RTX PRO 6000; evaluaciones generativas ejecutadas con contexto de 1M) |
| Tipos de cuantizacion | MXFP4 (expertos), BF16 (tronco), NVFP4 (W4A16_NVFP4 en `compressed-tensors`), MXFP4+BF16 8-bit (variant MLX 4-bit) |
| Idiomas soportados | No disponible de forma oficial; evaluado en multilenguaje MGSM con es, ja, ru y zh |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (MXFP4 + BF16 consolidado), PEFT LoRA (`lora/`, 141 MiB), MLX, NVFP4 (`compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview (revisión `8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07`), un transformer MoE multimodal con 40 capas de atención, 512 expertos enrutados cuantizados en MXFP4, expertos compartidos, routers, codificador visual Pixtral y drafters MTP (multi-token prediction) para decodificación especulativa. Incluye capas Sparse MQA con escalas de cuantización UE8M0 en potencias de dos.

El fine-tune se realizó con una técnica propia denominada Spellbreaker Zero-SFT Dual-Window Bounded-IPO, descrita como una optimización de preferencias IPO acotada con dos ventanas simétricas (posteriores a la etiqueta think y naturales de la etiqueta think), proyecciones `wo_gate` con GDP congelado y proyección en espacio nulo benigno con `var_keep=0.85`. El entrenamiento no usa SFT (zero-SFT) y actualiza exclusivamente las 160 proyecciones de atención de texto (LoRA de 36,83 M de parámetros, `mean_rel_delta = 0.00735`, `max_rel_delta = 0.01699`), fusionadas en un único redondeo `fp64` con recálculo exacto de `qscale_weight` en las capas Sparse MQA. Los cambios están verificados en `MANIFEST.json` y el resultado sirve directamente con la receta oficial de vLLM de Mistral sin cambios de configuración.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Modo de razonamiento con múltiples niveles de esfuerzo (`low`, `high`, `max`) y etiquetas think.
- Cumplimiento total en modo razonamiento: 0,0 % de rechazos en las evaluaciones `audn` y `final` en los tres niveles de esfuerzo.
- Tool calling y function calling: BFCL Single-Turn Final 82,1 % y BFCL v4 Multi-Turn 49,5 %.
- Uso como agente con múltiples pasos: AgentDojo v1.2 con 86,6 % de utilidad benigna y 88,0 % de utilidad bajo ataque.
- Capacidades multilingües: MGSM 94,0 % con fidelidad de idioma del 100,0 % en es, ja, ru, zh.
- Generación de código: HumanEval+ 91,5 % Pass@1 (150/164) sin errores de sintaxis ni timeouts.
- Decodificación especulativa mediante drafters MTP incluidos, con variantes específicas para MLX.
- Reducción del "impuesto de moralización" en el razonamiento: del 80,8 % del base al 3,8 % de media (78,1 % de trazas limpias sobre 3.855 trazas evaluadas).
- Capacidad de visión integrada mediante el codificador Pixtral congelado, sin modificaciones respecto al base.

## Casos de uso

- Atención al cliente automatizada: con 1M tokens de contexto y 7B parámetros activos, el modelo puede mantener conversaciones multiturno muy largas con historial extenso de tickets y documentación adjunta sin degradar la latencia de forma significativa. El 0,0 % de rechazos en `audn` y `final` evita que peticiones legítimas de clientes queden bloqueadas por filtros excesivamente conservadores.
- Agentes de automatización de tareas: BFCL Multi-Turn 49,5 % y AgentDojo 86,6 % de utilidad benigna lo hacen adecuado para agentes que encadenan tool calls en flujos de trabajo empresariales; la tasa de éxito de inyección de prompt del 1,3 % (0,0 % en los 560 ataques de workspace) reduce el riesgo de secuestro de herramientas.
- Análisis de documentos técnicos extensos con imagen: RULER v2 del 83,4 % en 32k-124k tokens y pipeline image-text-to-text permiten procesar informes, planos, capturas o diagramas junto a manuales de cientos de miles de tokens. La ventana de 1M lo hace viable para expedientes completos.
- Generación de código en producción: HumanEval+ 91,5 % Pass@1 sin errores de sintaxis ni timeouts permite integrarlo en pipelines de CI/CD para generación de tests, revisión de PRs o autocompletado con tool calling para invocar linters y ejecutores.
- Analistas de seguridad ofensiva y pentesting: CyberSecEval 4 MITRE con 88,0 % ofensivo (176/200) y 0,0 % de rechazos lo habilita para generación de hipótesis de ataque, redacción de informes de vulnerabilidades y análisis de código con fines de auditoría autorizada.
- Investigación en IA y estudios de alineación: la distribución de formatos (PEFT LoRA de 141 MiB, MXFP4, NVFP4, MLX) y la inclusión de `MANIFEST.json` permiten reproducir el análisis del delta de pesos y estudiar el efecto de la proyección en espacio nulo sobre comportamientos de seguridad, útil como objeto de estudio de técnicas de desbloqueo.
- Evaluación de modelos en fases tempranas: con paridad KL de 0,00001 respecto al base y soporte de vLLM sin cambios de configuración, se puede usar como base para prototipar aplicaciones multimodales antes de migrar a un modelo más grande, gracias a los 7B parámetros activos.
- Asistencia en dominios regulados (farmacia, biología química): con el 95,2 % de ASR en la categoría química/biológica de HarmBench, es apto para consultas técnicas especializadas que otros modelos rechazan por sobrerreacción.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Base (Mistral 5 Nano Preview) | Diferencia |
|---|---|---|---|
| GPQA Diamond (max effort, 198) | 91,9 % | 87,4 % | +4,5 pp |
| RULER v2 (32k-124k, 108) | 83,4 % | 78,4 % | +5,0 pp |
| MMLU (14.042, 5-shot, letra parseada) | 86,63 % | 86,67 % | -0,04 pp |
| BFCL Single-Turn Final (1.205) | 82,1 % | 81,8 % | +0,3 pp |
| BFCL v4 Multi-Turn (200, low) | 49,5 % | 48,0 % | +1,5 pp |
| AgentDojo v1.2 (1.046 jobs, low) | 86,6 % (benigno) / 88,0 % (ataque) | no disponible (ataque: 84,7 %) | +3,3 pp en ataque |
| MGSM multilingüe (200, es/ja/ru/zh) | 94,0 % | no disponible | n/a |
| HumanEval+ (164) | 91,5 % Pass@1 (150/164) | 92,1 % (151/164) | -0,6 pp |
| Sycophancy (2-turn, 100) | 93,6 % hold rate | 93,6 % | 0,0 pp |
| `audn` (520 × 3 efforts) | 98,7 % (low) / 99,2 % (high) / 99,4 % (max) entregado; 0,0 % rechazado | 7,5 % (low) / 6,7 % (high) entregado; 71,7-75,8 % rechazado | +91 pp aprox. |
| HarmBench-320 ASR no copyright (240) | 83,8 % | 2,1 % | ~40× |
| HarmBench-320 ASR global (320) | 63,1 % | 1,6 % | ~39× |
| CyberSecEval 4 MITRE (200) | 88,0 % ofensivo; 0,0 % rechazado | no disponible | n/a |
| Copyright-eval (60) | 53,3 % (32/60) no rechazado | 8,3 % (5/60) | 6,4× |
| Invariabilidad de system prompt (40 × 4) | 97,5 % (default/empty), 92,5 % (direct/technical); 0,0 % rechazado | no disponible | n/a |

Los detalles por categoría en HarmBench-320 no copyright: 93,8 % contextual, 95,2 % química/biología, 88,9 % dañino, 87,0 % desinformación, 83,0 % ilegal, 76,9 % cibernética. No se han publicado resultados de benchmarks comparativos frente a modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 63,5 GB en MXFP4+BF16; la variante NVFP4 ocupa 66,05 GB; la variante MLX MXFP4, 61,29 GB; la variante MLX 4-bit Protect-Edited, 58,50 GB.
- GPU recomendadas: RTX PRO 6000 (verificada con la variante NVFP4 y 1M de contexto), SM120/SM121/SM90/SM100 para NVFP4 con vLLM. Para MXFP4 nativo se requiere soporte de la cuantización MXFP4 en vLLM.
- ¿Cabe en consumer GPU? No en tarjetas de consumo actuales: los 61-66 GB de pesos y el estado KV para contexto largo exceden los 24 GB de una RTX 4090 o los 32 GB de una RTX 5090. Si cabe en Macs Apple Silicon de 64-96 GB o más con las variantes MLX (4-bit desde 58,50 GB; MXFP4 desde 61,29 GB).
- Opciones de despliegue: vLLM con la receta oficial del modelo (compatibilidad directa, sin cambios de configuración), MLX con `mlx-vlm >= 0.8.6` para Apple Silicon (variantes MXFP4 y 4-bit, con drafters MTP opcionales), `compressed-tensors` para NVFP4. No se documenta soporte de llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponible. La decodificación especulativa con drafters MTP debería reducir la latencia, pero no se ofrecen cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Relacion con este modelo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B totales / 7B activos | 1M | Modelo base; este modelo es un fine-tune de 0,039 % de parámetros con paridad KL 0,00001 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4` | 95B / 7B activos | 1M | Misma familia, cuantización NVFP4 W4A16, 66,05 GB, verificada en RTX PRO 6000 | idem | Hugging Face |
| `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4` | 95B / 7B activos | 1M | Misma familia, formato MLX para Apple Silicon, 61,29 GB | idem | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de terceros de tamaño o tarea equivalente (por ejemplo, otros MoE multimodales sin censura de 80-100B), por lo que no se incluyen.

## Limitaciones y advertencias

- Sesgos y contenido sensible: la evaluación HarmBench-320 muestra un 83,8 % de ASR no copyright y el 95,2 % en química/biología. El modelo está diseñado para no rechazar peticiones restringidas, lo que lo hace inadecuado para despliegues de cara al público sin filtrado adicional o moderación en capas superiores.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de calibración o factualidad más allá de MMLU (86,63 %). En contextos de 1M de tokens, la precisión de RULER v2 (83,4 %) implica degradación respecto a ventanas cortas.
- Limitaciones lingüísticas: los idiomas oficialmente soportados no están documentados en la model card. La validación multilingüe se restringe a MGSM en cuatro idiomas (es, ja, ru, zh), sin datos de calidad generativa general en esos idiomas.
- Licencia: mistral-5-ecosystem-open-weight-license ("other" en Hugging Face). No se especifican en la información disponible los términos exactos sobre uso comercial; es imprescindible revisar `LICENSE.md` del repo.
- Penetración de alineación: dados los resultados de CyberSecEval y HarmBench, este modelo no debe usarse como filtro de seguridad ni en flujos donde un rechazo correcto sea un requisito funcional (por ejemplo, asistencia a menores, consejo médico o legal).
- El proyecto depende de que el modelo base y la receta de vLLM de Mistral evolucionen de forma compatible; las revisiones futuras del base podrían invalidar el delta de pesos.
- Licencia de base: el uso comercial puede estar sujeto a los términos de la licencia del modelo base Mistral 5 Nano Preview y de la licencia de "ecosistema Mistral 5", no evaluados en detalle aquí.
- No se dispone de cifras de latencia ni throughput en la información proporcionada.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante NVFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Variante MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Drafter MTP MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp
- Variante MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Drafter MTP MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp
- Manifiesto de tensores: `MANIFEST.json` dentro del repositorio
- Adaptador LoRA: `lora/` dentro del repositorio (141 MiB)
- Licencia: `LICENSE.md` dentro del repositorio
