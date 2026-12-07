# zveloxy/Veloxy-Qwen4-35B-A9B-GGUF

## Resumen

Veloxy-Qwen4-35B-A9B es un modelo multimodal de tipo vision-language derivado de Qwen/Qwen4-35B-A3B mediante una tecnica propietaria de "Active-Expert Upscaling" (ampliacion del numero de expertos activos), desarrollado por el usuario zveloxy bajo el paraguas que denomina "Veloxy Core". El resultado es un modelo MoE disperso con aproximadamente 55.500 millones de parametros totales y un tronco activo de unos 9.050 millones (hasta ~10.850 millones si se incluye la cabeza de prediccion multi-token). Esta ficha documenta la variante cuantizada en GGUF, publicada para su uso con llama.cpp.

El modelo parte de una arquitectura Qwen4-MoE que incorpora componentes poco habituales: una tabla PLE (per-layer embedding) de n-gramas de 3 tokens con ~41 GB en BF16, conexiones residuales de 4 flujos ("Hyper-Connections") y una convolucion depthwise (`ple_conv1d`). Estos componentes degradan con cuantizaciones genericas, por lo que el autor aplica proteccion selectiva a nivel de tensor y calibracion con una importance matrix especifica de Qwen4.

La relevancia practica del repositorio esta en que ofrece una suite GGUF completa (siete variantes y componentes) con soporte de vision mediante `mmproj` y decodificacion especulativa via cabezas MTP, ademas de una guia de offload hibrido GPU/CPU que permite ejecutar el modelo en GPUs de consumo de 12-24 GB. El modelo se presenta como "uncensored/abliterated", es decir, con las capas de rechazo atenuadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Qwen4-MoE) con PLE de n-gramas de 3 tokens, Hyper-Connections de 4 flujos y convolucion depthwise `ple_conv1d` |
| Parametros totales | 55.518.065.792 (~55,5 B) |
| Parametros activos | ~9,05 B en el tronco; ~10,85 B incluyendo la cabeza MTP |
| Longitud de contexto | No disponible (el ejemplo de servidor usa `--ctx-size 32768`, pero no se declara el maximo nativo) |
| Tipos de cuantizacion | Q8_0, i1-Q6_K, i1-Q4_K_M, i1-Q2_K (LM); mmproj Q8_0 (vision); MTP en Q8_0 y Q4_0 |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (layout de 2 ficheros `--no-tensor-first-split`); pesos fuente BF16 en safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo es un MoE disperso construido sobre Qwen4-35B-A3B, con un proceso de "Active-Expert Upscaling" que eleva el numero de expertos activos de k=8 a k=56, lo que explica la diferencia entre los ~35 B nominales del nombre y los ~55,5 B reales del checkpoint. La arquitectura incluye 40 capas de atencion y una tabla PLE de n-gramas de 3 tokens de aproximadamente 41 GB en BF16, que actua como embedding disperso de grano grueso y que solo realiza pequenas consultas de filas por token. Las Hyper-Connections mantienen cuatro flujos residuales con sus proyecciones de mezcla, y una convolucion 1D depthwise (`ple_conv1d`) procesa la salida de la tabla PLE.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; la model card no los detalla. La innovacion tecnica documentada se centra en la cuantizacion: la tabla PLE se comprime a `IQ4_NL` (~11 GB) para preservar precision lexica, las proyecciones `hc_*` se mantienen en BF16 para evitar deriva numerica entre flujos, y `blk.1.ple_conv1d.weight` se guarda en F16. Los cuants i1 se calibran con la importance matrix `pcuenq/qwen4-imatrix`. Ademas, se incluyen cabezas MTP nativas para decodificacion especulativa multi-token.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (el autor recomienda i1-Q6_K para "maxima fidelidad en codigo y matematicas").
- Generacion de codigo.
- Vision-language: entrada de imagen y texto mediante el componente `mmproj` Q8_0 (pipeline `image-text-to-text`).
- Decodificacion especulativa con Multi-Token Prediction (cabezas MTP en Q8_0 o Q4_0) para acelerar la inferencia.
- Multilinguee limitado a ingles y turco segun los metadatos de idioma.
- Modo "uncensored/abliterated": capas de rechazo atenuadas, lo que amplia el rango de respuestas pero elimina salvaguardas.
- Compatibilidad con endpoints OpenAI mediante `llama-server` (`endpoints_compatible`).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede servir conversaciones multi-turno a traves de `llama-server` con API compatible con OpenAI, usando `--jinja` para plantillas de chat y una ventana de 32k tokens en el ejemplo de despliegue.
- Analisis de imagenes y documentos escaneados: gracias al `mmproj` de vision, admite entradas image-text-to-text, util para extraer informacion de capturas, diagramas o formularios sin depender de un servicio en la nube.
- Generacion de codigo en local: con el cuant i1-Q6_K, el autor lo orienta a tareas de codigo y matematicas donde se busca maxima fidelidad, ejecutable en una GPU de 48 GB o en un Mac de 64 GB.
- Despliegue en estaciones de trabajo con GPU de consumo: la estrategia de offload hibrido (expertos enrutados y tabla PLE en RAM, atencion y expertos compartidos en GPU) permite correr i1-Q4_K_M en tarjetas de 12-24 GB, adecuado para prototipado y demos internas.
- Investigacion sobre cuantizacion de MoE: el repositorio documenta tecnicas de proteccion por tensor (IQ4_NL para PLE, BF16 para Hyper-Connections) que sirven como referencia para quien cuantice arquitecturas Qwen4-MoE.
- Aceleracion de inferencia con decodificacion especulativa: las cabezas MTP permiten medir ganancias de throughput en pipelines de llama.cpp con `--flash-attn on`.
- Procesamiento por lotes en ingles o turco: para organizaciones que operan en esos dos idiomas y necesitan un modelo local sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos; solo menciona cualidades relativas de cada cuantizacion (por ejemplo, que i1-Q6_K ofrece "maxima fidelidad" en codigo y matematicas).

## Requisitos de hardware

- VRAM/tamano por cuantizacion (LM): Q8_0 = 55,01 GiB; i1-Q6_K = 38,36 GiB; i1-Q4_K_M = 30,63 GiB; i1-Q2_K = 25,94 GiB. Componentes adicionales: mmproj vision = 0,57 GiB; MTP Q8_0 = 1,87 GiB; MTP Q4_0 = 1,01 GiB.
- 64-96 GB de VRAM o Apple Silicon de 64-128 GB: Q8_0 o i1-Q6_K con offload completo (`-ngl 99`).
- 48 GB de VRAM (RTX 6000 Ada, A6000, 2x RTX 3090/4090): i1-Q6_K o i1-Q4_K_M con offload completo.
- 24 GB de VRAM (RTX 3090, 4090, L4) + 32 GB de RAM o mas: i1-Q4_K_M con atencion, expertos compartidos y capas superiores en GPU, y PLE/expertos enrutados en CPU.
- 12-16 GB de VRAM (RTX 3060, 4060 Ti, 4070 Ti, 5070) + 32-48 GB de RAM: i1-Q4_K_M o i1-Q2_K con atencion, KV cache y expertos compartidos en GPU, y expertos enrutados mas PLE en RAM.
- Cabe en GPU de consumo: si, en el rango de 12-24 GB con offload hibrido; en 48 GB o mas, con offload completo de las cuantizaciones menores.
- Despliegue: llama.cpp build b13032/b13036 o superior con soporte nativo `qwen4moe`; `llama-server -hf` y `llama-cli`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo incluye cabezas MTP para decodificacion especulativa, pero no se aportan cifras de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Veloxy-Qwen4-35B-A9B (este) | ~55,5 B / ~9,05 B | No disponible (ejemplo a 32k) | Apache-2.0 | Vision, MTP, uncensored, GGUF |
| Qwen/Qwen4-35B-A3B (base) | ~35 B / ~3 B | No disponible | Apache-2.0 (segun metadatos del derivado) | Modelo upstream sin el upscaling de expertos |
| zveloxy/Veloxy-Qwen4-35B-A9B (BF16) | ~55,5 B / ~9,05 B | No disponible | Apache-2.0 | Pesos fuente lossless (105,87 GiB) del que deriva este GGUF |

No se dispone de datos de rendimiento comparado con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio linaje.

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": las salvaguardas de rechazo estan atenuadas, lo que aumenta el riesgo de generar contenido inapropiado o danino; no es adecuado para exposicion directa a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad factual.
- Cobertura idiomatica limitada a ingles y turco; el rendimiento en castellano no esta documentado.
- El proceso de Active-Expert Upscaling (k=8 a k=56) no viene acompanado de datos de evaluacion que confirmen que la ampliacion preserva o mejora la calidad respecto al base.
- La cuantizacion i1-Q2_K mantiene ~11 GiB de tabla PLE protegida, de modo que incluso la variante mas pequena exige ~26 GiB; no es un modelo ligero pese a su caracter disperso.
- Requiere llama.cpp reciente (b13032+) con soporte `qwen4moe`; versiones anteriores no cargaran el modelo.
- El repositorio tiene 0 descargas y 3 likes en el momento de la ficha, sin validacion independiente de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero la condicion de modelo abliterated puede entrar en conflicto con politicas de moderacion de plataformas de despliegue.
- No se documentan limitaciones especificas de contexto largo ni comportamiento en tareas de agente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A9B-GGUF
- Pesos fuente BF16: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A9B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Importance matrix de calibracion: https://huggingface.co/pcuenq/qwen4-imatrix
