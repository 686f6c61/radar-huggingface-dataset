# tieubaoca/Hy-MT3-1.8B-en-vi

## Resumen

Hy-MT3-1.8B-en-vi es un ajuste fino (fine-tune) bidireccional ingles-vietnamita del modelo Tencent/Hy-MT3-1.8B, publicado por el usuario tieubaoca en Hugging Face. El modelo base emplea la arquitectura HunYuanDenseV1ForCausalLM con 1.791.080.448 parametros reales (1,8B) y esta orientado a traduccion automatica. El fine-tune se realizo mediante LoRA SFT sobre un corpus curado de 50.000 pares limpios que se expandieron a 100.000 ejemplos de entrenamiento.

El modelo resuelve el problema de la traduccion contextual natural entre ingles y vietnamita, un par de idiomas con recursos limitados en comparacion con los pares europeos. La mejora respecto al modelo base es medible: +2,82 BLEU en EN->VI y +4,18 BLEU en VI->EN sobre un conjunto de test de 400 frases, con mejoras de chrF++ de +1,20 y +2,36 respectivamente. Es relevante para desarrolladores que necesiten traduccion EN-VI de calidad en produccion con un modelo compacto que cabe en GPUs de consumo.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors BF16 (3,42 GB) y adaptadores PEFT, ademas de versiones GGUF para llama.cpp y Ollama. Su tamano contenido y su ventana de contexto de 384 tokens durante el entrenamiento lo posicionan como una opcion practica para pipelines de traduccion de frases y parrafos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1ForCausalLM (transformer denso) |
| Parametros totales | 1.791.080.448 (1,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 384 tokens (max_seq_length de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0 (GGUF); LoRA en FP32 |
| Idiomas soportados | ingles (en), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 3,42 GB) + adaptador PEFT LoRA; GGUF (Q8_0, F16, BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en la arquitectura HunYuanDenseV1ForCausalLM de Tencent, con 1,8B parametros. El fine-tune se realizo con LoRA SFT (r=32, alpha=64, dropout=0,05, bias=none) sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, lo que supone 38.797.312 parametros entrenables (2,12% del total). El entrenamiento uso precision FP16 con Tensor Cores (pesos LoRA en FP32), atencion SDPA y gradient checkpointing sobre una unica NVIDIA Tesla T4 de 15 GB, con un pico de VRAM de 8,45 GB.

El corpus de entrenamiento se construyo a partir de tres fuentes: TED2020 (30.000 pares, 60%), OPUS-100 (12.500 pares, 25%) y OpenSubtitles 2018 (7.500 pares, 15%), con filtrado de HTML, normalizacion Unicode NFC, deduplicacion, limites de longitud (20-1.200 caracteres) y ratio maximo de 2,3. Se reservaron 1.000 pares para validacion y 1.000 para test antes de la expansion bidireccional, garantizando cero solapamiento. El entrenamiento duro 1.000 pasos con batch efectivo de 32 (8 x 4 de acumulacion de gradientes), learning rate de 1e-4 con schedule cosine_with_min_lr y warmup del 3%. La perdida de entrenamiento final fue de 1,2346 y la de evaluacion mejoro monotonicamente de 1,224 a 1,1295. Se aplico enmascaramiento de perdida solo sobre el turno del asistente (desde el token 120007 hasta el EOS 120020).

## Capacidades

- Traduccion bidireccional ingles-vietnamita y vietnamita-ingles con salida directa sin explicaciones adicionales.
- Traduccion contextual de frases y parrafos cortos, con mejoras cualitativas en naturalidad respecto al modelo base (por ejemplo, "Grand Canyon" traducido como "hem núi lon" en lugar de mantener el termino ingles).
- Generacion de texto causal (el modelo base es un modelo de lenguaje; el fine-tune preserva esta capacidad aunque esta optimizado para traduccion).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles y vietnamita.
- Modo thinking o etiquetas think: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Traduccion de documentacion tecnica EN-VI: el modelo puede traducir parrafos de documentacion, manuales o articulos manteniendo terminologia consistente, gracias al entrenamiento sobre TED2020 y OPUS-100, que incluyen texto tecnico y divulgativo.
- Localizacion de interfaces y contenido web: integrado en un pipeline de CI/CD, el modelo traduce cadenas de texto y fragmentos de contenido para aplicaciones dirigidas al mercado vietnamita, con un coste computacional bajo al caber en una T4.
- Subtitulado automatico: el entrenamiento incluye OpenSubtitles 2018, por lo que el modelo maneja el registro coloquial y las frases cortas tipicas de subtitulos, adecuado para traducir pistas de subtitulos EN-VI.
- Atencion al cliente bilingue: el modelo puede traducir mensajes de usuarios vietnamitas a ingles para su procesamiento por parte de agentes o sistemas que operen en ingles, y viceversa, en conversaciones de soporte.
- Traduccion de contenido editorial y periodistico: el corpus TED2020 aporta un registro divulgativo que el modelo replica bien en articulos, blogs y transcripciones de charlas.
- Investigacion en traduccion automatica de bajos recursos: el modelo sirve como linea base reproducible para experimentos de fine-tuning LoRA en pares de idiomas con recursos limitados, dado que la model card documenta hiperparametros y procedimiento completos.
- Despliegue en dispositivos con recursos limitados: las versiones GGUF Q8_0 (1,82 GB) permiten ejecutar el modelo en llama.cpp u Ollama en equipos sin GPU dedicada, util para prototipos y aplicaciones de escritorio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto de test curado de 400 frases (200 EN->VI y 200 VI->EN) extraidas de TED2020 y OPUS-100, con decodificacion greedy (do_sample=False, max_new_tokens=384). Metricas calculadas con sacrebleu (tokenizer intl para EN->VI, 13a para VI->EN, chrF++ con word_order=2).

| Direccion | Muestras | BLEU base | BLEU fine-tune | Delta BLEU | chrF++ base | chrF++ fine-tune | Delta chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|
| EN -> VI | 200 | 26,58 | 29,40 | +2,82 | 49,28 | 50,48 | +1,20 |
| VI -> EN | 200 | 24,62 | 28,80 | +4,18 | 49,29 | 51,65 | +2,36 |
| Media | 400 | 25,60 | 29,10 | +3,50 | 49,28 | 51,06 | +1,78 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,6 GB para los pesos mas overhead de activaciones; el entrenamiento LoRA requirio un pico de 8,45 GB en una T4.
- VRAM estimada en GGUF Q8_0: aproximadamente 2 GB, apto para GPUs de 4 GB o incluso CPU.
- GPU recomendadas: NVIDIA Tesla T4 (16 GB) para entrenamiento e inferencia; RTX 4090, A100 o H100 para mayor throughput; cualquier GPU consumer con 6 GB o mas para inferencia en BF16.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 y similares; en Q8_0 cabe en GPUs de 4 GB.
- Opciones de despliegue: transformers >= 5.6.0 con trust_remote_code=True; llama.cpp y Ollama mediante los builds GGUF del repositorio tieubaoca/Hy-MT3-1.8B-en-vi-GGUF; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| tieubaoca/Hy-MT3-1.8B-en-vi | 1,8B | 384 (entrenamiento) | en, vi | Apache 2.0 | safetensors, GGUF |
| tencent/Hy-MT3-1.8B (base) | 1,8B | no disponible | no disponible | no disponible | safetensors |
| Otros modelos de traduccion EN-VI de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base tencent/Hy-MT3-1.8B obtiene 26,58 BLEU en EN->VI y 24,62 en VI->EN sobre el mismo test, frente a 29,40 y 28,80 del fine-tune. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El contexto de entrenamiento es de solo 384 tokens, lo que limita la traduccion a frases y parrafos cortos; textos mas largos requeriran segmentacion previa.
- El modelo solo soporta ingles y vietnamita; no debe usarse para otros pares de idiomas.
- Riesgo de alucinacion y de traducciones literales en terminologia especializada no presente en el corpus de entrenamiento (TED2020, OPUS-100, OpenSubtitles).
- Los benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index); el conjunto de test es propio y de solo 400 frases, por lo que la varianza estadistica es alta.
- El modelo no dispone de datos publicados sobre sesgos; al entrenarse sobre subtitulos y charlas TED, puede reflejar sesgos de genero, culturales o de registro de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tencent/Hy-MT3-1.8B debe verificarse por separado para confirmar compatibilidad.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no es adecuado para tareas que las requieran.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tieubaoca/Hy-MT3-1.8B-en-vi
- Repositorio GGUF: https://huggingface.co/tieubaoca/Hy-MT3-1.8B-en-vi-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Paper referenciado (arxiv:2611.27673): https://arxiv.org/abs/2611.27673
