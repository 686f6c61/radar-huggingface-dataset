# wiltodelta/ai-text-humanizer

## Resumen

RAIW Factual AI Text Humanizer 9B es un modelo de reescritura de texto orientado a transformar prosa generada por IA en texto con cadencia humana, preservando la fidelidad de los datos numericos. Lo desarrolla el usuario wiltodelta y deriva del modelo base `wiltodelta/raiw-text-rewriter-9b`, a su vez construido sobre `Qwen/Qwen3.5-9B` (licencia Apache-2.0). Esta publicacion concreta son las cuantizaciones GGUF oficiales pensadas para Ollama, llama.cpp y LM Studio.

El modelo resuelve un problema especifico: reescribir texto en un solo paso ("1 shot") en nueve idiomas (EN, RU, DE, FR, ES, PT, ZH, JA, KO) manteniendo el 97,2% de las cifras exactas segun el autor. Segun la model card, alcanza 69/69 (100%) de tasa humana en GPTZero Model 5.0b con una probabilidad mediana de IA de 0,0002.

Con 8.953.803.264 parametros totales (aproximadamente 9B) y un peso de repositorio de 15,2 GB, es relevante para equipos que necesitan normalizar o humanizar contenido multilingue en local con hardware de consumo, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B, segun la model card) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 4096 tokens (recomendado en la model card) |
| Tipos de cuantizacion | Q4_K_M (4-bit), Q8_0 (8-bit); pesos bf16 en el repo base; MLX 4-bit en repo separado |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (esta publicacion); safetensors bf16 en el repo base |

## Arquitectura y entrenamiento

La model card identifica el modelo como derivado de `Qwen/Qwen3.5-9B`, una arquitectura transformer de aproximadamente 9B parametros. La variante se denomina internamente `qwen35-9b-v5-dpo`, lo que sugiere un ajuste fino con optimizacion por preferencias (DPO) sobre el modelo base, aunque la informacion proporcionada no detalla el volumen de tokens de entrenamiento ni la composicion del dataset.

La tarea esta formulada como "factual style transfer": reescritura de estilo preservando hechos y cifras. La model card recomienda plantilla ChatML, desactivar el modo de razonamiento (`enable_thinking=false`), temperatura 0,7, top_p 0,9 y contexto de hasta 4096 tokens. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reescritura de texto generado por IA hacia un estilo con cadencia humana en un solo paso.
- Preservacion de fidelidad numerica: 97,2% de cifras exactas en 9 idiomas y 98,3% en ingles amplio (datos declarados por el autor).
- Transferencia de estilo factual ("factual style transfer") y parafraseo.
- Soporte multilingue en 9 idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Ejecucion local mediante llama.cpp, Ollama y LM Studio gracias al formato GGUF.
- Compatibilidad con plantilla ChatML y modo conversacional.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Normalizacion de contenido editorial: reescribir borradores generados por IA antes de publicarlos en blogs o webs, manteniendo cifras y datos intactos gracias a la fidelidad numerica declarada.
- Localizacion multilingue: procesar el mismo texto en espanol, frances, aleman o japones con un unico modelo, reduciendo la necesidad de pipelines separados por idioma.
- Generacion de resenas y descripciones de producto: transformar textos de catalogo generados automaticamente en prosa mas natural para e-commerce.
- Preparacion de material academico o divulgativo: reformular borradores asistidos por IA preservando porcentajes, fechas y estadisticas citadas.
- Despliegue en local con Ollama: `ollama run hf.co/wiltodelta/ai-text-humanizer:Q4_K_M` permite integrar la reescritura en flujos internos sin enviar datos a terceros, util para contenido confidencial.
- Prototipado en Apple Silicon: la variante MLX 4-bit permite probar el flujo en portatiles Mac antes de escalar a servidores.
- Integracion en pipelines de publicacion: via llama.cpp o LM Studio, insertar un paso de humanizacion entre la generacion y la revision humana.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Tasa humana en GPTZero 5.0b (EN + no EN, N=69) | Broad 180-Passage 9-Language Held-Out Benchmark | 100% (69/69) |
| Fidelidad numerica exacta (9 idiomas, N=180) | Broad 180-Passage 9-Language Held-Out Benchmark | 97,2% |
| Fidelidad numerica exacta (EN amplio, N=60) | Broad 180-Passage 9-Language Held-Out Benchmark | 98,3% |

La model card indica ademas 100% de fidelidad numerica en DE/ES/PT/FR/ZH/KO y una probabilidad mediana de IA de 0,0002 en GPTZero Model 5.0b. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 8 GB o mas para Q4_K_M (5,3 GiB de pesos); 12 GB o mas para Q8_0 (8,9 GiB).
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con Q4_K_M; Q8_0 requiere 12 GB o mas.
- Apple Silicon: variante MLX 4-bit disponible en repo separado.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio; el repo base ofrece pesos bf16 para otros runners.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de reescritura o humanizacion de texto con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El uso orientado a eludir detectores de IA (GPTZero) plantea implicaciones eticas y puede contravenir politicas de plataformas o instituciones academicas.
- La ventana de contexto recomendada es de 4096 tokens, insuficiente para documentos largos sin troceado.
- La fidelidad numerica del 97,2% implica que una parte de las cifras puede alterarse; requiere revision en contextos criticos (finanzas, salud, legal).
- No se documentan sesgos especificos, pero al derivar de un modelo base multilingue puede heredar sesgos de este.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen3.5-9B antes de uso comercial.
- El modelo esta especializado en reescritura; no debe emplearse como modelo generalista de razonamiento o codigo.

## Enlaces

- Hugging Face (esta publicacion GGUF): https://huggingface.co/wiltodelta/ai-text-humanizer
- Modelo base con pesos bf16 y benchmarks: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Repo GGUF canonico: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-GGUF
- Variante Apple Silicon MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- GitHub (CLI y ejemplos): https://github.com/wiltodelta/ai-text-humanizer
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
