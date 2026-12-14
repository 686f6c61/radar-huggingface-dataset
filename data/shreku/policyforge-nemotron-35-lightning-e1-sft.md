# shreku/policyforge-nemotron-35-lightning-e1-sft

## Resumen

`policyforge-nemotron-35-lightning-e1-sft` es un adaptador LoRA (PEFT) publicado por el usuario `shreku` sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`. Su propósito es la compilación de enmiendas de políticas escritas a funciones Python restringidas y verificables (`decide(case)`), un dominio conocido como "PolicyForge" o compilación de políticas verificada por ejecución. El adaptador se entrenó mediante SFT sobre un conjunto de 685 filas (`shreku/policyforge-nemotron-e1-sft-clean`) y se presenta como participación en la competición White Circle Halo 2026 (track `ft-nemotron`).

El modelo hereda la arquitectura híbrida del base: 52 capas compuestas por 23 capas Mamba-2 (SSM), 23 capas MoE y 6 capas de atención, con un total de 30B parámetros y 3B activos (A3B). El adaptador ocupa 34,90 MB en formato safetensors y está pensado para cargarse sobre el modelo base en BF16. Su relevancia radica en que demuestra mejoras medibles en tareas de compilación de políticas y retención de capacidades generales (GSM8K, MMLU-Pro, IFEval) con un coste de adaptación muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 23 capas Mamba-2 (SSM) + 23 capas MoE + 6 capas de atención (base: Nemotron-3.5-Lightning-30B-A3B) |
| Parametros totales | 30B (modelo base); adaptador LoRA de 34,90 MB |
| Parametros activos | 3B (MoE, modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base se distribuye en BF16) |
| Idiomas soportados | en |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un modelo híbrido de 52 capas que combina 23 capas Mamba-2 (State Space Model), 23 capas de mezcla de expertos (MoE) y 6 capas de atención clásica. El entrenamiento del adaptador es un SFT (supervised fine-tuning) con LoRA sobre el dataset `shreku/policyforge-nemotron-e1-sft-clean` (685 filas), ejecutado con el framework White Circle Halo 1.3.0 sin modificaciones del núcleo. El checkpoint publicado corresponde a `checkpoint-86`, semilla `s303`.

La model card documenta además un estudio de "Mamba-2 Freeze Law": congelar las capas Mamba-2 (`r=0`, solo atención, 7,13 MB) reduce el `anchor_jsd` en un factor de 2,35× (de 4,87e-4 a 2,07e-4), mejora la retención en `B6 Macro` (74,95 %, sin olvido) y en `Tool-Use-80` (71/80), pero reduce la capacidad de RLVR multi-cláusula frente a Mamba-2 sin congelar. También se documenta una bifurcación de modo de razonamiento (`think=True` frente a `think=False`) a `@1024` tokens: el modo con razonamiento alcanza 171/200 en GSM8K con el 100 % de los límites de política, mientras que el modo sin razonamiento restaura `real_statutes` (65,4 %) e IFEval (38/42) a costa de bajar a 24/200 en GSM8K. Se menciona además un experimento V9.4 con atención `r=64` que fue rechazado por regresión en `real_statutes` (-15,75 pp) y en la tasa de falsos positivos de herramientas (3,1 % → 21,9 %).

## Capacidades

- Compilación de enmiendas de políticas escritas a funciones Python restringidas y verificables por ejecución (`decide(case)`).
- Generación de texto en inglés.
- Razonamiento con modo de pensamiento (`think=True`/`think=False`, etiquetas think).
- Retención de capacidades generales: GSM8K, MMLU-Pro e IFEval.
- Uso de herramientas (tool calling) evaluado en `Tool-Use-80`, con mejora en el slice `competing_tools` (43,8 % → 87,5 %).
- Ejecución verificada en sandbox C1 AST (restricted-Python).
- Soporte de agentes y trayectorias multi-paso (dataset `shreku/policyforge-agent-trajectories`).
- Capacidad multilingüe: limitada a inglés según la model card.

## Casos de uso

- Compilación de políticas regulatorias a código ejecutable: el modelo transforma enmiendas de estatutos federales (17 eCFR + Catala) en funciones `decide(case)` verificables, con un 100 % de ejecutabilidad en el conjunto `real_statutes`.
- CI/CD de políticas ("Compile-Once Policy CI/CD"): integrar el adaptador en un pipeline que compile cambios normativos y valide las funciones generadas dentro de un sandbox AST antes de desplegarlas.
- Auditoría y verificación de cumplimiento: generar funciones deterministas que permitan reproducir decisiones regulatorias y auditar su lógica paso a paso.
- Asistencia a equipos legales y de compliance: traducir texto normativo enmendado a lógica ejecutable que pueda revisarse y probarse automáticamente.
- Evaluación de retención de capacidades generales: usar el adaptador como caso de estudio de SFT con LoRA sobre modelos híbridos SSM+MoE, midiendo GSM8K, MMLU-Pro e IFEval.
- Investigación en post-entrenamiento eficiente: reproducir el estudio de congelación de Mamba-2 y la bifurcación de modo de razonamiento con un adaptador de 34,90 MB sobre el base BF16.
- Generación de trayectorias de agente: emplear el modelo en entornos donde se registran trayectorias multi-paso para análisis posterior (dataset de trayectorias publicado por el autor).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados externamente):

| Tarea | Dataset | Metrica | Valor | Notas |
|---|---|---|---|---|
| Execution-Verified Policy Amendment Compilation | PolicyForge dev (E1-SFT s303) | accuracy | 93,39 | Family-Macro B1; +2,49 pp vs Base 90,90 %; media de 3 semillas 94,06 % |
| Real Federal Statutes Compilation | Real Federal Statutes (17 eCFR + Catala) | accuracy | 79,83 | Family-Macro B1; +7,24 pp vs Base 72,59 %; 100 % ejecutable |
| Complex Policy Amendment Compilation | PolicyForge dev-hard (E1-SFT s303) | accuracy | 12,34 | Family-Macro B1; +7,03 pp vs Base 5,31 %; caps 55→16; p<1e-12 |
| General Capability Retention (B6 Macro & GSM8K) | PolicyForge B6 (442 items: IFEval + GSM8K + MMLU-Pro) | accuracy | 73,37 | B6 Macro; +22,80 pp vs Base 50,57 %; GSM8K 23→135/200 = +56,00 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 30B parámetros en BF16 (aproximadamente 60 GB de pesos), por lo que la inferencia en BF16 requiere GPUs de gama alta.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del base, se requerirían A100/H100 de 80 GB para BF16 sin cuantizar.
- Cabe en consumer GPU: no disponible; el base de 30B en BF16 no cabe en GPUs de consumo sin cuantización, y no se documentan cuantizaciones del adaptador.
- Opciones de despliegue: la model card menciona inferencia con vLLM en BF16 offline (`mamba_ssm_cache_dtype=float32`, decodificación greedy). No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa con alternativas de la misma categoría. La información proporcionada solo incluye comparaciones frente al modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (Base E0 s303: dev 90,90 %, real_statutes 72,59 %, dev-hard 5,31 %, B6 Macro 50,57 %). No se han publicado comparativas con otros adaptadores o modelos de compilación de políticas en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se documenta soporte multilingüe.
- Los benchmarks son declarados por el autor y figuran como `verified: false`; no hay verificación externa.
- El rendimiento en `dev-hard` es bajo en términos absolutos (12,34 %), aunque mejora respecto al base (5,31 %).
- El adaptador depende del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` en una revisión concreta (`a9904d24bcc1d289a1950fa9d2b978c47cf903b9`); cambios de revisión pueden afectar la compatibilidad.
- La licencia `openmdw-1.1` debe revisarse para uso comercial; la model card enlaza a https://openmdw.ai/license/1-1/.
- El estudio documenta que congelar Mamba-2 mejora la retención pero reduce la capacidad de RLVR multi-cláusula, y que el experimento V9.4 con atención `r=64` regresó en `real_statutes` y en la tasa de falsos positivos de herramientas; estos resultados deben tenerse en cuenta al reentrenar.
- Riesgo de alucinación en la generación de funciones `decide(case)` fuera del dominio de políticas: la verificación por ejecución en sandbox AST es la salvaguarda principal.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se documentan sesgos conocidos más allá de la limitación a inglés.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/shreku/policyforge-nemotron-35-lightning-e1-sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/shreku/policyforge-nemotron-e1-sft-clean
- Dataset de trayectorias de agente: https://huggingface.co/datasets/shreku/policyforge-agent-trajectories
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Rama de envío: https://github.com/shrreku/halo/tree/sub/ft-nemotron
- Writeup e Interactive Lab: https://policyforges.lovable.app/tracks/ft-nemotron
- Publicación en X: https://x.com/shreyashh_s/status/2132383173707489483
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
