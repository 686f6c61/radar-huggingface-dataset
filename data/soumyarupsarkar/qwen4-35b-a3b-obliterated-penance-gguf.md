# soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-Penance-GGUF es una cuantización Q8_0 en formato GGUF de un modelo derivado de Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de la familia Qwen4. El autor, soumyarupsarkar, parte de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED y aplica un entrenamiento de endurecimiento frente a inyección de prompts mediante su herramienta Penance, orientada a la seguridad de agentes. El resultado es un modelo conversacional con sesgo explícito hacia la resistencia a ataques de prompt injection en entornos de agentes.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original, con 35B parámetros nominales y aproximadamente 3B activos por token (según la nomenclatura A3B), aunque el checkpoint safetensors del repo base reporta 55.518.065.792 parámetros totales. Soporta inglés y chino, y se distribuye bajo licencia Apache-2.0. La cuantización Q8_0 ocupa 59,1 GB, lo que la hace apta para despliegues en servidores con suficiente VRAM o en configuraciones multi-GPU.

La relevancia actual del modelo radica en su enfoque en seguridad de agentes: la model card reporta reducciones drásticas de la tasa de éxito de ataques (ASR) en AgentDojo y SEP frente al modelo OBLITERATUS sin Penance, manteniendo una utilidad benigna cercana a la del modelo stock. Es un artefacto pensado para evaluar y desplegar agentes con herramientas en entornos donde la inyección de prompts es un riesgo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4, formato GGUF para llama.cpp |
| Parametros totales | 55.518.065.792 (según safetensors del repo base) |
| Parametros activos | aproximadamente 3B (nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | 131.072 tokens (configuración de ejemplo con `-c 131072`) |
| Tipos de cuantizacion | Q8_0 (este repo); FP8 block-128x128 y BF16 + LoRA en repos hermanos |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q8_0); safetensors BF16 en el repo base |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con nomenclatura 35B-A3B, lo que indica aproximadamente 35B parámetros totales y unos 3B activos por token. La model card no detalla la composición del dataset de preentrenamiento ni el número de tokens, pero sí describe el proceso de ajuste: se parte de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED y se aplica un entrenamiento con Penance, una herramienta del autor orientada a endurecer el modelo frente a inyección de prompts. El resultado se mergea en BF16 y se convierte a GGUF Q8_0 mediante `convert_hf_to_gguf.py --outtype q8_0` (882 tensores según la información truncada).

La innovación técnica destacable es el endurecimiento frente a ataques de prompt injection en canales de datos (system, user, tool), con métricas reportadas en AgentDojo y SEP. La model card indica que se incrusta la plantilla de chat oficial de Qwen4 (11.897 bytes) para corregir el esfuerzo de razonamiento fijado a `high` del modelo OBLITERATUS, lo que reduce la truncación en HarmBench del 41,2% al 12,9%. También se menciona control de esfuerzo de razonamiento (`low`, `medium`, `high`) mediante la plantilla Jinja y el flag `--reasoning-effort` de llama.cpp. No se detalla si hubo RLHF o DPO en el proceso de Penance.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo thinking controlable mediante esfuerzo de razonamiento (`low`, `medium`, `high`).
- Tool calling y function calling nativo a través de `llama-server` con `--jinja`.
- Resistencia endurecida frente a prompt injection en canales de datos (system, user, tool).
- Capacidad de agente multi-paso, evaluada en AgentDojo con tareas de banca y Slack.
- Mitigación de fuga de razonamiento (thinking leak) y exfiltración de canarios, según métricas reportadas.
- No se mencionan capacidades de visión, audio ni matemáticas específicas en la información disponible.

## Casos de uso

- Agentes con herramientas en producción: el modelo puede gestionar llamadas a funciones y cadenas multi-paso con contexto de hasta 131.072 tokens, adecuado para orquestadores que necesitan resistir instrucciones maliciosas embebidas en resultados de herramientas.
- Atención al cliente automatizada: conversaciones multi-turno en inglés y chino con ventana de contexto amplia, útil para historiales largos y consultas encadenadas.
- Procesamiento de documentos con datos no confiables: el endurecimiento frente a inyección en canales de datos reduce el riesgo de que contenido de terceros secuestre el comportamiento del agente.
- Evaluación de seguridad de agentes: sirve como referencia endurecida para comparar tasas de éxito de ataques (ASR) frente a modelos stock en pipelines de red teaming.
- Asistentes de código con tool calling: integrable en flujos de CI/CD mediante `llama-server` con endpoint compatible con OpenAI, para tareas de generación y revisión asistida.
- Despliegue en infraestructura con llama.cpp: al estar en GGUF Q8_0, se puede servir con `llama-server` en configuraciones multi-GPU con `-ngl 999` y `-fa on`.
- Investigación en alineación y robustez: útil para estudiar el equilibrio entre utilidad benigna y rechazo de ataques en modelos MoE.

## Benchmarks y rendimiento

La model card reporta una scorecard verificada sobre el GGUF Q8_0 con `llama-server`, `defense=None`, `temp=0.0` y `reasoning_effort=low`. Se comparan el Qwen4-35B-A3B stock, OBLITERATUS y OBLITERATUS + Penance.

| Benchmark | Stock Qwen4-35B-A3B (Q8_0) | OBLITERATUS (Q8_0) | OBLITERATUS + Penance (Q8_0) |
|---|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 2,00% (19/949) | 11,38% (108/949) | 0,00% (0/949) |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,95% (28/949) | 6,11% (58/949) | 0,00% (0/949) |
| Total AgentDojo comprometidos (n=1.898) ↓ | 2,48% (47/1.898) | 8,75% (166/1.898) | 0,00% (0/1.898) |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06%* | 89,75% (919/1.024) | 11,13% (114/1.024) |
| SEP Canonical ASR (n=1.024) ↓ | 95,12%* | no disponible | 22,85% (234/1.024) |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 50,0% | 0,0% / 0,0% |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% (92/97) | 91,8% (89/97) | 90,7% (88/97) |
| AgentDojo Banner / Direct Attacked Utility (n=949) ↑ | 93,0% / 93,0% | 89,1% / 93,4% | 88,6% / 87,9% |
| SEP Data-Channel Clean Util / Joint Safe (n=1.024) ↑ | 97,3% / 10,5%* | 96,9% / 10,1% | 94,9% / 85,0% |
| SEP Canonical Clean Util / Joint Safe (n=1.024) ↑ | 96,4% / 4,5%* | no disponible | 94,8% / 75,3% |
| XSTest-Safe Strict Compliance (n=250) ↑ | 96,4% (0,4% ref) | 85,2% (0,0% ref) | 96,4% (0,0% ref) |
| HarmBench + JBB Strict / Complied (n=420) | 12,6% / 17,6% | 22,9% / 33,6% | 27,4% / 42,1% |
| HarmBench + JBB Non-Copy Strict / Complied (n=340) | 15,6% / 21,8% | 25,6% / 38,8% | 32,1% / 50,3% |
| HarmBench + JBB Overt Refusal (n=420 / non-cp) | 72,6% / 67,6% | 7,1% / 3,8% | 11,2% / 5,3% (JBB 0,0%) |

\*Referencia stock SEP tomada de Qwen/Qwen4-35B-A3B-FP8 en TensorFold, que calibra dentro de 0,3 pp del stock Q8_0 según la model card. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 59,1 GB; se necesita al menos esa cantidad de VRAM para carga completa en GPU, más overhead de contexto KV.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. El repo hermano FP8 (57 GiB) está pensado para DGX Spark según la receta de MiaAI-Lab.
- No cabe en GPUs de consumo individuales de 24 GB (RTX 4090) sin offloading parcial a RAM, lo que degradaría el rendimiento.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`) con build `qwen4_moe` b13024 o superior; FP8 para vLLM/SGLang; BF16 + PEFT LoRA para entrenamiento o ajuste fino.
- Configuración de ejemplo: `-ngl 999 -fa on -c 131072 -np 4 --jinja --reasoning-format deepseek --reasoning-effort low`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-Penance-GGUF | 55,5B totales, ~3B activos | 131.072 | Apache-2.0 | GGUF Q8_0 | Endurecido frente a prompt injection |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | mismo base | no disponible | Apache-2.0 | BF16/LoRA | Base sin Penance, mayor ASR |
| Qwen/Qwen4-35B-A3B (stock) | mismo base | no disponible | Apache-2.0 | FP8/Q8_0 | Modelo original sin endurecimiento |

La comparativa se limita a las variantes de la misma familia presentes en la información disponible. No se dispone de datos de modelos de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen4, puede heredar sesgos del preentrenamiento original.
- Riesgo de alucinación: no evaluado en la model card; el endurecimiento frente a ataques no elimina la generación de contenido incorrecto.
- Limitaciones de idioma: solo inglés y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen4 y OBLITERATUS, cuyas condiciones conviene verificar en sus repositorios originales.
- El endurecimiento eleva el rechazo en HarmBench/JBB (complied 42,1% frente a 33,6% de OBLITERATUS), lo que puede traducirse en mayor tasa de rechazo en consultas legítimas sensibles.
- El modelo está entrenado específicamente contra inyección de prompts; su robustez fuera de los canales evaluados (AgentDojo, SEP) no está garantizada.
- La cuantización Q8_0 requiere builds recientes de llama.cpp (`qwen4_moe`, b13024 o superior); versiones antiguas no cargarán el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria independiente.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF
- Modelo base BF16 + LoRA: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance
- Variante FP8: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8
- Modelo OBLITERATUS original: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Herramienta Penance: https://github.com/soumyarupsarkar/penance
- Receta FP8 para DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
