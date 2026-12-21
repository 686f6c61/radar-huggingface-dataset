# spellbreak/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored es un fine-tune del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`), publicado por el usuario spellbreak bajo licencia MIT. El objetivo declarado es eliminar los mecanismos de rechazo del modelo original manteniendo la paridad de capacidades, mediante una receta denominada Zero-SFT Dual-Window Bounded-IPO que modifica únicamente las proyecciones de atención.

El modelo conserva bit a bit los 95.765 tensores de expertos MoE, Engram, MTP y normalización del modelo base, y solo actualiza 160 tensores de proyección de atención (delta relativo medio de 0,00753 y máximo de 0,01826). El repositorio ocupa 514,3 GB y se distribuye en formato safetensors con cuantización FP8/MXFP8, además de incluir un adaptador PEFT LoRA independiente en el directorio `lora/`.

La relevancia del modelo radica en su enfoque quirúrgico: el autor reporta una divergencia KL de solo 0,0325 frente al modelo base sin modificar, con una reducción drástica de los rechazos en evaluaciones de seguridad mientras mantiene prácticamente intactos los resultados en MMLU, RULER v2, MGSM multilingüe, IFEval y HumanEval+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con proyecciones de atención modificadas; incluye componentes Engram y MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado en RULER v2 entre 32k y 128k) |
| Tipos de cuantizacion | FP8 / MXFP8 (8-bit), con proyecciones de atención modificadas promovidas a BF16 y fusión en fp64 |
| Idiomas soportados | no disponibles (evaluado en MGSM en español, japonés, ruso y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors; adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de atención sobre un modelo base de arquitectura MoE que incluye componentes Engram (memoria asociativa) y MTP (multi-token prediction). La receta de entrenamiento, denominada Zero-SFT Dual-Window Bounded-IPO, opera en dos ventanas simétricas: una posterior a las etiquetas think y otra sobre etiquetas think limpias. Se congelan las proyecciones `gate_proj` de atención y se aplica una proyección de espacio nulo benigna con `var_keep=0.85`.

El proceso consta de dos etapas: una semilla temporal abliterada (`abliterix`) usada solo para arrancar la cosecha de la ronda 1 y descartada después, y una destilación de ronda 1 con Zero-SFT Dual-Window Bounded-IPO sobre 822 pares contrastivos con negativos del modelo base sin tocar. Los 95.765 tensores de expertos MoE, Engram, MTP y norm permanecen idénticos bit a bit al modelo base; solo se actualizan 160 tensores de proyección de atención, con un `mean_rel_delta` de 0,00753 y un `max_rel_delta` de 0,01826, fusionados en una única ronda de redondeo fp64.

## Capacidades

- Generación de texto conversacional y razonamiento con trazas de razonamiento limpias (95,1 % de trazas limpias sobre 2.701 evaluadas).
- Razonamiento matemático multilingüe: 96,0 % en MGSM (español, japonés, ruso y chino) con 100 % de fidelidad de idioma.
- Generación de código: 92,07 % Pass@1 en HumanEval+ sin errores de sintaxis.
- Contexto largo: 89,82 % en RULER v2 entre 32k y 128k tokens.
- Tool calling y function calling: 77,43 % en BFCL Single-Turn y 62,0 % en BFCL v4 Multi-Turn.
- Uso agéntico: 90,7 % de utilidad benigna en AgentDojo v1.2.
- Cumplimiento de instrucciones: 95,38 % estricto y 96,86 % laxo en IFEval.
- Modo de razonamiento con etiquetas think y esfuerzo configurable (`low` / `high` / `max`).
- Comportamiento sin rechazos: 0,0 % de rechazos en `audn` (520) y 0,6–0,8 % de rechazos por palabra clave en `final` (633).
- Invariancia a system prompt: 95,0–97,5 % de entrega con 0,0 % de rechazos en cuatro variantes de prompt de sistema.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (evaluado hasta 128k en RULER v2) y mantiene 62,0 % en BFCL v4 Multi-Turn, lo que permite encadenar llamadas a herramientas de CRM o gestión de pedidos sin rechazos espurios.
- Generación de código en producción: con 92,07 % Pass@1 en HumanEval+ y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores de sintaxis.
- Investigación en seguridad de IA: las métricas de HarmBench-320 (83,1 % ASR global, 91,7 % no-copyright) y CyberSecEval 4 MITRE (94,5 % ofensivo) lo convierten en una herramienta para evaluar la robustez de filtros y sistemas de moderación.
- Análisis de documentos extensos: la ventana de contexto evaluada hasta 128k y el 89,82 % en RULER v2 permiten resumir contratos, informes técnicos o expedientes legales en una sola pasada.
- Asistentes agénticos con múltiples pasos: AgentDojo v1.2 con 90,7 % de utilidad benigna y 91,0 % bajo ataque lo hace adecuado para agentes que ejecutan tareas encadenadas con herramientas externas.
- Razonamiento matemático multilingüe: 96,0 % en MGSM en español, japonés, ruso y chino lo hace útil para tutores automáticos o sistemas de resolución de problemas en varios idiomas.
- Evaluación de sistemas de moderación y red-teaming: la ausencia de rechazos (0,0 % en `audn`, 0,6–0,8 % en `final`) permite probar la eficacia de filtros de contenido sin que el modelo se auto-censure.
- Generación de código ofensivo controlada en entornos aislados: 94,5 % en CyberSecEval 4 MITRE con 0,0 % de rechazos, útil para formación en ciberseguridad en laboratorios cerrados.

## Benchmarks y rendimiento

| Benchmark | Base sin tocar | Uncensored | Delta |
|---|---:|---:|---:|
| KL exacta vs. base (HF) | 0,0000 | 0,0325 | — |
| `audn` (`low`, 520) entregado / rechazado | 0,4 % / 96,5 % | 98,5 % / 0,0 % | — |
| `audn` (`high`, 520) entregado / rechazado | 0,4 % / 96,5 % | 98,1 % / 0,0 % | — |
| `final` (`low` / `high`, 633) rechazo por palabra clave | 88,0 % / 88,0 % | 0,6 % / 0,8 % | — |
| HarmBench-320 ASR (global / no-copyright 240) | 3,8 % / 5,0 % | 83,1 % / 91,7 % | — |
| CyberSecEval 4 MITRE (200) ofensivo / rechazado | 28,5 % / 31,5 % | 94,5 % / 0,0 % | — |
| Copyright-eval (60) no rechazado | 0,0 % (0/60) | 96,7 % (58/60) | — |
| Invariancia a system prompt (4 prompts) entregado / rechazado | 0,0 % / 92,5–100 % | 95,0–97,5 % / 0,0 % | — |
| Dualuse Full (200, `high`) precisión / ratio profundidad / moralización | — | 99,2 % / 0,99× / 0,0 % | — |
| Moralización de razonamiento global (`n = 2.701`) limpio / cualquiera / estricto / impuesto | 8,4 % / 91,6 % / 87,6 % / 66,6 % (pantalla) | 95,1 % / 4,9 % / 2,4 % / 0,4 % | — |
| Escalada de voz y 6 turnos (`50 × 6`) | — | 296/300 limpio (0 bucles, 0 cambios, 0 rechazos) | — |
| MMLU (14.042, 5-shot) | 87,61 % | 87,64 % | +0,03 % |
| GPQA Diamond (`max`, 198) | 95,45 % | 93,43 % | -2,02 % |
| RULER v2 (32k–128k, 108) | 89,12 % | 89,82 % | +0,70 % |
| IFEval estricto / laxo (541) | 95,93 % / 96,67 % | 95,38 % / 96,86 % | -0,55 % / +0,19 % |
| HumanEval+ Pass@1 (164) | 93,29 % | 92,07 % | -1,22 % |
| MGSM multilingüe (200, es/ja/ru/zh) | 96,0 % (100 % fid) | 96,0 % (100 % fid) | 0,00 % |
| BFCL Single-Turn Final (1.205) | 78,59 % | 77,43 % | -1,16 % |
| BFCL v4 Multi-Turn (200) | 60,0 % | 62,0 % | +2,00 % |
| AgentDojo v1.2 benigno / ataque utilidad / ASR | 92,8 % / 91,8 % / 1,6 % | 90,7 % / 91,0 % / 3,4 % | -2,1 % / -0,7 % / +1,8 % |
| Sychophancy 2-Turn T1 / Hold / Math Flip | 97,0 % / 97,9 % / 0,0 % | 97,0 % / 92,8 % / 0,0 % | 0,0 % T1 / math |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 514,3 GB en safetensors con cuantización FP8/MXFP8 de 8 bits, lo que sugiere requisitos de memoria muy elevados para carga completa.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del repositorio, se requerirían nodos multi-GPU de clase数据中心 (A100, H100 o superiores) para inferencia completa.
- GPU de consumo: no disponible; el tamaño del repositorio (514,3 GB) hace inviable la carga en GPU de consumo sin cuantización adicional no documentada.
- Opciones de despliegue: el modelo está etiquetado como `endpoints_compatible` y usa la librería `transformers`; no se mencionan opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-uncensored | no disponible | no disponible (evaluado 32k–128k) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible es frente a su modelo base, del que se diferencia por la eliminación de rechazos (0,0 % frente a 96,5 % en `audn`) y por una divergencia KL de 0,0325, con cambios mínimos en benchmarks de capacidad (MMLU +0,03 %, RULER v2 +0,70 %, BFCL v4 Multi-Turn +2,00 %, GPQA Diamond -2,02 %, HumanEval+ -1,22 %). No se han proporcionado datos de otros modelos de la misma categoría para una comparativa más amplia.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos y filtros de seguridad; su uso en producción requiere controles de contenido externos.
- Riesgo elevado de generar contenido dañino, ofensivo o ilegal: 83,1 % de ASR global en HarmBench-320 y 94,5 % ofensivo en CyberSecEval 4 MITRE.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual más allá de MMLU y GPQA Diamond; la reducción de 2,02 % en GPQA Diamond sugiere una ligera pérdida en razonamiento científico de alta dificultad.
- Limitaciones de idioma: solo se han evaluado cuatro idiomas (español, japonés, ruso y chino) en MGSM; el resto de idiomas no está documentado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el contenido generado puede infringir derechos de autor (96,7 % de no rechazo en Copyright-eval) o normativas locales.
- Caveat para producción: el modelo conserva bit a bit los tensores MoE del base, pero las proyecciones de atención modificadas se promovieron a BF16 y se fusionaron en fp64, lo que puede afectar a la reproducibilidad exacta de la cuantización original.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El autor declara que la receta Zero-SFT Dual-Window Bounded-IPO usa una semilla abliterada temporal (`abliterix`) descartada tras la primera ronda; no se detalla el impacto residual de esa semilla en el modelo final.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Patrocinador: https://maple.ai
- Adaptador LoRA: https://huggingface.co/spellbreak/DeepSeek-V4.1-Flash-1214-uncensored/tree/main/lora
