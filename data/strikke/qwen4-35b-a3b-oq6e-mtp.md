# strikke/Qwen4-35B-A3B-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-mtp es una cuantizacion comunitaria en formato MLX del modelo Qwen4-35B-A3B, publicado por el usuario strikke. El modelo base lo desarrolla el equipo Qwen (Alibaba) y emplea una arquitectura MoE (mixture of experts) con 56,82 mil millones de parametros totales, de los cuales aproximadamente 3 mil millones se activan por token (de ahi la denominacion A3B). Esta version concreta aplica una cuantizacion mixta de 6 bits (oQ6e, nivel 6 con asignacion guiada por imatrix) mediante la herramienta oMLX 0.8.5, manteniendo la cabeza MTP (multi-token prediction) y la torre de vision.

El interes de esta ficha radica en que es una de las pocas distribuciones que permite ejecutar un MoE multimodal de gran tamano en Apple Silicon con MLX, preservando capacidades que habitualmente se pierden en las cuantizaciones: decodificacion especulativa via MTP, prefill con activaciones INT8 y offload de la tabla PLE por SSD. El resultado es un modelo de 45,4 GiB en disco con 6,86 bits por peso efectivos, orientado a inferencia local en equipos con memoria unificada amplia.

Se trata, no obstante, de una cuantizacion no oficial: requiere el runtime oMLX (mlx-lm y mlx-vlm por si solos no cargan el tipo `qwen4_moe`) y hereda la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (model_type `qwen4_moe`), con atencion/GDN, expertos enrutados y experto compartido; incluye torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,82 B) |
| Parametros activos | Aproximadamente 3 B por token (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ6e: affine 6-bit grupo 32 (tabla n-gram), affine 6-bit grupo 64 (expertos enrutados, atencion/GDN), affine 8-bit grupo 64 y 128 (embeddings, lm_head, hiperconexiones, experto compartido), BF16 (torre de vision); 6,86 bits/peso efectivos |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | Safetensors (10 shards), libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 56,82 B de parametros totales y unos 3 B activos por token. La model card de esta cuantizacion menciona componentes concretos: expertos enrutados, un experto compartido con su compuerta, capas de atencion y GDN, hiperconexiones y una tabla PLE (probablemente positional/lookup embeddings) que se mantiene en un fichero separado para permitir offload por SSD mediante mmap. Incorpora ademas una torre de vision, lo que lo convierte en un modelo image-text-to-text, y una cabeza MTP (multi-token prediction) de profundidad 3, denominada Lightning MTP en el ecosistema oMLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta distribucion es la cuantizacion mixta por capas: los pesos mas sensibles (embeddings, lm_head, hiperconexiones, compuerta del experto compartido) se mantienen en 8 bits, la torre de vision en BF16 y el resto en 6 bits, con grupos de 32 o 64 elementos. La cabeza MTP se preserva para permitir decodificacion especulativa, y se soporta prefill con activaciones INT8 (A8) a partir de 128 tokens.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) activable y presupuesto configurable de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision conservada en BF16.
- Razonamiento matematico: resultados altos en GSM8K segun los benchmarks del autor.
- Decodificacion especulativa mediante cabeza MTP con profundidad adaptativa maxima de 3.
- Capacidades multilingues limitadas a ingles, chino y otros idiomas segun el modelo base.
- Soporte de cuantizacion de KV cache (TurboQuant affine8 a 8 bits) para reducir memoria en contextos largos.
- Offload de la tabla PLE a SSD por mmap para aliviar el uso de memoria unificada.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: un Mac con 64 GB de memoria unificada puede cargar los 45,4 GiB del modelo y servirlo mediante `omlx serve` con API compatible con OpenAI, lo que permite trabajar sin conexion ni coste por token.
- Asistente multimodal en escritorio: al conservar la torre de vision, puede describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en un flujo local.
- Razonamiento matematico asistido: con GSM8K en torno al 96-97 %, es adecuado para resolver problemas aritmeticos paso a paso activando el modo thinking con un presupuesto de 8.192 tokens.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP preservada permite acelerar la generacion en tareas de razonamiento multi-paso, util para experimentar con pipelines agenticos antes de migrar a infraestructura de servidor.
- Evaluacion comparativa de cuantizaciones: al existir un hermano oQ4e con el mismo layout, sirve para medir el impacto de la precision (6,86 frente a aproximadamente 5 bits/peso) en tareas de razonamiento de cola larga.
- Procesamiento de documentos bilingues ingles-chino: el soporte nativo de ambos idiomas lo hace util para traduccion y resumen de documentacion tecnica en entornos de investigacion.
- Servicio de chat con contexto largo: la cuantizacion de KV cache a 8 bits y el offload PLE permiten mantener conversaciones multi-turno en memoria limitada, aunque la longitud exacta de contexto no esta documentada.

## Benchmarks y rendimiento

Resultados del arnes de precision de oMLX, 100 muestras sembradas por suite, greedy determinista, batch 1, MTP y A8 activados, ejecutados en un M5 Pro con 64 GB. El modo thinking-off usa presupuestos por defecto (128 tokens, 512 en GSM8K) y el thinking-on un presupuesto de 8.192 tokens.

| Suite | Thinking off | Thinking on |
|---|---:|---:|
| MMLU | 72,0 % | 88,0 % |
| HellaSwag | 93,0 % | 94,0 % |
| ARC-Challenge | 87,0 % | 96,0 % |
| WinoGrande | 77,0 % | 90,0 % |
| GSM8K | 96,0 % | 97,0 % |
| TruthfulQA | 82,0 % | 91,0 % |
| Media | 84,5 % | 92,7 % |

El autor advierte que con 100 muestras por suite la varianza es de mas o menos 3-4 puntos porcentuales, y que el hermano oQ4e obtuvo 86,0 % en off y 93,2 % en on, por lo que ambas cuantizaciones son equivalentes dentro del ruido estadistico. Los tiempos totales fueron de 7 minutos 22 segundos en thinking-off y 24 minutos 1 segundo en thinking-on.

## Requisitos de hardware

- Memoria: el repo ocupa 45,4 GiB en disco (48,72 GB de tensores); se necesita memoria unificada suficiente para cargar los pesos mas la KV cache y las activaciones. El autor lo ejecuta en un M5 Pro con 64 GB.
- Plataforma: exclusivamente Apple Silicon con MLX 0.29 o superior; no hay soporte CUDA ni ROCm en esta distribucion.
- Runtime: requiere oMLX 0.8.5 o superior; mlx-lm y mlx-vlm por si solos no pueden cargar el tipo `qwen4_moe`.
- Opciones de despliegue: `omlx serve --model-dir ~/.omlx/models` con API compatible con OpenAI. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Aceleraciones recomendadas: MTP activado con profundidad adaptativa 3, prefill A8 a partir de 128 tokens, KV cache TurboQuant affine8 a 8 bits y offload PLE por SSD.
- Latencia y throughput: no se publican tokens por segundo; solo se documentan los tiempos totales de las suites de benchmark en el hardware del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-mtp (esta ficha) | 56,82 B totales, ~3 B activos | No disponible | oQ6e, 6,86 bits/peso | Apache-2.0 | Apple Silicon (MLX) |
| strikke/Qwen4-35B-A3B-oQ4e-mtp | 56,82 B totales, ~3 B activos | No disponible | oQ4e, ~5 bits/peso | Apache-2.0 | Apple Silicon (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 56,82 B totales, ~3 B activos | No disponible | BF16 | Apache-2.0 | Multiples (runtime oficial) |

La comparacion con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria, no una publicacion oficial de Qwen; el soporte depende del autor y del proyecto oMLX.
- La cuantizacion reduce el error respecto a oQ4e, pero no es sin perdidas: el razonamiento de cola larga puede diferir del modelo en BF16.
- La torre de vision se mantiene en BF16, lo que concentra en ella una parte desproporcionada del peso en bits.
- Dependencia estricta del runtime oMLX; no funciona con las librerias estandar mlx-lm o mlx-vlm.
- Solo esta disponible para Apple Silicon, lo que excluye su uso en servidores con GPU NVIDIA o AMD.
- La longitud de contexto no esta documentada en la informacion disponible.
- Cobertura linguistica limitada a ingles, chino y multilingue generico; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente al modelo base; TruthfulQA en torno al 91 % en modo thinking indica que persisten respuestas factualmente incorrectas.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado principalmente en ingles y chino es esperable un sesgo cultural y linguistico hacia esos idiomas.
- La licencia Apache-2.0 permite uso comercial, pero al ser una modificacion conviene conservar los avisos de atribucion del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strikke/Qwen4-35B-A3B-oQ6e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano oQ4e: https://huggingface.co/strikke/Qwen4-35B-A3B-oQ4e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Leaderboard MMLU thinking off: https://omlx.ai/benchmarks/intelligence/gkwnli7p
- Leaderboard MMLU thinking on: https://omlx.ai/benchmarks/intelligence/7q7yw6sm
- Leaderboard HellaSwag thinking off: https://omlx.ai/benchmarks/intelligence/lzhaan1q
- Leaderboard HellaSwag thinking on: https://omlx.ai/benchmarks/intelligence/ksv1ehfe
- Leaderboard ARC-Challenge thinking off: https://omlx.ai/benchmarks/intelligence/jsz6zgi1
- Leaderboard ARC-Challenge thinking on: https://omlx.ai/benchmarks/intelligence/yrjg3xcm
- Leaderboard WinoGrande thinking off: https://omlx.ai/benchmarks/intelligence/1l7ag1vc
- Leaderboard WinoGrande thinking on: https://omlx.ai/benchmarks/intelligence/vwhe20m6
- Leaderboard GSM8K thinking off: https://omlx.ai/benchmarks/intelligence/xyhcnkp7
- Leaderboard GSM8K thinking on: https://omlx.ai/benchmarks/intelligence/94dd304e
- Leaderboard TruthfulQA thinking off: https://omlx.ai/benchmarks/intelligence/vv0x1wqk
- Leaderboard TruthfulQA thinking on: https://omlx.ai/benchmarks/intelligence/e601b0rf
