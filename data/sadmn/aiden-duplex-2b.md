# sadmN/aiden-duplex-2b

## Resumen

Aiden Duplex 2B es una publicacion de investigacion de sadmN que implementa un sistema de voz full-duplex con una cadencia real de 80 ms por tick. Se compone de dos piezas: un thinker basado en Qwen3.5-2B congelado y adaptado mediante LoRA sobre las 24 ultimas capas, y un bridge talker de 2B (`PrimeCV2BridgeV3`, condicionamiento de 2048 dimensiones) que conecta la salida del thinker con el decodificador CosyVoice2.

El thinker procesa codigos Mimi del usuario (8 libros), feedback del agente con retardo, transcripcion ASR final, envolturas de resultados de herramientas y senales de estado (drop, echo, actividad, barge-in), y emite predicciones de floor, fronteras de respuesta y tokens de habla. El modelo fue entrenado sobre 21.683 ventanas a un tick de 80 ms (una posicion de Qwen por frame Mimi) con un contrato de flujo `stream_v4`.

Es relevante porque propone un enfoque concreto para el problema del turn-taking en voz conversacional: separar el razonamiento full-duplex (thinker) de la sintesis (talker) con etiquetas explicitas de control de turno (`IDLE/START/SPEAK/END`) y una cadencia fija de 80 ms. Es un checkpoint de investigacion, con validacion E2E en navegador aun no confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-2B congelado + LoRA en 24 capas, r=64, alpha=128) con cabezas adicionales de fusion de audio, floor (5 clases), emit, resp_ctrl y speech-token |
| Parametros totales | 2B (backbone) + adaptadores LoRA y cabezas; el bridge talker es otro modelo de 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la ventana de proceso se define por ticks de 80 ms y 541 tokens de prefijo de persona/herramientas en el tick 0 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (.pt), no safetensors; tamano del repo 3.3 GB |

## Arquitectura y entrenamiento

El thinker parte de `Qwen/Qwen3.5-2B` congelado y aplica LoRA (r=64, alpha=128) sobre las 24 capas superiores, junto con una fusion de audio entrenable (`stream_contract_5090`), una cabeza `floor` de 5 clases, una cabeza `emit`, una cabeza explicita `resp_ctrl` con cuatro estados (`IDLE`, `START`, `SPEAK`, `END`) y una cabeza de tokens de habla. Es un modelo duplex-only: se eliminaron las cabezas de tool calling (`action`, `name`, `fc_ctrl`, `fc_dec`), aunque los 21.683 ejemplos de entrenamiento incluyen ventanas con eventos de herramienta y los tokens de resultado de herramienta siguen presentes como contexto discreto.

El contrato de tick (`stream_v4`, corpus `duplex_windows_v3_80ms`) fija `frames_per_tick=1` (80 ms), drenaje de ASR/herramientas de 2 tokens por tick, retardo de transcripcion final de 8 ticks y un hueco silencioso maximo de 160 ms para fronteras de respuesta. La continuacion v2 se entreno con `p_own=0.5`, sampled sampling programado con `rollout_steps=2`, estado de runtime de floor predicho y actividad/feedback autoderivados, un 50% de augmentacion causal de feedback del agente (retardo, ausencia, drop) y perdida ponderada por contenido calcada de los pesos relativos de NemotronLabs VoiceChat (contenido 5, onset 12.5, digito 10, capital 7.5, pad 1, silencio 0.5; START de respuesta 4 y END 8). Se entreno con LR 3e-5, 1.500 pasos, batch 1 y acumulacion 4, partiendo del paso 1.351 de v1. El decodificador de audio es CosyVoice2-0.5B con un prompt de voz propio de Aiden incluido en el repo, y el tokenizador de audio es Mimi (`kyutai/moshiko-pytorch-bf16`). La rama de ASR usa `UsefulSensors/moonshine-streaming-small`.

## Capacidades

- Razonamiento full-duplex a cadencia fija de 80 ms, con prediccion de floor (quien tiene el turno) y fronteras de respuesta START/END.
- Generacion de tokens de habla (vocabulario base, `<|text_blank|>` y `<|silence|>`) que alimentan el bridge talker de 2B hacia CosyVoice2.
- Gestion de barge-in y senales de actividad, echo y drop para interrupciones del usuario.
- Condicionamiento por feedback del agente con retardo y por transcripcion ASR final (retardo de 8 ticks).
- Ingesta de tokens de resultado de herramientas como contexto discreto, aunque sin cabezas activas de function calling en esta version.
- Capacidad de drenaje de 2 tokens por tick para ASR y resultados de herramientas dentro del mismo flujo.
- Solo ingles como idioma de trabajo.
- Modo de inferencia con prefijo de persona y herramientas de 541 tokens en el tick 0.

## Casos de uso

- Prototipado de agentes de voz full-duplex: el modelo permite probar politicas de turn-taking (floor, barge-in, fronteras START/END) a una resolucion de 80 ms, lo que es adecuado para experimentar con interrupciones realistas sin reentrenar un modelo de audio extremo a extremo.
- Asistente conversacional con CosyVoice2 en el servidor nativo: `run_server.sh` levanta el servidor web en `127.0.0.1:8998` con thinker + bridge + token table, util para demos locales de un asistente de voz de una sola voz (Aiden) con persona y herramientas predefinidas en el prefijo de 541 tokens.
- Investigacion sobre feedback causal del agente: el modelo esta entrenado con augmentacion de retardo, ausencia y drop del feedback, por lo que sirve para estudiar robustez de sistemas duplex ante perdida de paquetes o latencia variable.
- Evaluacion de contratos de tick: el repo incluye `evaluate_sequential_80ms_5090.py` y ventanas de ejemplo en `examples/windows/constructed/`, lo que permite reproducir metricas de WER, floor y fronteras de respuesta sobre ventanas held-out.
- Integracion ASR + duplex: la rama Moonshine streaming alimenta transcripcion final con retardo de 8 ticks, util para construir pipelines donde el texto final guia la respuesta mientras el audio bruto guia el floor.
- Experimentos de destilacion o comparacion de arquitecturas thinker/talker: la separacion en dos checkpoints de 2B con un bridge que proyecta el hidden del thinker a 2048 dimensiones hacia el decoder permite sustituir el thinker o el talker por separado para evaluar cada componente.
- Base para investigacion en speech tokens compartidos: el modelo emite tanto tokens de control (`<|text_blank|>`, `<|silence|>`) como tokens del vocabulario base, lo que facilita estudios de alineacion entre lenguaje y habla.

## Benchmarks y rendimiento

Validacion teacher-forced de v2 en el paso 500 (datos de la model card):

| Split | floor | false_yield | echo_fy | bc_ack | START P/R | END P/R | speech tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| constructed | 0,9607 | 0,105 | 0,429 | 1,000 | 0,581/0,942 | 0,397/0,970 | 0,7859 |
| sampled | 0,9790 | 0,000 | ? | ? | 0,657/0,984 | 0,511/0,967 | 0,7307 |

La model card indica ademas metricas de exactitud de tokens de contenido, pero el dato esta truncado en la informacion disponible y no se reproduce. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. El repo ocupa 3,3 GB; con thinker 2B + bridge 2B + Qwen3.5-2B + CosyVoice2-0.5B + Mimi + Moonshine streaming, conviene presupuestar varios modelos cargados simultaneamente.
- GPU recomendadas: la evaluacion incluida se denomina `evaluate_sequential_80ms_5090.py`, lo que sugiere que se ha probado en RTX 5090; el entrenamiento referencia `stream_contract_5090`.
- Cabe en consumer GPU: previsiblemente si, en GPU de gama alta con suficiente VRAM para thinker + talker + vocoder, ya que el thinker base es de 2B y el talker/bridge tambien de 2B; no se detallan cifras exactas.
- Opciones de despliegue: servidor nativo incluido en el repo (`run_server.sh`, `server.py --engine native` con `stream_worker_2b.py`), demo de thinker (`run_model.sh`) y flujo con `transformers` via `Qwen/Qwen3.5-2B`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el contrato fija un tick de 80 ms y un drenaje de 2 tokens por tick; no hay cifras de throughput en tokens/s en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aiden Duplex 2B (este) | 2B thinker + 2B bridge | No disponible (tick 80 ms, prefijo 541 tokens) | Si, tick de 80 ms | MIT | Hugging Face, checkpoints .pt |
| Qwen3.5-2B (base) | 2B | No disponible en esta informacion | No | No disponible en esta informacion | Hugging Face |
| CosyVoice2-0.5B (decodificador) | 0.5B | No aplica (TTS) | No | No disponible en esta informacion | Hugging Face |
| Moonshine streaming small (ASR) | No disponible | No disponible | No | No disponible en esta informacion | Hugging Face |

No se dispone de datos comparativos de rendimiento con otros sistemas full-duplex en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card advierte explicitamente que el contenido de habla en modo libre (free-running) es debil.
- La ruta E2E en navegador no esta validada, aunque `stream_worker_2b.py` pasa un smoke test en el pod.
- Solo ingles (`en`); no hay soporte multilingue declarado.
- Sin cabezas de tool calling: `action`, `name`, `fc_ctrl` y `fc_dec` fueron eliminadas en la version duplex-only; los resultados de herramientas solo entran como contexto discreto.
- Riesgo de alucinacion y de falsas cesiones de turno: `false_yield` es 0,105 en el split constructed y `echo_fy` es 0,429, ambos sensiblemente peores que en el split sampled (0,000 y no disponible). Las precisiones de START (0,581 en constructed, 0,657 en sampled) son bajas, lo que puede provocar respuestas prematuras.
- Exactitud de tokens de habla moderada: 0,7859 en constructed y 0,7307 en sampled.
- Dependencias externas pesadas: Qwen3.5-2B, CosyVoice2-0.5B, Mimi y Moonshine streaming small se descargan aparte; el zip de inferencia incorpora fuentes vendorizadas de CosyVoice y Moshi.
- Licencia MIT del repo, pero conviene revisar las licencias de los modelos externos (Qwen3.5-2B, CosyVoice2, Mimi, Moonshine) antes de uso comercial en produccion.
- Repositorio recien publicado (0 descargas, 0 likes en el momento de la consulta) y con actualizaciones muy recientes: la estabilidad de la API y de los scripts puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/sadmN/aiden-duplex-2b
- Base: https://huggingface.co/Qwen/Qwen3.5-2B
- ASR: https://huggingface.co/UsefulSensors/moonshine-streaming-small
- Tokenizador Mimi: https://huggingface.co/kyutai/moshiko-pytorch-bf16
- Decodificador TTS: https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
