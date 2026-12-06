# Project-Ikusei/Sakura-MAIA-Gemma-4-114B-A39B-QAT

## Resumen

Sakura-MAIA-Gemma-4-114B-A39B-QAT es un modelo de lenguaje multimodal desarrollado por Project Ikusei, un proyecto independiente que construye una familia de modelos Mixture-of-Experts (MoE) de grano fino mediante "sparse upcycling" a partir de modelos densos de Google. En concreto, este modelo deriva de Gemma 4 31B y se presenta como un MoE con 113,95 mil millones de parametros totales y 38,51 mil millones activos por token, lo que le permite mantener una latencia de inferencia propia de un modelo denso de ~39B mientras preserva la capacidad representacional del backbone original.

La propuesta tecnica combina tres innovaciones: upcycling disperso del backbone denso (que se conserva intacto como un experto compartido de ancho completo, acompanado de 32 expertos enrutados de grano fino con 1/8 del ancho del FFN), cabezas de Multi-Token Prediction (MTP) y una ablacion ortogonalizada de la direccion de rechazo (denominada "Heretic") que elimina respuestas de rechazo sin degradar la inteligencia base. Ademas, el modelo se somete a Quantization-Aware Training (QAT) para formatos de 4 bits, lo que facilita su despliegue en hardware con memoria limitada.

El modelo esta orientado a asistencia personal agentica, gestion de tareas, orquestacion de herramientas JSON y razonamiento multimodal sobre texto e imagenes (capturas de pantalla de interfaz, entradas visuales). Su licencia Apache 2.0 y su compatibilidad con endpoints lo hacen relevante para desarrolladores que necesiten un asistente multimodal con tool calling y baja latencia por token activo. El modelo fue publicado en diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes, por lo que su validacion por parte de la comunidad es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con upcycling a MoE de grano fino (32 expertos enrutados + 1 experto compartido) y cabezas MTP |
| Parametros totales | 113,95 mil millones |
| Parametros activos | 38,51 mil millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, AWQ, EXL2 (entrenado con QAT a 4 bits) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); no se confirma disponibilidad de GGUF |
| Modelo base | google/gemma-4-31B-it; finetune de Project-Ikusei/Sakura-Heretic-Gemma-4-31B |
| Dataset de entrenamiento | Project-Ikusei/Project-Ikusei-MAIA-Mix (v1.0) |
| Modalidad | image-text-to-text (multimodal) |

## Arquitectura y entrenamiento

La arquitectura parte de un transformer denso (Gemma 4 31B) que se somete a un proceso de "sparse upcycling": el backbone denso original se conserva intacto y se reutiliza como un unico experto compartido de ancho completo, mientras que se anaden 32 expertos enrutados de grano fino con 1/8 del ancho del FFN. Este diseno eleva el total a 113,95B de parametros, pero solo 38,51B se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de ese tamano. Ademas se incorporan cabezas de Multi-Token Prediction (MTP), que permiten predecir varios tokens futuros por paso y se emplean habitualmente para decodificacion especulativa o aceleracion de generacion.

El pipeline de entrenamiento consta de cuatro fases documentadas. Primero, una ablacion ortogonalizada de la direccion de rechazo ("Heretic") sobre Gemma 4 31B-it, que produce el modelo raiz Sakura-Heretic-Gemma-4-31B sin degradar la inteligencia de referencia. Segundo, el upcycling a MoE con integracion de las cabezas MTP. Tercero, un entrenamiento de dominio y enrutador sobre 60 millones de tokens de datos intercalados de multiples fuentes del dataset MAIA-Mix v1.0. Cuarto, un QAT de 15 millones de tokens para formatos de 4 bits (Q4_K_M, AWQ, EXL2), seguido de una pasada de verificacion de 10 millones de tokens. No se especifica la composicion detallada del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Razonamiento multimodal: procesa texto e imagenes (pipeline image-text-to-text), incluida la interpretacion de capturas de pantalla de interfaz.
- Tool calling y orquestacion de herramientas en JSON para flujos agenticos.
- Ejecucion de tareas multi-paso (planificacion, programacion, gestion de tareas diarias).
- Asistencia personal agentica y companion workflows.
- Prediccion multi-token (MTP) que puede aprovecharse para decodificacion especulativa.
- Capacidades multilingues limitadas: la model card solo declara ingles.
- Modo "abliterated"/"heretic": ausencia de respuestas de rechazo por defecto.

## Casos de uso

- Asistencia personal agentica: el modelo puede planificar y ejecutar tareas multi-paso (agendar citas, gestionar listas, recordatorios) combinando razonamiento y tool calling, gracias a sus 38,51B parametros activos que mantienen latencia contenida.
- Orquestacion de herramientas JSON: integrable como motor de function calling en backends de agentes, ya que la model card lo disena explicitamente para orquestacion de herramientas en JSON.
- Razonamiento sobre capturas de pantalla: al ser multimodal image-text-to-text, puede interpretar interfaces de usuario y asistir en tareas de automatizacion o soporte visual.
- Automatizacion de tareas diarias: gestion de correo, calendario y flujos de productividad mediante llamadas a APIs externas.
- Companero conversacional multimodal: conversaciones multi-turno con entradas visuales y de texto para asistencia personal.
- Despliegue en hardware con memoria limitada: gracias al QAT a 4 bits (Q4_K_M, AWQ, EXL2), puede servirse en configuraciones con menos VRAM que un modelo denso de 114B, manteniendo la ventaja de los 39B activos.
- Prototipado de agentes sin restricciones de rechazo: util en entornos de investigacion donde se necesita que el modelo no decline peticiones por defecto, siempre bajo supervision y cumplimiento legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion de 4 bits (QAT), el peso completo de 113,95B parametros se situa en torno a 57-60 GB, mas overhead de contexto y cache KV. En precision completa (BF16) requeriria aproximadamente 228 GB, inviable en GPU consumer.
- GPU recomendadas: para 4 bits, una unica A100 80GB o H100 80GB puede alojar el modelo; en configuraciones multi-GPU, 2x RTX 4090 (48 GB) podrian ser insuficientes para el peso completo y requeririan offload a CPU o cuantizacion mas agresiva. Para BF16 se necesitarian multiples A100/H100.
- Cabe en GPU consumer: no de forma holgada. Solo con cuantizacion de 4 bits y offload parcial podria ejecutarse en 2x RTX 4090 o 1x RTX 6000 Ada (48 GB) con limitaciones de contexto.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving en GPU; llama.cpp/Ollama si se publican pesos GGUF (no confirmado); EXL2 y AWQ para inferencia cuantizada.
- Latencia y throughput: no disponibles. La ventaja de los 38,51B activos frente a un denso de 114B deberia reducir el coste por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-MAIA-Gemma-4-114B-A39B-QAT | 113,95B | 38,51B | no disponible | Apache 2.0 | Hugging Face (transformers) |
| google/gemma-4-31B-it | 31B (denso) | 31B | no disponible | Gemma license | Hugging Face |
| Project-Ikusei/Sakura-Heretic-Gemma-4-31B | 31B (denso) | 31B | no disponible | no disponible | Hugging Face |

La comparativa directa con otros MoE de tamano similar (por ejemplo, familias tipo Mixtral o Qwen-MoE) no puede establecerse con rigor porque no se han publicado benchmarks ni especificaciones de contexto en la informacion disponible. Frente a su modelo base denso (Gemma 4 31B), la version MAIA multiplica por 3,7 los parametros totales pero solo activa un 25% mas por token, lo que en teoria ofrece mayor capacidad a coste de inferencia moderado.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- No se ha publicado la longitud de contexto, dato critico para planificar despliegues con conversaciones largas o documentos extensos.
- El proceso "abliterated"/"heretic" elimina las respuestas de rechazo, lo que incrementa el riesgo de generar contenido danino o inapropiado; requiere filtros de seguridad externos en produccion.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks publicados, no puede estimarse su fiabilidad factual.
- El entrenamiento de dominio se limita a 60M tokens y el QAT a 25M, volumenes modestos que pueden limitar la especializacion frente a modelos entrenados con ordenes de magnitud mas de datos.
- Sin descargas ni likes en el momento de la publicacion: ausencia total de validacion por la comunidad.
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 4, cuyos terminos de uso pueden imponer restricciones adicionales que conviene revisar antes de un uso comercial.
- El formato GGUF no esta confirmado; el despliegue en llama.cpp/Ollama puede no ser posible sin conversion manual.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Ikusei/Sakura-MAIA-Gemma-4-114B-A39B-QAT
- Hub del proyecto: https://huggingface.co/Project-Ikusei
- Dataset MAIA-Mix v1.0: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-MAIA-Mix
- Modelo raiz (Heretic Rootstock): https://huggingface.co/Project-Ikusei/Sakura-Heretic-Gemma-4-31B
- Modelo base upstream: https://huggingface.co/google/gemma-4-31B-it
