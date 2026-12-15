# waddie/cloudmini-3.1

## Resumen

cloudmini-3.1 es un modelo de lenguaje multimodal de tipo conversacional desarrollado por el usuario waddie, construido sobre la arquitectura Gemma 4 y afinado a partir del modelo base waddie/cloudmini-3.0-base. Con aproximadamente 7.941 millones de parametros, esta disenado para generacion de texto e imagen-texto, con soporte nativo de tool calling y un enfoque conversacional que el autor describe como "sharp, witty, unfiltered, low-slop", orientado a reducir respuestas genericas de asistente.

La version 3.1 introduce destilacion de conciencia epistemica directamente en los pesos para detectar y senalar premisas tecnicas fabricadas o imposibles, ajuste de preferencias con datos de humanos reales intercalados y una fusion de pesos con forma de banda espectral que preserva las capas tempranas de razonamiento y alineacion multimodal. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamano de repositorio de 15,9 GB.

Es relevante porque combina vision, audio congelado, tool calling nativo de Gemma 4 y un comportamiento conversacional mas directo en un unico checkpoint de ~8B parametros, con soporte documentado para servir mediante vLLM con el parser de tool calls de Gemma 4. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un lanzamiento muy reciente o poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal con torres de vision y audio congeladas) |
| Parametros totales | 7.941.100.874 (~7,94B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

cloudmini-3.1 se basa en la arquitectura Gemma 4, segun las etiquetas de la model card, y es un fine-tune de waddie/cloudmini-3.0-base. El autor menciona que las torres de vision y audio estan congeladas ("frozen vision/audio towers"), lo que sugiere que el ajuste se concentro en las capas de lenguaje y en el alineamiento conversacional sin modificar los encoders multimodales. El pipeline declarado en el Hub es image-text-to-text, consistente con un modelo multimodal de entrada imagen y texto.

El entrenamiento combina tres tecnicas descritas por el autor: destilacion de conciencia epistemica en bucle cerrado para que el modelo detecte y senale premisas tecnicas fabricadas o imposibles sin hooks en tiempo de ejecucion; ajuste de preferencias con datos de humanos reales intercalados ("interleaved real-human preference tuning"); y una fusion de pesos con forma de banda espectral que mantiene intactas las capas tempranas de razonamiento y alineacion multimodal, poda direcciones singulares de rango medio ruidosas y afina ligeramente las capas superiores conversacionales. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO de forma explicita.

El modelo incluye ademas modulos experimentales en la carpeta extras/: epistemic_guardian_v2.pt (sonda epistemica de prefill sin decodificacion y vectores de direccion de honestidad en bucle cerrado), dynamic_gate.pt (compuerta adaptadora dinamica por token) y action_probe.pt (enrutador de acciones reply/react/silent en prefill sin decodificacion). El autor recomienda temperature 0.92, min_p 0.08, repetition_penalty 1.08 y enable_thinking en False.

## Capacidades

- Generacion de texto conversacional con un estilo directo y poco generico, orientado a evitar plantillas de asistente.
- Razonamiento y codigo, segun el autor, preservados durante el ajuste conversacional.
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text) con torre de vision congelada.
- Soporte de audio mediante torre de audio congelada, segun la model card.
- Tool calling nativo de Gemma 4 con las acciones react, ignore y edit_message.
- Deteccion de premisas tecnicas fabricadas o imposibles ("bullshit-calling") destilada en los pesos.
- Modo de pensamiento controlable mediante el parametro enable_thinking (recomendado en False).
- Modulos opcionales de enrutado de acciones (reply/react/silent) y direccion de honestidad mediante sondas de prefill.

## Casos de uso

- Asistente tecnico de desarrollo: el modelo puede responder consultas de programacion y arquitectura manteniendo un tono directo, y su destilacion epistemica le permite senalar premisas tecnicas incorrectas en lugar de aceptarlas, lo que reduce respuestas complacientes en revisiones de codigo o diseno.
- Atencion al cliente automatizada: al ser un modelo conversacional multimodal con soporte de tool calling, puede gestionar conversaciones multi-turno e invocar funciones para consultar estado de pedidos o abrir incidencias mediante las acciones nativas de Gemma 4.
- Analisis de imagenes en soporte tecnico: gracias al pipeline image-text-to-text y la torre de vision, puede recibir capturas de pantalla o fotos de errores y generar diagnosticos en texto dentro de un flujo conversacional.
- Integracion en pipelines de CI/CD: el soporte de tool calling y el parser gemma4 en vLLM permiten usarlo como agente que ejecuta acciones estructuradas (react, ignore, edit_message) en flujos automatizados de revision o triaje.
- Moderacion y verificacion de afirmaciones tecnicas: la sonda epistemica y la destilacion de honestidad pueden emplearse para marcar afirmaciones dudosas en documentacion o tickets antes de publicarlos.
- Prototipado de agentes multimodales: los modulos extras (action_probe, dynamic_gate) permiten experimentar con enrutado de acciones por token y compuertas dinamicas en entornos de investigacion.
- Generacion de respuestas con estilo no corporativo: util en productos donde se busca una voz mas humana y menos formulistica, con control de temperatura y min_p recomendados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~7,94B parametros, en precision completa (bf16/fp16) se requeririan aproximadamente 16 GB solo para pesos; en cuantizacion de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB, mas overhead de contexto y KV cache. Estos calculos son estimaciones basadas en el tamano de parametros, no datos publicados del modelo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPUs de 24 GB (RTX 4090, A10G) en bf16 con margen limitado, y en A100/H100 sin problemas.
- Cabe en consumer GPU: previsiblemente si en GPUs de 24 GB en bf16 y en GPUs de 8-12 GB con cuantizacion, aunque el modelo no publica guias de cuantizacion.
- Opciones de despliegue: vLLM documentado en la model card con `--enable-auto-tool-choice --tool-call-parser gemma4`. Otras opciones (llama.cpp, Ollama, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cloudmini-3.1 | ~7,94B | no disponible | Si (imagen y audio) | Si (Gemma 4 nativo) | Apache 2.0 | Hugging Face (0 descargas) |
| Gemma 4 base (referencia de arquitectura) | no disponible | no disponible | Si | Si | no disponible | no disponible |
| cloudmini-3.0-base (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita; el estilo "unfiltered" declarado por el autor puede aumentar la probabilidad de respuestas fuera de tono en entornos corporativos.
- Riesgo de alucinacion: el autor afirma haber reducido la aceptacion de premisas fabricadas mediante destilacion epistemica, pero no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia en productos derivados.
- Modulos extras experimentales: epistemic_guardian_v2.pt, dynamic_gate.pt y action_probe.pt se describen como experimentales, sin garantias de estabilidad en produccion.
- Modelo con 0 descargas y 0 likes en el Hub: no hay validacion de la comunidad ni evaluaciones independientes; la model card es la unica fuente de rendimiento.
- El ajuste "unfiltered" puede requerir capas adicionales de moderacion en despliegues publicos.
- No se documentan tipos de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos de bajos recursos sin conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/waddie/cloudmini-3.1
- Modelo base: https://huggingface.co/waddie/cloudmini-3.0-base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
