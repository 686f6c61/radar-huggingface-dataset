# vivxkrizz/Qwen4-35B-A3B-abliterated-perlayer

## Resumen

Qwen4-35B-A3B-abliterated-perlayer es una variante no oficial del modelo Qwen4-35B-A3B, publicado por el usuario vivxkrizz en Hugging Face. El modelo base es un transformer causal multimodal (lenguaje más codificador de visión) desarrollado por el equipo Qwen, con arquitectura MoE de 35B parámetros totales y 3B activos, más 20B de embeddings n-gram y 2B de un módulo de predicción multi-token (MTP). La variante "abliterated-perlayer" aplica una modificación de tipo abliteration, presumiblemente capa por capa, que elimina direcciones de rechazo del espacio de activaciones para reducir las negativas del modelo a peticiones que el modelo original rechazaría.

El modelo base destaca por su arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Está orientado a cargas de trabajo agénticas de largo horizonte, generación de código, tareas multimodales de imagen a texto y flujos de trabajo profesionales sostenidos.

Esta variante concreta no cuenta con descargas ni likes en el momento de la consulta, y su model card es prácticamente la del modelo base sin documentación específica sobre el proceso de abliteration aplicado. El repositorio ocupa 113,7 GB y los pesos suman 56.823.261.843 parámetros reales según safetensors, coherente con los 35B del LM más los 20B de embeddings n-gram y los 2B del MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion via frameworks de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura causal con codificador de vision y un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimension intermedia de 512. Incluye tambien un residual con compuerta de 4 ramas y rango de cuello de botella 256, y embeddings n-gram de 10 millones de bigramas y trigramas en la capa 2.

La dimension oculta es 2048, el vocabulario de entrada y salida es 248320 (con padding) y el módulo MTP consta de 1 capa entrenada con múltiples pasos, actualizado el 2026/12/07 para mejorar la velocidad de generación sin cambiar los pesos principales. El modelo base ha pasado por preentrenamiento y postentrenamiento; la model card no detalla el número de tokens, la composición del dataset ni si se usó RLHF o DPO. La variante abliterated-perlayer modifica presumiblemente las activaciones por capa para eliminar la dirección de rechazo, aunque el autor no documenta el procedimiento, los datos ni las métricas de degradación asociadas.

## Capacidades

- Generacion de texto y razonamiento de proposito general con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables.
- Generacion y edicion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento multimodal de imagen a texto mediante el codificador de vision integrado.
- Soporte de tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Capacidades agenticas de largo horizonte y razonamiento multi-paso, con contexto nativo de 1M tokens.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Modulo MTP para decodificacion especulativa y aceleracion de generacion.
- Variante abliterated: se espera menor tasa de rechazo ante peticiones que el modelo base declinaria, sin garantia de preservacion de capacidades.

## Casos de uso

- Agentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo asistido, con soporte de tool calling y contexto de 1M tokens para mantener el estado de repositorios completos sin truncamiento.
- Analisis de documentos extensos: gracias a la ventana nativa de 1.048.576 tokens y a la atencion hibrida con cache reducida, permite procesar libros, expedientes o bases de codigo completas en una sola pasada.
- Automatizacion de flujos de trabajo profesionales: el modelo base esta disenado para tareas sostenidas de conocimiento (Work360) y automatizacion (AutomationBench-AA), adecuado para asistentes que ejecutan tareas de varios pasos durante horas.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, formularios, productos) y mantener contexto largo entre interacciones.
- Generacion de interfaces y prototipos visuales: su rendimiento en frontend y creatividad visual permite generar componentes UI a partir de descripciones o capturas de diseno.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar como la eliminacion de direcciones de rechazo afecta a la utilidad, la seguridad y la coherencia del modelo en tareas sensibles.
- Despliegue self-hosted con vLLM, SGLang o TokenSpeed: la arquitectura MoE con 3B activos permite servir el modelo en hardware mas modesto que un denso de 35B, con throughput alto en produccion.

## Benchmarks y rendimiento

La model card del modelo base referencia una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están incluidos en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible para esta variante abliterated.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos (56,8B parametros), lo que exige multiples GPU o una GPU de 141 GB o superior (H200, B200).
- Cuantizacion a 8 bits: unos 57 GB, viable en una A100 80GB o H100 80GB.
- Cuantizacion a 4 bits: unos 29 GB, viable en una RTX 4090 (24 GB) solo con cuantizaciones agresivas adicionales y offload parcial; en una RTX 6000 Ada (48 GB) o L40S (48 GB) con holgura.
- GPU recomendadas: H100, H200 o B200 para BF16 en produccion; A100 80GB para 8 bits; RTX 4090 o RTX 6000 Ada para cuantizacion 4 bits en entornos locales.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed y plataforma Qwen Cloud (API oficial del modelo base).
- Latencia y throughput: no disponibles en la informacion proporcionada; la arquitectura MoE con 3B activos y el modulo MTP estan disenados para reducir el coste por token en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-perlayer | 56,8B (35B LM) | 3B | 1.048.576 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 35B LM + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Qwen Cloud / blog Qwen |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo y puede degradar la seguridad, la coherencia y las capacidades de razonamiento del modelo; el autor no documenta evaluaciones de regresion.
- Riesgo elevado de alucinacion y de respuestas a peticiones daninas o sensibles que el modelo base rechazaria; no apto para produccion sin filtros externos.
- No hay datos sobre idiomas soportados ni sobre la calidad multilingue tras la modificacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- Repositorio sin descargas ni validacion de la comunidad; integridad de los pesos no verificada de forma independiente.
- Ventana de contexto de 1M tokens: el rendimiento efectivo en el extremo de la ventana no esta documentado para esta variante.
- Requiere hardware considerable en BF16 (unos 114 GB de pesos) y frameworks actualizados para soportar la arquitectura Qwen4.
- El proceso per-layer de abliteration puede introducir artefactos por capa no detectados en pruebas superficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivxkrizz/Qwen4-35B-A3B-abliterated-perlayer
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
