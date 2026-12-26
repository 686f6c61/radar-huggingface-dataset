# zenlm/zen-guard-8b

## Resumen
Zen Guard (Safety Classifier) es un clasificador de seguridad y moderacion de contenido de pesos abiertos, identificado en el Hub como `zenlm/zen-guard-8b`. Lo desarrollan conjuntamente Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite de especialistas Zen LM. Su proposito es actuar como guardrail antes y despues de la generacion de texto: detectar contenido que viola politicas y filtrar tanto entradas de usuario como salidas de otros modelos.

Aunque se publica con pipeline `text-generation`, la model card lo describe explicitamente como un clasificador de moderacion (`text-classification`, etiquetas `safety`, `moderation`, `content-classification`). Los metadatos del Hub declaran 5.779.996.672 parametros de pesos completos, es decir, un modelo denso de escala 8B, con 11,6 GB de repositorio y pesos en safetensors compatibles con transformers.

Su relevancia actual radica en que ofrece un guardrail con licencia Apache-2.0, sin restricciones de uso comercial, para despliegues que necesitan moderacion propia sin depender de API de terceros. La model card indica que forma parte de una familia junto a Zen Guard, Zen Guard Gen y Zen Guard Stream, orientada a moderacion en pre y post-generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Granite (etiqueta `granite` del Hub; detalles no disponibles) |
| Parametros totales | 5.779.996.672 (~8B segun metadatos del Hub) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin versiones GGUF documentadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un transformer denso del orden de 5,78 mil millones de parametros, asociado en el Hub a la familia Granite. La model card no proporciona detalle sobre numero de capas, dimensiones de atencion, tipo de atencion (MHA/GQA), funcion de activacion ni tokenizador empleado. Tampoco se documenta si el modelo usa cabezas especificas de clasificacion o informa de la etiqueta mediante generacion de texto, aunque la model card emplea la carga generica `AutoModelForCausalLM`.

No hay informacion publicada en la informacion proporcionada sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO, SFT) ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La documentacion se limita a la descripcion funcional como clasificador de politicas y a la organizacion del proyecto.

## Capacidades
- Clasificacion de contenido seguro/no seguro y de politicas de moderacion.
- Guardrail de pre-generacion: analisis de prompts de entrada antes de pasar a un LLM.
- Guardrail de post-generacion: evaluacion de respuestas generadas antes de mostrarlas al usuario.
- Deteccion de contenido politicamente sensible, abusivo, dañino o inapropiado (segun la finalidad declarada de safety/moderation).
- Compatibilidad con la libreria transformers y con `endpoints_compatible` segun las etiquetas del Hub.
- Soporte de idioma limitado al ingles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio.

## Casos de uso
- Moderacion de chat en linea: insertar Zen Guard como filtro en la entrada y la salida de un asistente conversacional para bloquear prompts maliciosos y respuestas inapropiadas antes de llegar al usuario final.
- Guardrail en pipelines RAG: evaluar documentos recuperados y respuestas sintetizadas para evitar que el modelo generador filtre contenido no seguro o inapropiado.
- Filtrado de UGC en plataformas: clasificar comentarios, titulos y descripciones generadas por usuarios antes de su publicacion en foros o redes sociales.
- Conformidad y auditoria: registrar decisiones de moderacion para justificar bloqueos ante revisiones regulatorias o equipos de confianza y seguridad.
- Contenido para colectivos sensibles: proteger aplicaciones educativas o infantiles filtrando tanto entradas como salidas del modelo generador.
- Pipeline de moderacion por lotes: clasificar grandes volumenes de texto de forma offline antes de alimentar un corpus a un modelo generador, aprovechando pesos Apache-2.0 y despliegue self-hosted.
- Cortafuegos entre multiples LLM: situar Zen Guard como capa intermedia entre agentes o entre el modelo generador y sistemas downstream para limitar la difusion de contenido no conforme.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en bf16/fp16: en torno a 12-14 GB para pesos mas activaciones y overhead de inferencia en funcion de la longitud de contexto (no disponible el contexto oficial).
- VRAM estimada en int8: aprox. 6-8 GB; en int4: aprox. 4-6 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas para produccion: A100, H100, L40S o similares con al menos 16 GB de VRAM.
- Consumo en GPU: cabe en tarjetas de consumo como RTX 4090 (24 GB) en bf16 y en RTX 3090 (24 GB); con cuantizacion cabria en gamas de 8-12 GB, pero sin conversiones oficiales documentadas.
- Opciones de despliegue: transformers (metodo documentado en la model card), y potencialmente vLLM, TGI o llama.cpp si se realizan conversiones, aunque no hay compatibilidades oficialmente declaradas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de parametros detallados de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Se puede indicar a nivel estructural:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zenlm/zen-guard-8b | ~5,78B | no disponible | Apache-2.0 | Clasificador de seguridad, solo ingles |
| zenlm/zen-guard | no disponible | no disponible | Apache-2.0 (segun familia) | Variante de la misma familia |
| zenlm/zen-guard-gen | no disponible | no disponible | no disponible | Variante de la misma familia |
| zenlm/zen-guard-stream | no disponible | no disponible | no disponible | Variante orientada a streaming (nombre) |

## Limitaciones y advertencias
- Solo soporta ingles; el uso en otros idiomas puede degradar gravemente la deteccion.
- No se publican benchmarks ni metricas de precision/recall, por lo que el rendimiento real de moderacion no es verificable.
- Riesgo de falsos positivos y negativos: como cualquier clasificador de politicas, puede bloquear contenido legitimo o dejar pasar contenido dañino.
- La naturaleza de generacion (`text-generation` / `AutoModelForCausalLM`) frente a su uso como clasificador puede requerir prompts y post-procesado especificos no documentados en la model card.
- No se documenta el contexto maximo soportado, lo que dificulta planificar el analisis de documentos largos.
- Riesgo de alucinacion introducido si se usa el modelo fuera de su funcion de clasificacion, por ejemplo para generacion libre.
- Requiere validacion empirica en el dominio concreto antes de usarse como guardrail en produccion.

## Enlaces
- [Hugging Face: zenlm/zen-guard-8b](https://huggingface.co/zenlm/zen-guard-8b)
- [Zen LM](https://zenlm.io)
- [Documentation](https://docs.zenlm.io)
- [Zen LM Blog](https://blog.zenlm.io)
- [Zen LM Papers](https://papers.zenlm.io)
- [Coleccion Zen Guard Classifier](https://huggingface.co/collections/zenlm/zen-3-guard-safety-classification)
- [Coleccion Zen Guard](https://huggingface.co/collections/zenlm/zen-guard-content-moderation)
- [Hanzo AI](https://hanzo.ai)
- [Zoo Labs Foundation](https://zoo.ngo)
- [Zen Guard](https://huggingface.co/zenlm/zen-guard)
- [Zen Guard Gen](https://huggingface.co/zenlm/zen-guard-gen)
- [Zen Guard Stream](https://huggingface.co/zenlm/zen-guard-stream)
