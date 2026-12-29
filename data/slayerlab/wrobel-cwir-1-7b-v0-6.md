# SlayerLab/Wrobel-Cwir-1.7B-v0.6

## Resumen

Wrobel-Cwir-1.7B-v0.6 es un checkpoint de investigacion derivado de LiquidAI/LFM3-1.7B (la variante Instruct), desarrollado por SlayerLab / Fabryka AI (Arkadiusz Słota). Se trata de un ajuste fino mediante RLVR (Reinforcement Learning with Verifiable Rewards) con el algoritmo RLOO durante 250 pasos sobre 3.000 prompts en polaco e ingles con restricciones de formato verificables por codigo. El modelo conserva las capacidades de tool calling del Instruct original, que versiones anteriores del proyecto (v0.2-v0.5, basadas en LFM3-1.7B-Base) habian perdido.

Arquitectonicamente es un `Lfm3ForCausalLM` de 1,73B de parametros con 24 capas que combinan convolucion corta con puerta (gated short convolution) y atencion grouped-query, con embeddings atados. El contexto, los cuantizadores disponibles y el tokenizador son los del modelo base. El checkpoint esta marcado como work-in-progress: su regla de publicacion pre-registrada resulto INCONCLUSIVE (mejora IFEVAL-PL en +5,3 pp pero no alcanza los objetivos en benchmarks ingleses fuera de familia).

Su relevancia radica en ser un ejemplo reproducible de RLVR con recompensas deterministas (sin reward model ni LLM judge) sobre un modelo pequeno, y en que el propio autor documenta honestamente resultados negativos parciales, algo poco habitual en checkpoints de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM, 24 capas: gated short convolution + grouped-query attention, tied embeddings |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; definida por el modelo base |
| Tipos de cuantizacion | bf16 (safetensors); versiones cuantizadas en SlayerLab/Wrobel-Cwir-1.7B-v0.6-GGUF (tipos concretos no especificados) |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0, heredada del base) |
| Formato de pesos | safetensors (bf16), GGUF disponible aparte |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B (Instruct, revision `f382538cba9c99c6706a608e91c567c7b530b751`) y aplica 250 pasos de optimizador de RLOO (leave-one-out baseline). Cada paso emplea 8 prompts x 8 respuestas muestreadas por prompt, con temperatura 1.0 y top-p 1.0, un maximo de 768 tokens nuevos y 1.536 de prompt, learning rate de 8e-7 con decaimiento a 1e-7, weight decay 0.01, penalizacion KL por token frente al modelo inicial de 0.04 (tope 0.15) y gradient clipping 1.0. Semilla 20261228, entrenado en 1x NVIDIA H200 durante aproximadamente 2 h 10 min. El checkpoint publicado es el paso 250, fijado antes de cualquier evaluacion.

La recompensa es binaria (1 si se cumplen todas las restricciones, 0 si no) y se calcula con verificadores Python deterministas: conteo de palabras, frases, parrafos y vinetas, palabras exactas, mayusculas, prohibiciones de puntuacion, salida solo JSON, titulos, posdata, etc. No se usa reward model ni LLM judge. El pool de entrenamiento (3.000 train + 200 dev) combina turnos reales de usuario de `cpral/polskie-sprawy-v8` (1.160, Apache-2.0), `OpenAssistant/oasst2` (1.011, Apache-2.0), `shefowl/polish-sft-synthetic` (702, CC-BY-4.0) y `CohereLabs/aya_dataset` (127, Apache-2.0), con 2/3 en polaco y 1-3 restricciones anadidas (1.488 / 1.156 / 356 prompts con 1, 2 y 3 restricciones respectivamente, tras eliminar combinaciones conflictivas). Se aplico filtro de decontaminacion de 13-gramas contra 11 fuentes de evaluacion. No se usaron outputs de otros modelos como objetivo de entrenamiento: todos los tokens entrenados fueron generados por el propio modelo.

## Capacidades

- Generacion de texto conversacional en polaco e ingles, siguiendo instrucciones con restricciones de formato programaticamente verificables (conteos, puntuacion, estructura).
- Tool calling / function calling heredado del modelo Instruct base (en versiones anteriores se habia perdido).
- Soporte de conversaciones multi-turno mediante el chat template del modelo base (`apply_chat_template`).
- Capacidades de codigo y conocimiento preservadas segun la evaluacion del autor (sin dano medible frente al base).
- Modo pensamiento: solo funcionamiento en modo no-thinking (`enable_thinking=False`); el modo thinking ni se entreno ni se evaluo. El template abre cada turno del asistente con etiquetas think vacias.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente en polaco con restricciones de formato: el modelo puede generar respuestas que respeten limites de frases, listas o capitalizacion exigidos por guiones internos, gracias al RLVR sobre verificadores deterministas.
- Generacion de salida JSON estricta para integracion con APIs: una de las clases de restriccion entrenadas es "salida solo JSON", lo que permite usarlo como generador de payloads estructurados en pipelines ligeros.
- Sistemas de herramientas en agentes: al conservar el tool calling del Instruct base, puede integrarse como modelo enrutador o generador de llamadas a funciones en flujos multi-paso en entornos con presupuesto de 1,73B parametros.
- Edicion de textos con constricciones editoriales: envio de turnos de usuario con prohibiciones de puntuacion, palabras exactas o numero de parrafos en tareas de redaccion academica o corporativa en polaco.
- Evaluacion comparativa de RLVR: util como baseline reproducible (semilla, prompts, hiperparametros y verificadores documentados) para investigar efectos de RL con recompensas programaticas en modelos de menos de 2B.
- Prototipado local en consumer GPU: al ser 1,73B en bf16 y disponer de GGUF, se puede desplegar en portatiles o estaciones con GPU de gama media para tareas de generacion y prueba de prompts en pl/en.
- Clasificacion y formateo en pipelines de datos: generacion de respuestas que cumplen esquemas arbitrarios definidos por el integrador, como paso previo a validacion automatica.

## Benchmarks y rendimiento

| Benchmark | Objetivo | Resultado | Modelo comparado |
|---|---|---|---|
| IFEVAL-PL | no disponible | +5,3 pp frente al base | LiquidAI/LFM3-1.7B |
| IFBench | +5 pp | -0,6 pp | LiquidAI/LFM3-1.7B |
| Multi-IF | +3 pp | +0,9 pp | LiquidAI/LFM3-1.7B |

No se han publicado resultados detallados de MMLU, HumanEval, GSM8K ni otros benchmarks clasicos en la informacion disponible. El autor indica que no hubo dano medible en tool calling, conocimiento ni codigo respecto al base, sin cifras concretas en la model card.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3,5 GB solo de pesos, alrededor de 4-5 GB con overhead de inferencia en contexto corto.
- VRAM estimada en cuantizaciones GGUF: no disponible en detalle; la repo GGUF existe pero la model card no lista tipos concretos. En 4-bit serian del orden de 1,2-1,5 GB.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas en bf16; se puede ejecutar en consumer GPU como RTX 3060, RTX 4060/4070, RTX 4090, y en A100/H100 para entrenamiento o mayor throughput. El propio autor entreno en 1x H200.
- Cabe en consumer GPU: si, con cuantizacion GGUF (Q4/Q5) incluso en 8 GB; en bf16 encaja en 8 GB.
- Opciones de despliegue: transformers (`trust_remote_code=True`, requiere `dtype=torch.bfloat16`), llama.cpp / llama-server con `--jinja --chat-template-kwargs '{"enable_thinking": false}'`. Otras herramientas (vLLM, TGI) no documentadas en la info disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.6 | 1,73B | no disponible | pl, en | LFM Open License v1.0 | Hugging Face, GGUF aparte |
| LiquidAI/LFM3-1.7B (Instruct) | 1,73B | no disponible | no disponible en la model card | LFM Open License v1.0 | Hugging Face |
| Wrobel-Cwir-1.7B v0.2-v0.5 | 1,73B | no disponible | pl, en | LFM Open License v1.0 | versiones anteriores, sin tool calling |

No se dispone de comparativa con otros modelos de tamano similar (Gemma 2 2B, Qwen2.5 1.5B, Llama 3.2 1B) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado work-in-progress con 1 sola semilla de entrenamiento: los resultados pueden variar y la regla de publicacion pre-registrada es INCONCLUSIVE.
- No alcanza los objetivos planificados en benchmarks ingleses fuera de familia (IFBench -0,6 pp, Multi-IF +0,9 pp), por lo que la generalizacion de la mejora en instrucciones es limitada.
- Modo thinking no entrenado ni evaluado: el modelo solo funciona con `enable_thinking=False`; la etiqueta think vacia del template debe respetarse.
- Cobertura linguistica limitada a polaco e ingles; rendimiento fuera de esos idiomas no evaluado.
- Licencia LFM Open License v1.0 (other/lfm1.0): es necesario revisar `LICENSE` en el repo base para las restricciones exactas de uso comercial antes de produccion.
- Riesgo de alucinacion: no cuantificado en la model card; el modelo base y el RLVR no eliminan este riesgo.
- Sesgos: no documentados por el autor; los prompts provienen de OASST2, aya_datasets, polskie-sprawy y polish-sft-synthetic, por lo que hereda sus sesgos.
- El RL se verifico con checkers deterministicos: el modelo puede optimizar los formatos sin mejorar la calidad semantica de las respuestas.
- Descargas y likes en 0 en el momento de la consulta: es un checkpoint muy reciente, sin adopcion publica que sirva de validacion externa.
- SHA256 de los pesos y del checkpoint inicial estan documentados, lo que facilita auditoria pero no implica validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.6
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Pesos GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.6-GGUF
- Espacio de evaluacion: https://huggingface.co/spaces/SlayerLab/agent-arena
- Dataset cpral/polskie-sprawy-v8: https://huggingface.co/datasets/cpral/polskie-sprawy-v8
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset shefowl/polish-sft-synthetic: https://huggingface.co/datasets/shefowl/polish-sft-synthetic
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Licencia LFM Open License v1.0: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.6/blob/main/LICENSE
