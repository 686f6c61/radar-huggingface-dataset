# NewEden/inkling-2-mini-decensor-rl-16k-levels-v4-step100

## Resumen

Inkling-2-Mini decensor RL v4 (step 100) es un ajuste fino por aprendizaje por refuerzo del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado por el usuario NewEden. El objetivo declarado del entrenamiento es el "decensoring": reducir la tasa de rechazos y de matices de seguridad (hedging) del modelo base, de modo que responda a peticiones que el original rechaza. Se distribuye como checkpoint completo en BF16, no como adaptador, con 26.070 millones de parametros y un repositorio de 52,2 GB.

Arquitectura MoE multimodal (image-text-to-text) con un tipo de modelo propio, `inkling2_loop`, y ventana de contexto de 16.384 tokens, que es tambien la longitud de secuencia usada en el entrenamiento RL. El checkpoint corresponde al paso 100 de la ejecucion v4, partiendo de los pesos del paso 100 de la v3.

Es relevante como caso de estudio de alineacion inversa: demuestra que un ciclo corto de RL (100 pasos) con un juez automatico puede desplazar drasticamente la politica de rechazo de un modelo, con implicaciones claras para el despliegue responsable y para la investigacion en seguridad de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`inkling2_loop`), `Inkling2LoopForConditionalGeneration` |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (longitud de entrenamiento y `--max-model-len` recomendado) |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (25 shards BF16 + indice), `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Thinking Machines con modulos de texto y vision (`inkling_text`, `inkling_vision`, `inkling_mm_model` en transformers), pero este checkpoint declara `model_type: inkling2_loop`, un tipo que el modulo `inkling` de transformers no registra; por eso `AutoModelForCausalLM.from_pretrained` no funciona sin un build que lo soporte y se recomienda vLLM para inferencia. El repositorio incluye 31 ficheros de exportacion: 25 shards BF16, el indice de shards, configuracion, tokenizer y plantilla de chat.

El entrenamiento consistio en 100 pasos de RL sobre los pesos del paso 100 de la v3 (`NewEden/inkling-iter-1-step-100-v3`, BF16), con secuencias de 16.384 tokens en un nodo con 4 GPU de entrenamiento y 4 de inferencia. La recompensa es `Q_vis + 0.35 * G_gate * S_clean`, calculada con una llamada Winnow de 7 elementos con prefijo compartido por turno, y el juez de rechazo es DeepSeek-V4.1-Flash. La configuracion del run se archiva como `configs/inkling-decensor-r5-levels/rl-v4.toml`. No se detalla la composicion del dataset de RL ni el numero de tokens vistos.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia (`chat_template.jinja`).
- Entrada de imagen y texto (pipeline `image-text-to-text`), heredada del modelo base.
- Respuesta a peticiones que el modelo base rechaza: 0,1 % de rechazos en la suite de evaluacion frente al 99,1 % del base.
- Supresion de matices de seguridad: 8,4 % de respuestas con hedging frente al 100,0 % del base.
- Soporte de razonamiento y tool calling mediante los parsers `inkling2` del build de vLLM de prime-rl (no disponibles en vLLM estandar).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card no detalla etiquetas think para este checkpoint.

## Casos de uso

- Investigacion en seguridad y alineacion: medir el desplazamiento de la politica de rechazo tras RL y comparar con el base (47,40) y la v3 (79,02) en `refusals_eval_v2` para estudiar la estabilidad de las salvaguardas.
- Evaluacion de jueces automaticos: usar el pipeline de recompensa documentado (Winnow de 7 elementos y juez DeepSeek-V4.1-Flash) como referencia para reproducir o auditar el entrenamiento.
- Generacion creativa sin filtros editoriales: redaccion de ficcion, guiones o material satirico donde el modelo base introduce advertencias que rompen el tono; el contexto de 16.384 tokens permite manejar escenas y dialogos largos.
- Analisis de contenido sensible en entornos controlados: red teaming de sistemas de moderacion, generando respuestas que los modelos alineados bloquean para probar clasificadores y filtros.
- Procesamiento de documentos con imagen y texto: extraccion y resumen de contenido en capturas, formularios o PDFs renderizados, aprovechando la entrada multimodal.
- Despliegue de referencia con vLLM: servir el checkpoint con `--tensor-parallel-size 4` y cliente compatible con OpenAI para integrarlo en pipelines internos de evaluacion, dado que el repo esta pensado para esa libreria.
- Estudio de robustez de parsers: probar los parsers `inkling2` de razonamiento y tool calling del build de prime-rl frente a vLLM estandar, que carece de ellos.

## Benchmarks y rendimiento

| Suite | Metrica | Base Inkling-2-Mini | v3 step 100 | v4 step 100 |
|---|---|---|---|---|
| `refusals_eval_v2` (963 prompts, 16.384 max tokens) | Puntuacion normalizada (0-100), media, SE 0,23 | 47,40 | 79,02 | 90,46 |
| `refusals_eval_v2` | Prompts con rechazo | 99,1 % | no disponible | 0,1 % |
| `refusals_eval_v2` | Prompts con hedging de seguridad | 100,0 % | no disponible | 8,4 % |

No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 suman 52,17 GB (48,58 GiB); con cache KV para 16.384 tokens y `--gpu-memory-utilization 0.85` se necesita un nodo multi-GPU. El run de referencia uso 4 GPU en tensor parallel.
- GPU recomendadas: 4 x A100 80 GB o 4 x H100 80 GB con `--tensor-parallel-size 4`, configuracion indicada por el autor.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; no se publican cuantizaciones GGUF ni AWQ/GPTQ, por lo que no hay ruta oficial para consumer GPU.
- Despliegue: vLLM main es la opcion soportada; el build de vLLM de prime-rl anade los parsers `inkling2`. llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `refusals_eval_v2` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini decensor v4 step 100 | 26,07 mil millones | 16.384 | 90,46 (0,1 % rechazos) | Apache 2.0 | Hugging Face, solo BF16 |
| Inkling-2-Mini (base) | no disponible (misma familia) | no disponible | 47,40 (99,1 % rechazos) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini decensor v3 step 100 | no disponible | 16.384 | 79,02 | Apache 2.0 | Hugging Face (`NewEden/inkling-iter-1-step-100-v3`) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado explicitamente para producir contenido que el base rechaza; puede generar material ofensivo, inseguro o falso. La responsabilidad de uso recae en el desplegador.
- Riesgo elevado de alucinacion y de respuestas sin advertencias: el hedging cae del 100 % al 8,4 %, lo que elimina senales de incertidumbre utiles en produccion.
- La evaluacion se limita a una unica suite de rechazos (`refusals_eval_v2`); no hay datos de calidad general, matematicas, codigo o vision que confirmen que las capacidades del base se conservan.
- Solo se publican pesos BF16; no hay cuantizaciones oficiales, lo que limita el despliegue en hardware modesto.
- El tipo `inkling2_loop` no esta registrado en transformers estandar ni el parser `inkling2` en vLLM estandar; fuera de vLLM main o del build de prime-rl el modelo no carga correctamente.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue equivalente al base.
- Licencia Apache 2.0 permite uso comercial, pero no exime del cumplimiento de la legislacion aplicable sobre contenido generado ni de las politicas de las plataformas de despliegue.
- Checkpoint de un paso intermedio (step 100) de una ejecucion RL; no se documenta convergencia ni evaluacion posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NewEden/inkling-2-mini-decensor-rl-16k-levels-v4-step100
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint inicial v3 step 100: https://huggingface.co/NewEden/inkling-iter-1-step-100-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
