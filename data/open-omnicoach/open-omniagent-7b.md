# Open-OmniCoach/Open-OmniAgent-7B

## Resumen

Open-OmniAgent-7B es un agente de video omni-modal de percepcion activa desarrollado por Open-OmniCoach, un grupo de investigacion academica vinculado a la publicacion arXiv 2611.31891 ("Open-OmniCoach: Evidence-Enhanced Trajectory Learning for Omni Video Agents"). Se construye mediante fine-tuning del modelo base Qwen/Qwen2.5-Omni-7B y esta disenado especificamente para tareas de comprension de video que combinan senales visuales y auditivas, con capacidad de razonamiento multi-paso sobre la evidencia extraida.

El modelo se entrena con el framework Open-OmniCoach, que emplea el dataset OmniCoach-240K (trayectorias multi-span con reflexion) y una etapa de post-entrenamiento denominada SEPO (step-level credit RL). Su propuesta diferencial es el paradigma de "percepcion activa": el agente decide que fragmentos del video muestrear y como encadenar la evidencia audiovisual antes de responder, en lugar de procesar el video completo de forma pasiva.

Con 10.732 millones de parametros totales (heredados de la arquitectura Qwen2.5-Omni-7B) y un repositorio de 22,4 GB en safetensors, es relevante ahora porque demuestra que un modelo compacto de 7B puede superar a su base en benchmarks omni-video, manteniendo un despliegue viable en una unica GPU de 24-48 GB. La licencia Apache 2.0 facilita su adopcion comercial e investigadora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-Omni); agente de percepcion activa con razonamiento multi-paso |
| Parametros totales | 10.732.225.440 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se menciona despliegue via vLLM / SGLang) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Open-OmniAgent-7B parte de Qwen2.5-Omni-7B, un modelo multimodal que procesa texto, imagen, audio y video. Sobre esa base, Open-OmniCoach introduce un paradigma de agente de video con percepcion activa: el modelo genera trayectorias de razonamiento que seleccionan multiples spans (fragmentos) del video, extraen evidencia audiovisual y reflexionan sobre ella antes de emitir una respuesta. El entrenamiento combina datos del dataset OmniCoach-240K, compuesto por trayectorias multi-span con reflexion, y una etapa de post-entrenamiento llamada SEPO (step-level credit reinforcement learning), que asigna credito a nivel de paso para optimizar las decisiones de muestreo y razonamiento del agente.

La model card indica que el pipeline completo de SFT y RL, asi como la receta detallada de SEPO y 17,4K trayectorias de recuperacion por reflexion, se publicaran proximamente en el repositorio GitHub. En el momento de redactar esta ficha, solo los pesos del checkpoint y la plantilla de chat del agente estan publicamente disponibles; los scripts de servicio y las configuraciones de evaluacion residen en el repositorio Open-OmniCoach/omnicoach. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplico RLHF o DPO adicionales.

## Capacidades

- Comprension de video omni-modal: procesa simultaneamente pistas visuales y auditivas para responder preguntas sobre contenido de video.
- Percepcion activa: selecciona y muestrea fragmentos (spans) relevantes del video en lugar de procesar el flujo completo de forma pasiva.
- Razonamiento multi-paso con reflexion: encadena evidencia extraida de varios fragmentos y reflexiona sobre ella antes de responder.
- Generacion de texto y respuesta a preguntas (VQA) sobre video y audio.
- Procesamiento de audio y habla integrado (heredado de Qwen2.5-Omni).
- Capacidad de agente conversacional multi-turno con plantilla de chat especifica para el agente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible; la model card menciona trayectorias con reflexion, pero no detalla etiquetas think.

## Casos de uso

- Analisis de videos largos de vigilancia o monitorizacion: el agente muestrea spans relevantes y razona sobre evidencia audiovisual para detectar eventos concretos, aprovechando su capacidad de percepcion activa en lugar de procesar el video completo.
- Asistencia a personas con discapacidad visual: descripcion y respuesta a preguntas sobre contenido audiovisual en tiempo real, combinando pistas de audio y video.
- Moderacion de contenido audiovisual: identificacion de escenas o fragmentos problematicos mediante muestreo dirigido y razonamiento multi-paso sobre la evidencia.
- Analisis de reuniones y clases grabadas: extraccion de conclusiones, resumenes y respuestas a preguntas combinando la pista de audio (habla) y la visual (presentaciones, pizarra).
- Investigacion en agentes de video: banco de pruebas reproducible para estudiar percepcion activa, ya que el repositorio incluye recetas de SFT/RL y un Evaluation Kit (Video Agent EvalKit).
- Evaluacion comparativa de modelos omni-video: uso del checkpoint como referencia en benchmarks como Video-MME, LongVideoBench, LVBench, OmniVideoBench, Daily-Omni y LVOmniBench.
- Despliegue en produccion con recursos limitados: servicio en una unica GPU de 24-48 GB mediante vLLM o SGLang para tareas de comprension de video en tiempo casi real.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparacion con el modelo base Qwen2.5-Omni-7B):

| Benchmark | Open-OmniAgent-7B | Mejora vs. Qwen2.5-Omni-7B |
|---|---|---|
| Media Omni-Video 5 benchmarks | 51,3 % | +6,3 pp |
| OmniVideoBench | no disponible (valor absoluto) | +11,1 pp |
| Daily-Omni | no disponible (valor absoluto) | +8,1 pp |
| LVOmniBench | no disponible (valor absoluto) | +5,8 pp |
| Video-MME | 67,9 % | +3,6 pp |
| LongVideoBench | 57,1 % | +3,3 pp |
| LVBench | 51,7 % | +8,7 pp |

No se han publicado en la informacion disponible los valores absolutos de OmniVideoBench, Daily-Omni ni LVOmniBench, solo las diferencias respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que el modelo funciona comodamente en una unica GPU de 24-48 GB; los pesos en safetensors ocupan 22,4 GB, por lo que en BF16 se requiere al menos ~24 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S, RTX 4090 (24 GB) y RTX A6000 (48 GB).
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16 ajustado o con cuantizacion; no se detallan recetas de cuantizacion especificas.
- Opciones de despliegue: vLLM y SGLang (segun la model card); no se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open-OmniAgent-7B | 10,73 B | no disponible | Media Omni-Video 5: 51,3 %; Video-MME 67,9 %; LVBench 51,7 % | Apache 2.0 | Pesos en HF; recetas en GitHub |
| Qwen2.5-Omni-7B (base) | ~7 B (nominal) | no disponible | Media Omni-Video 5: 45,0 % (inferido de +6,3 pp); Video-MME 64,3 % (inferido); LVBench 43,0 % (inferido) | Apache 2.0 | Pesos en HF |
| Otros agentes omni-video de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

Los valores del modelo base se infieren de las diferencias porcentuales publicadas en la model card; no se han verificado de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al heredar de Qwen2.5-Omni-7B, puede arrastrar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: inherente a los modelos generativos; el paradigma de percepcion activa mitiga parcialmente el riesgo al fundamentar la respuesta en evidencia muestreada, pero no lo elimina.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados; la model card no los detalla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Omni-7B y de los datasets empleados.
- Madurez del ecosistema: en el momento de la publicacion solo estan disponibles los pesos y la plantilla de chat; los scripts de servicio, la receta SEPO completa y las 17,4K trayectorias de reflexion estan marcados como "proximamente".
- Dependencia de infraestructura: el despliegue recomendado requiere vLLM o SGLang; no se confirma soporte para otros runners.
- Adopcion limitada: 83 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Open-OmniCoach/Open-OmniAgent-7B
- Paper (arXiv): https://arxiv.org/abs/2611.31891
- Repositorio GitHub: https://github.com/Open-OmniCoach/omnicoach
- Issues / soporte: https://github.com/Open-OmniCoach/omnicoach/issues
- Pagina del proyecto: https://open-omnicoach.github.io
- Dataset OmniCoach-240K: https://huggingface.co/datasets/Open-OmniCoach/OmniCoach-240K
- Evaluation Kit (Video Agent EvalKit): https://github.com/Open-OmniCoach/video-agent-evalkit
- Coleccion HF: https://huggingface.co/collections/Open-OmniCoach/open-omnicoach-6b02b581ecac90284c6009d9
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
