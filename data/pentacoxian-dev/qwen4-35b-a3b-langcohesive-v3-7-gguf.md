# pentacoxian-dev/Qwen4-35B-A3B-LangCohesive-v3.7-GGUF

## Resumen

Qwen4-35B-A3B-LangCohesive-v3.7-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B-LangCohesive-v3.7, un ajuste fino del Qwen4-35B-A3B de Alibaba Qwen orientado a cohesion linguistica multilingue y estabilidad en conversaciones multi-turno. Lo publica el usuario pentacoxian-dev y esta pensado para su ejecucion local con llama.cpp. La cuantizacion concreta, denominada Q4_K_M-Pro, incorpora una importance matrix de 96 fragmentos en 13 idiomas mas codigo y protege tensores sensibles en precision alta para preservar los ajustes quirurgicos del modelo base.

El modelo es un transformer con mezcla de expertos (MoE) de 35B parametros nominales y aproximadamente 3B activos, con componentes arquitectonicos propios de la familia Qwen4: atencion dispersa QSA, capas DeltaNet con compuertas ssm_beta_alpha, mezcladores Hyper-Connection y una tabla de embeddings n-gram por capa (PLE) que reside en RAM de CPU. Segun la model card, el repositorio safetensors del modelo base declara 56.376.690.560 parametros totales.

Su relevancia practica esta en que permite servir un contexto de 262.144 tokens en una unica GPU de 32 GiB (por ejemplo, una RTX 5090) manteniendo velocidades de decodificacion cercanas a 200 tok/s, algo poco habitual en modelos de esta categoria. La licencia Apache 2.0 facilita el uso comercial, y el enfasis en evitar bucles, derivas de idioma y dobles cierres de razonamiento lo hace atractivo para despliegues agente y de atencion al cliente multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa QSA, DeltaNet, Hyper-Connection y tabla PLE n-gram por capa |
| Parametros totales | 56.376.690.560 (dato del repo safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B (designacion A3B) |
| Longitud de contexto | 262.144 tokens (verificado en llama-server con cache KV q8_0) |
| Tipos de cuantizacion | Q4_K_M-Pro (imatrix multilingue, tensores selectivos en Q8_0, Q6_K, Q5_0 y BF16) |
| Idiomas soportados | en, ja, zh, ko, fr, de, es, pt, ru, ar, vi, id (12 idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix GGUF separada |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que combina varios mecanismos: atencion dispersa Qwen Sparse Attention (QSA) con proyecciones K/V dedicadas, capas DeltaNet con compuertas de decaimiento y actualizacion (ssm_beta_alpha), mezcladores residuales Hyper-Connection de cuatro ramas y expertos compartidos siempre activos (shexp) junto a expertos enrutados. Ademas incorpora una tabla de embeddings n-gram por capa (PLE) de aproximadamente 20B de parametros que, en la cuantizacion, se mantiene en RAM de CPU para no consumir VRAM.

El ajuste LangCohesive v3.7 introduce ediciones quirurgicas de rango 1 sobre 24 tensores del modelo BF16 original, segun el manifiesto lang_edit_manifest.json, orientadas a cohesion linguistica y a un mecanismo anti-bucle. La cuantizacion Q4_K_M-Pro se genero con soporte de llama.cpp para Qwen4 (PR #33626+) y una importance matrix de 96 fragmentos que cubre 13 idiomas y codigo, con 633 entradas de tensor. Los tensores sensibles se protegen en precision superior: lm_head en Q8_0, token_embd en Q6_K, PLE en Q5_0, compuertas DeltaNet y proyecciones QSA en BF16, y mezcladores Hyper-Connection y expertos compartidos en Q8_0. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el proceso de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo, verificado hasta 11.6K tokens de historial previo en las pruebas del autor.
- Razonamiento con modo thinking por defecto (etiquetas think internas), con temperatura 1.0, top-p 0.95, top-k 20 y min-p 0.
- Soporte de tool calling y function calling mediante plantilla Jinja, probado con 31 definiciones de herramientas en prompts agente.
- Capacidades agente multi-paso: invocacion de herramientas como ask_user_question y generacion de artefactos HTML y Three.js en pruebas del autor.
- Multilingue en 12 idiomas (en, ja, zh, ko, fr, de, es, pt, ru, ar, vi, id) con mecanismo anti-deriva de idioma y anti-bucle.
- Razonamiento aritmetico basico verificado en el Cognitive Reflection Test (respuesta correcta de 0,05 dolares).
- Recuperacion de informacion en contexto largo: prueba de passkey needle-in-a-haystack con coincidencia exacta.
- Vision: el encoder visual es identico bit a bit al de Qwen4-35B-A3B, aunque las tareas multimodales no se re-evaluaron en esta cuantizacion.

## Casos de uso

- Atencion al cliente multilingue: el modelo mantiene conversaciones multi-turno en 12 idiomas con deteccion de deriva linguistica, lo que permite atender usuarios en espanol, japones, arabe o vietnamita desde un unico despliegue sin cambiar de modelo por idioma.
- Agentes con herramientas en produccion: con soporte de tool calling via Jinja y 31 herramientas probadas, puede integrarse en pipelines que consulten APIs, bases de datos o sistemas internos y encadenen varios pasos de razonamiento.
- Asistentes de codigo en local: la imatrix incluye calibracion sobre codigo y el modelo genera artefactos HTML y Three.js; encaja en entornos de desarrollo con requisitos de privacidad donde no se puede enviar codigo a la nube.
- Analisis de documentos largos: con 262.144 tokens de contexto en una sola GPU de 32 GiB, permite resumir, extraer y responder preguntas sobre contratos, informes o expedientes completos sin trocear el texto.
- Generacion de contenido creativo y guiones: las pruebas del autor incluyen conversaciones sobre Blender y VTuber con respuestas coherentes a lo largo de cinco turnos, util para asistentes de creacion audiovisual.
- Despliegue en estaciones de trabajo con GPU consumer: al caber en una RTX 5090 con 32 GiB y ofrecer cerca de 200 tok/s, sirve para prototipado rapido, demos internas y entornos de investigacion sin infraestructura de centro de datos.
- Evaluacion de modelos y experimentacion: la imatrix y el recetario de tipos de tensor publicados permiten reproducir la cuantizacion y comparar variantes, util para equipos que investigan tecnicas de cuantizacion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Si recoge verificaciones en vivo realizadas por el autor en una RTX 5090:

| Prueba en vivo | Resultado | Velocidad | Bucles |
|---|---|---|---|
| Chat Blender/VTuber de 5 turnos (5.6K sistema EN, 31 herramientas) | Paradas limpias en T1, T2 y T5; T3 y T4 invocaron ask_user_question | 156-201 tok/s | Ninguno |
| Replay exacto del turno 4 (11.6K historial, 2 ensayos) | 2/2 paradas limpias | 193-203 tok/s | Ninguno |
| Guia agente HTML y Three.js (2 ensayos) | 2/2 paradas limpias | 204 tok/s | Ninguno |
| Cognitive Reflection Test (bat and ball) | Respuesta correcta: 0,05 dolares | 198,9 tok/s | Ninguno |
| Passkey needle-in-a-haystack (cobalt-harbor-881) | Coincidencia exacta | No disponible | Ninguno |

El consumo de VRAM medido es de 28.923 de 32.607 MiB en RTX 5090 con contexto de 262.144 y cache KV q8_0, mas unos 11 GiB de RAM de CPU para la tabla PLE en Q5_0.

## Requisitos de hardware

- VRAM estimada: 28,9 GiB en RTX 5090 con contexto completo de 262.144 y cache KV q8_0; el fichero GGUF ocupa 34,11 GiB en disco.
- RAM de CPU: aproximadamente 11 GiB adicionales para la tabla PLE en Q5_0.
- GPU recomendadas: RTX 5090 (32 GiB) para contexto completo; RTX 4090 y otras GPU de 24 GiB requieren reducir el contexto a 65.536 o descargar algunas capas MoE a CPU.
- Cabe en GPU consumer de 32 GiB; en 24 GiB funciona con contexto reducido o descarga parcial de capas.
- Opciones de despliegue: llama.cpp (PR #33626 o superior) con llama-server, llama-cli o llama-quantize; compatible con endpoints estilo OpenAI gracias a la plantilla Jinja.
- Parametros de arranque recomendados por el autor: -ngl all, -c 262144, -fa on, -ctk q8_0, -ctv q8_0, -ub 2048, -b 4096, --jinja, --temp 1.0, --top-p 0.95, --top-k 20, --min-p 0.
- Throughput estimado: 192-204 tok/s de decodificacion con prompts agente de 5.6K a 11.6K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LangCohesive-v3.7-GGUF (este) | 56,4B totales, ~3B activos | 262.144 | Apache 2.0 | GGUF Q4_K_M-Pro | Cuantizacion con imatrix multilingue y proteccion de tensores |
| Qwen4-35B-A3B (modelo base) | 56,4B totales, ~3B activos | No disponible en la informacion | Apache 2.0 | Safetensors y otras variantes | Sin los ajustes de cohesion linguistica ni anti-bucle |
| Qwen4-35B-A3B-LangCohesive-v3.7 (BF16) | 56,4B totales, ~3B activos | No disponible en la informacion | Apache 2.0 | Safetensors (BF16) | Version sin cuantizar; requiere mucha mas VRAM |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las trazas internas de razonamiento (etiquetas think) pueden escribirse en ingles bajo prompts de sistema agente largos en ingles, aunque las respuestas finales respetan el idioma del usuario.
- Los prompts cortos que incluyen palabras en ingles pueden reducir la estabilidad del idioma de respuesta.
- El encoder visual y los tensores MTP son identicos bit a bit al modelo original, pero las tareas multimodales no se re-evaluaron en esta cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad en la informacion disponible.
- No se han publicado resultados de benchmarks academicos estandar, por lo que la comparacion con otros modelos se limita a las pruebas en vivo del autor.
- El modelo requiere una version reciente de llama.cpp (PR #33626+) con soporte para Qwen4; versiones anteriores no cargaran la arquitectura correctamente.
- El rendimiento medido corresponde a una RTX 5090; en GPU de 24 GiB el contexto debe reducirse o descargar capas, con impacto en velocidad.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen4-35B-A3B para confirmar obligaciones de atribucion.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pentacoxian-dev/Qwen4-35B-A3B-LangCohesive-v3.7-GGUF
- Modelo base (BF16): https://huggingface.co/pentacoxian-dev/Qwen4-35B-A3B-LangCohesive-v3.7
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (soporte Qwen4, PR #33626+): https://github.com/ggml-org/llama.cpp
