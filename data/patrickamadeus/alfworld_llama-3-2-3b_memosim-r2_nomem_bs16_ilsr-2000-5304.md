# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.2000.5304

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.2000.5304` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` desarrollado por el usuario patrickamadeus, orientado especificamente a la resolucion de tareas de agente en el entorno ALFWorld (TextWorld household tasks). No se trata de un modelo de proposito general, sino de un checkpoint especializado en navegacion de entornos textuales y ejecucion de acciones encadenadas.

El modelo parte de la arquitectura Llama 3.2 de 3.606.752.256 parametros y se entrena mediante SFT (supervised fine-tuning) con LlamaFactory sobre una mezcla de filas expertas procedentes de `osunlp/early-experience` y filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de alternativas simuladas con MemoSim-r2. El checkpoint publicado corresponde al paso 2.000 de un schedule de 5.304 pasos, es decir, aproximadamente 0,75 epocas sobre 42.421 filas.

Es relevante porque documenta un flujo de entrenamiento reproducible para agentes en ALFWorld con un modelo pequeno (3B) y reporta un exito del 79,7% en 128 episodios del split seen, un resultado competitivo para su tamano en tareas de planificacion textual. El nombre codifica toda la metadata del entrenamiento (benchmark, modelo, ARM, batch, etapas y pasos), lo que facilita la trazabilidad experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; el modelo base soporta hasta 128K) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura estandar de Llama 3.2 3B Instruct, con atencion causal, RoPE y sin mezcla de expertos. El ajuste es un full fine-tune (no LoRA) realizado con LlamaFactory SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento combinan 21.335 filas expertas liberadas de `osunlp/early-experience` (alfworld/expert_sft.jsonl) con 21.086 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas propias del modelo base y sus resultados simulados con MemoSim-r2, filtradas con el propio modelo base (D-108, D-128). El total son 42.421 filas mezcladas y barajadas, con batch efectivo de 16 filas por paso. El checkpoint publicado es un snapshot del paso 2.000 de un schedule de 5.304 pasos (0,75 epocas), e incluye solo pesos, sin estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento secuencial orientado a entornos textuales.
- Ejecucion de acciones de agente en ALFWorld (navegacion, manipulacion de objetos, tareas de hogar).
- Planificacion multi-paso con contexto de hasta 4.096 tokens.
- Aprendizaje por reflexion: el entrenamiento incorpora filas de reflexion generadas a partir de alternativas simuladas, lo que refuerza la correccion de trayectorias.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (el modelo base Llama 3.2 Instruct lo soporta, pero no se documenta en este checkpoint).
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponible (sin vision, audio ni thinking mode documentado).

## Casos de uso

- Investigacion en agentes textuales: el modelo sirve como baseline reproducible para experimentos en ALFWorld, con metadata de entrenamiento codificada en el nombre y resultados publicados sobre 128 episodios del split seen.
- Evaluacion de tecnicas de reflexion sintetica: permite comparar el efecto de anadir filas de reflexion generadas por un modelo mayor (Qwen3.8-27B-FP8) frente a entrenamiento solo con datos expertos.
- Navegacion de entornos simulados: el modelo ejecuta comandos de movimiento y manipulacion en TextWorld, util para prototipar agentes de hogar en entornos simulados antes de pasar a robotica.
- Generacion de trayectorias de demostracion: puede usarse para producir trayectorias adicionales que alimenten otros pipelines de entrenamiento por imitacion.
- Estudio de checkpoints intermedios: al ser un snapshot en el paso 2.000 de 5.304, permite analizar la evolucion del rendimiento a lo largo del schedule y detectar sobreajuste temprano.
- Base para fine-tuning adicional en tareas de agente: al ser un full fine-tune de Llama 3.2 3B Instruct, puede reutilizarse como punto de partida para otros benchmarks de agente con requisitos de hardware modestos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld (split seen, 128 episodios, seeds 1000+, 50 pasos, temperature 0.4) | Tasa de exito | 79,7 (pesos en el update 2000 de 5304) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contexto completo de 4.096 tokens.
- En cuantizacion 8-bit: alrededor de 4 GB de pesos, viable en GPUs de 8 GB.
- En cuantizacion 4-bit (si se generan pesos GGUF/AWQ): alrededor de 2 GB de pesos, viable en GPUs consumer de 6-8 GB.
- GPUs recomendadas: A100, H100 o L40S para throughput alto; RTX 4090, RTX 3090 o RTX 4080 para desarrollo e inferencia individual.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), transformers con accelerate.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim-r2 (este) | 3,6B | 4.096 (entrenamiento) | 79,7 | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face |
| osunlp/early-experience (datos expertos) | no aplica | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion de rendimiento queda limitada al resultado propio del checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.304), no el modelo final del schedule; el rendimiento puede mejorar con los pesos completos.
- Especializado en ALFWorld: su rendimiento fuera de ese entorno no esta documentado y probablemente degrade respecto al modelo base en tareas generales.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion en la generacion de acciones o estados no observados, inherente a los modelos de lenguaje pequenos en entornos de agente.
- Limitacion de contexto: el entrenamiento usa 4.096 tokens, aunque el modelo base soporta 128K; usar contextos mas largos sin ajuste puede degradar el rendimiento.
- Idiomas soportados no documentados; se asume herencia del modelo base, pero sin garantia.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la Llama 3.2 Community License, con restricciones para entidades con mas de 700 millones de usuarios mensuales y obligacion de incluir el aviso "Built with Llama".
- Solo se publican pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde el paso 2.000.
- El modelo depende de datos generados por Qwen3.8-27B-FP8 y filtrados por el propio modelo base, lo que puede introducir sesgos de destilacion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.2000.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de datos expertos: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (paper original): https://arxiv.org/abs/2010.03768
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
