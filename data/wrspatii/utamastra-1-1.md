# wrspatii/Utamastra-1.1

## Resumen

Utamastra-1.1 es un modelo de lenguaje causal de 132,15 millones de parametros desarrollado por WRSPATI (usuario `wrspatii` en Hugging Face). Se trata de un modelo base entrenado desde cero sobre una arquitectura propia denominada Kanasra-Ha, orientada a generacion de texto en ingles en multiples dominios (web, texto sintetico, matematicas y codigo).

El modelo emplea componentes estandar de los transformers modernos: Grouped-Query Attention (GQA) con relacion 3:1, activacion SwiGLU, normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE) y word embeddings atados. Con 17 capas y dimension oculta de 768, se situa en la categoria de modelos pequenos (sub-200M), aptos para experimentacion, fine-tuning y despliegue en hardware modesto.

Su relevancia radica en ser un ejemplo de entrenamiento completo desde cero en 2x Tesla T4 (26 shards del dataset `wrspatii/Utamastra-3`, ~2,5 mil millones de tokens objetivo), con un checkpoint publicado en el paso 3.200 (838,86M tokens vistos, perplexity media 11,22). El repositorio tiene infraestructura minima de comunidad (5 descargas, 0 likes en el momento de la consulta) y un ecosistema de uso muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kanasra-Ha (`KanasraHaForCausalLM`), transformer causal con GQA, SwiGLU, RMSNorm, RoPE y embeddings atados |
| Parametros totales | 132.147.456 (132,15M, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (`max_seq_len`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, precision FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` (libreria `pytorch`) |
| Dimension oculta (`d_model`) | 768 |
| Capas | 17 |
| Cabezas de atencion | 12 (4 KV heads, GQA 3:1) |
| FFN intermedio | 2.048 (SwiGLU) |
| Vocabulario | 32.768 (tokenizer `wrspatii/asna`) |
| Precision | FP16 (mixed precision DDP durante entrenamiento) |
| Tamano del repo | 11,1 GB |

## Arquitectura y entrenamiento

Kanasra-Ha es una arquitectura transformer causal con atencion de consulta agrupada (GQA 3:1: 12 cabezas de query y 4 de key/value), SwiGLU en el bloque feed-forward, RMSNorm con `eps=1e-6`, RoPE con `theta=10000.0` y word embeddings compartidos entre entrada y salida. Con 132,15M parametros unicos y 17 capas de dimension 768, el modelo se enmarca en la clase de LMs compactos tipo GPT-2/GPT-NeoX reducidos.

El entrenamiento partio de cero usando los 26 primeros shards (identificadores `0000`–`0025`) del dataset `wrspatii/Utamastra-3`, con 2.500.845.755 tokens `uint16` (4,66 GiB). La mezcla por dominios es: web 1.375.340.228 tokens (55,0%, peso 0,555), sintetico 500.000.000 (20,0%, peso 0,200), matematicas 375.505.527 (15,0%, peso 0,156) y codigo 250.000.000 (10,0%, peso 0,089). El hardware fueron 2x NVIDIA Tesla T4 de 15,6 GB con PyTorch 2.11.0+cu130 y DDP; `micro_batch_size=4`, `grad_accum=16`, `seq_len=2048` y 2 GPUs, dando un tamano efectivo de batch de 262.144 tokens por paso. El optimizador fue AdamW (`fused=True`, `betas=(0.9, 0.95)`, `eps=1e-8`, `weight_decay=0.1`, `grad_clip=1.0`) con Cosine Decay y warmup lineal (`lr_max=5.0e-4`, `lr_min=5.0e-5`, `warmup_steps=500`, `total_steps=9.537`). El throughput reportado es de ~20,5–20,6k tok/s y 3,0 GB de VRAM usada de 14,6 GB disponibles por GPU.

La evaluacion se hizo cada 400 pasos en los cuatro dominios, subiendo al Hub solo cuando se lograba menor `avg_ppl`. El run objetivo es de 2,5B tokens, y el checkpoint publicado corresponde al 33,6% del objetivo. No se documenta RLHF, DPO ni ajuste por instrucciones: es estrictamente un modelo base preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles, condicionada a prompts.
- Modelado causal a nivel de token, util para continuation, rewriting o pipelines de laTeX en ingles.
- Dominio incipiente de codigo Python y problemas de matematicas basicas, por la mezcla de entrenamiento.
- Word embeddings atados que reducen el numero de parametros efectivos (no equivale a un modelo denso de 132M completo: los embeddings comparten proyeccion).
- No dispone de modo de razonamiento explicito, tool calling, function calling ni capacidades agenticas documentadas.
- No tiene capacidades multilingues: solo se ha entrenado y declarado para ingles.
- No se documentan capacidades de vision, audio ni de uso de herramientas externas.
- Compatible con el tokenizer `wrspatii/asna` de vocabulario 32.768.

## Casos de uso

- Experimentacion e investigacion academica en arquitecturas transformer propias: al ser un LM de 132M con clase de modelo personalizada (`KanasraHaForCausalLM`), sirve como banco de pruebas de bajo coste para estudiar GQA, RoPE o mezclas de datos con 2x T4.
- Fine-tuning dominio-especifico en ingles: con 132M parametros y 2.048 de contexto, es viable reentrenarlo (SFT o LoRA) sobre corpus pequenos verticales (soporte tecnico, FAQ, documentacion interna) en GPUs de consumo.
- Generacion de completado de texto en herramientas de autocompletado para ingles: por su tamano, se puede servir en una RTX 3060/4060 o incluso en CPU con cuantizacion, aunque el modelo no lleve cuantizaciones publicadas oficiales.
- Clasificacion o etiquetado de textos mediante scoring de probabilidad: usar el LM como modelo base y consultar la probabilidad asignada a tokens etiqueta para tareas de analisis de sentimiento o deteccion de topicos en ingles.
- Prototipado de modelos de codigo asistencial para Python: la mezcla incluye 10% de codigo, por lo que el modelo puede servir de punto de partida barato para fine-tuning en generacion de snippets de utilidad, aunque su calidad real en el checkpoint publicado es limitada.
- Estudio de degeneracion y alucinacion en modelos base: el ejemplo de generacion publicado muestra repeticiones y continuaciones incoherentes, lo que lo hace un caso util para analizar fallos de generacion en modelos de muy bajo presupuesto.
- Benchmark interno de pipelines de entrenamiento DDP: los hiperparametros completos (batch, LR, throughput) estan publicados, por lo que se puede reproducir el pipeline en un entorno controlado y medir escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas equivalentes). Tan solo se proporcionan perdidas por dominio y perplexity media durante el entrenamiento.

| Checkpoint | Tokens vistos | Web loss | Synth loss | Math loss | Code loss | Avg PPL |
|---|---:|---:|---:|---:|---:|---:|
| Step 1 (baseline) | 0,26M | — | — | — | — | 37.947,40 |
| Step 400 | 0,10B | 4,888 | 4,249 | 4,958 | 3,871 | 89,25 |
| Step 800 | 0,21B | 4,151 | 3,293 | 3,521 | 2,224 | 27,04 |
| Step 1.200 | 0,31B | 3,925 | 3,017 | 3,107 | 1,792 | 19,30 |
| Step 1.600 | 0,42B | 3,558 | 2,725 | 2,595 | 1,723 | 14,16 |
| Step 2.000 | 0,52B | 3,638 | 2,669 | 2,693 | 1,656 | 14,35 (descartado) |
| Step 2.400 | 0,63B | 3,400 | 2,625 | 2,813 | 1,492 | 13,23 |
| Step 2.800 | 0,73B | 3,524 | 2,480 | 3,018 | 1,438 | 13,67 (descartado) |
| Step 3.200 (best) | 0,84B | 3,470 | 2,438 | 2,483 | 1,280 | 11,22 |

## Requisitos de hardware

- Inferencia en FP16: aproximadamente 264 MB de pesos (132,15M x 2 bytes) mas cache KV. Con 17 capas, 4 KV heads y `d_model`/`n_heads` = 64 por cabeza, el cache KV a 2.048 tokens es pequeno (decenas de MB), por lo que menos de 1 GB de VRAM es suficiente.
- GPU recomendadas: cualquier GPU moderna desde una GTX 1060 6GB o RTX 3060 8GB en adelante. No requiere A100/H100; el hardware de entrenamiento original fueron 2x Tesla T4.
- Cabe en GPU de consumo sin problema; tambien en CPU con llama.cpp tras conversion a GGUF (no hay GGUF publicado oficialmente).
- Opciones de despliegue: al usar una clase custom `KanasraHaForCausalLM`, no es compatible de serie con vLLM, TGI, Ollama ni llama.cpp sin portar la arquitectura. El uso documentado es cargar los pesos safetensors con la definicion de clase del autor y el tokenizer `wrspatii/asna`.
- Latencia y throughput: no disponibles para inferencia. En entrenamiento se reportan ~20,5–20,6k tok/s por par de T4 con DDP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Utamastra-1.1 | 132,15M | 2.048 | Apache-2.0 | Hugging Face (`wrspatii/Utamastra-1.1`) |
| GPT-2 small | 124M | 1.024 | MIT (derivada) | Amplia en HF, transformers, llama.cpp |
| GPT-Neo 125M | 125M | 2.048 | Apache-2.0 | Amplia en HF, transformers, llama.cpp |
| Pythia-160M | 160M | 2.048 | Apache-2.0 | Amplia en HF, transformers, llama.cpp |

Frente a GPT-2 small o GPT-Neo 125M, Utamastra-1.1 introduce GQA y SwiGLU (propias de disenos mas recientes) pero con menor cobertura de comunidad y sin integracion en librerias de inferencia populares. Los modelos comparables de la misma clase estan ampliamente soportados por `transformers`, `vLLM`, `llama.cpp` y similares, mientras que Utamastra-1.1 requiere codigo del autor. No se han publicado benchmarks que permitan comparar rendimiento con estos modelos.

## Limitaciones y advertencias

- El modelo esta en estado base y al 33,6% del objetivo de entrenamiento (838,86M de 2,5B tokens); la calidad esperada es muy baja, como refleja una PPL media de 11,22.
- Las muestras de generacion publicadas (ingles, codigo Python y matematicas) muestran repeticiones. En el ejemplo de matematicas el modelo repite la misma pregunta con dimensiones cambiadas, y en el de codigo Python la salida es una funcion `binary_search` que no implementa la logica esperada. Son indicios graves de alucinacion y falta de coherencia.
- Solo esta entrenado en ingles; no se recomienda su uso en castellano u otros idiomas.
- Contexto limitado a 2.048 tokens: no adecuado para conversaciones largas, documentos extensos ni RAG con contexto grande.
- No hay datos de sesgo ni documentacion etica; al entrenarse sobre datos web y sinteticos sin filtro documentado, el riesgo de sesgos sociales y contenido danino no esta cuantificado.
- Licencia Apache-2.0 sin restricciones comerciales aparentes, aunque la ausencia de documentacion de datos de entrenamiento dificulta recomendar su uso en produccion.
- Soporte tecnico inexistente y sin integraciones de inferencia (vLLM, llama.cpp, Ollama): el autor no publica scripts de conversion GGUF ni configuracion de despliegue.
- No es un modelo de instrucciones: el prompt debe formularse como continuation de texto, no como instruccion.

## Enlaces

- Hugging Face: https://huggingface.co/wrspatii/Utamastra-1.1
- Perfil del autor en HF: https://hf.co/wrspatii
- Sitio web del autor: https://wrspati.ai.id
- Dataset: `wrspatii/Utamastra-3`
- Tokenizer: `wrspatii/asna`
