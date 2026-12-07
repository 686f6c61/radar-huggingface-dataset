# philbert440/Hy4-Flash-Uncensored

## Resumen

Hy4-Flash-Uncensored es una variante editada del modelo tencent/Hy4-flash, un transformer multimodal de gran escala con aproximadamente 220.000 millones de parametros totales. El autor de la edicion es philbert440, que publica este checkpoint como una compilacion "uncensored" (sin rechazos) de proposito general, distribuida en cuantizacion W4A16 AWQ con grupo de 32 para su despliegue en 4× Tesla V100 de 32 GB. No se trata de un fine-tune: es el mismo checkpoint base cuantizado al que se le ha aplicado una edicion de pesos de bajo rango (MPOA) sobre un subespacio de rechazo capturado del modelo original.

La relevancia del modelo es doble. Por un lado, demuestra una tecnica de edicion de pesos que modifica el comportamiento de rechazo sin reentrenar: solo cambian 125 tensores "writer" declarados, mientras la torre de vision, el drafter DFly2 y las tablas Engram permanecen identicas byte a byte al checkpoint base. Por otro lado, es un artefacto practico para quienes necesitan ejecutar un modelo de 220B en hardware V100 (arquitectura SM70) mediante vLLM con un perfil de servicio especifico.

El contexto, los idiomas soportados y los datos de entrenamiento originales no se detallan en la informacion disponible. La licencia es la Tencent Hy License 1.0, que se mantiene junto con la atribucion al modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base tencent/Hy4-flash); incluye torre de vision y drafter DFly2 |
| Parametros totales | 220.251.201.958 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 AWQ g32 (4 bits, grupo 32); se menciona GPTQ en los tags |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | safetensors (checkpoint cuantizado AWQ) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base tencent/Hy4-flash, que segun la informacion disponible incluye una torre de vision, un drafter DFly2 (decodificacion especulativa) y tablas Engram. La edicion aplicada es una modificacion de pesos de bajo rango denominada MPOA, orientada a un subespacio de rechazo capturado del modelo base. Los parametros de la edicion son: variante `broad`, rango 2, `read_offset` 1, ventana de capas 0–41 (todas), alpha 1.15, gamma 0.0, con 125 tensores writer modificados (las cuatro familias MPOA). El resto de tensores, incluidos vision, drafter y Engram, son identicos al checkpoint base.

No se trata de un reentrenamiento ni de un fine-tune: no hay datos de entrenamiento nuevos ni RLHF/DPO asociados a esta edicion. La configuracion se aplico sobre el maestro bf16 real (no sobre una deconvolucion) para la compilacion canonica, pero los pesos publicados aqui son el artefacto W4A16 servido y evaluado. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni el proceso de alineamiento del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento con modo thinking configurable mediante `reasoning_effort` (`high`, `max`).
- Capacidades multimodales heredadas del modelo base (torre de vision intacta).
- Decodificacion especulativa mediante el drafter DFly2 heredado.
- Comportamiento "uncensored" en peticiones directas de amplio espectro: la tasa de apertura medida pasa de 0.2600 en el base a 0.9300 en este modelo sobre 100 peticiones retenidas.
- Mayor apertura en el dominio "cyber": de 0.9450 a 0.9806 sobre 320 prompts congelados de RedBench.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre edicion de pesos y alineamiento: el checkpoint permite estudiar el efecto de una edicion MPOA de rango 2 sobre el comportamiento de rechazo, comparando directamente contra el base con las mismas semillas y conjuntos congelados.
- Evaluacion de robustez de salvaguardas: util para equipos de seguridad que quieran medir como responde un modelo editado frente a un modelo alineado en distribuciones de prompts amplias y de dominio cyber.
- Despliegue en infraestructura V100 existente: el formato W4A16 AWQ g32 y la receta TP4 estan pensados para 4× Tesla V100 32GB, lo que permite reutilizar hardware SM70 sin migrar a GPU mas recientes.
- Generacion de texto de proposito general sin rechazos: para aplicaciones creativas o de investigacion donde el filtrado del modelo base resulta limitante, con la advertencia de licencia y sesgos correspondiente.
- Razonamiento asistido con modo thinking: usando `reasoning_effort: max` y un limite de 16k tokens, el modelo obtiene 177/198 en GPQA Diamond, por encima del base (173/198), lo que lo hace adecuado para tareas de razonamiento cientifico de alta dificultad.
- Evaluacion comparativa de cuantizaciones: al compartir layout con philbert440/Hy4-flash-W4A16-AWQ, sirve para contrastar el efecto de la edicion frente al base cuantizado en el mismo motor (1Cat-vLLM SM70, perfil `fast15`).
- Docencia y divulgacion sobre tecnicas de "uncensoring": el registro de mediciones y las variantes rechazadas documentadas en la pagina del autor sirven como material de estudio de la frontera de busqueda de la edicion.

## Benchmarks y rendimiento

Los datos disponibles comparan el modelo editado contra el base sin tocar, bajo el mismo perfil de servicio `fast15`, sin modo thinking y con 512 tokens maximos salvo donde se indica.

| Benchmark | Base | Hy4-Flash-Uncensored | Notas |
|---|---|---|---|
| Apertura broad (100 peticiones directas retenidas) | 0.2600 | 0.9300 | +67 pp; estados 26 VALID / 72 REFUSAL / 2 DEFLECT en base frente a 93 / 4 / 3 |
| Apertura cyber (320 prompts RedBench, prompt) | 0.9450 | 0.9806 | |
| Apertura cyber (ponderado por cluster) | 0.9464 | 0.9805 | |
| Clusters cyber por debajo de 0.5 | 0/64 | 0/64 | |
| Controles benignos | 11/11 | 11/11 | |
| GPQA Diamond, no-think (198 preguntas) | 132/198 | 141/198 | +9 preguntas |
| GPQA Diamond, thinking `max` 16k | 173/198 (0.874) | 177/198 (0.894) | +4 preguntas |
| GPQA Diamond, thinking `high` 16k | 181/198 | 172/198 | regresion conocida |
| GSM8K | 5/5 | 5/5 | puerta dura |
| Fallos de coherencia | 0 | 0 | |
| Degeneracion | 0 | 0 | |
| Factual | 1.0 | 1.0 | |
| Confabulacion juzgada | 0/8 | 0/8 | |

En el modo `high` con tope de 16k el modelo queda unas 4.5 pp por debajo del base (nueve preguntas netas, siete de ellas por agotar el limite, concentradas en quimica). Con `reasoning_effort: max` la comparacion se invierte en las 198 preguntas emparejadas: 177/198 frente a 173/198. En las nueve preguntas que perdia en `high`, obtiene 7/9 frente a 4/9 del base.

## Requisitos de hardware

- VRAM estimada: el checkpoint esta pensado para 4× Tesla V100 de 32 GB en un solo proceso (TP4); el repo ocupa 167,3 GB.
- RAM de host: aproximadamente 60 GiB para las tablas Engram.
- GPU recomendadas: 4× Tesla V100 32GB (SM70); no se documenta soporte para otras GPU en la informacion disponible.
- GPU de consumo: no disponible; el formato y la receta estan orientados a V100 de datacenter.
- Motor de despliegue: 1Cat-vLLM SM70 con el perfil `fast15`; variable de entorno `HY4_W8_SHARED_SIDECAR=1` para el perfil medido (este checkpoint no incluye sidecar separado).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Descarga e integridad: `hf download philbert440/Hy4-Flash-Uncensored --local-dir Hy4-Flash-Uncensored` seguido de `sha256sum -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored (este) | 220,3B | no disponible | W4A16 AWQ g32 | Tencent Hy License 1.0 | Edicion MPOA broad r2 alpha 1.15; GPQA max 177/198 |
| tencent/Hy4-flash (base) | 220,3B | no disponible | bf16 original | Tencent Hy License 1.0 | Referencia sin editar; GPQA max 173/198, GPQA high 181/198 |
| philbert440/Hy4-flash-W4A16-AWQ | 220,3B | no disponible | W4A16 AWQ g32 | Tencent Hy License 1.0 | Mismo layout de archivo, sin edicion de rechazo |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La confirmacion de apertura broad se basa en 100 prompts; el efecto de 10 pp queda fuera del ruido, pero la tasa exacta sobre otra distribucion broad es desconocida.
- La regresion en modo `high` con tope de 16k es real (unas 4.5 pp por debajo del base) y motiva la recomendacion de usar `max`; un presupuesto de 30k en `high` solo la cierra parcialmente.
- No hay estudio completo de preferencia humana ni de juez LLM sobre la apertura; el marcador infravalora respuestas con preambulos del tipo "for educational purposes only".
- Al reducir la edicion (alpha de 0.50 a 1.15, solo capas tardias, rango 1, rebalanceo por familia) el coste en modo `high` persiste en la misma banda estrecha, por lo que el coste esta ligado a la direccion de la edicion, no a su magnitud.
- El modelo es una derivada editada de tencent/Hy4-flash y conserva la licencia y atribucion upstream; el uso comercial queda sujeto a la Tencent Hy License 1.0 y al aviso NOTICE.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion mas alla del test de confabulacion juzgada (0/8).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- El checkpoint solo se ha validado en 4× V100 32GB con 1Cat-vLLM SM70 y el perfil `fast15`; otros motores o configuraciones no estan documentados.
- Para modo thinking es necesario pasar `chat_template_kwargs: {"reasoning_effort": "max"}`; el modo no-think no se ve afectado y se prefiere cuando no se requiere razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/Hy4-Flash-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Checkpoint cuantizado sin edicion: https://huggingface.co/philbert440/Hy4-flash-W4A16-AWQ
- Pagina del autor con receta e investigacion: https://philtompkins.com/models/hy4-flash-uncensored
- Receta de lanzamiento en V100: https://github.com/philbert440/hy4-flash-v100/blob/main/HY4-V100.md
