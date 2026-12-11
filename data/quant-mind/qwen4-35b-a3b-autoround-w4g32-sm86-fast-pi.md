# quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi

## Resumen

Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi es una cuantizacion INT4 de tipo GPTQ/AutoRound del modelo Qwen4-35B-A3B, publicada por el usuario quant-mind. Se trata de un checkpoint de pesos de 4 bits (W4A16, grupo 32) en el que se ha fusionado, en fase de construccion, un adaptador LoRA entrenado con GRPO para el agente de programacion pi con esfuerzo de razonamiento `xhigh`. El resultado es un unico artefacto listo para servir sin necesidad de cargar LoRA en tiempo de ejecucion.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4; el checkpoint cuantizado declara 56.957.479.571 parametros totales en safetensors, aunque el nombre comercial hace referencia a 35B. La cuantizacion esta optimizada para GPUs con arquitectura sm_86 (RTX 3090), con atencion, Gated DeltaNet, expertos compartidos y PLE mantenidos en BF16, y solo los expertos enrutados y el `lm_head` en INT4.

La relevancia de esta ficha radica en que combina tres tecnicas en un solo artefacto: cuantizacion AutoRound W4G32, fusion de un adaptador de agente y un cabezal MTP de borrador para decodificacion especulativa. El autor reporta 318,3 tok/s de decodificacion a 8k de contexto en 2x RTX 3090 con TP2 y DFlash2, con un consumo de 19,1 GiB de VRAM por GPU. La licencia es Apache 2.0, heredada del modelo base y del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, con capas de atencion completa y Gated DeltaNet) |
| Parametros totales | 56.957.479.571 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor reporta pruebas a 8k y 32k, y un pool KV de 628.494 tokens) |
| Tipos de cuantizacion | INT4 GPTQ/AutoRound W4G32 en expertos enrutados y `lm_head`; BF16 en atencion, Gated DeltaNet, expertos compartidos y PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ, `qwen4_exp`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion completa en 10 capas y capas Gated DeltaNet en el resto, segun se deduce de la model card (menciona "10 full-attention layers"). La cuantizacion AutoRound aplica INT4 con grupo 32 a los expertos enrutados, mientras que el `lm_head` se cuantiza con GPTQ INT4 grupo 32 y se recalibra sobre las propias salidas del modelo. El resto de componentes (atencion, Gated DeltaNet, expertos compartidos y PLE) permanece en BF16.

El adaptador pi es un LoRA entrenado con GRPO para el agente de programacion pi con esfuerzo `xhigh`. Se fusiona unicamente en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` en BF16 de las 10 capas de atencion completa, con la formula `W' = W + (64/32) · B·A` calculada en fp32 y redondeada una sola vez a BF16. El checkpoint incluye un cabezal MTP (Multi-Token Prediction) de borrador con vocabulario de 65.536 filas, pensado para decodificacion especulativa con el drafter DFlash2. La model card no detalla el numero de tokens de entrenamiento del modelo base ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional y de codigo, con soporte para el agente de programacion pi.
- Razonamiento multi-paso con esfuerzos configurables (`off`, `low`, `high`, `xhigh`); el chat template por defecto usa `xhigh`.
- Tool calling y function calling, con parser `qwen3_coder` y parser de razonamiento `qwen3` en vLLM.
- Capacidad de continuacion de resultados de herramientas y streaming de tool calls.
- Decodificacion especulativa mediante cabezal MTP de borrador y drafter DFlash2 (7 tokens especulativos).
- Generacion multilingue: la model card reporta un ensayo en portugues brasileno de 1.300 palabras sin repeticion de 8-gramas.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Agente de programacion automatizado: el adaptador pi esta entrenado para el agente pi y reduce entre un 36% y un 47% los tokens de salida a esfuerzo `xhigh` sin perdida significativa de precision, lo que abarata tareas de edicion y generacion de codigo en pipelines de CI/CD.
- Servicio de tool calling en produccion: el modelo supera 28/30 y 30/30 en pruebas de tool calls opcionales y controles, con continuacion de resultados de herramientas, adecuado para asistentes que invocan APIs externas.
- Despliegue en hardware de consumo: con 19,1 GiB de VRAM por GPU en 2x RTX 3090, permite servir un MoE de 57B parametros en estaciones de trabajo con dos GPUs consumer.
- Generacion de codigo en produccion: soporta tool calling y se integra en pipelines mediante vLLM 0.34.0 con los parches Qwen4 publicados por el autor.
- Razonamiento con esfuerzo configurable: el chat template mapea los nombres de esfuerzo de OpenAI (`none`, `minimal`, `medium`, `max`) a los del modelo, lo que facilita integrarlo en aplicaciones que ya usan esa convencion.
- Generacion de texto largo multilingue: el autor reporta un ensayo de 1.300 palabras en portugues brasileno con 0% de repeticion de 8-gramas, util para redaccion de contenido.
- Evaluacion de calidad y perplexity: el checkpoint se ha validado con perplexity sobre 36.465 tokens de codigo Go (2,2405 con adaptador) y GSM8K 200 greedy (198 aciertos), lo que permite usarlo como referencia en pruebas de regresion de cuantizacion.

## Benchmarks y rendimiento

Rendimiento medido por el autor el 2026-12-07 en 2x RTX 3090 a 270 W, TP2, DFlash2 y un solo stream:

| Metrica | Con adaptador | Sin adaptador |
|---|---:|---:|
| Decodificacion a 8k de contexto | 318,3 tok/s (una ejecucion) | 332,2 tok/s (mediana de 5, rango 307-342) |
| Prefill en frio a 32k | 8.571 tok/s | 8.984 tok/s |
| VRAM pico por GPU | 19,1 / 19,0 GiB | 19,0 / 19,0 GiB |
| Pool KV | 628.494 tokens | 626.866 tokens |

Puertas de calidad (misma build y sesion, a traves del proxy):

| Unidad | Perplexity (36.465 tokens de Go) | GSM8K 200 greedy, effort `low` | Copia verbatim de 10 ficheros | Tool calls opcionales / controles (30 + 30) |
|---|---:|---:|---:|---:|
| AutoRound sin adaptador | 2,2425 | 197 | 9/10 | 30/30, 30/30 |
| AutoRound + pi adapter | 2,2405 | 198 | 8/10 | 28/30, 30/30 |
| AutoRound + edit, sin adaptador | 2,2487 | 196 | 9/10 | 30/30, 30/30 |
| AutoRound + pi adapter + edit | 2,2504 | 197 | 9/10 | 28/30, 30/30 |

El autor indica que las 4 llamadas de herramienta fallidas del adaptador anaden un eco de estado de salida (`; echo "exit=$?"`) a un comando por lo demas exacto. No se han publicado resultados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,1 GiB por GPU en configuracion TP2 con 2x RTX 3090, segun medicion del autor.
- GPUs recomendadas: 2x RTX 3090 (sm_86) es el objetivo declarado; el checkpoint esta optimizado para sm_86.
- Cabe en GPU consumer: si, en 2x RTX 3090; no se documenta que quepa en una sola GPU consumer.
- Opciones de despliegue: vLLM 0.34.0 con los parches locales Qwen4 (`qwen4_exp-aux-hidden-states`, `qwen4_exp-quant-head-draft-vocab`), TP2, `kv-cache-dtype fp8`, `block-size 2304`, `engram-config {"disk_offload":true}`, `tool-call-parser qwen3_coder`, `reasoning-parser qwen3`, chat template `chat_template.agents.jinja` y drafter DFlash2 con 7 tokens especulativos.
- Latencia y throughput: 318,3 tok/s de decodificacion a 8k y 8.571 tok/s de prefill a 32k en la configuracion medida por el autor.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Qwen4-35B-A3B AutoRound W4G32 SM86-Fast + pi) | 56.957.479.571 | no disponible | INT4 W4G32 + BF16 parcial | Apache 2.0 | Adaptador pi fusionado, cabezal MTP, optimizado para sm_86 |
| quant-mind/Qwen4-35B-A3B-AutoRound-W4G32 | no disponible | no disponible | INT4 W4G32 | Apache 2.0 | Misma cuantizacion sin el adaptador pi |
| quant-mind/Qwen4-35B-A3B-SM86-Fast | no disponible | no disponible | no disponible | Apache 2.0 | Variante "Fast" con parches Qwen4 para vLLM |
| quant-mind/Qwen4-35B-A3B-DFlash2-W4A16 | no disponible | no disponible | W4A16 | Apache 2.0 | Drafter de decodificacion especulativa usado junto a este checkpoint |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador pi solo fue entrenado y evaluado a esfuerzo `xhigh`; su model card reporta puntuaciones inferiores al modelo base en `high` y `low`, por lo que forzar otros esfuerzos puede degradar la calidad.
- El autor no re-midio los ahorros de tokens ni la precision de agente del adaptador sobre este checkpoint cuantizado; esas cifras provienen de la evaluacion del adaptador en BF16 con LoRA en tiempo de ejecucion.
- El adaptador introduce un habito de anadir `; echo "exit=$?"` a comandos de shell, lo que provoca 4/30 fallos en pruebas de tool calls opcionales.
- La copia verbatim de ficheros baja de 9/10 a 8/10 con el adaptador en una de las configuraciones, lo que sugiere una ligera perdida en tareas de copia exacta.
- La cuantizacion INT4 puede degradar tareas sensibles a precision numerica; el autor reporta un coste de perplexity de +0,28% a +0,44% para la edicion "uncensored" opcional.
- Requiere vLLM 0.34.0 con parches locales Qwen4; no es un checkpoint plug-and-play en versiones estandar de vLLM, llama.cpp u Ollama.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador originales.

## Enlaces

- Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Cuantizacion sin adaptador: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32
- Variante SM86-Fast con parches vLLM: https://huggingface.co/quant-mind/Qwen4-35B-A3B-SM86-Fast
- Drafter DFlash2: https://huggingface.co/quant-mind/Qwen4-35B-A3B-DFlash2-W4A16
