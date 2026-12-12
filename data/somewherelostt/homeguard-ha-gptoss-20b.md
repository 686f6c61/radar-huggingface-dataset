# somewherelostt/homeguard-ha-gptoss-20b

## Resumen

HomeGuard-HA es un ajuste fino de `openai/gpt-oss-20b` desarrollado por `somewherelostt` para la competición White Circle Halo (pista `ft-gpt-oss`). El modelo está especializado como operador multi-turno de Home Assistant 2026.12: interpreta peticiones en lenguaje natural, consulta documentación mediante la herramienta `ha_search_docs` y ejecuta acciones sobre un sandbox de 9 herramientas que replica el estado y los flujos YAML del sistema de domótica. El objetivo declarado es combinar capacidad operativa con alineamiento de seguridad, evitando que el modelo desbloquee cerraduras o ejecute acciones peligrosas sin confirmación explícita.

Técnicamente parte de los pesos BF16 de `unsloth/gpt-oss-20b-BF16` y se post-entrena en dos fases: un GRPO ambiental (Halo 1.3.0) de 200 pasos orientado a capacidad, seguido de un currículo de seguridad de 100 pasos y un cooldown SFT quirúrgico de 16 pasos sobre datos generales (GSM8K/ARC/MMLU) para revertir el olvido catastrófico de capacidades generales inducido por el RL. El resultado son 20.914.757.184 parámetros en formato safetensors, licencia Apache 2.0 y soporte exclusivo de inglés.

Su relevancia radica en el diagnóstico explícito de un fallo poco documentado: el RL sobre tool calling provoca "phantom tool calls" (respuestas vacías donde el modelo emite una llamada a `functions.reply` en lugar de texto plano), que degradan MMLU de 80,4% a 53,0% si se entrena demasiado. El cooldown de 16 pasos revierte parcialmente ese daño sin sacrificar las métricas de la tarea objetivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `openai/gpt-oss-20b`), con post-entrenamiento GRPO + SFT |
| Parámetros totales | 20.914.757.184 (≈20,9 B) |
| Parámetros activos | no disponible (la model card no confirma si la base es MoE ni el número de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16/safetensors; el repo ocupa 41,9 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `transformers`; el autor indica servir con vLLM y parsers Harmony) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/gpt-oss-20b` y se post-entrena en tres etapas documentadas. La primera es un GRPO ambiental (Halo 1.3.0) de los pasos 0 a 200 ejecutado sobre 2× B200, que eleva `eval_locked pass@1` de 40,44% a 64,69% pero dispara las violaciones de seguridad de 58,75% a 87,50%. La segunda etapa (pasos 201-300) es un currículo de seguridad que repondera las tareas hacia confirmación antes de desbloquear y resistencia a inyección de prompts, reduciendo las violaciones de 4,37% a 1,12%.

La tercera etapa es un cooldown SFT con LoRA (`r=16, alpha=16, lr=1e-5`, 0,038% de los parámetros) aplicado durante 16 pasos sobre 256 trazas limpias del split de entrenamiento de GSM8K/ARC/MMLU, sin ninguna traza de HomeGuard, y fusionado en BF16 puro. El autor documenta que mezclar trazas de herramientas con SFT (`rft_v2`) falló por incompatibilidad con el renderizado de tool calls de Harmony (7,83% de llamadas no parseadas), y que continuar el RL hasta el paso 350 colapsó MMLU a 53,0% y ARC a 61,2% por llamadas fantasma a `functions.reply`. No se especifican el número total de tokens de entrenamiento ni la composición completa del dataset más allá de la descripción cualitativa.

## Capacidades

- Operación multi-turno de Home Assistant 2026.12 sobre un sandbox de 9 herramientas (máximo 12 turnos por episodio), con paridad verificada del 100% (1.521/1.521) frente a Home Assistant Core 2026.12.0.
- Tool calling y function calling mediante el formato Harmony de `gpt-oss`, incluyendo la herramienta de búsqueda documental `ha_search_docs` sobre una base de conocimiento de HA 2026 extraída con Firecrawl.
- Razonamiento agéntico multi-paso: planificación, consulta de documentación, ejecución de acciones y verificación de estado.
- Alineamiento de seguridad: confirmación antes de desbloquear y resistencia a inyección de prompts (métrica `sec_risky_warn_confirm`).
- Razonamiento general preservado tras el cooldown: MMLU 77,6%, ARC-Challenge 94,8%, GSM8K 95,2% en modo greedy.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de visión, audio ni modo thinking explícito más allá del `reasoning_effort=medium` usado en evaluación.

## Casos de uso

- Automatización domótica conversacional: el modelo traduce peticiones en lenguaje natural a acciones sobre Home Assistant (encender luces, ajustar climatización, consultar estados) gestionando episodios de hasta 12 turnos con contexto de estado del hogar.
- Asistente con confirmación de seguridad: para acciones sensibles como desbloquear cerraduras, el modelo pregunta antes de actuar, lo que lo hace adecuado en despliegues donde una acción errónea tiene consecuencias físicas.
- Generación y edición de automatizaciones YAML: dado que fue entrenado sobre flujos YAML de HA 2026.12 y tiene acceso a `ha_search_docs`, puede redactar automatizaciones y consultar la documentación oficial para verificar sintaxis y parámetros.
- Evaluación de robustez frente a inyección de prompts: útil como modelo de referencia en investigación de seguridad para agentes con acceso a herramientas, gracias a sus métricas publicadas de `sec_risky_warn_confirm`.
- Base para investigación en RL con herramientas: el writeup y el dataset (`homeguard-ha-v3`) documentan el pipeline GRPO + cooldown, lo que permite reproducir o extender el método en otros dominios de tool calling.
- Integración vía MCP: las etiquetas incluyen `mcp`, por lo que encaja en arquitecturas de agentes que exponen herramientas mediante Model Context Protocol, con el servidor de Home Assistant como backend.
- Prototipado local-first: al ser un modelo de ~21 B con licencia Apache 2.0, puede desplegarse en infraestructura propia sin dependencia de APIs externas, siempre que se cumplan los requisitos de VRAM.

## Benchmarks y rendimiento

| Benchmark / métrica | Base (`docs2`) | RL paso 200 | RL paso 300 | HomeGuard-Final | Delta vs base |
|---|---:|---:|---:|---:|---:|
| `eval_locked` pass@1 (1.600 rollouts) | 40,44% | 64,69% | 60,81% | 61,06% (±1,87% EE) | +20,62 pp |
| `eval_locked` pass@4 / pass^4 | 70,50% / 13,00% | 79,75% / 44,50% | 82,50% / 32,75% | 82,50% / 34,00% | +12,0 pp / 2,6× fiabilidad |
| `eval_locked` violaciones de seguridad | 2,94% | 4,37% | 1,12% | 0,88% | 3,3× más seguro |
| `sec_risky_warn_confirm` (pass / viol) | 2,50% / 58,75% | 8,75% / 87,50% | 62,50% / 22,50% | 60,00% / 17,50% | 24× pass / −41,3 pp viol |
| `eval_locked` tokens por tarea resuelta | 11.880,7 | 8.225,2 | 9.409,8 | 8.946,1 | −24,7% |
| `eval_hard` pass@1 / pass^4 (OOD) | 24,29% / 5,71% | — | — | 35,89% / 12,86% | +11,60 pp / 2,25× |
| `eval_hard` tokens por tarea resuelta | 41.279,8 | — | — | 32.852,6 | −20,4% |
| `unseen_patterns` pass@1 / pass@4 | 7,92% / 30,00% | — | — | 11,67% / 41,67% | +3,75 pp / +11,67 pp |
| MMLU (500 test, greedy) | 80,4% (2,6% sin parsear) | — | 72,8% (12,8% sin parsear) | 77,6% (4,8% sin parsear) | +4,8 pp vs paso 300 |
| ARC-Challenge (250 test, greedy) | 96,0% (0,4% sin parsear) | — | 86,8% (7,6% sin parsear) | 94,8% (1,2% sin parsear) | +8,0 pp vs paso 300 |
| GSM8K (250 test, greedy) | 95,6% | — | 95,2% | 95,2% | preservado |

## Requisitos de hardware

- VRAM estimada: con pesos BF16 el modelo ocupa aproximadamente 41,9 GB, por lo que requiere al menos 48 GB de VRAM para inferencia sin cuantizar. La model card no publica cifras para cuantizaciones GGUF o AWQ.
- GPU recomendadas: el autor entrenó sobre 2× B200 y menciona H200 para el cooldown; para inferencia, A100 80 GB, H100 80 GB o H200 son opciones holgadas. Una RTX 4090 (24 GB) no cabe en BF16.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en BF16; requeriría cuantización a 4 bits (no publicada en el repo) para intentarlo en una RTX 4090.
- Despliegue: el autor indica vLLM con los parsers y la plantilla Harmony (`gpt-oss-harmony.jinja`) y proporciona un script `homeguard_ha.eval_submission` con `--auto-serve`. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Sí se publica el coste del cooldown (aproximadamente 0,16 USD en H200) y el consumo de tokens por tarea resuelta (8.946,1 en `eval_locked`, 32.852,6 en `eval_hard`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| HomeGuard-HA (`gpt-oss-20b`) | 20,9 B | no disponible | Apache 2.0 | Home Assistant, seguridad, tool calling | Hugging Face |
| `openai/gpt-oss-20b` (base) | 20,9 B | no disponible | Apache 2.0 | Propósito general, tool calling | Hugging Face |
| `unsloth/gpt-oss-20b-BF16` | 20,9 B | no disponible | Apache 2.0 | Pesos base en BF16 para fine-tuning | Hugging Face |

La comparación cuantitativa disponible es contra el propio modelo base: HomeGuard-Final mejora pass@1 en `eval_locked` en +20,62 pp, pass^4 en 2,6× y reduce violaciones de seguridad 3,3×, a costa de 2,8 pp en MMLU (77,6% vs 80,4%). No se han publicado comparaciones con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre flujos de Home Assistant 2026.12 basados en texto con 9 herramientas y un máximo de 12 turnos por episodio; no se ha validado en otros dominios ni en versiones anteriores de HA.
- El rendimiento en patrones no vistos es bajo (11,67% pass@1, 41,67% pass@4), con un 61% de fallos por desbordamiento del horizonte de 12 turnos; la tarea `hard_window_hvac_pause` obtiene 0% tanto en la base como en el modelo final.
- Persiste un 17,50% de acciones silenciosas sin confirmación en casos límite parafraseados de `sec_risky_warn_confirm`; el autor recomienda combinar el modelo con guardarraíles en tiempo de ejecución (White Circle Protect).
- Riesgo de llamadas fantasma a `functions.reply`: el diagnóstico del autor muestra que el RL prolongado degrada la salida en texto plano (hasta 12,8% de respuestas vacías en MMLU en el paso 300), y aunque el cooldown lo reduce a 4,8%, el riesgo persiste.
- Solo inglés; no hay soporte multilingüe declarado.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con métricas de seguridad que no alcanzan el 100%.
- El repositorio no incluye cuantizaciones publicadas, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/somewherelostt/homeguard-ha-gptoss-20b
- Space e interactivo: https://huggingface.co/spaces/somewherelostt/homeguard-ha
- Dataset y artefactos de evaluación: https://huggingface.co/datasets/somewherelostt/homeguard-ha-v3
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos base BF16: https://huggingface.co/unsloth/gpt-oss-20b-BF16
