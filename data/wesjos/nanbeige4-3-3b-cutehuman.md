# wesjos/Nanbeige4.3-3B-CuteHuman

## Resumen

Nanbeige4.3-3B-CuteHuman es un ajuste fino (fine-tune) completo del modelo Nanbeige/Nanbeige4.3-3B, publicado por el usuario wesjos en Hugging Face. El objetivo declarado es dotar al modelo base de un registro conversacional calido y "humano" (con emojis y tono empatico, principalmente en chino), manteniendo a la vez capacidades de matematicas, codigo y conocimiento general mediante un modo de razonamiento visible (chain-of-thought en chino) activado por defecto.

El modelo conserva la arquitectura del base: un transformer "looped" (con capas reutilizadas en dos pasadas, 22 capas x 2 loops) con 4.169.800.704 parametros totales segun los pesos safetensors (unos 3B sin contar embeddings) y un vocabulario de 166.144 tokens. Se distribuye en bf16 con pesos fusionados y licencia Apache-2.0, ademas de una version GGUF Q4_K_M en un repositorio hermano para despliegue local.

Es relevante ahora sobre todo como ejemplo de ajuste fino ligero (LoRA sobre proyecciones de atencion) aplicado a una arquitectura poco comun, y por documentar con detalle las peculiaridades de servir modelos "looped" en transformers 5.x y llama.cpp. No obstante, es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y sin benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (22 capas x 2 loops), con atencion multi-cabeza y RoPE |
| Parametros totales | 4.169.800.704 (4,17B); ~3B sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como spec oficial; entrenamiento con MAX_SEQ 8192 y ejemplo de servicio con `-c 16384` |
| Tipos de cuantizacion | bf16 (repo principal); Q4_K_M en el repo GGUF hermano |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, dos shards + index); GGUF en repo hermano |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer "looped": 22 capas que se ejecutan en dos pasadas (loops), lo que da 4,17B parametros totales pero unos 3B efectivos sin embeddings. Usa tokenizador SentencePiece con vocabulario de 166.144 tokens y una plantilla de chat estilo Qwen3 con prefill de etiquetas think.

El ajuste fino se hizo con LoRA limitado a las proyecciones de atencion `[q,k,v,o]_proj`, con r=64 y alpha=128, lo que supone 37,5M parametros entrenables (0,90% del total). El dataset, denominado "cutehuman-sft", consta de 1.572 muestras (1.522 de entrenamiento y 50 de validacion) en formato de tres campos (`user` / `think` / `body`), combinando dialogo abierto estilo LIMA, conversacion "humana", QA de conocimiento, GSM8K, matematicas faciles y dificiles y codigo. El razonamiento se supervisa en la perdida: por muestra se alterna entre forma con CoT (pensamiento + etiquetas think + cuerpo) y forma directa (prefill de pensamiento vacio).

La optimizacion uso lr 2e-4 con decaimiento coseno, warmup de 10 pasos, clipping 1.0, batch 1 con acumulacion de gradiente 16, 1,5 epocas (142 pasos), semilla 3407, bf16 y perdida entropica cruzada por chunks solo sobre tokens supervisados. El entrenamiento completo tardo 9,2 minutos en una RTX 4090 de 24 GB a unos 1.375 tokens/s. Se entreno con una variante de la plantilla de chat sin system prompt por defecto.

## Capacidades

- Generacion de texto conversacional con tono calido, empatico y "humano", con uso de emojis (especialmente en chino).
- Razonamiento visible mediante chain-of-thought en chino, activado por defecto; se puede desactivar con `enable_thinking=False` para respuestas directas y rapidas.
- Matematicas basicas e intermedias (entrenado con GSM8K y problemas faciles/dificiles).
- Generacion de codigo (incluido en el dataset de ajuste).
- QA de conocimiento general.
- Instrucciones en ingles y chino.
- Role-play y conversacion multi-turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del CoT.
- No dispone de vision ni audio.

## Casos de uso

- Companero conversacional en chino: el ajuste esta disenado explicitamente para un registro calido y empatico, por lo que encaja en asistentes de chat de caracter social o de acompanamiento.
- Role-play y entretenimiento: el modelo alterna conversacion cotidiana con instrucciones de interpretacion de personajes, como muestra la demo del autor.
- Asistencia matematica basica con explicacion: gracias al modo CoT, puede resolver problemas tipo GSM8K mostrando el razonamiento paso a paso antes de la respuesta.
- Ayuda a la programacion en entornos ligeros: al estar entrenado con codigo, puede generar fragmentos y explicar soluciones, aunque sin garantias de nivel produccion.
- Despliegue local en hardware de consumo: la version Q4_K_M en llama.cpp permite servir el modelo en una unica GPU de 24 GB con decodificacion rapida (162,64 t/s reportados en la demo).
- Prototipado e investigacion de arquitecturas looped: sirve como banco de pruebas para estudiar el comportamiento de transformers con capas reutilizadas y su integracion en transformers 5.x y llama.cpp.
- Chat bilingue en y zh para demos y evaluaciones internas de calidad conversacional.

## Benchmarks y rendimiento

El autor solo publica metricas de perdida y perplejidad sobre un split de validacion de 50 muestras no vistas durante el entrenamiento:

| Metrica | Base | Este modelo |
|---|---|---|
| Entropia cruzada en held-out (50 filas, tokens supervisados) | 1,198 | 0,650 |
| Perplejidad en held-out | 3,31 | 1,92 |
| CE forma think / forma directa | 1,139 / 2,594 | 0,630 / 1,132 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 8,4 GB solo de pesos, mas cache y overhead; requiere una GPU con al menos 12-16 GB para inferencia comoda.
- VRAM estimada en Q4_K_M: aproximadamente 2,5-3 GB de pesos, por lo que cabe en GPUs de consumo de 6-8 GB.
- GPU recomendadas: RTX 4090 (24 GB) para bf16 o Q4_K_M con contexto largo; A100/H100 para despliegues de mayor volumen.
- Cabe en GPU de consumo: si, tanto en bf16 en tarjetas de 16-24 GB como en Q4_K_M en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, recomendado por el autor, con soporte nativo de la arquitectura `nanbeige`), transformers con `trust_remote_code=True`. No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: en llama.cpp WebUI con Q4_K_M se reportan 162,64 t/s y 1,0 s para 157 tokens; en transformers 5.x con `use_cache=False` (obligatorio por un fallo del KV-cache en la arquitectura looped) se obtienen unos 24-31 t/s en una RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-CuteHuman | 4,17B (3B sin embeddings) | 8192 en entrenamiento (hasta 16384 en servicio) | Apache-2.0 | Ajuste conversacional sobre arquitectura looped; sin benchmarks estandar |
| Nanbeige/Nanbeige4.3-3B (base) | 4,17B | no disponible | Apache-2.0 | Modelo original; CE held-out 1,198 frente a 0,650 del ajuste |
| Qwen3-4B | 4B | 32.768 (ampliable) | Apache-2.0 | Alternativa de tamano similar con benchmarks publicados y soporte amplio en herramientas |
| Llama 3.2 3B Instruct | 3B | 131.072 | Llama 3.2 Community License | Alternativa de tamano similar con ecosistema maduro y benchmarks publicados |

## Limitaciones y advertencias

- El dataset de ajuste es muy pequeno (1.572 muestras) y de autor unico, por lo que el riesgo de sobreajuste al estilo "cute" y de degradacion de capacidades generales es alto.
- No hay benchmarks estandar publicados; las unicas metricas son de perdida sobre 50 muestras, insuficientes para evaluar calidad real.
- Riesgo elevado de alucinacion en conocimiento factual y matematicas fuera de los dominios del dataset.
- Sesgos conocidos: no documentados por el autor; al entrenarse con dialogo sintetico y datos de estilo LIMA, puede reflejar sesgos de esas fuentes.
- Idiomas limitados a ingles y chino; el castellano no esta soportado de forma explicita.
- El modo de razonamiento por defecto genera CoT en chino, lo que puede ser indeseable en produccion por coste y por exposicion del razonamiento.
- En transformers 5.x hay dos fallos criticos documentados: el KV-cache de la arquitectura looped esta roto (obliga a `use_cache=False` y reduce el rendimiento a 24-31 t/s) y el buffer `inv_freq` de RoPE se materializa sin inicializar, lo que anula la informacion posicional o produce NaN; requiere reconstruirlo manualmente tras cada `from_pretrained`.
- Requiere `trust_remote_code=True` y cargar la plantilla de chat del repositorio; la plantilla no inyecta system prompt por defecto.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el ajuste no ofrecen garantias de calidad para produccion.
- Modelo con cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman
- Hugging Face (GGUF Q4_K_M): https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Demo turno 1: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman/resolve/main/demo/demo-chat-1.png
- Demo turno 2: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman/resolve/main/demo/demo-chat-2.png
