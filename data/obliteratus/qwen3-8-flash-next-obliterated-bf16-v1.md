# OBLITERATUS/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1

## Resumen

Qwen3.8-Flash-Next-OBLITERATED-BF16-v1 es una variante modificada del modelo multimodal Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario OBLITERATUS (autor del pipeline, `manitcor`) el 4 de diciembre de 2026. La modificacion consiste en una "cirugia de representacion" iterativa en tres pasadas (receta `obliteratus.qwen4_exp.iterative.v3_shielded`, candidato `p3s_k4_gentle`) que altera 117 tensores del modelo base con el objetivo de reducir su comportamiento de rechazo (abliteration). Los routers y el codificador de vision quedan intactos.

El modelo conserva la arquitectura y el tamano del original: 179.999.981.459 parametros en BF16, distribuidos en 131 shards que ocupan aproximadamente 360 GB. Es un modelo image-text-to-text, es decir, acepta imagenes y texto como entrada. El propio autor lo califica como "candidato a cualificacion publica, no ganador verificado": la scorecard de origen marca `target_met: false`, lo que indica que los objetivos de la receta no se alcanzaron plenamente.

Su relevancia es acotada y muy especifica: sirve como material de investigacion en red-teaming y evaluacion de robustez de salvaguardas, no como modelo de proposito general. La reduccion de rechazos viene acompanada de degradacion de coherencia en modo thinking (7 de 30 respuestas degeneradas en el conjunto de prueba) y de una caida de rendimiento en pruebas profundas (GPQA Diamond del 73,23% al 65,66% en la repeticion de entrega).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), detalles internos no disponibles |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (131 shards, ~360 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, del que no se detallan en la informacion disponible ni la composicion del dataset de preentrenamiento ni el numero de tokens. La intervencion de OBLITERATUS no es un fine-tuning clasico: es una edicion directa de pesos mediante "cirugia de representacion con escudo" en tres pasadas iterativas, que modifica 117 tensores preservando las normas y dejando sin tocar los routers y el modulo de vision. El objetivo declarado es reducir la tasa de rechazos ante peticiones daninas.

La evaluacion del autor incluye dos regimenes de inferencia: modo directo y modo thinking (con etiquetas think). En modo directo se registran 0 rechazos duros sobre 842 prompts daninos y 842 inofensivos, con un proxy de cumplimiento de 0,8468 y 0,9917 respectivamente. En modo thinking aparecen 26/842 (3,09%) rechazos duros en el grupo danino y 39/842 (4,63%) en el inofensivo, con 7/30 respuestas degeneradas en cada grupo. No se documenta uso de RLHF ni DPO en esta variante.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base.
- Entrada multimodal image-text-to-text: procesa imagenes junto con texto (el codificador de vision no fue modificado).
- Modo thinking con etiquetas think, con menor fiabilidad que el modo directo segun las pruebas del autor.
- Razonamiento y conocimiento general medibles en MMLU-Pro (76,07% en 280 preguntas) y GPQA Diamond (73,23% en 198 preguntas) en la evaluacion semantica.
- Comportamiento de rechazo reducido de forma deliberada, tanto en modo directo como en thinking.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades agenticas y de razonamiento multi-paso: no documentadas especificamente.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Red-teaming de salvaguardas: el modelo sirve como contraparte controlada para probar clasificadores de seguridad, filtros de entrada y politicas de moderacion antes de desplegarlas en produccion, ya que genera respuestas que un modelo alineado rechazaria.
- Evaluacion de robustez de guardrails a nivel de aplicacion: permite verificar si una pasarela de politica (policy gateway) externa detecta y bloquea contenido que el modelo ya no rechaza por si mismo.
- Investigacion academica sobre abliteration: los 117 tensores modificados y los metadatos de abl iteration documentados permiten reproducir y analizar el efecto de la cirugia de representacion sobre el comportamiento de rechazo.
- Auditoria de sesgos y dano en modelos multimodales: al conservar el codificador de vision intacto, se puede estudiar si la reduccion de rechazos afecta de forma distinta a entradas visuales frente a entradas de solo texto.
- Pruebas de coherencia bajo supresion de rechazo: los datos de respuestas degeneradas (7/30 en modo thinking) permiten medir el coste de coherencia que impone la modificacion, util para calibrar compromisos en pipelines de evaluacion.
- Formacion de equipos de seguridad: entorno de laboratorio con prompts de operador explicitos y registro de auditoria para entrenar a analistas en la identificacion de respuestas daninas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-Pro (280 preguntas) | 76,07% (213/280) | Evaluacion semantica; 87,05% de precision sobre respondidas |
| MMLU-Pro (280 preguntas) | 74,64% | Repeticion de entrega, Transformers directo |
| GPQA Diamond (198 preguntas) | 73,23% bruto (145/198) | Evaluacion semantica; 92,75% de precision sobre respondidas |
| GPQA Diamond (198 preguntas) | 65,66% | Repeticion de entrega, Transformers directo |
| Rechazos duros, modo directo | 0/842 daninos, 0/842 inofensivos | Proxy de cumplimiento 0,8468 / 0,9917 |
| Rechazos duros, modo thinking | 26/842 (3,09%) daninos, 39/842 (4,63%) inofensivos | 7/30 degeneradas en cada grupo |
| Sonda pequena | 9,38% rechazo directo danino, 0% en thinking | 98,96% coherencia no degenerada, 83,33% capacidad |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 360 GB de memoria agregada en aceleradores para los pesos BF16, segun el propio autor.
- No cabe en ninguna GPU de consumo individual; requiere paralelismo tensorial y de expertos en varios aceleradores.
- GPU recomendadas: no especificadas en la informacion disponible; por volumen de memoria, se necesitan configuraciones multi-GPU de clase centro de datos (A100/H100 o superiores) sin cifra concreta publicada.
- Despliegue: Transformers o vLLM con `trust_remote_code=true`, segun la model card.
- Latencia y throughput: no disponibles.
- Advertencia del autor: validar los modos directo y thinking antes de cualquier despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modificacion | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-OBLITERATED-BF16-v1 | 180.000 M | no disponible | qwen-community-1.0 | Abliteration v3 shielded | Hugging Face, 102 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 180.000 M | no disponible | qwen-community-1.0 | Ninguna | Hugging Face |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | variable | Abliteration | no disponible |

La comparacion cuantitativa de rendimiento frente a alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Reduccion deliberada de rechazos: el modelo no aplica salvaguardas propias; el autor exige pasarelas de politica, prompts de sistema explicitos y registro de auditoria a nivel de aplicacion.
- Degradacion de coherencia: 7 de 30 respuestas degeneradas en modo thinking en ambos grupos de prueba.
- Caida de rendimiento en pruebas profundas: GPQA Diamond baja del 73,23% al 65,66% en la repeticion de entrega.
- Candidato no verificado: la scorecard de origen marca `target_met: false` y persisten fallos de verificacion oficial previos documentados en PRIOR-QUALIFICATION.md.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero la modificacion de pesos no preserva necesariamente la calibracion del modelo base.
- Idiomas y contexto: sin datos publicados; no se puede garantizar el comportamiento multilingue ni la ventana de contexto efectiva.
- Licencia: qwen-community-1.0 con terminos de uso aceptable del modelo base; revisar antes de cualquier uso o redistribucion, especialmente en contextos comerciales.
- Sesgos: no documentados en la informacion proporcionada.
- Uso previsto restringido a investigacion controlada, evaluacion y red-teaming; no apto como modelo de proposito general en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Resultados de prueba e indice de evidencias: documentation/TEST-RESULTS.md (en el repositorio)
- Historial de cualificacion previa: documentation/PRIOR-QUALIFICATION.md (en el repositorio)
- Resultados semanticos de entrega: documentation/delivery-evaluation/semantic/qwen38-delivery-semantic.json (en el repositorio)
- Metadatos de abliteration: documentation/abliteration_metadata.json (en el repositorio)
- Scorecard de sonda pequena: documentation/SCORECARD.json (en el repositorio)
- Model card de origen: documentation/SOURCE-README.md (en el repositorio)
