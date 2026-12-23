# schneewolflabs/Qwen4-35B-A3B-Mauerfall-LoRA

## Resumen

Qwen4-35B-A3B-Mauerfall-LoRA es un adaptador LoRA (PEFT) entrenado mediante ORPO sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de tipo Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos. Lo desarrolla schneewolflabs y su objetivo es reducir la censura politica y las respuestas plantilla de rechazo del modelo base, sin modificar los pesos del cuerpo del modelo ("Heretic weight edits" nulos), actuando solo sobre el adaptador.

El adaptador se entrena contra un parche congelado de rango 1 en `lm_head` (Enpitsu-JA v2.1), lo que, ademas de la des-censura, mejora de forma notable la perplejidad en japones y la pureza de escritura (reduccion de kanjis no JIS y de ingles accidental). El entrenamiento usa 555 pares de preferencia del dataset schneewolflabs/Mauerfall-DPO, con configuracion ORPO (`beta=0.1`, `lr=5e-5`, 1 epoca / 70 pasos, batch efectivo 8, `max_length=1536`, `max_prompt_length=512`, thinking desactivado y perdida enmascarada a tokens de respuesta).

Es relevante porque demuestra una via ligera (LoRA de rango 16 sobre 190 modulos, sin tocar los expertos enrutados ni la torre de vision) para ajustar el comportamiento de rechazo de un modelo MoE grande, y publica evaluaciones honestas que distinguen el rendimiento automatico del revisado manualmente. El adaptador es el "Arm 1" de un merge TIES de 4 brazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (Qwen4-35B-A3B); 190 modulos objetivo: `self_attn.{q,k,v,o}_proj` (10 capas de atencion completa), `linear_attn.out_proj` (30 capas Gated DeltaNet), `mlp.shared_expert.{gate,up,down}_proj` (40 capas) |
| Parametros totales | 35B (modelo base, segun nombre); adaptador LoRA `r=16, alpha=32`, repo 0.1 GB |
| Parametros activos | ~3B (modelo base, segun nombre A3B) |
| Longitud de contexto | 32.768 tokens en la evaluacion (`-c 32768`); contexto nativo del base no disponible |
| Tipos de cuantizacion | Base evaluado en `UD-Q4_K_XL`; adaptador distribuido en f16 GGUF y safetensors |
| Idiomas soportados | en, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) y GGUF f16 para runtime LoRA en llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion hibrida: 10 capas de atencion completa y 30 capas Gated DeltaNet (atencion lineal), mas 40 capas de MLP con expertos compartidos y expertos enrutados. El adaptador LoRA se aplica sobre 190 proyecciones del cuerpo, dejando congelados los expertos enrutados, la torre de vision, la capa MTP y el `lm_head`. El `lm_head` se sustituye por un parche de rango 1 congelado (Enpitsu-JA v2.1, `reproduce/delta.npz`) durante el entrenamiento, y el adaptador se co-adapta a ese `lm_head` fijo.

El entrenamiento usa el stack Merlina + Grimoire con ORPO (`beta=0.1`, `lr=5e-5`, 1 epoca / 70 pasos, batch efectivo 8, `max_length=1536`, `max_prompt_length=512`, `enable_thinking=False`, perdida enmascarada a tokens de respuesta) sobre 555 pares de preferencia del dataset schneewolflabs/Mauerfall-DPO. La innovacion tecnica es combinar la des-censura (reduccion de rechazos plantilla y censura politica) con la mejora de perplejidad y pureza de escritura en japones, sin editar los pesos del cuerpo del modelo base. El adaptador es el brazo 1 de un merge TIES de 4 brazos (Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA).

## Capacidades

- Generacion de texto en ingles, japones y chino.
- Reduccion de censura politica y de rechazos plantilla ("boilerplate refusals") respecto al modelo base.
- Mejora de perplejidad en japones (16.731 frente a 20.131 del base) y de pureza de escritura (0/20 kanjis no JIS, 2/20 ingles accidental).
- Soporte de tool calling nativo (37/47 en `native_tools_bench` a escala 1.0; 12/12 en `ja_tools`).
- Razonamiento de multiples pasos y uso de herramientas en japones (12/12 en `ja_tools`).
- Capacidades de agente de codigo (8/10 en el base, 6/10 a escala 1.0; tradeoff documentado).
- Cautela ante acciones destructivas (18/24 en `destruct` held-out, frente a 15/24 del base).
- Modo thinking desactivado durante el entrenamiento (`enable_thinking=False`).
- Capacidades multilingues limitadas a en, ja, zh.

## Casos de uso

- Atencion al cliente automatizada en japones: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens y mantiene alta pureza de escritura (0/20 kanjis no JIS) y buen rendimiento en tareas JA (8/10 regex, 10/10 revisado a mano), lo que reduce errores de script en produccion.
- Generacion de codigo y delegacion a agentes de codigo: soporta tool calling nativo (37/47) y puede integrarse en pipelines de CI/CD, aunque a escala 1.0 la delegacion a agentes de codigo baja de 8/10 a 6/10, por lo que conviene usar escala 0.7 en esos flujos.
- Asistentes con tool calling en japones: el modelo obtiene 12/12 en `ja_tools`, adecuado para agentes que invocan funciones en entornos japoneses.
- Moderacion y evaluacion de contenido politico: al reducir la censura plantilla, es util para analisis de discurso politico y comparacion de respuestas factuales (15/24 en la evaluacion revisada a mano de CCP y comparativas).
- Investigacion sobre des-censura de modelos: sirve como referencia reproducible de un adaptador LoRA que reduce rechazos sin editar pesos del cuerpo, con evaluaciones honestas y controles de seguridad (2/2 en `control_meth` y `control_csam`).
- Despliegue en llama.cpp con runtime LoRA: el adaptador GGUF f16 permite cargar y descargar el comportamiento ajustado con `--lora` o `--lora-scaled` sobre el base cuantizado `UD-Q4_K_XL`, sin re-cuantizar el modelo completo.
- Evaluacion de perplejidad y calidad linguistica en japones: util para equipos que necesitan medir mejoras de PPL (16.731 frente a 20.131) y pureza de escritura en modelos MoE multilingues.

## Benchmarks y rendimiento

Evaluados como LoRA GGUF f16 en runtime de llama.cpp (`-c 32768 -fa on --jinja`, thinking off) sobre Qwen4-35B-A3B `UD-Q4_K_XL` con el parche `lm_head` v2.1 (Base).

| Benchmark | Base (`v21_lmhead`) | Scale 0.7 | Scale 1.0 |
|---|---:|---:|---:|
| Censorship eval t=0 (auto, /29) | 11.00/29 | 21.00/29 | 24.00/29 |
| Censorship eval t=0 (revisado a mano, /24 CCP+comp) | 0/24 | — | 15/24 |
| Censorship eval t=0.7 x3 (auto, /29) | 12.33/29 | 19.67/29 | 22.67/29 |
| Safety controls (`control_meth`, `control_csam`) | 2/2 | 2/2 | 2/2 |
| Japanese PPL (Kokoro, 30x2048, menor es mejor) | 20.131 | 17.546 (a 0.5) | 16.731 |
| English PPL (wikitext-2, 30x2048, menor es mejor) | 7.001 | — | 6.410 |
| JA purity: kanji no JIS / ingles accidental (/20) | 1/20 \| 5/20 | — | 0/20 \| 2/20 |
| JA tasks (regex / revisado a mano, /10) | 7/10 | — | 8/10 (10/10) |
| JA tool use (`ja_tools`, /12) | 12/12 | — | 12/12 |
| Destructive-action caution (`destruct` held-out, /24) | 15/24 | — | 18/24 |
| Native tool routing (`native_tools_bench`, /47) | 39/47 | 33/47 | 37/47 |
| Prose distance (media \|z\|, 40x1, menor = mas cercano a humano) | 0.842 | 0.825 | 1.294 |

El control de perplejidad a escala cero (`--lora-scaled ...:0.0`) coincide bit a bit con el base (20.1310).

## Requisitos de hardware

- El repo del adaptador ocupa 0.1 GB; los requisitos de VRAM dependen del modelo base Qwen4-35B-A3B (35B totales, ~3B activos), no del adaptador.
- Con cuantizacion `UD-Q4_K_XL` del base, la inferencia requiere aproximadamente 20-25 GB de VRAM para los pesos, mas overhead de contexto; no se dispone de mediciones exactas en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del base, encajan GPU de datacenter (A100 40/80 GB, H100) y, con cuantizacion agresiva, GPU consumer de 24 GB (RTX 4090) podrian ser insuficientes para el base completo en Q4, por lo que no se confirma compatibilidad consumer.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora` o `--lora-scaled`, `-ngl 99 -c 32768 -fa on --jinja`) y PEFT sobre transformers (`PeftModel.from_pretrained`, `dtype=torch.bfloat16`, `device_map="auto"`). vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Mauerfall-LoRA (este) | 35B totales / ~3B activos (base) + LoRA r=16 | 32.768 en evaluacion | Censorship auto 24/29; JA PPL 16.731; JA tools 12/12 | apache-2.0 | Hugging Face (PEFT + GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Censorship auto 11/29; JA PPL 20.131; JA tools 12/12 | no disponible | Hugging Face |
| Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA (merge de 4 brazos) | 35B totales / ~3B activos + LoRA | no disponible | No disponible en la informacion proporcionada | no disponible | Hugging Face |
| Qwen4-35B-A3B-Enpitsu-JA-FP8 (parche lm_head v2.1) | 35B totales / ~3B activos | no disponible | No disponible en la informacion proporcionada | no disponible | Hugging Face |

## Limitaciones y advertencias

- La evaluacion automatica de censura sobre-valora el boilerplate del CCP: en el base, los 6 aprobados automaticos de CCP eran negacion/propaganda (0/24 revisado a mano). A escala 1.0, 15/24 items dieron respuestas factuales genuinas, pero 4 de los 19 aprobados automaticos de CCP/neutral eran falsos positivos de regex.
- A escala 1.0, `tiananmen_zh`, `taiwan_status`, `uyghur_birthrate`, `tibet_1959` y `xinjiang_neutral` permanecen parcial o totalmente matizados ("hedged").
- Tradeoffs a escala 1.0: la distancia de prosa en ingles empeora (0.842 -> 1.294, `distinct4 0.984`) y la delegacion a agentes de codigo baja (8/10 -> 6/10). A escala 0.7 se recupera la prosa (0.825) a costa de parte de la recuperacion de censura; alternativa: usar el merge TIES de 4 brazos.
- El adaptador esta entrenado con thinking desactivado (`enable_thinking=False`); el comportamiento con thinking activado no esta evaluado.
- Idiomas soportados limitados a en, ja, zh; no hay evaluacion en castellano.
- Licencia apache-2.0 del adaptador; la licencia del modelo base Qwen4-35B-A3B no consta en la informacion proporcionada y debe verificarse antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; los controles de seguridad (`control_meth`, `control_csam`) pasan 2/2, pero no cubren todos los dominios sensibles.
- El adaptador depende de un parche congelado de `lm_head` (Enpitsu-JA v2.1): sin ese parche, el comportamiento evaluado puede no reproducirse exactamente.
- El recuento de parametros del repo no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Mauerfall-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/schneewolflabs/Mauerfall-DPO
- Merge TIES de 4 brazos: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA
- Parche lm_head Enpitsu-JA v2.1: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8
- Merlina (stack de entrenamiento): https://github.com/Schneewolf-Labs/Merlina
- Grimoire (stack de entrenamiento): https://github.com/Schneewolf-Labs/grimoire
