# Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT-GGUF es una distribucion en formato GGUF del modelo ThinkingCap-Qwen4-35B-A3B, un modelo multimodal (image-text-to-text) derivado de Qwen/Qwen4-35B-A3B y ajustado por BottleCapAI para razonamiento conciso ("token-efficient"). Esta version concreta, publicada por el usuario Tiiny, aplica entrenamiento consciente de cuantizacion (QAT) para producir pesos Pure-Q4_0 que reducen la perdida de calidad respecto a la cuantizacion post-entrenamiento (PTQ) tradicional.

El modelo base es un transformer de tipo MoE (qwen4_moe) con 35B parametros totales y 3B activos por token, e incorpora atencion lineal hibrida con componentes SSM, hiperconexiones (hc_*) e indexadores QSA, ademas de una tabla PLE (n-gram) de 20B que se carga de forma perezosa desde disco. El resultado es un unico fichero GGUF de 39,43 GiB (6,10 BPW efectivos) que mantiene una VRAM activa de aproximadamente 19 GiB.

La relevancia de esta ficha radica en que demuestra que QAT Pure-Q4_0 puede recuperar gran parte de la calidad del BF16 (82,36 % frente a 83,79 % en MMLU-Pro) con solo un 6,5 % de sobrecoste en tokens de salida, eliminando el 76,2 % del "bloat" que introduce la PTQ. Es una opcion atractiva para despliegue local en hardware de consumo con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (qwen4_moe) con atencion lineal/SSM, hiperconexiones y tabla PLE n-gram |
| Parametros totales | 55.518.065.792 segun metadatos del Hub (etiquetado comercial 35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo (no se especifica el maximo nativo) |
| Tipos de cuantizacion | Pure-Q4_0 (371 tensores), Q8_0 (4 tensores de embeddings/PLE), BF16 (183 tensores), F32 (324 tensores de routers y normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal de 39,43 GiB + mmproj Q8_0 de 586 MiB para vision) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 35B parametros totales y 3B activos, al que BottleCapAI aplico un ajuste fino orientado a razonamiento conciso (ThinkingCap). La arquitectura combina capas de atencion completa (attn_q/k/v/output) con capas de atencion lineal y componentes de espacio de estados (attn_qkv_gate, ssm_out, ssm_beta_alpha, ssm_conv1d, ssm_a, ssm_dt), ademas de hiperconexiones (hc_*) e indexadores QSA (indexer.q_proj/k_proj). Incluye expertos MoE enrutados y compartidos (ffn_*_exps y ffn_*_shexp) y una tabla PLE n-gram de 20B parametros (per_layer_token_embd) que se carga de forma perezosa.

Sobre esa base, Tiiny aplico QAT para producir pesos Pure-Q4_0: todas las capas lineales, de atencion, expertos MoE y lm_head se cuantizan estrictamente a Q4_0, mientras que embeddings y tabla PLE quedan en Q8_0 y los routers, convoluciones SSM y normas se mantienen en F32/BF16 para preservar estabilidad numerica. La conversion se realizo con llama.cpp usando el flag --pure y overrides alineados con QAT, sin fallback a Q6_K/Q8_0 en capas lineales. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento configurable (reasoning_effort=high en las evaluaciones).
- Razonamiento conciso y eficiente en tokens, objetivo declarado del ajuste ThinkingCap.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector multimodal mmproj en Q8_0.
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (endpoints_compatible) para servir via API.
- Capacidades de codigo y matematicas implicitamente cubiertas por las evaluaciones de razonamiento (MMLU-Pro) y el conjunto de validacion de "reasoning + code tokens".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).

## Casos de uso

- Razonamiento local en estaciones de trabajo con GPU de consumo: el modelo cabe con ~19 GiB de VRAM activa gracias a la carga perezosa de la tabla PLE, lo que permite ejecutar un MoE de 35B en tarjetas de 24 GB.
- Asistentes de analisis de documentos con imagen: el proyector mmproj Q8_0 habilita entrada de imagenes junto a texto, util para extraer y razonar sobre capturas, diagramas o formularios.
- Agentes de razonamiento multi-paso en produccion: el modo reasoning_effort=high y la ventana de 32K permiten cadenas de razonamiento largas con contexto suficiente para tareas de planificacion.
- Evaluacion comparativa de cuantizaciones: util como referencia QAT Pure-Q4_0 para medir perdida de calidad frente a BF16 en pipelines de investigacion (KL, acuerdo top-1, perplejidad).
- Despliegue en servidores sin GPU de datacenter: llama-server con -ngl 999 y contexto de 32K ofrece una via sencilla de servir el modelo desde un unico fichero GGUF.
- Generacion de codigo y razonamiento tecnico asistido: el conjunto de validacion incluye tokens de codigo y el modelo mantiene un 91,72 % de acuerdo top-1 con BF16, adecuado para autocompletado y explicacion de codigo.
- Prototipado rapido via Hugging Face: el comando llama-server -hf descarga y sirve directamente el modelo sin gestion manual de ficheros.

## Benchmarks y rendimiento

MMLU-Pro (1.400 preguntas, 14 materias x 100, 0-shot, reasoning_effort=high; temperature=1.0, top_p=0.95, top_k=20, max_tokens=16384, seed=42):

| Modelo | Precision | Accuracy | Delta vs. BF16 | Tokens de salida medios | Sobrecoste de tokens | Acuerdo con BF16 |
|---|---|---:|---:|---:|---:|---:|
| ThinkingCap-Qwen4-35B-A3B | BF16 (ref.) | 83,79 % | — | 910,9 | — | 100,00 % |
| ThinkingCap-Qwen4-35B-A3B | PTQ Pure-Q4_0 | 82,00 % | -1,79 pp | 1.161,1 | +27,5 % | 89,21 % |
| ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT | QAT Pure-Q4_0 | 82,36 % | -1,43 pp | 970,4 | +6,5 % | 89,64 % |

Alineacion con vocabulario completo (248K) sobre 15.361 tokens de validacion de razonamiento y codigo:

| Modelo en Pure-Q4_0 estricto | KL directa (BF16 || Q4_0) | KL inversa (Q4_0 || BF16) | Acuerdo top-1 | PPL (BF16 = 2,2527) |
|---|---:|---:|---:|---:|
| ThinkingCap PTQ Pure-Q4_0 | 0,0797 | 0,0836 | 89,23 % | 2,3270 (+0,0743) |
| ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT | 0,0518 (-35,0 %) | 0,0492 (-41,1 %) | 91,72 % (+2,49 pp) | 2,2702 (+0,0175) |

## Requisitos de hardware

- VRAM activa estimada: ~19 GiB con llama.cpp en modo lazy por defecto (la tabla PLE de 20B se carga desde disco y no consume VRAM).
- Tamano en disco: 39,43 GiB para el GGUF principal + 586 MiB para el proyector mmproj Q8_0.
- GPU recomendadas: tarjetas con 24 GB o mas (RTX 3090, RTX 4090, RTX 5090, A100, H100) para mantener todos los tensores activos en VRAM; en GPUs de 16 GB puede requerir offload parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 3090/4090/5090 (24 GB+) con -ngl 999; en GPUs menores funcionara con descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (llama-server / llama-cli) con soporte qwen4_moe/qwen4exp (PR #33626 o posterior); no se mencionan vLLM, TGI, Ollama ni otros backends en la informacion disponible.
- Latencia y throughput: no disponibles; el modelo reporta un sobrecoste de tokens de salida del +6,5 % frente a BF16, lo que implica mayor tiempo de generacion proporcional.
- Almacenamiento: se recomienda SSD/NVMe por la carga perezosa de la tabla PLE de 20B desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (0-shot) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT (este) | 35B totales / 3B activos | 32K (en ejemplos) | 82,36 % | Apache 2.0 | GGUF en HF |
| ThinkingCap-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | 83,79 % | Apache 2.0 | BF16 en HF |
| ThinkingCap-Qwen4-35B-A3B PTQ Pure-Q4_0 | 35B totales / 3B activos | no disponible | 82,00 % | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | HF |

## Limitaciones y advertencias

- Perdida de calidad respecto a BF16: -1,43 pp en MMLU-Pro y perplejidad +0,0175; no es una replica exacta del modelo sin cuantizar.
- Mayor consumo de tokens: +6,5 % de tokens de salida frente a BF16, con impacto en coste y latencia.
- Dependencia de version de llama.cpp: requiere un build reciente con soporte qwen4_moe/qwen4exp (PR #33626+); versiones antiguas no cargaran el modelo.
- Carga perezosa de la tabla PLE: el rendimiento depende de la velocidad de disco; en almacenamiento lento puede degradar la latencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base es un LLM y conserva ese riesgo.
- Idiomas soportados no documentados: no hay garantia explicita de calidad multilingue.
- Tool calling y capacidades de agente no documentadas en la model card.
- Licencia Apache 2.0 heredada de Qwen/Qwen4-35B-A3B y BottleCapAI/ThinkingCap-Qwen4-35B-A3B; conviene revisar las condiciones de los modelos base para uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: ecosistema y validacion externa practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Pesos QAT sin cuantizar: https://huggingface.co/Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT
- GGUF base Q4_0 QAT: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Modelo ThinkingCap base: https://huggingface.co/BottleCapAI/ThinkingCap-Qwen4-35B-A3B
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de llama.cpp con soporte qwen4_moe: https://github.com/ggml-org/llama.cpp/pull/33626
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
