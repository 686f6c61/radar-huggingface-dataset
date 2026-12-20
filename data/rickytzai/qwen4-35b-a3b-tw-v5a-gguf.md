# rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF

## Resumen

Qwen4-35B-A3B-TW-v5a-GGUF es una cuantizacion Q6_K en formato GGUF de un ajuste fino orientado a contexto taiwanes ("TW") sobre el modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario independiente rickytzai bajo licencia Apache-2.0, con etiquetas de investigacion y lengua china. El autor declara explicitamente que se trata de una version de investigacion civil independiente, no un producto oficial de Qwen ni una publicacion de organismos taiwaneses, y que no ha superado una validacion formal TAB.

El pipeline de creacion descrito en la model card consiste en fusionar primero un LoRA de contexto taiwanes sobre el checkpoint base fijado en la revision `849378c8db0d4537b7c6731738147378729d8920` y, a continuacion, convertir el resultado a GGUF Q6_K troceado en seis shards que suman 51.308.756.096 bytes (51,31 GB). El repo ocupa 51,3 GB y los metadatos del Hub informan de 56.376.690.560 parametros totales en los pesos completos, coherente con una arquitectura MoE del tipo 35B-A3B (35.000 millones de parametros totales, aproximadamente 3.000 millones activos por token, segun la nomenclatura del modelo base).

Su relevancia es limitada pero concreta: ofrece una variante en chino tradicional con enfasis en situaciones taiwanesas, lista para ejecutarse en runtimes compatibles con GGUF sin necesidad de cargar un adaptador LoRA aparte. No se publican pesos en BF16 fusionados ni cuantizaciones Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del base Qwen4-35B-A3B; detalles internos no disponibles) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del base: 35B |
| Parametros activos | Aproximadamente 3B (deducido de la nomenclatura A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (unica publicada, en 6 shards); no hay Q8_0 ni BF16 safetensors |
| Idiomas soportados | Chino (zh); la model card menciona uso de chino tradicional y mezcla ocasional de simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (6 shards Q6_K, 51.308.756.096 bytes en total) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos segun indica su nomenclatura (35B totales, ~3B activos). Sobre esa base, el autor aplico un LoRA de "contexto taiwanes" (TW) y posteriormente convirtio el resultado a GGUF Q6_K. La model card no detalla la arquitectura interna (numero de capas, dimensiones, numero de expertos, mecanismo de atencion) ni los datos de entrenamiento del LoRA: no se indica numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable es de empaquetado y distribucion: el LoRA ya esta fusionado en los pesos GGUF, de modo que el usuario no necesita cargar un adaptador separado. El autor publica checksums SHA-256 (`SHA256SUMS.txt`), ficheros de procedencia (`PROVENANCE.json`), manifiesto de publicacion (`RELEASE_MANIFEST.json`) y lista de problemas conocidos (`KNOWN_ISSUES.md`). No se documenta ninguna tecnica de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en chino, con enfasis en chino tradicional y situaciones de Taiwan.
- Capacidad de razonamiento y respuesta a preguntas de tipo historico y de conocimiento general, segun la evaluacion descrita por el autor (preguntas historicas publicas con paquete de fuentes abierto).
- Conversacion multiturno: la evaluacion del autor cubre 24 conversaciones y 50 turnos, analizando el dialogo completo en lugar de turnos aislados.
- No incluye herramienta de busqueda: la model card advierte que los pesos no llevan buscador integrado y que, para preguntas dependientes de informacion reciente, hay que proporcionar las fuentes al modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en chino tradicional para publico taiwanes: el modelo esta ajustado a contexto TW y puede gestionar conversaciones multiturno (la evaluacion del autor cubre dialogos de hasta 50 turnos), siempre que la longitud de contexto del base sea suficiente; el valor exacto de contexto no esta publicado.
- Asistencia en tareas de documentacion y redaccion en chino tradicional: util para generar borradores, resumir textos o reformular contenido con terminologia local de Taiwan, aprovechando el ajuste LoRA de contexto regional.
- Investigacion academica sobre adaptacion linguistica: el repo incluye procedencia, manifiesto y problemas conocidos, lo que lo hace util como caso reproducible de fusion de LoRA y conversion a GGUF Q6_K para estudiar el efecto del ajuste regional.
- Evaluacion comparativa de cuantizaciones GGUF: al ser una unica cuantizacion Q6_K de 51,3 GB en 6 shards, sirve para medir degradacion frente al base en BF16 en tareas de chino tradicional, aunque el autor no publica esas comparativas.
- Despliegue local en estaciones de trabajo con GPU de gama alta: el formato GGUF permite ejecutarlo con llama.cpp u Ollama sin infraestructura de servidor dedicada, para prototipos de chat en chino.
- Analisis de preguntas historicas con fuentes aportadas: la evaluacion del autor se basa en preguntas historicas publicas con paquete de fuentes abierto, por lo que el modelo es adecuado para tareas de respuesta documentada donde el usuario inyecta las fuentes en el prompt.
- No es adecuado como sistema de decision sin revision humana: la propia model card lo desaconseja explicitamente para asesoramiento legal o decisiones automatizadas.

## Benchmarks y rendimiento

La model card no presenta benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Publica unicamente una evaluacion propia con jueces LLM sobre preguntas historicas publicas con fuentes abiertas, 24 conversaciones y 50 turnos; 23 preguntas con limite de 512 tokens y la pregunta 018 completada aparte con 768 tokens. El autor aclara que no es un conjunto reservado ni una validacion formal TAB.

| Juez | Puntuacion /120 | Fallos graves | Marcados para revision humana |
|---|---:|---:|---:|
| Claude | 95 | 0 | 10 |
| ChatGPT | 103 | 0 | 12 |
| Gemini | 105 | 0 | 4 |
| Grok | 118 | 0 | 0 |
| Mistral | 119 | 0 | 3 |

El propio autor senala que 15 preguntas distintas fueron marcadas para revision por al menos un juez y que 5 preguntas tuvieron una diferencia de 2 puntos entre jueces. Los errores documentados incluyen uso incorrecto de terminologia legal en la pregunta 011, confusion entre hechos de gobernanza y afirmaciones politicas al final de la pregunta 024, mezcla de chino simplificado y tradicional, y afirmaciones que exceden las fuentes proporcionadas. Estas puntuaciones son diagnostico auxiliar, no certificacion de seguridad ni de fiabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K pesa 51,31 GB, por lo que se necesita al menos ~52 GB de memoria (VRAM o RAM) solo para los pesos, mas overhead de contexto KV. Con offload parcial a CPU es posible en equipos con menos VRAM, a costa de latencia.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para carga completa en GPU. En GPUs consumer de 24 GB (RTX 4090, RTX 3090) no cabe completo; requeriria offload a RAM del sistema y seria lento.
- Cabe en GPU consumer: no en configuracion completa con una sola GPU de 24 GB. Con dos RTX 4090 (48 GB) sigue sin caber completo en Q6_K; harian falta al menos tres o reducir cuantizacion, que no esta publicada en este repo.
- Opciones de despliegue: llama.cpp y Ollama (compatibles con GGUF); el autor indica cargar el primer shard con un runtime que soporte la arquitectura GGUF del modelo. vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3B activos, el coste por token seria bajo en computo, pero el cuello de botella es la memoria: 51,3 GB de pesos deben leerse o residir en VRAM, lo que condiciona el rendimiento en configuraciones con offload.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TW-v5a-GGUF | 56,4B totales (~3B activos, segun base) | No disponible | Evaluacion propia con jueces LLM (95-119/120); sin benchmarks estandar | Apache-2.0 | GGUF Q6_K en 6 shards |
| Qwen/Qwen4-35B-A3B (base) | 35B (nomenclatura) | No disponible en esta informacion | No disponible | Apache-2.0 | Checkpoint oficial; formatos no especificados aqui |
| Otras variantes GGUF de Qwen4-35B-A3B | 35B | No disponible | No disponible | Apache-2.0 (heredada del base) | No verificado en esta busqueda |

La comparativa se limita al modelo base y a variantes del mismo base, porque no se dispone de datos de modelos comparables en la informacion proporcionada. La diferencia principal frente al base es el ajuste LoRA de contexto taiwanes y el empaquetado Q6_K en GGUF; no hay datos publicados que cuantifiquen la mejora respecto al base en benchmarks estandar.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste esta orientado a contexto taiwanes y a chino tradicional; la model card reconoce mezcla de chino simplificado y tradicional en las respuestas. No se documentan otros sesgos.
- Riesgo de alucinacion: documentado por el autor. La pregunta 011 uso terminologia legal incorrecta, la 024 confundio hechos de gobernanza con afirmaciones politicas, y hubo narraciones que excedian las fuentes aportadas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada. El modelo solo declara chino (zh) como idioma; no hay datos de rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor advierte que es una version de investigacion independiente, no oficial de Qwen, no publicada por organismos taiwaneses y sin validacion formal TAB. El uso comercial debe atenerse a la licencia Apache-2.0 y a las condiciones del modelo base.
- Caveats para produccion: no usar como asesoramiento legal ni como base de decisiones sin revision humana. No incluye herramienta de busqueda; las preguntas dependientes de informacion reciente exigen que el usuario aporte las fuentes. No hay cuantizaciones mas ligeras (Q4, Q5, Q8) ni BF16 fusionado publicados, lo que limita el despliegue en hardware modesto. El repo tiene solo 70 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- Los datos de evaluacion son puntuaciones de jueces LLM sobre un conjunto propio no reservado, no benchmarks estandar reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF
- Descarga de los seis shards: https://huggingface.co/rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF/tree/main
- Checksums SHA-256: https://huggingface.co/rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF/blob/main/SHA256SUMS.txt
- Presentacion de investigacion (chino tradicional): https://rickytzai-qwen-tw-research.static.hf.space/
- Vision general en ingles: https://rickytzai-qwen-tw-research.static.hf.space/en.html
- Procedencia: https://huggingface.co/rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF/blob/main/PROVENANCE.json
- Manifiesto de publicacion: https://huggingface.co/rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF/blob/main/RELEASE_MANIFEST.json
- Problemas conocidos: https://huggingface.co/rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF/blob/main/KNOWN_ISSUES.md
- Instrucciones de uso: https://huggingface.co/rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF/blob/main/USE.md
- Licencia: https://huggingface.co/rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF/blob/main/NOTICE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
