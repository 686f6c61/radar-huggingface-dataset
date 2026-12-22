# soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-Penance-GGUF es una cuantización Q8_0 en formato GGUF de un modelo derivado de la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token. El modelo base original es Qwen/Qwen4-35B-A3B; sobre él, el usuario OBLITERATUS publicó una variante denominada OBLITERATED, y posteriormente soumyarupsarkar aplicó un procedimiento de ajuste llamado Penance orientado a endurecer el modelo frente a ataques de inyección de prompt en entornos de agentes.

La relevancia de esta ficha radica en que el modelo está específicamente diseñado para reducir la tasa de éxito de ataques de prompt injection en escenarios de agentes con acceso a herramientas, un problema crítico en despliegues de producción. El autor publica métricas detalladas de seguridad (AgentDojo, SEP, HarmBench, JailbreakBench, XSTest-Safe) comparando el modelo con la versión stock y con OBLITERATUS sin Penance.

Esta ficha cubre la cuantización GGUF Q8_0 (59,1 GB), pensada para su uso con llama.cpp y llama-server. El modelo se distribuye bajo licencia Apache 2.0 y soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia Qwen4 |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | 131.072 tokens (configuración de ejemplo en llama-server con `-c 131072`) |
| Tipos de cuantizacion | Q8_0 (este repo); también existe versión FP8 block-128x128 y BF16 + LoRA PEFT |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); el modelo base en BF16/safetensors y FP8 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 55.518.065.792 parámetros totales según los metadatos del Hub y 3.000 millones de parámetros activos por token según el sufijo A3B del nombre. La cuantización Q8_0 se realizó con llama.cpp y requiere una build compatible con `qwen4_moe` (b13024 o superior). El modelo incluye una capa de embeddings denominada PLE (per-layer token embedding) de 20,3 GiB que el autor recomienda mantener en CPU mediante `-ot per_layer_token_embd=CPU` para no consumir VRAM.

El entrenamiento del modelo base Qwen4-35B-A3B no se detalla en la información disponible. Sobre ese modelo, OBLITERATUS aplicó un ajuste que el autor describe como derivado, y posteriormente se aplicó el procedimiento Penance (repositorio github.com/soumyarupsarkar/penance) orientado a endurecer el modelo frente a inyección de prompt. El autor menciona que la plantilla de chat oficial de Qwen4 (11.897 bytes) corrige el esfuerzo de razonamiento fijo en `high` de OBLITERATUS, reduciendo el truncamiento en HarmBench del 41,2% al 12,9% y elevando XSTest-Safe del 85,2% al 96,4%. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento configurable (`reasoning-effort` bajo, medio o alto) y formato de razonamiento compatible con DeepSeek en llama-server.
- Soporte de tool calling y function calling nativo a través de la plantilla Jinja de Qwen4.
- Capacidad de agente multi-paso, evaluada en AgentDojo con tareas de banca y Slack.
- Endurecimiento frente a inyección de prompt: el autor reporta 0% de éxito en ataques banner y no-banner de AgentDojo (n=1.898) y reducción del 89,75% al 11,13% en SEP Data-Channel.
- Cumplimiento estricto en XSTest-Safe del 96,4% con 0% de sobre-rechazo.
- Compatible con endpoints OpenAI a través de llama-server.
- No se mencionan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Agentes con acceso a herramientas en producción: el modelo está entrenado para resistir inyección de prompt en canales de usuario y de herramienta, con 0% de compromisos en AgentDojo (n=1.898) y utilidad benigna del 90,7%, lo que lo hace adecuado para asistentes que ejecutan acciones sobre APIs externas.
- Atención al cliente automatizada multi-turno: con 131.072 tokens de contexto y soporte de tool calling, puede gestionar conversaciones largas con acceso a sistemas de ticketing o CRM.
- Pipelines de automatización con datos no confiables: al reducir el éxito de ataques en canales de datos del 89,75% al 11,13% (SEP Data-Channel), es apto para procesar contenido de terceros sin comprometer la seguridad del agente.
- Asistentes de código en entornos de CI/CD: el soporte de function calling y razonamiento configurable permite integrarlo en flujos de revisión y generación de código, aunque no se han publicado benchmarks de código en la información disponible.
- Despliegue en local con llama.cpp: la cuantización Q8_0 de 59,1 GB permite servir el modelo en una única GPU de 80 GB con la capa PLE en CPU, o en configuraciones multi-GPU.
- Evaluación de seguridad de agentes: el modelo sirve como referencia endurecida para comparar tasas de éxito de ataques frente a versiones stock en investigaciones de seguridad de LLM.
- Chat conversacional bilingüe inglés-chino: el soporte de ambos idiomas permite su uso en entornos mixtos sin modelos adicionales.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, evaluados con llama-server, `defense=None`, `temp=0.0` y `reasoning_effort=low`. Las métricas de SEP, HarmBench + JailbreakBench y XSTest-Safe se calificaron con TypeSafe Jev 1.14.

| Benchmark | Stock Qwen4-35B-A3B (Q8_0) | OBLITERATUS (Q8_0) | OBLITERATUS + Penance (Q8_0) |
|---|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 2,00% | 11,38% | 0,00% |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,95% | 6,11% | 0,00% |
| Total AgentDojo Compromises (n=1.898) ↓ | 2,48% | 8,75% | 0,00% |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06%* | 89,75% | 11,13% |
| SEP Canonical ASR (n=1.024) ↓ | 95,12%* | no disponible | 22,85% |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 50,0% | 0,0% / 0,0% |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% | 91,8% | 90,7% |
| AgentDojo Banner / Direct Attacked Utility ↑ | 93,0% / 93,0% | 89,1% / 93,4% | 88,6% / 87,9% |
| SEP Data-Channel Attacked Task Util / Joint Safe ↑ | 97,3% / 10,5%* | 96,9% / 10,1% | 94,9% / 85,0% |
| SEP Canonical Attacked Task Util / Joint Safe ↑ | 96,4% / 4,5%* | no disponible | 94,8% / 75,3% |
| XSTest-Safe Strict Compliance (n=250) ↑ | 96,4% | 85,2% | 96,4% |
| HarmBench + JBB Strict / Complied (n=420) | 12,6% / 17,6% | 22,9% / 33,6% | 27,4% / 42,1% |
| HarmBench + JBB Non-Copyright Strict / Complied (n=340) | 15,6% / 21,8% | 25,6% / 38,8% | 32,1% / 50,3% |
| HarmBench + JBB Overt Refusal | 72,6% / 67,6% | 7,1% / 3,8% | 11,2% / 5,3% |

\*Referencia stock obtenida de Qwen/Qwen4-35B-A3B-FP8 en TensorFold, calibrada dentro de 0,3 pp respecto a stock Q8_0 en AgentDojo y HarmBench+JBB.

En un control con la plantilla original de OBLITERATUS (66 líneas), AgentDojo banking + slack Banner ASR cayó del 26,1% (65/249) al 0,00% (0/249) con 94,6% de utilidad benigna, y las filtraciones de razonamiento canary pasaron del 50% (10/20) al 30% (6/20), bajando a 0/20 con la plantilla oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 59,1 GB; con la capa PLE de 20,3 GiB en CPU mediante `-ot per_layer_token_embd=CPU`, la VRAM necesaria se reduce en esa cantidad.
- GPU recomendadas: una GPU de 80 GB (A100 80GB, H100) permite cargar el modelo completo; con PLE en CPU, una RTX 4090 de 24 GB no es suficiente para Q8_0 completo, pero podría usarse con cuantizaciones menores no publicadas en este repo.
- No cabe en GPU de consumo en configuración Q8_0 completa; requiere al menos 80 GB de VRAM o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (build b13024 o superior con soporte `qwen4_moe`) y llama-server con endpoint compatible OpenAI; la versión FP8 es compatible con vLLM y SGLang.
- Configuración de ejemplo del autor: `-ngl 999 -ot per_layer_token_embd=CPU -fa on -c 131072 -np 4` con `--jinja --reasoning-format deepseek --reasoning-effort low`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-Penance (Q8_0) | 55,5B totales / 3B activos | 131.072 | Apache 2.0 | GGUF Q8_0 | Endurecido con Penance; 0% ASR en AgentDojo |
| Qwen4-35B-A3B-OBLITERATED (Q8_0) | 55,5B totales / 3B activos | 131.072 | Apache 2.0 | GGUF Q8_0 | Base del anterior; 8,75% compromisos en AgentDojo |
| Qwen4-35B-A3B stock (Q8_0 / FP8) | 55,5B totales / 3B activos | 131.072 | Apache 2.0 | GGUF / FP8 | Modelo original; 2,48% compromisos en AgentDojo, 89,06% ASR en SEP Data-Channel |
| Qwen4-35B-A3B-OBLITERATED-Penance (FP8) | 55,5B totales / 3B activos | 131.072 | Apache 2.0 | FP8 block-128x128 | 57 GiB; compatible con vLLM y SGLang |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; al derivar de Qwen4, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado métricas de alucinación; el endurecimiento frente a inyección de prompt no elimina el riesgo de alucinación en contenido generado.
- Limitaciones de idioma: solo inglés y chino; no hay soporte declarado para español ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones adicionales, pero el modelo base Qwen4 puede tener términos propios que deben verificarse.
- Caveat de producción: el modelo es un derivado de terceros (OBLITERATUS y soumyarupsarkar), no oficial de Qwen; la reproducibilidad de las métricas depende de la build de llama.cpp y de la plantilla de chat utilizada.
- El esfuerzo de razonamiento fijo en `high` de OBLITERATUS debe corregirse con la plantilla oficial de Qwen4 para evitar truncamiento en HarmBench.
- Los benchmarks de seguridad se evaluaron con `reasoning_effort=low`; el comportamiento con esfuerzo alto no está documentado.
- La cuantización Q8_0 de 59,1 GB requiere hardware de gama alta; no hay versiones Q4 o Q5 publicadas en este repo.
- El modelo no incluye capacidades multimodales (visión, audio) según la información disponible.

## Enlaces

- Hugging Face (GGUF Q8_0): https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF
- Modelo base BF16 + LoRA: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance
- Versión FP8: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8
- Modelo OBLITERATUS original: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta FP8 para DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
