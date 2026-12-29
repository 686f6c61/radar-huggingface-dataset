# reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored

## Resumen

DiStil-Qwen3-1.7B-uncensored es un modelo de lenguaje de 1,7B parametros efectivos (~2,03B de pesos completos segun los metadatos del Hub) desarrollado por reaperdoesntknow (Convergent Intelligence LLC: Research Division). Se trata de un ajuste supervisado (SFT) sobre Qwen3-1.7B realizado con datos de instrucciones sin censura, con el objetivo de eliminar los comportamientos de rechazo impuestos por el alineamiento y conservar las capacidades de razonamiento y generacion del modelo base.

El modelo emplea la arquitectura Qwen3ForCausalLM con atencion GQA, 28 capas, tamano oculto de 2048 y 40.960 tokens de contexto, lo que resulta relevante para tareas de recuperacion de informacion en documentos largos o analisis tecnico multi-turno. Su interes actual radica en ser un caso de estudio de "transferencia de capacidades sin alineamiento" en modelos pequenos, pensado para despliegue en edge y para investigacion sobre el equilibrio entre seguridad y utilidad en el ajuste fino.

Forma parte de una cadena de destilacion del autor junto a Disctil-Qwen3-1.7B y otros modelos de la coleccion DistilQwen, con metodologia asociada a un articulo sobre "Discrepancy Calculus" (DISC) y un DOI publico. El modelo acumula 683 descargas y 2 "likes" en el Hub en la fecha de actualizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con atencion GQA) |
| Parametros totales | 2.031.739.904 segun metadatos del Hub (~2,03B; el autor indica "1,7B efectivos") |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en BF16/auto; existe una variante GGUF enlazada: DistilQwen3-1.7B-uncensored-GGUF) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Capas | 28 |
| Tamano oculto | 2048 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Dimension intermedia | 6144 |
| Vocabulario | 151.936 tokens |
| Modelo base | reaperdoesntknow/TopologicalQwen (fine-tune a su vez de Qwen3-1.7B) |
| Tamano del repositorio | 8,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3ForCausalLM sin modificaciones estructurales: un transformer decoder-only denso con 28 capas, tamano oculto 2048, 16 cabezas de query y 8 de clave/valor (GQA), dimension intermedia de 6144 y un vocabulario de 151.936 tokens. El modelo conserva el tokenizador y la arquitectura del base Qwen3, de modo que la intervencion se limita a la superficie de respuesta.

El entrenamiento consistio en un ajuste supervisado (SFT) con la libreria TRL sobre datos de instrucciones sin censura, con el fin de desplazar la distribucion de respuestas del modelo fuera de los patrones de rechazo. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO posteriores. La model card menciona como marco teorico el "Discrepancy Calculus" (DISC), un operador de discrepancia basado en una integral de diferencias en el limite epsilon hacia cero, que se propone como alternativa a la KL divergencia para medir desajustes locales en la distribucion del profesor; la metodologia se atribuye al documento "Structure Over Scale" (DOI: 10.57967/hf/8165). No se proporcionan datos cuantitativos sobre el efecto de estas tecnicas en las metricas finales.

## Capacidades

- Generacion de texto autoregresiva en ingles, segun los ejemplos de la model card.
- Razonamiento y explicaciones tecnicas sobre temas de investigacion (el ejemplo oficial pide explicar los compromisos entre alineamiento y preservacion de capacidades en modelos pequenos).
- Reduccion de comportamientos de rechazo: el autor declara que responde al prompt sin filtrado heuristico de seguridad.
- Plantillas de chat compatibles con `apply_chat_template` de Transformers.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Generacion de codigo, matematicas, tool calling, function calling y comportamiento agente: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es exclusivamente de texto.
- Modo "thinking": no confirmado para esta variante; la cadena del autor menciona un profesor "Thinking" en la coleccion general, pero no se detalla para este modelo concreto.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: utilizado como contrapunto experimental para estudiar que comportamientos de rechazo se eliminan con SFT y cuanto coste en utilidad supone. Su tamano reducido permite ejecutar comparativas controladas frente a Qwen3-1.7B base.
- Analisis tecnico y revision de codigo en local: con 40.960 tokens de contexto puede procesar ficheros y documentos extensos, y la ausencia de rechazos heuristicos evita bloqueos en consultas tecnicas legitimas (por ejemplo, analisis de vulnerabilidades o explicacion de mecanismos criptograficos).
- Despliegue en edge y dispositivos con poca memoria: con ~2B parametros en BF16 (~4 GB) o cuantizado a 4 bits (~1,1 GB), cabe en GPU de consumo y en portatiles con 8 GB de RAM; la variante GGUF enlazada sugiere despliegue con llama.cpp/Ollama.
- Generacion de texto en entornos sin conectividad o privacidad estricta: al ser un modelo local de ~4 GB, permite procesar documentos internos sin salida a la nube, con la ventaja de contexto de 40K para resumenes largos.
- Creacion de asistentes de chat personalizados mediante la plantilla de turnos de Qwen: integrable en aplicaciones con Transformers, llama.cpp u Ollama para prototipos de agentes conversacionales de un solo dominio.
- Filtrado y analisis de contenido sensible con fines de moderacion o auditoria: un modelo sin rechazos puede explicar contenido problematico de forma analitica en pipelines internos de revision, siempre que se acompañe de politicas de organizacion.
- Destilacion inversa o generacion sintetica de instrucciones: puede servir como generador de respuestas de referencia en pipelines de datos para modelos mas pequenos, dado su coste de inferencia bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor no aporta evaluaciones tipo MMLU, HumanEval, GSM8K ni comparativas cuantitativas con Qwen3-1.7B base o con otros modelos "uncensored". Tampoco se incluyen mediciones de la tasa de rechazo antes y despues del SFT.

## Requisitos de hardware

- VRAM aproximada en BF16: ~4,1 GB solo para pesos (2,03B parametros a 2 bytes), mas buffers de activaciones y KV-cache; con contexto largo (40K) el KV-cache crece considerablemente (el modelo usa GQA con 8 cabezas KV y 28 capas).
- VRAM en cuantizacion 4 bits: ~1,2-1,5 GB para pesos, adecuado para tarjetas de 6-8 GB.
- GPU recomendadas: RTX 3090/4090 con 24 GB pueden mantener el modelo en BF16 con contexto largo; A100 40/80 GB o H100 para despliegue de mayor throughput; RTX 3060 12 GB o RTX 4060 Ti 16 GB suficiente para 4 bits y contexto moderado.
- Comportamiento en GPU de consumo: si, cabe en GPUs de 8 GB usando cuantizacion 4 bits o GGUF (la variante GGUF del proyecto paralelo esta pensada explicitamente para edge).
- Opciones de despliegue: Transformers (ejemplo oficial con `AutoModelForCausalLM`), llama.cpp y Ollama mediante GGUF, vLLM y TGI (no verificados en la model card pero compatibles con Qwen3ForCausalLM), y ONNX/ExLlamaV2 no confirmados.
- Latencia y throughput estimados: no disponibles. No se publican mediciones de tokens por segundo ni tiempos de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| DiStil-Qwen3-1.7B-uncensored | ~2,03B (1,7B efectivos) | 40.960 | No disponible | No disponible | Hugging Face (683 descargas) |
| Qwen3-1.7B (oficial) | ~1,7-2B | 32.768 nativo (hasta 131K con RoPE scaling segun Qwen3) | Apache 2.0 (Qwen) segun el modelo original de Alibaba | Benchmarks publicos de Qwen3 | Hugging Face, ampliamente desplegado |
| DistilQwen3-1.7B-uncensored (mismo autor) | ~1,7B | No detallado | No disponible | No disponible | Hugging Face (351 descargas) |
| Disctil-Qwen3-1.7B (mismo autor, refinamiento DISC) | ~1,7B | No detallado | No disponible | No disponible | Hugging Face (286 descargas) |

La comparacion con Qwen3-1.7B oficial es la mas relevante: el modelo de Alibaba mantiene el alineamiento estandar y la licencia Apache 2.0 verificable, mientras que DiStil elimina los mecanismos de rechazo a cambio de una licencia no declarada y sin evaluaciones publicadas. Frente a los otros dos modelos del mismo autor, la diferencia es la etapa de la cadena de destilacion y el metodo (SFT puro frente a DISC).

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica con que terminos se distribuye el modelo. Para uso comercial es imprescindible contactar con el autor o asumir que no hay permisos explicitos. La base Qwen3 original es Apache 2.0, pero el autor no transfiere esa licencia en su tarjeta.
- Modelo "uncensored": el autor afirma que se eliminan los rechazos, lo que implica mayor riesgo de generar contenido danino, legalmente problemático o sesgado. No hay evaluaciones de seguridad publicadas ni mitigaciones documentadas.
- Riesgo de alucinacion: no se aportan mediciones de fidelidad ni evaluaciones de datos; toda la evidencia sobre capacidades es cualitativa.
- Datos de entrenamiento no documentados: se desconoce el volumen, la composicion y el idioma del corpus SFT, lo que impide auditar sesgos y calidad.
- Idiomas: no se especifica la cobertura multilingue. Los ejemplos son en ingles y no hay evidencia de rendimiento en castellano.
- Longitud efectiva: aunque la arquitectura declara 40.960 tokens, no se documenta si el entrenamiento SFT cubre esa longitud o solo ventanas cortas, por lo que el rendimiento real con contexto largo puede degradarse.
- Procedencia: el autor describe el modelo como parte de un ecosistema de investigacion con terminos teoricos ("Discrepancy Calculus", "TopologicalQwen") sin publicaciones revisadas por pares; conviene tratar las afirmaciones metodologicas con cautela.
- Repositorio de 8,1 GB para un modelo de ~4 GB en BF16: incluye probablemente checkpoints intermedios u otros artefactos, no verificable en la informacion disponible.
- Uso en produccion: requiere validacion propia (evaluacion de seguridad, red teaming y pruebas de sesgo) antes de exponerlo a usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo base (TopologicalQwen): https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Refinamiento DISC posterior (Disctil-Qwen3-1.7B): https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante paralela (DistilQwen3-1.7B-uncensored): https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Variante cuantizada GGUF: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Portfolio del autor: https://huggingface.co/reaperdoesntknow
- Metodologia "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
