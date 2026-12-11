# Tiiny/Qwen4-35B-A3B-Q4_0-QAT-GGUF

## Resumen

Qwen4-35B-A3B-Q4_0-QAT-GGUF es una distribucion en formato GGUF del checkpoint Qwen4-35B-A3B, un modelo MoE multimodal (texto e imagen) de Qwen, cuantizado mediante Quantization-Aware Training (QAT) por el autor independiente Tiiny. El objetivo del artefacto es ofrecer una version en 4 bits (Q4_0 puro, con grupo de 32) que conserve casi intacta la calidad del modelo original en BF16, algo que la cuantizacion post-entrenamiento (PTQ) convencional no logra en este rango de bits.

El modelo base emplea una arquitectura hibrida con atencion lineal y atencion completa, expertos enrutados tipo MoE, mecanismo de "hyper-connections" y una tabla PLE (n-gram) de 20B. El checkpoint QAT se ha optimizado mediante destilacion on-policy contra el modelo BF16 original bajo cuantizacion Q4_0 estricta, lo que reduce la degradacion en tareas de razonamiento.

La relevancia practica esta en el empaquetado: un unico fichero GGUF de 39,42 GiB (6,10 bits por peso de media) que, gracias a la carga perezosa de la tabla PLE, mantiene un uso de VRAM activo de aproximadamente 19 GiB, lo que permite ejecutarlo en GPUs de consumo de gama alta con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion completa, hyper-connections, tabla PLE n-gram) |
| Parametros totales | 55.518.065.792 (55,5B segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso de la model card (no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | Q4_0 puro (group_size=32) en lineales, atencion, expertos MoE y lm_head; Q8_0 en token_embd y tabla PLE; BF16 en hyper-connections e indexers QSA; F32 en routers MoE, ssm_conv1d, ssm_a, ssm_dt.bias y layer norms |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal de 39,42 GiB + proyector vision mmproj Q8_0 de 586 MiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con mezcla de capas de atencion lineal y atencion completa, ademas de componentes SSM (ssm_conv1d, ssm_a, ssm_dt) y un mecanismo de hyper-connections (hc_*). Incluye una tabla PLE (per-layer embedding) de tipo n-gram de 20B parametros que se carga de forma perezosa desde disco. La capa de salida (lm_head) y todos los expertos enrutados y compartidos se cuantizan en Q4_0 puro.

El proceso de QAT se realizo mediante destilacion on-policy contra el modelo BF16 original bajo cuantizacion Q4_0 estricta, sin fallback a Q6_K ni Q8_0 en ninguna capa lineal, de atencion, expertos MoE o lm_head. El layout exacto abarca 882 tensores: 371 en Q4_0, 4 en Q8_0, 183 en BF16 y 324 en F32. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de nivel alto (MMLU-Pro 83,64% en Q4_0 QAT).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text, proyector vision incluido).
- Soporte de modo de razonamiento configurable mediante reasoning_effort (el ejemplo de evaluacion usa high).
- Conversacion multi-turno (tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de plantillas Jinja en llama.cpp (--jinja), lo que habilita tool calling y function calling segun la plantilla del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento y QA de alta exigencia en local: con MMLU-Pro del 83,64% en 4 bits, es adecuado para asistentes de analisis que requieran respuestas razonadas sin depender de la nube, ejecutandose en una unica GPU de 24 GB.
- Analisis de documentos con imagen: el proyector mmproj permite procesar capturas, diagramas o documentos escaneados junto con texto, util para extraccion de informacion en pipelines internos.
- Despliegue en estaciones de trabajo con GPU de consumo: el uso activo de ~19 GiB de VRAM (gracias a la carga perezosa de la tabla PLE) permite servir el modelo con llama-server en una RTX 4090 o similar.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida real de PTQ frente a QAT en modelos MoE de gran tamano, con datos publicados de MMLU-Pro y acuerdo por pares.
- Prototipado de agentes conversacionales: la plantilla Jinja y el soporte de endpoints permiten integrarlo en frameworks de agentes que requieran tool calling sobre un backend compatible con OpenAI.
- Investigacion sobre cuantizacion: el layout documentado (882 tensores, dtypes por capa) facilita reproducir experimentos de QAT y analizar el impacto por tipo de tensor.
- Asistencia tecnica con contexto medio: la ventana de 32.768 tokens configurada en los ejemplos cubre conversaciones y documentos de extension moderada.

## Benchmarks y rendimiento

Evaluacion MMLU-Pro (1.400 preguntas, 0-shot, reasoning_effort=high, temperature=1.0, top_p=0.95, top_k=20, max_tokens=16384, seed=42):

| Metrica | BF16 | PTQ Q4_0 | QAT Q4_0 | QAT vs PTQ |
|---|---:|---:|---:|---:|
| Precision MMLU-Pro | 84,57% | 81,71% (-2,86 pp) | 83,64% (-0,93 pp) | +1,93 pp |
| Acuerdo por pares con BF16 | 100,00% | 91,14% | 93,07% | +1,93 pp |
| Tokens de salida medios por pregunta | 1.303 | 1.858 (+42,6%) | 1.307 (+0,3%) | -551 tokens |

El QAT recupera el 67,5% de la brecha de precision introducida por PTQ y practicamente elimina el aumento de longitud de salida (99,3% de recuperacion). No se han publicado otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM activa estimada: ~19 GiB con carga perezosa de la tabla PLE (--lazy-mode auto por defecto en llama.cpp).
- Tamano en disco: 39,42 GiB el fichero principal + 586 MiB el proyector vision.
- GPU recomendadas: RTX 4090 (24 GB) o superior para caber con contexto de 32k; A100 40/80 GB y H100 para mayor contexto o concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y modelos con 24 GB o mas; en GPUs de 16 GB no cabe el modelo completo en VRAM.
- Opciones de despliegue: llama.cpp (llama-server), con soporte requerido de qwen4_moe/qwen4exp (PR #33626 o posterior). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Parametros de muestreo recomendados: --temp 1.0 --top-p 0.95 --top-k 20.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4_0-QAT-GGUF (este) | 55,5B totales / 3B activos | 32k (ejemplo) | 83,64% (Q4_0) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (BF16) | 55,5B totales / 3B activos | no disponible | 84,57% | Apache 2.0 | safetensors |
| Qwen4-35B-A3B Q4_0 PTQ | 55,5B totales / 3B activos | no disponible | 81,71% | Apache 2.0 | GGUF |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_0 puro sigue introduciendo una perdida de 0,93 pp en MMLU-Pro frente a BF16; para tareas de maxima precision puede ser preferible el checkpoint BF16.
- El uso requiere una build reciente de llama.cpp con soporte qwen4_moe/qwen4exp; versiones antiguas no cargaran el modelo.
- La tabla PLE de 20B se carga de forma perezosa desde disco: el rendimiento dependera de la velocidad del almacenamiento y puede degradarse en discos lentos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de un modelo generativo de este tamano.
- Idiomas soportados: no disponible, lo que impide garantizar calidad fuera del ingles sin validacion previa.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen4-35B-A3B; conviene revisar los terminos del modelo original.
- El repositorio tiene muy pocas descargas (6) y likes (4) en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Pesos QAT sin cuantizar (BF16): https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de llama.cpp con soporte qwen4_moe/qwen4exp: https://github.com/ggml-org/llama.cpp/pull/33626
- Licencia Apache 2.0: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT-GGUF/blob/main/LICENSE
