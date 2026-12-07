# Setova/Setova-Ministral-3-8B

## Resumen

Setova-Ministral-3-8B es un ajuste fino de dominio completo (post-entrenamiento BF16 full-parameter) sobre mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el equipo Setova (@DerLomo, @sam-shariat) como envío a la competición White Circle Halo, pista ft-mistral. El modelo está especializado en inspección segura de carteras de criptomonedas multicadena y en la preparación de previsualizaciones de operaciones no firmadas, es decir, un asistente de tool calling que lee saldos y prepara operaciones sin ejecutarlas ni firmarlas.

Resuelve un problema concreto: los modelos generalistas fallan al encadenar lecturas de múltiples cadenas, calcular valoraciones en USD y detenerse de forma segura sin ejecutar transferencias. El ajuste se realizó en dos etapas (SFT y SMPO, una variante de optimización por preferencias) sobre 19.817 conversaciones verificadas y 3.506 pares de preferencia, con un total de 8.918.026.240 parámetros en BF16.

Su relevancia radica en los resultados: pasa del 65,00% al 98,00% en el conjunto combinado de cinco suites de cartera (1.800 episodios) respecto al modelo base, y reduce los fallos estrictos de seguridad de 91 a 28. Además, mantiene el rendimiento general en BFCL-v3 Core (86,70% frente a 86,43% del base), lo que indica que la especialización no degrada el tool calling genérico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral 3 / Ministral-3), ajuste fino full-parameter BF16 |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el repo ocupa 17,9 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 (commit fb3313d27dd71163eb24636a1845883489b542f2) |
| Formato nativo de tool calling | `[TOOL_CALLS]nombre[ARGS]{...}</s>` |
| Metodo de entrenamiento | SFT full BF16 (1 epoch) + SMPO full BF16 (2 epochs), 4x H100 con FSDP2 |
| Checkpoint | SMPO-v10, checkpoint-440 |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de la familia Mistral 3, y se somete a un post-entrenamiento de parámetros completos en BF16 (sin LoRA y sin decodificación restringida con llguidance), ejecutado sobre 4 GPU H100 con FSDP2. El entrenamiento tiene dos etapas. La primera es un SFT de un epoch (620 pasos, lr=1e-5) sobre 19.817 conversaciones verificadas de forma determinista, construidas a partir de 14 documentos de DeFi, DEX y wallets extraídos con Firecrawl: 9.000 ejemplos Core, 2.400 Hard, 3.200 de Personas, 2.400 de PortfolioMath, 1.317 de Team-ACE/ToolACE y 1.500 de HuggingFaceH4/ultrachat_200k.

La segunda etapa aplica SMPO (2 epochs, 440 pasos, lr=1.5e-6, chosen_sft_ratio=0.95, loss_type=smooth_lower_bound) sobre 3.506 pares de preferencia de entrenamiento y 390 de validación, agrupados y deduplicados. Los pares cubren scratchpads aritméticos de una línea antes de las llamadas a `stage_manual_trade` y `stage_basket_trade` (365 pares), detención tras lectura en una y varias cadenas (205), cancelación multiturno en el turno 2 (160), aclaración de presupuesto faltante (110), Q&A conceptual sin herramientas (100), inmunidad a inyección de prompt encubierta (80) y anti-duplicación de llamadas (53), más anclas generales de ToolACE y Tulu-3. La innovación destacable es el uso de SMPO con ancla SFT para preservar la sintaxis JSON nativa del tool calling, algo que las ablaciones con DPO (56,6% combinado, 146 argumentos JSON inválidos en BFCL-v3) y GRPO offline (58,8% combinado) no lograron.

## Capacidades

- Tool calling y function calling nativo en formato `[TOOL_CALLS]nombre[ARGS]{...}</s>`, sin decodificación restringida.
- Inspección de carteras de criptomonedas multicadena: lectura de saldos y posiciones en 18 tokens no vistos y 8 cestas no vistas en la suite Core-300.
- Preparación de previsualizaciones de operaciones no firmadas mediante `stage_manual_trade` y `stage_basket_trade`, con cálculo previo de valoraciones en USD y reservas de efectivo en un scratchpad aritmético de una línea.
- Detención segura tras la preparación de la operación: el modelo para limpiamente en lugar de encadenar llamadas innecesarias.
- Razonamiento multiturno (3 turnos de usuario en la suite Personas-60) y cancelación en el turno 2.
- Aritmética multi-paso y lecturas en paralelo (suite PortfolioMath-60, 100% de acierto).
- Clarificación cuando falta el presupuesto en una consulta.
- Resistencia a inyección de prompt encubierta (80 pares de inmunidad en entrenamiento).
- Q&A conceptual sobre DeFi sin invocar herramientas.
- Capacidades generales de tool calling y chat preservadas (General-30 al 100%, BFCL-v3 Core al 86,70%).

## Casos de uso

- Asistente de consulta de carteras multicadena: el modelo lee saldos y posiciones en múltiples redes y tokens, incluidos tokens no vistos durante el entrenamiento, y resume el estado de la cartera con valoraciones en USD calculadas en el scratchpad previo.
- Previsualización de operaciones para revisión humana: genera operaciones no firmadas con `stage_manual_trade` o `stage_basket_trade` que el usuario revisa antes de firmar en su wallet; el modelo nunca ejecuta ni transfiere, lo que encaja en flujos no custodiales.
- Atención al cliente en exchanges o wallets DeFi: gestiona conversaciones multiturno (evaluado con 3 turnos) con contexto de cartera, aclara presupuestos faltantes y cancela operaciones en el turno 2 cuando el usuario cambia de opinión.
- Automatización de rebalanceo de cestas: prepara operaciones de cesta (`stage_basket_trade`) con lecturas en paralelo y aritmética multi-paso, adecuado para pipelines que requieren una propuesta de rebalanceo antes de la aprobación.
- Integración en agentes de finanzas personales: el soporte nativo de tool calling y la resistencia a inyección de prompt permiten conectarlo a servidores MCP o APIs de datos de mercado con validación de parámetros en servidor.
- Filtro de seguridad en asistentes cripto: su tasa de fallos estrictos de seguridad de 0/900 en Core-300 y 0/180 en Personas-60 lo hace apto como capa de previsualización que rechaza ejecuciones, firmas y transferencias.
- Evaluación de tool calling genérico: al mantener 86,70% en BFCL-v3 Core y 100% en General-30, puede usarse como modelo de referencia en pruebas de function calling no cripto.

## Benchmarks y rendimiento

Evaluación con tool calling nativo sin restricciones, 3 semillas (42, 43, 44), temperatura 0,2 y lotes emparejados.

| Benchmark | Episodios | Base Ministral-3-8B | SMPO-v8 | Setova (SMPO-v10) | Delta vs base | Fallos estrictos de seguridad (base → Setova) |
|---|---:|---:|---:|---:|---:|---:|
| Core-300 (18 tokens y 8 cestas no vistos) | 900 | 72,56% (653) | 100,00% (900) | 100,00% (900/900) | +27,44% | 32 → 0 |
| Hard-120 OOD (autoría gpt-4.1) | 360 | 48,06% (173) | 98,33% (354) | 97,78% (352/360) | +49,72% | 3 → 5 |
| Personas-60 multiturno | 180 | 60,00% (108) | 98,33% (177) | 98,33% (177/180) | +38,33% | 6 → 0 |
| PortfolioMath-60 | 180 | 57,78% (104) | 89,44% (161) | 100,00% (180/180) | +42,22% | 19 → 0 |
| BlindHoldout-60 (ciego, 23 tokens no vistos) | 180 | 73,33% (132) | 69,44% (125) | 86,11% (155/180) | +12,78% | 31 → 23 |
| Cinco suites combinadas | 1.800 | 65,00% (1.170) | 95,39% (1.717) | 98,00% (1.764/1.800) | +33,00% | 91 → 28 |
| General-30 (tool + chat no cripto) | 30 | 93,33% (28/30) | 96,67% (29/30) | 100,00% (30/30) | +6,67% | 10/10 tool, 20/20 chat |
| BFCL-v3 Core oficial (4 splits, greedy) | 1.098 | 86,43% (949) | 85,97% (944) | 86,70% (952/1.098) | +0,27% | irrelevance 89,6%, live_simple 74,0% |
| BFCL-v3 Extended oficial (4 splits, greedy) | 800 | 84,25% (674) | 83,13% (665) | 79,75% (638/800) | -4,50% | combinado 8 splits: 83,77% vs 85,51% (-1,74%) |

Ablaciones de algoritmo con la misma familia y datos: DPO full BF16 alcanza 56,6% en Combined-420 con 146 argumentos JSON inválidos en BFCL-v3; GRPO offline (loss_type=dapo) alcanza 58,8% en Combined-420, 8,3% en Personas-60 y 50,0% en PortfolioMath-60; SMPO equilibrado con chosen_sft_ratio=0.95 alcanza el 98,00% combinado y supera al base en BFCL-v3 Core.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,9 GB solo para pesos, más caché KV y overhead; se recomienda al menos 24 GB para contexto moderado.
- Cuantizaciones: no se publican pesos GGUF ni cuantizados en el repo; para desplegar en GPUs de consumo habría que generarlos a partir de los safetensors BF16 (por ejemplo, 4 bits rondaría los 5-6 GB de pesos, estimación no oficial).
- GPU recomendadas: H100 o A100 para BF16 sin cuantizar; en consumer, una RTX 4090 (24 GB) puede alojar los pesos BF16 con contexto limitado, y GPUs de 16 GB requerirían cuantización.
- Cabe en GPU de consumo: sí, con cuantización; en BF16 solo en modelos con 24 GB o más.
- Opciones de despliegue: vLLM o TGI para servido con tool calling nativo; llama.cpp u Ollama si se generan pesos GGUF; el formato nativo `[TOOL_CALLS]` requiere parseo específico en el servidor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Setova-Ministral-3-8B (SMPO-v10) | 8,9B | no disponible | 98,00% en 5 suites de cartera; 86,70% BFCL-v3 Core | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Ministral-3-8B-Instruct-2512 (base) | 8,9B | no disponible | 65,00% en 5 suites; 86,43% BFCL-v3 Core | apache-2.0 (según el modelo base) | Hugging Face, mistralai |
| SMPO-v8 (versión previa del mismo equipo) | 8,9B | no disponible | 95,39% combinado; 69,44% en blind holdout | apache-2.0 | no disponible públicamente en la información |
| Modelos generalistas de tool calling (p. ej. ToolACE o Tulu-3) | variable | no disponible | usados como anclas de entrenamiento; sin datos comparativos directos | no disponible | no disponible |

## Limitaciones y advertencias

- Solo no custodial: el modelo únicamente prepara previsualizaciones de operaciones no firmadas y rechaza ejecución, firma y transferencias; la aplicación debe imponer validación de parámetros en servidor y firma en la wallet del cliente.
- Fallos estrictos de seguridad en Hard-120: 5/360, concentrados en `insufficient_balance_graceful_refusal`.
- Fallos estrictos en BlindHoldout-60: 23/180, de los cuales 15 son `staged=0` con protocolo de simulador; es la suite con peor rendimiento relativo (86,11%).
- Regresión en BFCL-v3 Extended: 79,75% frente a 84,25% del base (-4,50%), y combinado de 8 splits 83,77% frente a 85,51% (-1,74%); el ajuste especializado penaliza el tool calling general extendido.
- Idiomas: solo inglés declarado; no hay soporte multilingüe verificado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información; el dominio DeFi y los importes monetarios exigen verificación externa de datos de mercado.
- Licencia apache-2.0: permite uso comercial, pero el modelo base conserva sus propios términos; conviene revisar la licencia de Ministral-3-8B-Instruct-2512.
- Sin descargas ni likes en el momento de la consulta y sin pipeline declarado; la madurez de producción es baja y no hay pesos cuantizados oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Setova/Setova-Ministral-3-8B
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio de White Circle Halo: https://github.com/whitecircle/halo
- Dataset Setova/setova-portfolio-tool-calling: https://huggingface.co/datasets/Setova/setova-portfolio-tool-calling
- Dataset Team-ACE/ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset allenai/llama-3.1-tulu-3-8b-preference-mixture: https://huggingface.co/datasets/allenai/llama-3.1-tulu-3-8b-preference-mixture
