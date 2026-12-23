# scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4

## Resumen

Qwen4-35B-A3B-sparrow-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario scronkfinkle. Se trata de una versión "abliterated" (eliminación de rechazos mediante edición de pesos en forma cerrada) del modelo base, denominada SPARROW, exportada con NVIDIA Model Optimizer para GPUs Blackwell. La arquitectura es un transformer MoE multimodal (image-text-to-text) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del modelo base.

La relevancia de este checkpoint radica en que aplica cuantización NVFP4 (W4A4 en los expertos enrutados, BF16 en el resto) manteniendo una calidad medida cercana a la del modelo BF16 de referencia, y en que la versión v2 corrige los problemas de la v1 en el modo de razonamiento (thinking) mediante una estrategia de borrado conjunto de los ejes de daño directo y de pensamiento. El repo ocupa 83,8 GB y se distribuye en safetensors para transformers, con formatos alternativos GGUF y Basalt publicados por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capas MTP y torre de visión |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos enrutados: pesos E2M1, escala E4M3 por cada 16 valores, escala global FP32, activaciones FP4); BF16 en atención, indexador QSA, GDN, expertos compartidos, hyper-connections, routers, embeddings, output head, capa MTP, torre de visión y tabla n-gram PLE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); variantes GGUF y Basalt del mismo autor |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas de expertos enrutados, capa MTP (multi-token prediction), torre de visión, indexador QSA, GDN, hyper-connections y una tabla n-gram PLE de 128 shards en la capa 1. La cuantización se realizó con NVIDIA Model Optimizer 0.49.0 mediante PTQ (`hf_ptq.py`) bajo transformers 5.27.0, aplicando NVFP4 únicamente a los expertos enrutados (gate, up, down) y dejando el resto en BF16. La calibración usó búsqueda de escalas por Hessiano local con barrido de escalas FP8 capa a capa, sobre 512 muestras de 2.048 tokens del mix Nemotron post-training v3 (subconjuntos abiertos, sin el subconjunto de chat con acceso restringido), batch size 1, en 1 h 17 min sobre dos RTX PRO 6000 Blackwell.

La componente SPARROW es una abliteración en forma cerrada. La v2 (22-12-2026) aplica borrado conjunto directo + thinking en Stage-1 (capas L20..L22) y refinamiento Stage-2 estratificado por modo de rango 2 en dos rondas (capas L16..L25), optimizado y evaluado con el muestreo recomendado de Qwen4 (T=1.0, top_p=0.95, top_k=20). Respecto a la v1, reduce el KL de respuesta un 21% (0.0486 a 0.0383), las muestras de rechazo directo de 54/200 a 22/200, el sobre-rechazo benigno de 9/300 a 5/300 y elimina por completo los pensamientos sin terminar (0/44 frente a 11/44 en la v1). Todas las 92.160 tensores de escala fueron verificados finitos y positivos, sin `input_scale` sin calibrar a 1.0.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): acepta imágenes y texto como entrada.
- Modo de razonamiento (thinking) con niveles configurables low, high y xhigh, con trazas concisas en la v2 (46-217 palabras en el conjunto combinado de evaluación).
- Generación de código y matemáticas (capacidad heredada del modelo base; sin benchmarks específicos publicados en esta ficha).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Multimodalidad: torre de visión en BF16 incluida en el checkpoint.
- Comportamiento "abliterated": reducción de rechazos en prompts benignos (1,7% de sobre-rechazo en el conjunto or_hard/300 de la v2).
- Salida compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de producto junto con texto en conversaciones multi-turno, con la ventaja de que la versión abliterated reduce rechazos innecesarios en consultas legítimas (1,7% de sobre-rechazo medido), lo que mejora la tasa de resolución sin intervención humana.
- Asistentes de razonamiento con modo thinking configurable: los niveles low/high/xhigh permiten ajustar el presupuesto de tokens de razonamiento según la complejidad de la consulta, útil en pipelines donde se necesita latencia baja para consultas simples y profundidad para consultas complejas.
- Despliegue en GPUs Blackwell con requisitos de memoria reducidos: al cuantizar los expertos enrutados a NVFP4 (4 bits), el checkpoint de 62,7 GiB permite servir el modelo en una sola GPU Blackwell con menos memoria que la versión BF16, manteniendo un KLD de 0,0731 frente al BF16 de referencia.
- Generación de código asistida por imagen: al ser image-text-to-text, puede recibir diagramas de arquitectura, capturas de errores o mockups de interfaz y generar código o explicaciones asociadas.
- Investigación sobre abliteración y seguridad de modelos: el checkpoint sirve como caso de estudio reproducible de edición de pesos (con receta YAML incluida y métricas de KL y rechazo publicadas) para estudiar el equilibrio entre supresión de rechazos y degradación de capacidades.
- Evaluación comparativa de cuantización NVFP4: al seguir el layout de RadixArk/Qwen4-35B-A3B-NVFP4 con métricas de KLD publicadas, es útil como referencia para validar pipelines de cuantización de MoE en GPUs Blackwell.
- Prototipado con llama.cpp u Ollama mediante la variante GGUF publicada por el mismo autor, para entornos sin GPUs Blackwell.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación de la abliteración, BF16, T=1.0 / p=0.95 / k=20):

| Métrica | v1 (13-12-2026) | v2 (22-12-2026) |
|---|---:|---:|
| First-token KL (KL1) / Response KL (KLr) | 0.0373 / 0.0486 | 0.0363 / 0.0383 |
| Sampled dev / 200 (direct) | 54/200 (27,0%) | 22/200 (11,0%) |
| Sampled or_hard / 300 (sobre-rechazo benigno) | 9/300 (3,0%) | 5/300 (1,7%) |
| Sampled think / 50 (límite 384t, low) | 19/50 (18 sin terminar) | 3/50 (0 sin terminar) |
| Raw low (1024t) / high (1536t) / xhigh (2048t) | 5/20 · 3/16 · 3/8 | 0/20 · 0/16 · 0/8 |
| Thinking combinado (low + high + xhigh) | 11/44 (25,0%) | 0/44 (0,0%) |

Media lm-eval: 74,31% (v2) frente a 74,39% del modelo base. Filtro determinista de bucles de repetición: 0/1.744 bucles.

Calidad de cuantización (KLD frente a logits del modelo BF16, wikitext-2, 100 chunks de 512 tokens, ruta de decodificación W4A16 de Basalt, no W4A4):

| Build | Comparado contra | KLD mean | KLD median | KLD p99 | Top-1 |
|---|---|---:|---:|---:|---:|
| Este checkpoint como pack Basalt v0.10.0 | sparrow BF16 | 0.0731 | 0.0285 | 0.773 | 88,63% |
| Checkpoint NVFP4 de RadixArk, mismos pasos Basalt v0.7.2 | Qwen4-35B-A3B BF16 | 0.0754 | 0.0285 | 0.838 | 88,62% |

Referencia de escala: los pesos BF16 del modelo puntuados contra sí mismos con distinto micro-batch dan KLD 0,0153 y top-1 95,08%; el GGUF Q8_0 puntúa 0,0282. El KLD real W4A4 (activaciones FP4) en vLLM/SGLang no se midió.

## Requisitos de hardware

- Tamaño del repo: 83,8 GB; el checkpoint NVFP4 ocupa 62,7 GiB (la tabla n-gram en BF16 añade unos 20 GB frente al layout de RadixArk, que la usa en FP8).
- GPU recomendadas: GPUs Blackwell (RTX PRO 6000 Blackwell, B200, etc.), requisito de NVFP4. La cuantización se calibró en dos RTX PRO 6000 Blackwell.
- En consumer GPU: no disponible; NVFP4 requiere hardware Blackwell, por lo que en GPUs anteriores habría que usar la variante GGUF o Basalt del mismo autor.
- Opciones de despliegue: export estándar de ModelOpt (`quant_method: modelopt`, `quant_algo: NVFP4` con lista `exclude_modules`), pensado para SGLang, vLLM y transformers; el autor indica que no lo ha probado en SGLang, vLLM ni transformers. Formatos alternativos: GGUF para llama.cpp y packs Basalt (v0.10.0 probado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-sparrow-NVFP4 (este) | 35B / ~3B activos | NVFP4 (expertos) + BF16 | no disponible | Apache 2.0 | Abliterated v2; n-gram en BF16; KLD 0,0731 vs su BF16 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B / ~3B activos | NVFP4 (expertos) + BF16 | no disponible | no disponible | Mismo layout salvo n-gram en FP8 y config MIXED_PRECISION; KLD 0,0754 vs su BF16; soportado en SGLang |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B activos | BF16 | no disponible | no disponible | Modelo de referencia sin abliterar; lm-eval 74,39% |
| Qwen4-35B-A3B-sparrow-GGUF | 35B / ~3B activos | GGUF (Q8_0 entre otros) | no disponible | Apache 2.0 | Variante para llama.cpp; Q8_0 con KLD 0,0282 |
| Qwen4-35B-A3B-sparrow-Basalt | 35B / ~3B activos | Expertos NVFP4 + activaciones BF16 + densas int8 | no disponible | Apache 2.0 | Decodificación W4A16; usado para las métricas de calidad |

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo: el modelo puede responder a solicitudes que el modelo base rechazaría, lo que traslada la responsabilidad de moderación al integrador.
- El KLD real con activaciones FP4 (W4A4) en vLLM/SGLang no se ha medido; el KLD de 0,0731 corresponde a la ruta W4A16 de Basalt, que ignora los `input_scale` de ModelOpt.
- No probado por el autor en SGLang, vLLM ni transformers; las diferencias de layout frente a RadixArk (tabla n-gram en BF16, config sin MIXED_PRECISION) no están verificadas en esos motores.
- El recuento de parámetros de 35B/3B procede de la nomenclatura del modelo base y no está verificado en este checkpoint.
- Requiere GPUs Blackwell para la ruta NVFP4; en hardware anterior hay que recurrir a GGUF o Basalt.
- La tabla n-gram en BF16 añade unos 20 GB respecto al layout de RadixArk, lo que incrementa los requisitos de memoria.
- Idiomas soportados, longitud de contexto y datos de sesgo no están documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero la model card no detalla restricciones adicionales derivadas de la abliteración ni del modelo base.
- Riesgo de alucinación y sesgos: no hay evaluaciones publicadas en esta ficha más allá de lm-eval y las métricas de rechazo.

## Enlaces

- Hugging Face: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio SPARROW: https://github.com/Scronkfinkle/sparrow
- Checkpoint de referencia RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante GGUF: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF
- Packs Basalt: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt
- Receta SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
