# SLT-AI/vodka-llm-15M-GGUF

## Resumen

SLT-AI/vodka-llm-15M-GGUF es la distribucion en formato GGUF de vodka-llm-15M, un decodificador conversacional en ruso de tamano muy reducido (14.689.600 parametros) desarrollado por SLT-AI. La model card indica que tanto el tokenizador como los pesos se entrenaron desde cero en Google Colab sobre una NVIDIA L4, y que los pesos base se guardaron en safetensors float32. Esta version GGUF facilita la ejecucion via llama.cpp, Ollama o cualquier runtime compatible con GGUF, e incluye el template de chat en los propios ficheros.

Se trata de un modelo experimental de juguete (toy model) orientado exclusivamente a conversacion en ruso: 8 capas, hidden_size 320, 5 cabezas de atencion, vocabulario de 8000 tokens con BPE byte-level propio y una ventana de contexto de solo 512 tokens. El entrenamiento se realizo sobre 746.408 dialogos (39.064.064 tokens) mezclando dialogos generales, chistes rusos y comentarios toxicos, lo que condiciona fuertemente su comportamiento.

Su relevancia es limitada en terminos de rendimiento, pero es interesante como ejemplo educativo de entrenamiento end-to-end de un LLM minimo y como referencia de despliegue ultra-ligero en CPU. No es apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (model_type: llama), decoder-only transformer denso |
| Parametros totales | 14.689.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_position_embeddings) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | russo (ru) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo GGUF); safetensors float32 en el modelo base |

Detalles adicionales de arquitectura: 8 capas, hidden_size 320, 5 attention heads, 5 KV heads, head_dim 64, intermediate_size 1152, tied input/output embeddings, RoPE default con rope_theta 10000.0, activacion silu, RMSNorm con eps 1e-5, sin biases (attention_bias y mlp_bias false). Tokens especiales: BOS=1, EOS=4, PAD=0. Tamano del repo: 0,1 GB.

## Arquitectura y entrenamiento

Modelo transformer decoder-only denso con configuracion de tipo LLaMA: RMSNorm, RoPE, activacion silu y embeddings de entrada/salida compartidos. Vocabulario de 8000 tokens construido con un tokenizador BPE byte-level propio, entrenado desde cero junto con los pesos en Google Colab sobre una NVIDIA L4. Config declarado con transformers_version 5.27.1.

Entrenamiento sobre 746.408 dialogos (39.064.064 tokens) provenientes de: Den4ikAI/russian_dialogues (300.000, solo filas con relevance == 1), Den4ikAI/russian_dialogues_2 (150.000), kukunechka/russian-everyday-dialogues (20), IgorVolochay/russian_jokes (100.000), igorktech/anekdots_dialogs (96.388), d0rj/anekdot (60.000) y AlexSham/Toxic_Russian_Comments (40.000). Se reservo un split de evaluacion de 163.328 ejemplos. La perdida se calculo unicamente sobre los tokens del asistente. No se menciona RLHF, DPO ni fases de ajuste por preferencias en la informacion disponible.

Formato de chat: etiquetas especiales con BOS, marcador de usuario, marcador de asistente y token de parada id 4; el template solo contempla roles user y assistant y esta embebido en los ficheros GGUF.

## Capacidades

- Generacion de texto conversacional en ruso, estilo dialogo casual.
- Respuestas de un turno con contexto corto (512 tokens), suficiente para conversaciones muy breves.
- Generacion de chistes y textos coloquiales derivados de los datasets de anekdots.
- Salida potencialmente malsonante o toxica por la inclusion de AlexSham/Toxic_Russian_Comments en el entrenamiento.
- Sin capacidad demostrada de razonamiento, matematicas, codigo ni tool calling o function calling.
- Sin soporte multilingue acreditado: unicamente ruso.
- Sin modo thinking, vision, audio ni capacidades agenticas.

## Casos de uso

- Demostracion didactica de entrenamiento de un LLM minimo: sirve para explicar el ciclo completo (tokenizador propio, entrenamiento en Colab, exportacion a GGUF) a estudiantes de ML.
- Pruebas de humo de infraestructura: validar pipelines de llama.cpp u Ollama con un modelo de 12-30 MB que arranca en milisegundos en CPU.
- Generacion de respuestas coloquiales en ruso para prototipos muy controlados de chatbots de juguete, siempre con filtrado posterior de toxicidad.
- Banco de pruebas de cuantizacion: comparar calidad y velocidad entre F16, Q8_0, Q5_K_M y Q4_K_M sobre un mismo modelo pequeno.
- Evaluacion de latencia en entornos embebidos: con 14,7 millones de parametros cabe en cualquier dispositivo y permite medir throughput de runtimes sin coste de GPU.
- Generacion de chistes y textos de humor en ruso como filler o contenido de entretenimiento en demos, con revision humana obligatoria.
- Experimentos de investigacion sobre aprendizaje de pequenos modelos de dialogo y sobre el efecto de mezclar datos toxicos en modelos de 15M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente:

| Metrica | Valor |
|---|---|
| Generacion en CPU (Intel Xeon, 8 threads, float32, batch 1, seed 42, temp 0.8, top_p 0.9, repetition_penalty 1.1, max_new_tokens 80) | 224 tokens en 0,857 s = 261,32 tokens/s (incluye prefill) |
| Throughput reportado con vodka-llm-15M-Q8_0.gguf | 1292,9 tokens/s |
| Perplexity sobre Den4ikAI/russian_dialogues_2 (todos los tokens, 28.746 tokens, loss 4,9213) | 137,18 |
| Perplexity sobre Den4ikAI/russian_dialogues_2 (solo tokens assistant, 12.747 tokens, loss 4,1812) | 65,44 |

Advertencia del autor: la muestra de perplexity (300 dialogos, ultimas 500 de 1.701.649 filas) proviene de un dataset usado en entrenamiento, por lo que puede haber solapamiento y no es una evaluacion rigurosamente retenida. Las dos perplexities (todos los tokens frente a solo assistant) no deben mezclarse. En la prueba de sanidad GGUF con el prompt "Привет! Как дела?" el modelo respondio con texto incoherente y sin relacion con la pregunta.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,25 MB (Q4_K_M) y 29,85 MB (F16) de pesos; con KV cache diminuto (8 capas, 5 KV heads, contexto 512) el consumo total es inferior a 100 MB.
- GPU recomendadas: innecesaria; funciona en CPU. En GPU cabe en integradas (Intel, AMD APU) o cualquier dedicada, desde una GTX 1650 hasta A100/H100 sin aprovechamiento.
- Cabe en cualquier GPU consumer GPU y en dispositivos embebidos, Raspberry Pi incluida.
- Opciones de despliegue: llama.cpp (llama-cli -hf SLT-AI/vodka-llm-15M-GGUF:Q8_0), Ollama u otros frontends sobre llama.cpp; en transformers >= 5 con el repo base SLT-AI/vodka-llm-15M; en transformers 4.57 cargando el tokenizador manualmente.
- Latencia y throughput: 261,32 tokens/s en CPU Xeon de 8 threads con float32 y 1292,9 tokens/s reportados para Q8_0 en la prueba de sanidad GGUF.

## Comparativa con modelos similares

No hay comparativas oficiales publicadas. Los modelos de referencia de tamano (14-15M) son igualmente experimentales:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-AI/vodka-llm-15M-GGUF | 14.689.600 | 512 | ru | apache-2.0 | Hugging Face (GGUF) |
| SLT-AI/vodka-llm-15M (safetensors base) | 14.689.600 | 512 | ru | apache-2.0 | Hugging Face |
| Modelos TinyStories (por ejemplo, tinyllama-adjacent de ~15M) | ~10-20M | ~512 | en | varian | Hugging Face |
| SmolLM / SmolLM2 o Phi pequeños (1.135M-360M) | mas de 1.000M | superior | multi | son mul tas | Hugging Face |

La comparativa cuantitativa de rendimiento no esta disponible porque no hay datos de benchmarks de este modelo frente a alternativas. Frente a modelos de 1.135M+ como SmolLM, vodka-llm-15M es mas de un orden de magnitud mas pequeno y su ventana de contexto es de 512 tokens frente a 2048 o 8192 segun el modelo.

## Limitaciones y advertencias

- Sesgos y toxicidad: los datos incluyen AlexSham/Toxic_Russian_Comments, anekdots rusos y dialogos coloquiales; las salidas pueden contener lenguaje sobrante, insultos o contenido inapropiado incluso con prompts benignos.
- Alucinacion y coherencia: en la prueba de sanidad GGUF el modelo responde de forma incoherente ("У меня муж в детстве был, а я ему на диван..."), lo que muestra una incapacidad de mantener respuestas coherentes.
- Contexto de 512 tokens: insuficiente para conversaciones multi-turno extensas o documentos.
- Idioma: solo ruso; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial en terminos de licencia, aunque el modelo no es apto para produccion por calidad.
- Perplexity sobre muestra no retenida: las cifras de perplexity deben interpretarse como cota inferior optimista por posible solapamiento con el entrenamiento.
- Modelo experimental con 8 capas, 320 dimensiones y vocabulario de 8000 tokens: capacidad muy limitada de razonamiento, codigo y matematicas.
- Requiere transformers >= 5 para usar el tokenizador guardado; con 4.57 hay que cargarlo manualmente como PreTrainedTokenizerFast.
- Repositorio muy reciente (creado el 2026-12-30) y sin descargas ni likes: comunidad practicamente nula, sin mantenimiento acreditado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/SLT-AI/vodka-llm-15M-GGUF
- Modelo base (safetensors): https://huggingface.co/SLT-AI/vodka-llm-15M
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/Den4ikAI/russian_dialogues
  - https://huggingface.co/datasets/Den4ikAI/russian_dialogues_2
  - https://huggingface.co/datasets/kukunechka/russian-everyday-dialogues
  - https://huggingface.co/datasets/IgorVolochay/russian_jokes
  - https://huggingface.co/datasets/igorktech/anekdots_dialogs
  - https://huggingface.co/datasets/d0rj/anekdot
  - https://huggingface.co/datasets/AlexSham/Toxic_Russian_Comments
- Paper, blog o demo oficial: no disponibles
