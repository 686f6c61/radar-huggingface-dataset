# Soulgraft/Vessel-1-E4B-GGUF

## Resumen

Vessel-1-E4B es un fine-tune experimental del modelo google/gemma-4-E4B-it, desarrollado por Soulgraft como parte del runtime de companero de escritorio local del mismo nombre. El modelo parte de un backbone de clase 4B (7.463.013.674 parametros totales segun los pesos en safetensors del modelo base) y se distribuye unicamente en formato GGUF cuantizado a Q4_K_M con matriz de calibracion imatrix, lo que reduce el peso del fichero a 5,30 GB.

El objetivo del ajuste no es mejorar el razonamiento general, sino adaptar el modelo al protocolo compacto SRPv1 del runtime Soulgraft (etiquetas estructurales del tipo SRP, SOUL, MEM y EVENTS), con etiquetas de emocion y sonido para TTS en linea, ausencia de fugas de Markdown en modo voz, reduccion del texto meta de IA y preservacion del tool calling nativo de Gemma 4. Se trata, por tanto, de un modelo orientado a roleplay conversacional y a interacciones de companero local, no a tareas de razonamiento de alto riesgo.

Es relevante ahora porque demuestra un patron de especializacion muy concreto sobre un modelo multimodal pequeno: congela las torres de vision y audio y el proyector multimodal para no romper la compatibilidad con el mmproj del modelo base, y solo ajusta las proyecciones de atencion y MLP del backbone de texto. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte de que es un checkpoint temprano de la version 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B-it; backbone de texto ajustado, torres de vision y audio congeladas) |
| Parametros totales | 7.463.013.674 (pesos en safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con imatrix (unica cuantizacion publicada); se incluye la matriz de calibracion para recuantizar |
| Idiomas soportados | en, it, es, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (vessel-1-e4b-Q4_K_M.gguf, 5,30 GB; vessel-1-e4b.imatrix.gguf; manifest.json) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Gemma 4 E4B: un backbone de texto transformer con torres separadas de vision y audio y un proyector multimodal. El ajuste se realizo en dos etapas. La etapa A consistio en un SFT con QLoRA NF4 (r=16, alpha=32) aplicado exclusivamente a las proyecciones de atencion y MLP del backbone de texto (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). La etapa B aplico alineamiento de preferencias con ORPO usando pares rechazados generados on-policy por el propio Gemma 4 E4B.

Durante el entrenamiento se congelaron estrictamente vision_tower, audio_tower, multi_modal_projector, embed_tokens y lm_head, lo que preserva la compatibilidad con el fichero mmproj-BF16.gguf del modelo base (vision y audio verificados por el autor). Los datos de replay proceden de OpenAssistant/oasst2, CohereLabs/aya_dataset y NousResearch/hermes-function-calling-v1, todos bajo Apache 2.0. Tras el entrenamiento, el modelo se fusiono a BF16 y se cuantizo a Q4_K_M con llama.cpp usando un corpus de calibracion imatrix mixto de SRPv1, datos generales y datos de herramientas.

## Capacidades

- Generacion de texto conversacional orientada a personajes y roleplay, con seguimiento del protocolo SRPv1 (etiquetas SRP, SOUL, MEM y EVENTS).
- Emision de etiquetas de emocion y sonido en linea para sintesis de voz (TTS), con supresion de Markdown en modo voz.
- Tool calling y function calling nativo de Gemma 4, preservado por el ajuste.
- Capacidades multimodales de vision y audio heredadas del modelo base, siempre que se cargue el mmproj-BF16.gguf correspondiente.
- Soporte multilingue en ingles, italiano, espanol, frances, aleman y japones.
- Reduccion del texto meta de IA y de respuestas excesivamente aforisticas en comparacion con el modelo base.
- Modo de razonamiento desactivable en tiempo de ejecucion (reasoning off con presupuesto cero) para turnos de baja latencia.

## Casos de uso

- Companero de escritorio local: el modelo esta entrenado especificamente para el runtime Soulgraft y su protocolo SRPv1, de modo que gestiona memoria (MEM), eventos (EVENTS) y perfil de personaje (SOUL) dentro de la propia generacion, sin necesidad de plantillas externas complejas.
- Roleplay conversacional con voz: las etiquetas de emocion y sonido permiten alimentar un pipeline de TTS que module la entonacion, y la ausencia de Markdown evita artefactos en la sintesis hablada.
- Asistente personal con herramientas: al conservar el tool calling de Gemma 4, puede invocar funciones locales (calendario, ficheros, busquedas) en un escritorio, con la ventaja de ejecutarse en una sola GPU de consumo gracias a los 5,30 GB del GGUF.
- Prototipado de agentes multimodales en local: cargando el mmproj-BF16.gguf se dispone de vision y audio sobre un modelo de 4B cuantizado, util para demos de interaccion por voz o analisis de imagenes sin depender de la nube.
- Educacion y practica de idiomas: los seis idiomas declarados permiten conversaciones de practica con un interlocutor con personalidad configurable, ejecutandose en hardware modesto.
- Evaluacion de tecnicas de ajuste: sirve como referencia practica de un pipeline QLoRA NF4 mas ORPO sobre un modelo multimodal pequeno, con congelacion selectiva de torres y cuantizacion imatrix, replicable por otros equipos.
- Integracion en aplicaciones de escritorio con llama-server: la configuracion recomendada (plantilla jinja embebida, sampling con dry_multiplier y min_p) esta documentada por el autor, lo que facilita el despliegue directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 5,30 GB; con overhead de contexto y cache KV se puede estimar un uso en torno a 6-7 GB, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: no disponibles de forma especifica; por tamano, cabe en GPUs de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en GPUs profesionales tipo A100 o H100 sin problema.
- Cabe en GPU de consumo: si, en modelos con al menos 8 GB de VRAM; con 6 GB el margen es muy ajustado.
- Opciones de despliegue: llama.cpp y llama-server (configuracion recomendada por el autor con --jinja y reasoning off), asi como cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros). Para vision y audio es necesario cargar ademas el mmproj-BF16.gguf del modelo base.
- Latencia y throughput: no disponibles; el autor recomienda desactivar el razonamiento (reasoning-budget 0) para turnos de baja latencia en uso como companero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Vessel-1-E4B | 7.463.013.674 (pesos safetensors del base) | no disponible | GGUF Q4_K_M | Apache 2.0 | Roleplay y companero local con protocolo SRPv1 |
| google/gemma-4-E4B-it | 7.463.013.674 | no disponible | safetensors y GGUF (upstream) | Apache 2.0 | Modelo base multimodal de proposito general |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con el modelo base: Vessel-1-E4B anade el protocolo SRPv1 y el ajuste de estilo conversacional, pero renuncia a la distribucion en safetensors y a posibles mejoras de razonamiento general. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros fine-tunes de la misma familia.

## Limitaciones y advertencias

- Es un checkpoint temprano de la version 1 sobre un backbone de clase 4B: los meta-prompts abstractos o el fraseo muy fuera de distribucion pueden producir respuestas fuera de tema o excesivamente aforisticas.
- El autor lo destina a uso interactivo de personaje o companero local, no a razonamiento de alto riesgo; no debe usarse como fuente de verdad en dominios criticos.
- Riesgo de alucinacion inherente a un modelo de este tamano, agravado en tareas de conocimiento factual.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar conversaciones largas con garantias.
- El unico formato publicado es GGUF Q4_K_M; no hay versiones en BF16 o FP16 para quienes necesiten maxima fidelidad numerica.
- El ajuste se realizo solo sobre el backbone de texto; las capacidades de vision y audio dependen del mmproj del modelo base y no han sido mejoradas por el fine-tune.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es independiente y no esta afiliado ni respaldado por Google; conviene revisar los terminos del modelo base y de los datasets de replay citados.
- No se han publicado evaluaciones de sesgo; al estar orientado a personajes, puede reproducir estereotipos presentes en los datos de roleplay y conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulgraft/Vessel-1-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
