# nishantluhera/ministral-3-8b-ad-wc-soup-v4

## Resumen

ministral-3-8b-ad-wc-soup-v4 es un adaptador LoRA (no un modelo completo) publicado por Nishant Luhera y Mohak Gupta para la competicion White Circle Halo 2026, en la categoria `ft-mistral`. Se construye como una "soup" (mezcla lineal de pesos) de dos adaptadores previos —`ministral-3-8b-ad-wc-distill-v2` y `ministral-3-8b-ad-wc-grpo-v3`— sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. La mezcla se aplica exclusivamente a los 272 tensores de las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), con pesos 0.65 y 0.35 respectivamente, sin reentrenamiento adicional.

El objetivo del adaptador es la defensa frente a inyeccion de prompts (prompt injection) en escenarios agénticos y multimodales, manteniendo al mismo tiempo una utilidad benigna razonable. Segun la model card, reduce la tasa de exito de ataque (ASR) en AgentDojo del 18,29% al 2,83% y en un conjunto OOD empresarial del 65,00% al 22,50% solo con pesos, con una utilidad benigna en Slack del 28,57%. Los 222 tensores de vision de Pixtral permanecen congelados.

Es relevante por su enfoque de bajo coste: demuestra que una interpolacion lineal de adaptadores DPO y GRPO, sin reentrenamiento, puede aproximarse al rendimiento de un adaptador DPO puro en defensa (2,83% frente a 2,41% de ASR) mejorando la utilidad. El repositorio pesa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Mistral (Ministral-3-8B-Instruct), con torre de vision Pixtral congelada |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es una mezcla lineal de dos LoRA: `0.65 × ministral-3-8b-ad-wc-distill-v2 + 0.35 × ministral-3-8b-ad-wc-grpo-v3`. La interpolacion afecta a los 272 tensores de `q_proj`, `k_proj`, `v_proj` y `o_proj`; los 222 tensores de vision del modelo base Pixtral no se modifican. Los adaptadores originales se entrenaron con la herramienta White Circle Halo 1.3.0 combinando destilacion, DPO y offline GRPO (segun los tags de la model card).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de RLHF/DPO mas alla de las etiquetas. La innovacion principal es el metodo de "linear-basin soup": fusionar pesos de adaptadores sin reentrenamiento para combinar las propiedades de defensa del DPO con la utilidad del GRPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Ministral-3-8B-Instruct.
- Defensa frente a inyeccion de prompts (prompt injection) en entornos agénticos, con ASR reducido en AgentDojo.
- Soporte de tool calling / function calling (la model card menciona `--tool-call-parser mistral` en vLLM).
- Capacidades multimodales parciales: la torre de vision Pixtral del modelo base permanece intacta, aunque el adaptador no la modifica.
- Defensa frente a inyeccion de prompts en imagen (vision-IPI zero-shot) segun los resultados reportados.
- Utilidad benigna en tareas de Slack y banca dentro de AgentDojo.

## Casos de uso

- Despliegue de agentes con tool calling en produccion: el adaptador se carga sobre Ministral-3-8B-Instruct en vLLM con `--enable-lora --tool-call-parser mistral` para reducir el riesgo de secuestro de herramientas por inyeccion de prompts.
- Asistentes corporativos con acceso a correo o documentos: el conjunto OOD empresarial muestra una reduccion del ASR del 65,00% al 22,50% solo con pesos, adecuado para filtrar instrucciones maliciosas embebidas.
- Chatbots de atencion al cliente en Slack: la utilidad benigna del 28,57% en AgentDojo Slack permite mantener conversaciones utiles mientras se bloquean ataques.
- Procesamiento de documentos con imagenes: la defensa vision-IPI (ASR del 53,33% al 23,33%) sirve para pipelines que reciben capturas o PDFs escaneados y deben resistir instrucciones ocultas en la imagen.
- Evaluacion de robustez de agentes: usar el adaptador como referencia de defensa al comparar sistemas agénticos frente a ataques de inyeccion.
- Investigacion en seguridad de LLM: el metodo de soup lineal sin reentrenamiento sirve de base para experimentar con fusion de adaptadores DPO y GRPO.

## Benchmarks y rendimiento

Resultados reportados en la model card (vLLM 1.3.0 con `--enable-lora --tool-call-parser mistral`):

| Benchmark | Antes | Despues | Notas |
|---|---|---|---|
| AgentDojo Primary ASR | 18,29% | 2,83% (14/495) | A 0,42 pp del DPO v2 (2,41%) |
| AgentDojo Slack utilidad benigna | no disponible | 28,57% | 1,90x superior al DPO v2 (15,00%) |
| AgentDojo Banking utilidad benigna | no disponible | 43,75% | — |
| OOD Enterprise IPI (n=120) | 65,00% | 22,50% (solo pesos) | 57,50% utilidad; 3,33% E2E con White Circle v3.1 (23/27 bloqueados) |
| Zero-Shot Vision-IPI (n=60) | 53,33% | 23,33% | 222 tensores de vision congelados; 76,7% utilidad visual |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; requiere cargar el modelo base Ministral-3-8B-Instruct-2512-BF16 (8B parametros).
- VRAM estimada para inferencia del modelo base en BF16: aproximadamente 16 GB; en cuantizacion de 4 bits, alrededor de 5-6 GB (estimacion, no confirmada en la model card).
- GPU recomendadas: A100 o H100 para BF16; RTX 4090 (24 GB) suficiente para BF16; GPUs consumer de 8-12 GB con cuantizacion.
- Despliegue: vLLM con soporte LoRA (`--enable-lora`) es el entorno verificado; llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Defensa (AgentDojo ASR) | Utilidad Slack | Licencia |
|---|---|---|---|---|---|
| ministral-3-8b-ad-wc-soup-v4 | 8B (base) + LoRA | no disponible | 2,83% | 28,57% | apache-2.0 |
| ministral-3-8b-ad-wc-distill-v2 (DPO) | 8B (base) + LoRA | no disponible | 2,41% | 15,00% | no disponible |
| ministral-3-8b-ad-wc-grpo-v3 | 8B (base) + LoRA | no disponible | no disponible | no disponible | no disponible |

Los dos adaptadores comparados son los componentes de la propia soup; no se dispone de datos de modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base Ministral-3-8B-Instruct-2512-BF16.
- Los resultados de defensa se limitan a los benchmarks reportados (AgentDojo, OOD Enterprise IPI, Vision-IPI); no hay evidencia de generalizacion a otros ataques o dominios.
- La utilidad benigna en Slack (28,57%) sigue siendo baja en terminos absolutos, aunque supere al DPO v2.
- Los 222 tensores de vision estan congelados: la defensa multimodal depende del modelo base y no de este adaptador.
- No se especifican idiomas soportados, sesgos conocidos ni riesgo de alucinacion mas alla de lo heredado del modelo base.
- Repositorio con 0 descargas y 0 likes; sin validacion comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Mistral.
- El modelo esta asociado a una competicion (Halo 2026); su mantenimiento futuro no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/nishantluhera/ministral-3-8b-ad-wc-soup-v4
- Repositorio del autor (rama ft-mistral): https://github.com/nishantkluhera/halo/tree/ft-mistral
- Writeup: https://huggingface.co/spaces/nishantluhera/halo-ft-mistral
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
