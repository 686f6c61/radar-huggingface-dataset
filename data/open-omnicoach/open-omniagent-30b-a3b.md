# Open-OmniCoach/Open-OmniAgent-30B-A3B

## Resumen

Open-OmniAgent-30B-A3B es un agente de video omni-modal con percepción activa desarrollado por Open-OmniCoach, un grupo de investigacion vinculado a la Academia China de las Ciencias (Zhaoxiang Zhang) y a la Universidad de Wuhan (Xiangtai Li). Se construye mediante ajuste fino supervisado y aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct, una arquitectura Mixture-of-Experts (MoE) con 35.260 millones de parametros totales y aproximadamente 3.000 millones activos por token. El modelo resuelve el problema de la comprension de video largo: en lugar de procesar pasivamente un unico contexto visual, invoca activamente herramientas nativas (`get_frames`, `get_audio`, `get_clip`, `get_multi_span`) para recuperar evidencia de multiples segmentos del video antes de responder.

El modelo es relevante porque demuestra que el paradigma de agente con herramientas aplicado a video omni-modal (vision y audio) mejora de forma medible sobre el modelo base: +5,4 puntos porcentuales en la media de cinco benchmarks omni-video (58,1% global), +13,3 pp en LVBench y +10,3 pp en Video-MME v2. El entrenamiento combina SFT multi-span con reflexion sobre el dataset OmniCoach-240K, seguido de RL con SEPO y Turn-Level GSPO.

La ficha se basa unicamente en la model card y los metadatos de Hugging Face; no se dispone de informacion adicional sobre composicion exacta del dataset, idiomas o detalles de despliegue mas alla de lo publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, derivada de Qwen3-Omni-30B-A3B (transformer con encoder de vision y audio) |
| Parametros totales | 35.259.818.545 (35,26 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | video-text-to-text |
| Tamano del repositorio | 70,5 GB |
| Modelo base | Qwen/Qwen3-Omni-30B-A3B-Instruct |
| Fecha de creacion | 22 de noviembre de 2026 |
| Descargas / likes | 63 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura omni-modal de Qwen3-Omni-30B-A3B: un transformer MoE con capacidades de entrada de video, imagen, audio y texto, y salida de texto. Sobre esa base, Open-OmniCoach anade un comportamiento de agente con herramientas nativas para recuperacion de evidencia en videos largos. El modelo aprende a decidir que herramienta invocar y sobre que intervalo temporal (`get_frames` para fotogramas, `get_audio` para audio, `get_clip` para un clip concreto y `get_multi_span` para multiples intervalos), lo que constituye el mecanismo central de "percepcion activa".

El entrenamiento sigue dos fases. Primero, un ajuste fino supervisado (SFT) multi-span con reflexion sobre el dataset OmniCoach-240K, que ensena al modelo a emitir llamadas a herramientas y a razonar sobre la evidencia recuperada. Despues, un aprendizaje por refuerzo en dos variantes: SEPO (step-level credit, cuyo recipe completo esta anunciado como proxima publicacion) y Turn-Level GSPO (Group Sequence Policy Optimization a nivel de turno). La model card anuncia tambien la publicacion futura de 17.400 trayectorias de recuperacion por reflexion. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su nombre y tamano nominal (240K).

## Capacidades

- Comprension de video omni-modal: procesa video, audio, imagen y texto de forma conjunta para responder preguntas sobre contenido audiovisual.
- Percepcion activa con herramientas nativas: invoca `get_frames`, `get_audio`, `get_clip` y `get_multi_span` para recuperar evidencia de segmentos concretos de videos largos antes de responder.
- Razonamiento multi-step sobre video: encadena varias llamadas a herramientas y reflexiona sobre la evidencia recuperada (entrenado con trayectorias de reflexion).
- Video largo: resultados especificos en Video-MME, Video-MME v2 y LVBench, benchmarks orientados a videos de larga duracion.
- Comprension audio-visual combinada: el modelo base Qwen3-Omni incorpora entrada de audio, y el agente puede recuperar audio de intervalos concretos.
- Capacidades de texto y vision heredadas del modelo base Qwen3-Omni (generacion de texto, razonamiento, vision), aunque la model card no las detalla de forma especifica para este checkpoint.
- Soporte de tool calling: si, con un conjunto propio de herramientas de video definidas por el framework Open-OmniCoach.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de videos largos de vigilancia o monitorizacion: el agente puede recuperar fotogramas y clips de intervalos concretos con `get_multi_span` para responder preguntas sobre eventos distribuidos a lo largo de horas de grabacion, sin necesidad de cargar todo el video en contexto.
- Revision de reuniones y clases grabadas: combinando `get_audio` y `get_frames`, el modelo puede localizar momentos concretos, transcribir lo relevante y responder preguntas sobre lo discutido, aprovechando su entrenamiento audio-visual.
- Moderacion de contenido audiovisual: el agente inspecciona segmentos especificos de un video para clasificar o describir contenido potencialmente problematico, justificando la decision con la evidencia recuperada.
- Asistencia a produccion audiovisual: localizacion de tomas o fragmentos por descripcion semantica ("el momento en que aparece el coche rojo"), usando `get_clip` para extraer y verificar el fragmento.
- Investigacion en agentes de video: el checkpoint y el framework Open-OmniCoach (con recetas SFT y RL) sirven como base para reproducir y extender el paradigma de percepcion activa en video, incluyendo el entrenamiento con SEPO y GSPO.
- Evaluacion de modelos omni-video: el Video Agent EvalKit publicado permite reproducir los resultados en los cinco benchmarks omni-video y en Video-MME, Video-MME v2 y LVBench, util para comparar variantes.
- Deporte y analisis de rendimiento: extraccion de clips y audio de momentos clave para generar informes descriptivos sobre acciones concretas en un partido o entrenamiento.

## Benchmarks y rendimiento

Datos publicados en la model card (comparacion con Qwen3-Omni-30B-A3B, el modelo base):

| Benchmark | Open-OmniAgent-30B-A3B | Qwen3-Omni-30B-A3B (base) | Delta |
|---|---|---|---|
| Media Omni-Video 5 benchmarks | 58,1% | 52,7% (inferido del +5,4 pp) | +5,4 pp |
| LVOmniBench | no disponible (valor absoluto) | no disponible | +12,2 pp |
| OmniVideoBench | no disponible (valor absoluto) | no disponible | +9,5 pp |
| Video-MME | 75,9% | 70,5% (inferido del +5,4 pp) | +5,4 pp |
| Video-MME v2 | 44,4% | 34,1% (inferido del +10,3 pp) | +10,3 pp |
| LVBench | 63,5% | 50,2% (inferido del +13,3 pp) | +13,3 pp |

Nota: los valores del modelo base se han derivado restando el delta indicado en la model card; no se publican de forma explicita. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 35,26 mil millones de parametros en safetensors ocupa unos 70,5 GB en precision de 16 bits; en cuantizaciones de 8 bits o 4 bits (no publicadas oficialmente) el peso se reduciria aproximadamente a la mitad o a un cuarto, respectivamente, aunque no hay confirmacion de soporte.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el checkpoint completo en 16 bits requiere GPUs de clase profesional con 80 GB (A100, H100) o multiples GPUs.
- Cabe en GPU de consumo: no disponible. El checkpoint en safetensors no cabe en una unica GPU de consumo de 24 GB sin cuantizacion, y no se documentan versiones GGUF.
- Opciones de despliegue: la model card indica servir el checkpoint con SGLang o vLLM siguiendo `docs/deployment.md` del repositorio Open-OmniCoach. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Video-MME) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open-OmniAgent-30B-A3B | 35,26B totales / ~3B activos | no disponible | 75,9% | Apache 2.0 | Hugging Face (63 descargas) |
| Qwen3-Omni-30B-A3B-Instruct (base) | 35,26B totales / ~3B activos | no disponible | 70,5% (derivado) | Apache 2.0 (segun modelo base) | Hugging Face |
| Otros agentes de video omni-modal | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye otros modelos comparables de la misma categoria. No se dispone de datos de alternativas como Qwen2.5-Omni, Video-LLaVA o similares en esta busqueda.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el modelo base Qwen3-Omni, puede arrastrar sesgos de sus datos de entrenamiento, pero no se especifican.
- Riesgo de alucinacion: no evaluado en la informacion disponible. El agente puede invocar herramientas y basarse en evidencia recuperada, lo que en principio reduce la alucinacion, pero no se publican metricas de fidelidad.
- Limitaciones de contexto e idioma: la longitud de contexto no se documenta y los idiomas soportados no estan disponibles. El modelo esta entrenado principalmente para tareas de video, por lo que su rendimiento en texto puro puede diferir del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-Omni-30B-A3B-Instruct y de los datos de entrenamiento (OmniCoach-240K) antes de desplegar en produccion.
- Dependencia del framework: el uso correcto requiere el chat template y las herramientas del framework Open-OmniCoach; no es un modelo autonomo sin ese entorno.
- Madurez: checkpoint con 63 descargas y 0 likes, publicado en noviembre de 2026, con recetas de RL (SEPO) y trayectorias anunciadas pero aun no publicadas. La validacion externa es limitada.
- Requisitos de infraestructura: el tamano del checkpoint (70,5 GB) exige hardware profesional; no hay versiones cuantizadas oficiales, lo que limita el despliegue en entornos con recursos modestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Open-OmniCoach/Open-OmniAgent-30B-A3B
- Paper (arXiv:2611.31891): https://arxiv.org/abs/2611.31891
- Repositorio GitHub (codigo y recetas de entrenamiento): https://github.com/Open-OmniCoach/omnicoach
- Issues y soporte: https://github.com/Open-OmniCoach/omnicoach/issues
- Pagina del proyecto: https://open-omnicoach.github.io
- Dataset OmniCoach-240K: https://huggingface.co/datasets/Open-OmniCoach/OmniCoach-240K
- Evaluation Kit (Video Agent EvalKit): https://github.com/Open-OmniCoach/video-agent-evalkit
- Documentacion de despliegue: https://github.com/Open-OmniCoach/omnicoach/blob/main/docs/deployment.md
- Coleccion de modelos y datos en Hugging Face: https://huggingface.co/collections/Open-OmniCoach/open-omnicoach-6b02b581ecac90284c6009d9
