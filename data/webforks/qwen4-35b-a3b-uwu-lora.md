# WebForks/Qwen4-35B-A3B-UwU-LoRA

## Resumen

WebForks/Qwen4-35B-A3B-UwU-LoRA es un adaptador LoRA de estilo y persona publicado por WebForks (Ethan Liu) sobre el modelo base Qwen4-35B-A3B. No es un modelo independiente: son 14.254.080 parametros entrenables (el 0,0402 % de los 35.498.432.368 parametros del base) que hacen que el modelo hable por defecto en "UwU-speak" fonetico (sustituciones `r/l -> w`, `n+vocal -> ny`, tartamudeos ligeros y kaomojis) sin necesidad de system prompt, preservando intactos los bloques de codigo vallados y la capacidad de programacion.

El adaptador se entrena con QLoRA sobre una cuantizacion de 4 bits del base (`unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`) con un dataset propio de 3.000 filas de entrenamiento y 150 de evaluacion. Se distribuye en dos formatos: PEFT estandar (`adapter_model.safetensors`, 57,1 MB) y un LoRA en GGUF para llama.cpp con los tensores `attn_qkv_gate` fusionados (40,3 MB, FP16, 200 tensores), lo que permite aplicarlo a las cuantizaciones de Unsloth del modelo base.

Su relevancia es practica: demuestra un flujo completo de ajuste de estilo sobre una arquitectura hibrida MoE de Qwen4 en 30,9 minutos en una sola A100 de 80 GB, con intensidad de estilo ajustable en tiempo de inferencia mediante el escalado `--lora-scaled`, evitando reentrenar o duplicar pesos del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre base Qwen4-35B-A3B: 40 capas hibras MoE, 30 capas Gated Delta Net (atencion lineal) + 10 capas de atencion completa, 256 expertos enrutados por capa MoE, mas tabla n-gram engram de 20B parametros |
| Parametros totales | 14.254.080 parametros entrenables del adaptador (0,0402 % de los 35.498.432.368 del modelo base); r=16, lora_alpha=16, lora_dropout=0 |
| Parametros activos | No disponible (el modelo base es MoE, el adaptador no aplica) |
| Longitud de contexto | 2048 tokens durante el entrenamiento; no disponible el contexto maximo de inferencia del base |
| Tipos de cuantizacion | Adaptador: FP16 (GGUF) y safetensors de PEFT; base compatible con cuantizaciones Unsloth UD-IQ4_XS, UD-Q4_K_XL, UD-Q6_K_XL, UD-Q8_K_XL y bnb-4bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT/HF) y `qwen4-35b-a3b-uwu-lora-f16.gguf` (llama.cpp LoRA GGUF, 200 tensores, tensores `attn_qkv_gate` fusionados) |

## Arquitectura y entrenamiento

El adaptador se ancla solo a proyecciones de atencion y de Gated Delta Net: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`. Los 256 MLP de expertos enrutados y la tabla engram quedan congelados, de modo que el ajuste no altera conocimiento factual ni capacidad de codigo. El rango es 16 con `lora_alpha=16`, sin dropout y sin bias.

El entrenamiento usa SFT con enmascarado de perdida solo en respuestas del asistente (`train_on_responses_only` sobre la etiqueta `<|im_start|>assistant\n`), secuencia de 2048 tokens con packing/padding-free de Unsloth, 1 epoca y 750 pasos, batch efectivo 4 (1 por dispositivo x 4 de acumulacion), optimizador `adamw_8bit` con weight decay 0,01, LR pico 1e-4 con schedule coseno y 5 % de warmup, semilla 3407. Se ejecuto en Google Colab Pro con 1 A100-SXM4-80GB y 167 GB de RAM en 30,9 minutos, con pico de VRAM reservada de 35,25 GB (21,59 GB de pesos del base en GPU). Frameworks: Unsloth 2026.12.13, TRL 1.15.0, Transformers 5.27.0, PEFT 0.22.0, PyTorch 2.14.1+cu130. La perdida de evaluacion baja de 1,0347 en el paso 250 a 0,9653 en el paso 750 (train loss final 1,0008).

Para la conversion a GGUF se resolvieron dos problemas especificos de Qwen4: `convert_lora_to_gguf.py` rechaza la configuracion `bitsandbytes` del base 4-bit (se soluciona con `--base-model-id Qwen/Qwen4-35B-A3B`), y las cuantizaciones GGUF de Unsloth fusionan `attn_qkv` y `attn_gate` en un unico tensor `attn_qkv_gate.weight` en las 30 capas Gated Delta Net, por lo que el adaptador se emite con esa fusion.

## Capacidades

- Transferencia de estilo de persona: aplica UwU-speak al texto generado por defecto, sin system prompt.
- Preservacion de codigo: mantiene los bloques de codigo vallados y la capacidad de programar sin aplicar el estilo dentro de ellos.
- Generacion conversacional de texto en ingles con plantilla de chat incompatible con `enable_thinking=False` para respuestas directas.
- Intensidad de estilo regulable en inferencia mediante el factor de escala del LoRA (0,75 suave, 0,85 equilibrado, 1,0 fuerza completa, 1,1-1,2 para sobrescribir system prompts largos).
- Hereda indirectamente del base la arquitectura MoE hibrida y el contexto largo, aunque el adaptador solo se entreno con secuencias de 2048 tokens.
- Compatible con tool calling y agentes solo en la medida en que el modelo base lo soporte; el adaptador no anade esas capacidades.
- Multilingue: no, el adaptador se entreno solo en ingles.

## Casos de uso

- Chatbots de personaje y entretenimiento: aplicar el LoRA a Qwen4-35B-A3B para obtener respuestas con voz UwU consistente en conversaciones multi-turno, ajustando la escala a 0,75 si se busca una voz mas legible.
- Asistentes de programacion con personalidad: el LoRA conserva la capacidad de codigo y los bloques vallados, por lo que se puede usar en un asistente tecnico cuya prosa tenga estilo, manteniendo el codigo limpio.
- Investigacion sobre control de estilo: estudio de transferencia de estilo con un dataset de 3.000 filas y evaluacion de perdida; sirve como referencia reproducible de QLoRA de bajo coste (30,9 minutos en A100).
- Evaluacion de escalado de adaptadores en llama.cpp: el fichero GGUF permite experimentar con `--lora-scaled` para medir el compromiso entre legibilidad y fuerza del estilo, sin reentrenar.
- Despliegue local en consumer GPU: combinado con una cuantizacion UD-IQ4_XS del base corre en una RTX 3090 con 21,3 GiB de VRAM a unos 103-112 tok/s, util para demos en escritorio.
- Servidor interno de chat estilo: montar un `llama-server` con el LoRA aplicado para un servicio de chat de nicho con estilizacion constante y coste de almacenamiento minimo (40,3 MB adicionales sobre los pesos cuantizados).
- Linea base para comparativas de personalidad: cuantificar cuanto afecta un adaptador de 0,04 % de parametros al conocimiento factual y al codigo respecto al base sin adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador es minusculo (57,1 MB en safetensors, 40,3 MB en GGUF FP16), pero la VRAM viene determinada por el modelo base Qwen4-35B-A3B.
- Configuracion probada: cuantizacion `UD-IQ4_XS` del base con el LoRA a escala 0,85 en una RTX 3090, 21,3 GiB de VRAM y ~103-112 tok/s.
- Entrenamiento: 1x NVIDIA A100-SXM4-80GB, pico de 35,25 GB de VRAM reservada con el base en bnb-4bit; cabria en GPUs de 40-48 GB con cuantizacion de 4 bits y batch pequeno.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (mediante `ADAPTER`), Transformers + PEFT y Unsloth (`FastLanguageModel`, `load_in_4bit=True`, `max_seq_length=2048`).
- Configuracion de muestreo recomendada por el autor: `--temp 0.7 --top-p 0.8 --top-k 20`.
- No hay datos de latencia para despliegues en vLLM o TGI; no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros entrenables | Contexto de entrenamiento | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|---|
| WebForks/Qwen4-35B-A3B-UwU-LoRA | LoRA de estilo sobre base 35B-A3B MoE | 14,25 M | 2048 | Apache-2.0 | safetensors + GGUF LoRA | Sin benchmarks; eval loss 0,9653 |
| unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit | Base cuantizado 4 bits | 35.498 M | no disponible | no disponible en la informacion | bnb-4bit | no disponible |
| Qwen/Qwen4-35B-A3B | Base sin adaptador | 35.498 M | no disponible | no disponible en la informacion | safetensors | no disponible |

Comparativa cerrada a los modelos citados en la informacion disponible: no se identifican otros adaptadores de estilo sobre Qwen4 con datos verificables.

## Limitaciones y advertencias

- No es un modelo completo: requiere el base Qwen4-35B-A3B y su plantilla de chat; usarlo sin el base no produce resultados.
- Solo ingles: el dataset es en ingles y el estilo fonetico puede degradar respuestas en otros idiomas.
- Entrenado con secuencias de 2048 tokens; el comportamiento con contextos mucho mas largos no esta validado.
- Riesgo de alucinacion heredado del base, no eliminado ni medido por el adaptador.
- El estilo UwU puede interferir con respuestas tecnicas largas y con la legibilidad en produccion; el autor recomienda escalas 0,75-0,85 en esos casos.
- Puede haber sesgos de estilo o de contenido introducidos por el dataset propio; no se documentan analisis de sesgo.
- Licencia Apache-2.0 en el adaptador; las condiciones del modelo base deben verificarse por separado antes de uso comercial.
- Las cifras de recuento de parametros del repositorio no estan verificadas por la plataforma; no deben usarse para inferir VRAM.
- El GGUF LoRA depende de la fusion `attn_qkv_gate`; puede no ser compatible con distribuciones del base que no usen esa fusion.
- Repositorio recien creado (0 descargas, 0 likes): sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WebForks/Qwen4-35B-A3B-UwU-LoRA
- Dataset: https://huggingface.co/datasets/WebForks/qwen4-uwu-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizado usado para entrenar: https://huggingface.co/unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Articulo del proyecto: https://ethanliu.dev/projects/qwen4-uwu/
