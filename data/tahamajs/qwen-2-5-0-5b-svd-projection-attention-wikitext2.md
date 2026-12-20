# tahamajs/qwen-2.5-0.5b-svd-projection-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-svd-projection-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B publicado por Mohammad Taha Majlesi (Hoosha AI) dentro del proyecto NeuralOps "Attention Zoo". El modelo parte de los pesos de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención de 18 de sus 24 capas por un módulo propio denominado `svd_projection_attention` (`SVDProjectionAttention`), que factoriza las proyecciones lineales de atención mediante descomposición en valores singulares (SVD). Las 6 capas restantes conservan atención cuadrática completa como anclas, siguiendo un patrón híbrido 3:1.

El objetivo del experimento es evaluar si una atención subcuadrática basada en proyecciones SVD puede recuperar calidad tras una cirugía arquitectónica agresiva mediante destilación de conocimiento en dos etapas, usando WikiText-2 (`wikitext-2-raw-v1`) como conjunto de entrenamiento y validación. Tras la cirugía, la perplejidad zero-shot se dispara a 54 523,92; tras 411 pasos de destilación (unos 180 segundos), baja a 296,08 en validación. Es, por tanto, una pieza de investigación sobre eficiencia de atención, no un modelo listo para producción.

El repositorio es muy ligero (0,1 GB) porque solo contiene los pesos de atención destilados (`attention_weights.safetensors`, 55,07 MB), el tokenizador y la configuración; el resto de pesos debe cargarse desde el modelo base Qwen2.5-0.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida 3:1: 18/24 capas con `SVDProjectionAttention` (proyecciones lineales factorizadas por SVD) y 6/24 capas con atencion cuadratica completa |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; no se especifica el recuento exacto tras la cirugia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 55,07 MB) mas `config.json` y `tokenizer.json`; requiere cargar el modelo base Qwen2.5-0.5B |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen2.5-0.5B: un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV (GQA 7:1), `head_dim=64`. Sobre esa base, la cirugia `hybrid_3_1` reemplaza la atencion en 18 de las 24 capas mediante `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` con expansion automatica de cabezas KV (14:2) y un contrato de unica `o_proj`. Las capas 3, 7, 11, 15, 19 y 23 mantienen atencion cuadratica completa como anclas. El modulo `SVDProjectionAttention` soporta atencion causal, bidireccional, cross-attention y GQA nativo; no implementa RoPE propio (`supports_rope: N/A`).

El entrenamiento consistio en una destilacion de conocimiento en dos etapas sobre WikiText-2: la etapa 1 (alineamiento con backbone congelado, 125 pasos, 54,4 s) omite `lm_head` y usa MSE y coseno por capa sobre estados ocultos con peso 0,25; la etapa 2 (destilacion de representaciones multicapa, 286 pasos, 125,4 s) usa los mismos objetivos con peso 0,50. En total, 411 pasos en 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 17 489 MB en autocast FP16 y parametros maestros del estudiante en FP32. La perplejidad causal pasa de 54 523,92 (zero-shot tras la cirugia) a 296,08 tras la destilacion. El modulo incluye correcciones tecnicas como fallback Triton para CPU/MPS, gestion nativa de GQA mediante SDPA y eliminacion del casteo forzado a FP16.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Atencion causal con soporte nativo de GQA y SDPA en las capas sustituidas.
- Soporte de atencion bidireccional y cross-attention a nivel de modulo (segun la tabla de capacidades del modulo).
- Capacidad de continuacion de texto y modelado de lenguaje; el checkpoint esta entrenado especificamente para modelado de lenguaje causal sobre WikiText-2.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- Capacidades multilingues: solo ingles declarado; no hay evidencia de soporte en otros idiomas.
- La calidad generativa tras la cirugia y destilacion es limitada (perplejidad de 296,08 en WikiText-2), muy por encima de la del modelo base.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como banco de pruebas para medir si las proyecciones SVD factorizadas recuperan calidad frente a atencion cuadratica completa, comparando directamente la perplejidad de 296,08 con la del Qwen2.5-0.5B original.
- Experimentos de cirugia arquitectonica: permite reproducir el patron `hybrid_3_1` y evaluar el impacto de sustituir 18 de 24 capas de atencion en un modelo pequeno antes de escalar la tecnica a modelos mayores.
- Destilacion de conocimiento como linea de investigacion: el flujo de dos etapas (alineamiento con backbone congelado y destilacion de representaciones multicapa) puede reutilizarse para recuperar modelos danados por modificaciones estructurales.
- Pruebas de integracion con la libreria NeuralOps: el checkpoint valida la API `load_surgeried_model` y el registro `ATTENTION_REGISTRY`, util para desarrolladores que integren modulos de atencion personalizados.
- Benchmarking de eficiencia de atencion: al combinar capas SVD con anclas cuadraticas, es util para medir coste computacional y memoria frente a calidad en un modelo de 0,5B que cabe en GPU de consumo.
- Docencia y prototipado: por su tamano (0,5B) y su licencia MIT, sirve para ilustrar en clase o en talleres como se sustituye un bloque de atencion en un transformer real y se reentrena por destilacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad (validacion) | WikiText-2 (`wikitext-2-raw-v1`, split validation) | 296,08 |

Telemetria de entrenamiento declarada por el autor:

| Metrica / etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0, zero-shot tras cirugia) | 54 523,92 |
| Perplejidad causal post-KD | 296,08 |
| Delta de perplejidad | -54 227,84 |
| Etapa 1 (alineamiento con backbone congelado) | 125 pasos (54,4 s) |
| Etapa 2 (destilacion de representaciones multicapa) | 286 pasos (125,4 s) |
| Pasos y tiempo totales | 411 pasos / 180,1 s |
| VRAM pico en GPU | 17 489 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo. El pico de 17 489 MB corresponde al entrenamiento (autocast FP16 con parametros maestros FP32), no a inferencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en FP16; el entrenamiento de destilacion requirio unos 17,5 GB, compatible con A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no hay datos oficiales de latencia.
- Opciones de despliegue: la carga documentada es mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al requerir el modulo de atencion personalizado de NeuralOps es improbable que funcionen sin adaptacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-svd-projection-attention-wikitext2` | 0,5B | No disponible | PPL WikiText-2: 296,08 (autor) | MIT | Hugging Face (85 descargas) |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0,5B | 32 768 tokens (segun documentacion publica de Qwen2.5) | No disponible en esta ficha | Apache 2.0 (segun documentacion publica de Qwen2.5) | Hugging Face |
| Otros checkpoints del Attention Zoo de NeuralOps | 0,5B | No disponible | No disponible | MIT | Hugging Face / GitHub NeuralOps |

La comparativa directa con el modelo base es la mas relevante: el checkpoint destilado presenta una perplejidad de 296,08 en WikiText-2, lo que indica una degradacion sustancial respecto al Qwen2.5-0.5B original, cuyo valor de perplejidad en WikiText-2 no se proporciona en la informacion disponible. No hay datos de benchmarks de modelos comparables de atencion subcuadratica en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad de 296,08 en WikiText-2 es muy alta para un modelo de 0,5B, lo que sugiere que la destilacion solo recupera parcialmente la calidad perdida tras la cirugia; no es apto para produccion sin una evaluacion adicional.
- Solo ingles: el modelo declara unicamente `en`; no hay evidencia de capacidades multilingues.
- Contexto de entrenamiento corto: la destilacion se realizo con `seq_len=512`; no se documenta la longitud de contexto efectiva tras la cirugia.
- Requiere codigo externo: la carga depende del modulo NeuralOps (`apply_qwen_attention_surgery`, `load_surgeried_model`) y de los pesos del modelo base Qwen2.5-0.5B; no es un checkpoint autonomo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; dado el nivel de perplejidad, es previsible una generacion poco fiable.
- Sesgos: no documentados; al estar entrenado solo sobre WikiText-2, el dominio y la distribucion son muy limitados.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base Qwen2.5-0.5B (Apache 2.0 segun documentacion publica) debe respetarse al combinarse con este checkpoint.
- Checkpoint experimental de investigacion: el autor lo publica como parte de un "Attention Zoo"; no hay garantias de mantenimiento ni de soporte.
- No se documenta compatibilidad con motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-svd-projection-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
