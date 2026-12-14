# ViperEkura/AstrAI-V1-2B-pretrain

## Resumen

AstrAI-V1-2B es un modelo de lenguaje de tipo transformer decoder-only denso de aproximadamente 2.000 millones de parametros, desarrollado por ViperEkura bajo el nombre de proyecto AstrAI. El repositorio publicado no contiene un modelo final ajustado, sino cuatro checkpoints nativos de preentrenamiento organizados por etapas de entrenamiento: Stable, Decay, Mid y Long-Context 32K. El objetivo declarado es ofrecer los pesos intermedios del preentrenamiento de forma abierta, algo poco habitual en modelos de este tamano.

El modelo emplea una arquitectura convencional con 24 capas, hidden size de 2048, FFN de 8192 con activacion SwiGLU, normalizacion RMSNorm y atencion con Grouped Query Attention (16 cabezas de consulta y 4 de clave/valor). El vocabulario es amplio, de 131.072 tokens con BPE a nivel de byte, y el contexto se extiende desde 2.048 tokens en las primeras etapas hasta 32.768 en la etapa de contexto largo, con `rope_theta` ajustado a 500.000 en esa fase.

La relevancia del repositorio es fundamentalmente documental y de investigacion: expone la mezcla de datos por etapa, el proceso de deduplicacion y las metricas de entrenamiento, lo que permite estudiar la evolucion del preentrenamiento. No obstante, al tratarse de checkpoints de preentrenamiento sin ajuste por instrucciones ni alineacion, no esta pensado para uso directo en produccion conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (AutoRegressiveLM) |
| Parametros totales | ~2,0B (pesos BF16 de 3.993.202.816 bytes) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens en etapas Stable/Decay/Mid; 32.768 tokens entrenados en la etapa Long-Context (max_position_embeddings de 65.536) |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16) |
| Idiomas soportados | no disponible de forma explicita; los corpus incluyen web en ingles y chino, codigo en 11 lenguajes y matematicas |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16); incluye config.json, tokenizer.json, chat_template.jinja, scheduler.pt, meta.json, manifest.json y metric.jsonl |

## Arquitectura y entrenamiento

La arquitectura es un transformer autoregresivo denso con 24 capas, `hidden_size=2048`, `intermediate_size=8192` con SwiGLU, `rms_norm_eps=1e-5` y `tie_word_embeddings=false`. La atencion usa GQA con `num_heads=16`, `num_kv_heads=4`, `head_dim=128` y `rotary_dim=128`. El vocabulario es de 131.072 tokens con tokenizador BPE a nivel de byte. Las etapas de 2K usan `rope_theta=10.000` con `max_position_embeddings=32.768`, mientras que la etapa de contexto largo eleva `rope_theta` a 500.000 y entrena a 32.768 tokens con `max_position_embeddings=65.536`.

El entrenamiento se organiza en cuatro etapas con mezclas de datos crecientemente sesgadas hacia calidad y dominios tecnicos. La etapa Stable entrena 140B tokens (70B unicos, 2 epocas) con mezcla 65,7% web / 22,9% codigo / 11,4% matematicas y tiers de calidad 7,1% L1 / 84,3% L2 / 8,6% L3. La etapa Decay usa 20B tokens (1 epoca) con 50/30/20 y tiers 0% L1 / 55% L2 / 45% L3. La etapa Mid usa 10B tokens con 40/30/30 y tiers 0% L1 / 20% L2 / 80% L3. La etapa Long-Context 32K planifica 10B tokens (publicada en torno a 6,71B) con 46,6% web / 29,6% codigo / 23,8% matematicas, tiers 0% L1 / 55,6% L2 / 42,4% L3 y un 2,0% de datos sinteticos.

Los datos provienen de corpus abiertos por niveles de OpenBMB: `openbmb/Ultra-FineWeb` (web L2 en ingles y chino), `openbmb/Ultra-FineWeb-L3` (web sintetica de alta calidad), `openbmb/UltraData-Code` (codigo en 11 lenguajes) y `openbmb/UltraData-Math` (matematicas y razonamiento sintetico). La auditoria de deduplicacion sobre 209.314.004 filas crudas descarta un 0,09% por reglas, un 13,75% por duplicados exactos y un 6,65% por casi duplicados MinHash, conservando el 79,51% (166.426.425 filas). No se documenta RLHF, DPO ni ajuste por instrucciones en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva basica a partir de un prompt, propia de un checkpoint de preentrenamiento.
- Capacidad de continuacion y modelado de lenguaje en dominios web, codigo y matematicas, segun la mezcla de datos de cada etapa.
- Soporte de contexto largo de hasta 32.768 tokens en la etapa `longctx_32k`, con RoPE ajustado a 500.000.
- Cobertura multilingue parcial derivada de los corpus: web en ingles y chino, y codigo en 11 lenguajes.
- Incluye `chat_template.jinja`, aunque al ser un checkpoint de preentrenamiento no cabe esperar un comportamiento de chat alineado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre dinamica de preentrenamiento: comparar la evolucion de los cuatro checkpoints (Stable, Decay, Mid, Long-Context) permite estudiar como cambia la perdida y la calidad del texto segun la mezcla de datos y los tiers de calidad.
- Experimentos de ajuste fino supervisado: partir del checkpoint `stable` o `decay` como base para SFT y DPO en tareas concretas, aprovechando que se publican pesos BF16 limpios sin estados del optimizador.
- Estudio de extension de contexto: usar `longctx_32k` para analizar el efecto del cambio de `rope_theta` de 10.000 a 500.000 y el entrenamiento a 32.768 tokens sobre tareas de recuperacion en contexto largo.
- Generacion de codigo como base de investigacion: la mezcla con un 22,9-30% de codigo en las primeras etapas y corpus `UltraData-Code` en 11 lenguajes lo hace util para estudiar capacidades de codigo en modelos pequenos.
- Razonamiento matematico experimental: la presencia de `UltraData-Math` con datos sinteticos de razonamiento permite evaluar como influye el porcentaje de matematicas (11,4% a 30%) en el rendimiento aritmetico.
- Reproducibilidad de recetas de datos: los ficheros `meta.json`, `manifest.json` y `metric.jsonl` por etapa permiten replicar mezclas y comparar curvas de entrenamiento en entornos de investigacion.
- Benchmarking de modelos de ~2B: servir como referencia abierta para comparar arquitecturas densas de 24 capas y vocabulario de 131.072 tokens frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB solo para pesos (3,99 GB de safetensors mas overhead de activaciones y cache KV), por lo que encaja en GPUs consumer de 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2-2,5 GB de pesos; en 4 bits, en torno a 1,2-1,5 GB, aunque el repositorio solo publica BF16 y habria que cuantizar localmente.
- GPUs recomendadas: RTX 4090, RTX 3090, A100, H100 para inferencia en BF16; GPUs de 8 GB podrian requerir cuantizacion.
- Cache KV: con GQA (4 cabezas KV) y contexto de 32.768 tokens, el coste de cache es moderado, pero conviene monitorizarlo en GPUs de gama media.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF; Transformers con `AutoModelForCausalLM` para los pesos nativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AstrAI-V1-2B | ~2,0B | 2K / 32K (segun etapa) | no disponible | Checkpoints de preentrenamiento en HF | Cuatro etapas con mezcla de datos documentada |
| Modelos densos de ~2B de referencia (p. ej. familias abiertas tipo Qwen, Gemma, SmolLM) | ~1,5-2,5B | 4K-32K | Varía segun modelo | Pesos finales alineados en HF | No se dispone de comparacion numerica con AstrAI-V1-2B |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no un modelo ajustado por instrucciones: no cabe esperar respuestas conversacionales coherentes ni seguimiento de instrucciones fiable.
- Riesgo elevado de alucinacion y de generar contenido incoherente o repetitivo, especialmente en las etapas intermedias.
- Sesgos potenciales derivados de los corpus web (ingles y chino) y de los datos sinteticos de OpenBMB; no se documenta evaluacion de sesgos.
- Cobertura idiomatica no declarada formalmente; el castellano no aparece en la documentacion de la mezcla de datos.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Los estados del optimizador no se incluyen, por lo que no es posible reanudar el entrenamiento exactamente desde el punto publicado.
- La etapa `longctx_32k` esta publicada como intermedia (en torno a 6,71B de 10B tokens planificados), no como checkpoint final.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViperEkura/AstrAI-V1-2B-pretrain
- Corpus `openbmb/Ultra-FineWeb`: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Corpus `openbmb/Ultra-FineWeb-L3`: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Corpus `openbmb/UltraData-Code`: https://huggingface.co/datasets/openbmb/UltraData-Code
- Corpus `openbmb/UltraData-Math`: https://huggingface.co/datasets/openbmb/UltraData-Math
