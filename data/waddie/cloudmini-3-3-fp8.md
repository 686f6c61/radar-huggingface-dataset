# waddie/cloudmini-3.3-FP8

## Resumen

cloudmini-3.3-FP8 es una cuantizacion dinamica en FP8 (`FP8_DYNAMIC` mediante `compressed-tensors`) del modelo waddie/cloudmini-3.3, desarrollado por el usuario waddie. Se trata de un modelo multimodal de tipo image-text-to-text orientado a conversaciones multi-turno y entornos de chat grupal, con soporte de tool calling y capacidades de vision ancladas al contexto de la conversacion. El modelo base pertenece a la familia cloudmini-3.x y se distribuye bajo licencia Gemma.

La cuantizacion afecta a 258 capas lineales del bloque del modelo de lenguaje, con el objetivo de servir el modelo en GPUs de 24 GB (L4, L40S, H100) manteniendo compatibilidad directa con el drafter `waddie/cloudmini-3.x-drafter` para decodificacion especulativa. El repositorio ocupa 12,0 GB y los metadatos del Hub indican 7.941.100.874 parametros totales en los pesos.

La version 3.3 introduce mejoras sustanciales respecto a 3.2 en coherencia multi-turno (10/12 frente a 9/12), auto-reacciones calibradas (15/16 frente a 12/16), auto-edicion de mensajes (11/18 frente a 0/18) y vision anclada en chat grupal (9/12 frente a 5/12), segun los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); familia gemma4 segun tags |
| Parametros totales | 7.941.100.874 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (`FP8_DYNAMIC`, `compressed-tensors`) sobre 258 capas lineales del bloque de lenguaje |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo image-text-to-text, etiquetado en el Hub como `gemma4` y derivado de `waddie/cloudmini-3.2`. La cuantizacion FP8 dinamica se aplica a 258 capas lineales del bloque de lenguaje mediante `compressed-tensors`, lo que reduce el peso en memoria para servir en GPUs de 24 GB. El pipeline declarado es `image-text-to-text`, con soporte de conversacion y tool calling.

El autor indica que la version 3.3 se entreno sobre conversaciones de 6 a 12 turnos con cambios de tema, recuperacion de historiales anomalos y recuerdo del primer turno. Tambien se entrenaron turnos multimodales con imagenes dentro de lineas temporales `[+Xs] [mK]`, con herramientas activas e historial distractor. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona compatibilidad drop-in con el drafter `waddie/cloudmini-3.x-drafter`, lo que sugiere soporte de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con coherencia en conversaciones de 6 a 12 turnos.
- Recuerdo del primer turno y recuperacion ante historiales anomalos o cambios de tema.
- Tool calling y function calling, con cero herramientas malformadas segun los datos del autor.
- Vision multimodal anclada al contexto de chat grupal, con conservacion de OCR.
- Auto-reacciones calibradas sobre mensajes propios (`react` con `message_id="self"`).
- Auto-edicion de mensajes propios (`edit_message` con `message_id="self"`) para correcciones tipograficas y ajustes de contenido.
- Gestion de conversaciones paralelas: capacidad de ignorar conversaciones laterales (16/16 en el benchmark del autor).
- Detencion terminal (`ignore`) en 12/12 segun el benchmark del autor.
- Modo thinking desactivado por recomendacion del autor (`enable_thinking=False`).

## Casos de uso

- Chat grupal multiusuario: el modelo esta entrenado para seguir lineas temporales con multiples participantes, ignorar conversaciones laterales y mantener el hilo principal, lo que lo hace adecuado para asistentes integrados en grupos de mensajeria.
- Atencion al cliente multi-turno: la mejora en coherencia multi-turno y recuperacion de cambios de tema permite gestionar conversaciones largas sin perder el contexto del primer turno.
- Moderacion y correccion de mensajes propios: la capacidad de auto-edicion (`edit_message`) permite corregir erratas o reformular mensajes generados por el propio asistente antes de enviarlos.
- Analisis de imagenes en conversaciones: el soporte de vision anclada con OCR permite extraer texto de capturas o documentos compartidos en un chat y responder en el mismo hilo.
- Agentes con tool calling: la ausencia de herramientas malformadas en los benchmarks del autor y el soporte de function calling permiten integrarlo en pipelines de agentes que invocan APIs externas.
- Servicio en GPUs de 24 GB: la cuantizacion FP8 dinamica y la compatibilidad con el drafter permiten desplegar el modelo en L4, L40S o H100 con decodificacion especulativa para reducir latencia.
- Asistentes con reacciones sociales: la capacidad de emitir reacciones calibradas (`[+1s]` / `[+2s]`) encaja en aplicaciones de mensajeria que requieren respuestas sociales ademas de texto.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparativa 3.2 frente a 3.3):

| Metrica | 3.2 | 3.3 |
|---|---|---|
| Held-out IQ PPL (menor es mejor) | 4.303 | 3.855 |
| Held-out multi-turn anti-degradation | 9/12 | 10/12 |
| Held-out self-skull (`self`, `💀`) | 12/16 | 15/16 |
| Held-out `edit_message("self")` | 0/18 | 11/18 |
| Held-out multimodal grounded vision | 5/12 | 9/12 |
| Terminal stop (`ignore`) | 6/12 | 12/12 |
| Side convo ignore | 2/16 | 16/16 |
| Malformed tools | 0 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 12,0 GB en FP8, por lo que la inferencia requiere aproximadamente 12-14 GB de VRAM para los pesos, mas overhead de contexto y activaciones.
- GPU recomendadas por el autor: L4, L40S y H100, todas con 24 GB o mas.
- Cabe en GPU consumer de 24 GB (por ejemplo, RTX 4090) segun el objetivo declarado de servir en GPUs de 24 GB.
- Opciones de despliegue: no se especifican en la informacion disponible; el formato safetensors con `compressed-tensors` es compatible con servidores de inferencia que soporten FP8 dinamico.
- Latencia y throughput: no disponibles. El autor menciona compatibilidad con el drafter `waddie/cloudmini-3.x-drafter` para decodificacion especulativa, lo que puede reducir latencia.
- Sampling recomendado por el autor: `temperature=0.75`, `top_p=0.95`, `top_k=64`, `min_p=0.07`, `repetition_penalty=1.08`, `enable_thinking=False`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| waddie/cloudmini-3.3-FP8 | 7.941.100.874 | no disponible | gemma | safetensors (FP8) | Cuantizacion FP8 dinamica de cloudmini-3.3 |
| waddie/cloudmini-3.2 | no disponible | no disponible | gemma | no disponible | Modelo base de la version anterior; peor en multi-turno, auto-edicion y vision |
| waddie/cloudmini-3.3 | no disponible | no disponible | gemma | no disponible | Version sin cuantizar del mismo modelo |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el PPL held-out de 3.855 indica una perplejidad relativamente alta en el conjunto de evaluacion del autor.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: licencia Gemma, con las condiciones de uso asociadas a dicha licencia; es necesario revisar los terminos antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion externa.
- Los benchmarks publicados son internos del autor (sealed benchmark summary) y no han sido verificados por terceros.
- La cuantizacion FP8 puede introducir degradacion respecto al modelo sin cuantizar; no se proporcionan metricas comparativas entre cloudmini-3.3 y cloudmini-3.3-FP8.
- El modo thinking se recomienda desactivado; su comportamiento si se activa no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/waddie/cloudmini-3.3-FP8
- Modelo base: https://huggingface.co/waddie/cloudmini-3.2
- Drafter compatible: `waddie/cloudmini-3.x-drafter` (referenciado en la model card; sin URL directa en la informacion disponible)
