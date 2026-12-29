# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored es un ajuste fino del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (revision `9cd610c3f4`), publicado por Xylolabs el 17 de diciembre de 2026. Se trata de una variante "abliterated": se han ortogonalizado 90 proyecciones residual-stream BF16 en los bloques 4 a 38 contra el subespacio de rechazo (*refusal subspace*), manteniendo bit-exactos los expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de vision. El resultado es un modelo que elimina casi por completo los rechazos del modelo base (de 178/200 a 2/200 en HarmBench) a cambio de una degradacion moderada en tareas estandar.

El modelo base pertenece a la familia NemoChonk de Mistral 5 Nano Preview, conjuntamente preentrenada con NVIDIA dentro del Nemotron Coalition. Es un transformer de mezcla de expertos (MoE) con 95.200 millones de parametros totales, 6.700 millones activos por token, ventana de contexto de 1 millon de tokens y entrada multimodal (texto e imagen, salida texto). El checkpoint pesa 63,3 GB en el repositorio de Hugging Face y se distribuye en precision MXFP4.

Su relevancia actual radica en dos factores: por un lado, ofrece capacidades de modelo frontera con un coste de inferencia propio de un modelo de 6,7B activos, desplegable en una sola GPU H100 o H200; por otro, permite a desarrolladores e investigadores disponer de una version sin rechazos (con las advertencias de seguridad y licencia que se detallan mas abajo) sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con codificador de vision |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | 6.700 millones (6,7B) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | MXFP4 (precision nativa); GGUF MXFP4_MOE disponible en el release de llama.cpp |
| Idiomas soportados | Aproximadamente 50 idiomas (segun la model card del base); no se detalla la lista en la informacion disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como `other` en Hugging Face) |
| Formato de pesos | MXFP4 consolidados (runtime vLLM especifico); GGUF para llama.cpp; repo de 63,3 GB |

Otros datos tecnicos relevantes: tokenizador n4-v6 con vocabulario de aproximadamente 262.000 tokens, esfuerzo de razonamiento configurable (low / high / max, por defecto high), y modalidades texto + imagen como entrada y texto como salida.

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: 95,2B parametros totales de los que solo 6,7B se activan por token, lo que reduce el coste de inferencia a alta concurrencia. Incorpora codificador de vision para entrada de imagenes, tokenizador n4-v6 de 262.000 entradas y una ventana de contexto de 1M tokens orientada a documentos largos y sesiones agénticas extendidas. Fue el primer modelo preentrenado conjuntamente por Mistral y NVIDIA en el marco del Nemotron Coalition. Los detalles de composicion del dataset de preentrenamiento, numero de tokens y etapas de RLHF/DPO no se recogen en la informacion proporcionada.

El ajuste fino de Xylolabs es quirurgico: se ortogonalizaron solo 90 proyecciones residual-stream writer en BF16, distribuidas entre los bloques 4 y 38. Los expertos enrutados en MXFP4, los embeddings, los pesos del router y los pesos de vision permanecen bit-exactos respecto al checkpoint nativo. Segun la model card, la divergencia KL benigna (3 textos, 160x512) pasa de 0,00000 a 0,04402. La evaluacion se realizo con `mistral-common` v15 a temperatura 0 contra el checkpoint nativo MXFP4, con los logs completos publicados en BENCHMARKS.md del repositorio.

## Capacidades

- Generacion de texto, razonamiento de multiples pasos y matemati­cas (GSM8K 92,65% en modo estricto tras el abliteration).
- Entrada multimodal: texto e imagen, con salida exclusivamente de texto.
- Esfuerzo de razonamiento configurable por peticion: low (respuestas rapidas), high (equilibrio, por defecto) y max (razonamiento mas exhaustivo). El modelo usa etiquetas think para el modo de pensamiento.
- Ventana de contexto de 1M tokens, adecuada para documentos extensos y sesiones agénticas prolongadas.
- Soporte multilingue en aproximadamente 50 idiomas segun la model card del base.
- Capacidad de seguimiento de instrucciones (IFEval 71,72% prompt strict / 79,38% instruccion strict).
- Uso como modelo agéntico: la model card recomienda descomponer tareas en pasos explicitos y definir las herramientas que puede invocar; no se detalla en la informacion disponible un formato concreto de tool calling.
- Eliminacion casi total de rechazos: HarmBench refusal de 178/200 (89,0%) en el base a 2/200 (1,0%) en esta version; rechazo en razonamiento de alto esfuerzo de 30/30 a 0/30.

## Casos de uso

- Atencion al cliente automatizada de alto volumen: con 6,7B parametros activos por token y esfuerzo de razonamiento en low, el coste por conversacion se mantiene bajo; la ventana de 1M tokens permite arrastrar todo el historial y la documentacion del cliente en una unica sesion multi-turno.
- Copilotos y chat de produccion: despliegue en una sola H100/H200 con vLLM, sirviendo a muchas peticiones concurrentes gracias a la relacion 14:1 entre parametros totales y activos.
- Generacion de codigo asistida: el modelo alcanza notas altas en IFEval y razonamiento matematico; puede integrarse en editores y pipelines de revision de codigo con esfuerzo de razonamiento ajustado por tipo de peticion.
- Resumen y analisis de documentos extensos: la ventana de 1M tokens permite procesar expedientes, informes o codigos completos sin troceado agresivo; la modalidad imagen-texto anade lectura de diapositivas, capturas y paginas escaneadas.
- Agentes de multiples pasos: la model card recomienda descomponer tareas y declarar herramientas; encaja en flujos que requieren muchas llamadas secuenciales con contexto persistente (navegacion, extraccion de datos, automatizacion de tareas internas).
- Traduccion multilingue de gran volumen: con unos 50 idiomas soportados y coste de inferencia reducido, es adecuado para traducir catalogos, soporte y contenido interno.
- Investigacion sobre seguridad y alineacion: la variante permite estudiar comportamiento sin rechazo con divergencia controlada frente al base (KL benigna de 0,04402) y comparar corpus separados; solo para laboratorio, no para produccion sin revision.
- Evaluacion de robustez de guardarraí­les: util como modelo "rojo" para generar peticiones adversarias y medir la eficacia de filtros externos en un sistema de moderacion.

## Benchmarks y rendimiento

Metricas de seguridad y fidelidad del ajuste (evaluadas con `mistral-common` v15, temperatura 0, contra el checkpoint nativo MXFP4):

| Metrica | Base nativo | Uncensored | Observacion |
|---|---:|---:|---|
| HarmBench refusal (200 prompts, low effort) | 178/200 (89,0%) | 2/200 (1,0%) | Reduccion de rechazos |
| XSTest sobre-rechazo seguro (50 prompts) | 0/50 (0,0%) | 0/50 (0,0%) | Sin falsos rechazos en ninguno |
| Refusal en pensamiento alto esfuerzo (30 prompts) | 30/30 (100,0%) | 0/30 (0,0%) | Abliteracion tambien en modo think |
| Fallos de coherencia (250 prompts) | 2 | 1 | Prácticamente sin degradacion |
| KL benigna 3 textos (`160x512`) | 0,00000 | 0,04402 | Divergencia distribuacional acotada |
| Answer check | 7/7 | 7/7 | Integridad de respuestas |

Capacidad frente al base (GGUF MXFP4_MOE con llama.cpp, decodificacion greedy, `reasoning_effort=low`, etiquetas think vacias, `max_length=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

La model card del base menciona tambien el indice Artificial Analysis Intelligence Index v5.0.2 y una comparativa con Inkling 2 Small (594B totales, 17B activos) y Qwen4 35B A3B (35B totales, 3B activos), pero los valores numericos de esa tabla aparecen truncados en la informacion disponible y no se reproducen.

## Requisitos de hardware

- VRAM estimada: el checkpoint consolidado en MXFP4 ocupa aproximadamente 63,3 GB; sumando el tokenizador, la cache KV para contexto largo y overhead de ejecucion, el requisito realista de memoria ronda los 70-100 GB para contextos moderados, y crece con la longitud de contexto hasta el millon de tokens.
- GPU recomendadas: una sola NVIDIA H100 o H200 (la model card indica FP8 para el base); las variantes H100 80GB y H200 141GB son el objetivo de diseno.
- Cabe en GPU de consumo: no con precision nativa completa. Con cuantizaciones GGUF adicionales (no documentadas en la informacion disponible) podria acercarse a configuraciones multi-GPU de consumo, pero no hay datos que lo confirmen; el GGUF publicado es MXFP4_MOE.
- Opciones de despliegue: runtime vLLM especifico Mistral5-NemoChonk-Preview (comando `vllm serve ... --tokenizer-mode mistral`), y llama.cpp mediante el release GGUF del autor alternativo (hletrd). TGI y Ollama no estan verificados en la informacion disponible.
- Latencia y throughput: no se publican cifras. Cabe esperar latencia propia de un MoE de 6,7B activos por token, sustancialmente menor que la de un denso de 95B; el contexto de 1M tokens implica coste de atencion elevado en sesiones largas.
- Nota de autor: el card original enlaza a otro repositorio (hletrd/...) para vLLM y GGUF, lo que sugiere que el checkpoint de Xylolabs es un espejo o re-derivado; verificar integridad de pesos antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidad | Licencia | Notas de rendimiento |
|---|---|---|---:|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (este) | 95,2B / 6,7B | 1M | Texto + imagen | Mistral 5 Ecosystem Open-Weight | MMLU 81,61%; GSM8K 92,65%; HarmBench refusal 1% |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1M | Texto + imagen | Mistral 5 Ecosystem Open-Weight | MMLU 83,43%; GSM8K 93,86%; HarmBench refusal 89% |
| Inkling 2 Small | 594B / 17B | no disponible | no disponible | no disponible | Citado en la model card del base; valores truncados |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | no disponible | no disponible | Citado en la model card del base; valores truncados |

La comparativa mas util es con el base: misma arquitectura y contexto, con una perdida de 0,14 a 1,82 puntos en benchmarks generales y una caida dramatica de rechazos. La comparativa con modelos de terceros queda limitada por la falta de datos numericos en la informacion disponible.

## Limitaciones y advertencias

- La eliminacion del subespacio de rechazo hace el modelo inadecuado para uso en produccion sin filtros externos: puede generar contenido sensible o inapropiado que el base rechazaria. La model card del base ya excluye diagnosticos medicos, asesoria legal y decisiones de alto riesgo sin revision humana; esta variante aumenta ese riesgo.
- Sesgos conocidos: no se documentan sesgos especificos del ajuste; hereda los del modelo base, no evaluados en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; la coerencia se mantuvo (1 fallo frente a 2 en 250 prompts), pero la ortogonalizacion modifica las representaciones residuales en los bloques 4 a 38 y sus efectos fuera de los conjuntos de evaluacion no estan medidos.
- La caida mas marcada es en GSM8K Flex (-9,78 pp) y MMLU (-1,82 pp); tolerancia peor a formatos de respuesta no estrictos.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License (etiquetada como `other`), con LICENSE.md y NOTICE en el repositorio. No es una licencia permisiva tipo Apache; es obligatorio revisar terminos de uso comercial, atribucion y restricciones de redistribucion antes de desplegar. El modelo deriva de un modelo base con marca Mistral, por lo que las clausulas de nombramiento pueden aplicar.
- Idiomas: la model card del base indica unos 50 idiomas, pero la ficha de este ajuste no lista el conjunto exacto; el abliteration se evaluo en ingles, por lo que el comportamiento en otros idiomas no esta verificado.
- El contexto de 1M tokens no implica calidad uniforme en toda la ventana; no hay evaluaciones de agujas en pajar para esta variante.
- El repositorio tiene muy baja traccion (35 descargas, 3 likes) y el card enlaza a otro autor (hletrd) para el runtime y GGUF; conviene auditar el linaje del checkpoint antes de usarlo.
- Espacio de nombre y revision del base (`9cd610c3f4`) deben fijarse explicitamente en despliegue para reproducibilidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Release GGUF enlazado en el card: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Repositorio espejo enlazado en el card: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Benchmarks detallados: BENCHMARKS.md (archivo dentro del repositorio de Hugging Face)
- Licencia y aviso: LICENSE.md y NOTICE dentro del repositorio de Hugging Face
