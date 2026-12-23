# xxvoidsxx/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen
Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, distribuida en formato GGUF por el usuario xxvoidsxx a partir del trabajo de huihui-ai. El modelo base es un transformer MoE de Qwen con 35.000 millones de parametros nominales y 3.000 millones activos por token (de ahi el sufijo A3B), con capacidad multimodal image-text-to-text y un contexto declarado de hasta 262.144 tokens segun el ejemplo de llama.cpp de la model card. Los pesos completos en el Hub suman 19.105.054.720 parametros, coherente con un MoE donde solo una fraccion se activa en cada paso.

La relevancia de esta ficha es doble: por un lado documenta una variante sin censura pensada para investigacion y entornos controlados; por otro, el repositorio agrega cuantizaciones GGUF de terceros (unsloth, ISTA-DASLab y ukisai-Swift) junto con un parche que permite aplicar la abliteracion sobre cuantizaciones ya existentes sin duplicar almacenamiento. El repo pesa 880,7 GB, lo que refleja la acumulacion de multiples variantes de cuantizacion en un mismo espacio.

Se trata de un modelo experimental, con 0 descargas y 0 likes en el momento de la consulta, creado el 23 de diciembre de 2026, y con advertencias explicitas del autor sobre riesgo de contenido sensible y uso no recomendado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe) |
| Parametros totales | 35B nominales (19.105.054.720 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | 3B (sufijo A3B) |
| Longitud de contexto | Hasta 262.144 tokens (ejemplo de llama.cpp con `-c 262144`) |
| Tipos de cuantizacion | GGUF en multiples variantes: UD-IQ1_S hasta BF16 (unsloth), GSQ-RCO (ISTA-DASLab y ukisai-Swift) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo con libreria transformers |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Metodo de modificacion | Abliteration en capas 3-31 (0-indexadas) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad de representacion de un 35B. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos aparecen como no disponibles en la informacion proporcionada. Los tags del repositorio mencionan "reasoning", "efficient-thinking", "token-efficient", "post-training", "agentic" y "terminal-bench", lo que sugiere que el modelo base fue entrenado con enfasis en razonamiento eficiente en tokens y uso agentico.

La modificacion abliterated elimina direcciones de rechazo en las capas 3 a 31 (indexadas desde 0), siguiendo el enfoque del repositorio remove-refusals-with-transformers, que el autor describe como una implementacion "cruda" y de prueba de concepto para retirar rechazos sin usar TransformerLens. El repositorio incluye un parche (patch-unsloth) que aplica la abliteracion sobre cuantizaciones GGUF existentes de unsloth/Qwen4-35B-A3B-GGUF (desde UD-IQ1_S hasta BF16), de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF y de ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF, evitando re-subir cada variante completa. Las cuantizaciones GSQ-RCO provienen de ISTA-DASLab y ukisai-Swift, con pesos de abliteracion derivados de los de Unsloth.

## Capacidades
- Generacion de texto y razonamiento, con soporte declarado de modo de pensamiento eficiente en tokens ("efficient-thinking", "token-efficient").
- Capacidad multimodal image-text-to-text (entrada de imagen y texto, segun pipeline_tag).
- Razonamiento agentico y multi-paso, con tags "agentic" y "terminal-bench".
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion, aunque los tags agenticos lo sugieren.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Ejecucion en llama.cpp y Ollama con contexto de hasta 262.144 tokens.
- Comportamiento sin filtros de rechazo (abliterated) en las capas 3-31.

## Casos de uso
- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como la abliteracion afecta a la tasa de rechazos y a la calidad de las respuestas en un MoE de 35B, comparando directamente contra el modelo base Qwen/Qwen4-35B-A3B con la misma cuantizacion.
- Evaluacion de cuantizaciones GGUF: al reunir variantes de unsloth, ISTA-DASLab y ukisai-Swift en un mismo repo, sirve para medir el impacto de UD-IQ1_S frente a BF16 en tareas de razonamiento y en el modo de pensamiento eficiente.
- Pruebas de agentes en terminal: los tags "agentic" y "terminal-bench" apuntan a escenarios de automatizacion de shell y tareas multi-paso, donde el contexto de 262.144 tokens permite mantener el historial completo de una sesion larga.
- Analisis de contenido sensible en entornos controlados: util para red-team y auditoria de modelos, siempre que se apliquen revisiones manuales segun las advertencias del autor.
- Procesamiento multimodal de documentos: el pipeline image-text-to-text permite extraer y razonar sobre texto en imagenes dentro de un flujo con contexto largo.
- Despliegue local con llama.cpp u Ollama: el ejemplo de la model card (`llama-cli -m ... -c 262144`) y la disponibilidad en Ollama (`ollama run huihui_ai/Qwen4-abliterated`) facilitan pruebas en estaciones de trabajo sin infraestructura de servidor.
- Experimentos de eficiencia de tokens: el enfasis en "efficient-thinking" permite comparar coste de razonamiento frente a modelos que generan cadenas de pensamiento mas largas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los tags mencionan "terminal-bench", pero no se incluyen puntuaciones numericas en la model card ni en los metadatos consultados.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Como referencia, un MoE de 35B totales y 3B activos en cuantizacion UD-IQ1_S requiere del orden de 10-15 GB de VRAM para los pesos mas el cache KV, que crece con el contexto; en BF16 los pesos rondan los 70 GB. Estas cifras son estimaciones generales y no aparecen en la informacion proporcionada.
- GPU recomendadas: no disponible. El contexto de 262.144 tokens exige GPUs con memoria amplia (A100 80GB, H100) o configuraciones multi-GPU para cuantizaciones altas.
- Cabe en consumer GPU: las cuantizaciones bajas (UD-IQ1_S, IQ2, IQ3) podrian caber en RTX 4090 de 24 GB, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp (ejemplo con `llama-cli`), Ollama (`ollama run huihui_ai/Qwen4-abliterated`), y el repo declara compatibilidad con transformers y endpoints_compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B MoE / 3B activos | 262.144 tokens | apache-2.0 | Version sin censura, GGUF, multimodal |
| Qwen/Qwen4-35B-A3B | 35B MoE / 3B activos | no disponible en la informacion | apache-2.0 | Modelo base con filtros de seguridad |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE / 3B activos | no disponible | apache-2.0 | Cuantizaciones GGUF del modelo base |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B MoE / 3B activos | no disponible | no disponible | Cuantizacion GSQ-RCO del modelo base |

## Limitaciones y advertencias
- El filtrado de seguridad esta significativamente reducido: puede generar contenido sensible, controvertido o inapropiado.
- No es apto para audiencias generales ni para entornos publicos, usuarios menores o aplicaciones con requisitos altos de seguridad.
- La abliteracion se aplica solo a las capas 3-31; el comportamiento fuera de ese rango no esta modificado.
- El autor recomienda uso en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Responsabilidad legal y etica del usuario: el contenido generado puede conllevar riesgos legales o eticos.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- Sin garantias de seguridad por defecto; huihui.ai declara no ser responsable de las consecuencias de su uso.
- Riesgo de alucinacion: no disponible de forma especifica, aunque es inherente a los modelos de lenguaje.
- Idiomas soportados: no disponibles.
- Sesgos conocidos: no disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 23 de diciembre de 2026; es un artefacto reciente sin validacion comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xxvoidsxx/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Cuantizaciones ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones ukisai-Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi del autor: https://ko-fi.com/huihuiai
