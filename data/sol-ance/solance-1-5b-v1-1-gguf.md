# Sol-ance/solance-1.5b-v1.1-GGUF

## Resumen

Solance 1.5B v1.1 GGUF es la distribucion cuantizada en formato GGUF del modelo Sol-ance/solance-1.5b-v1.1, un modelo de lenguaje de 1.543.714.304 parametros derivado de Qwen/Qwen2.5-Coder-1.5B. Lo ha publicado el usuario Sol-ance el 23 de diciembre de 2026 bajo licencia Apache 2.0 y su repo ocupa 3,8 GB. Su enfoque es el codigo con grounding: el autor indica que el modelo base se entreno en cuatro fases, que incluyen CPT de codigo, SFT de razonamiento e instrucciones, SFT de RAG con anclaje a contexto y DPO de alineacion contra alucinaciones.

La relevancia practica de esta ficha es que ofrece tres builds GGUF listos para usar con llama.rn, PocketPal AI, llama.cpp y entornos compatibles con API de chat. El formato de prompt es ChatML con system, user y assistant delimitados por tokens im_start e im_end. Al ser un modelo de 1.5B cuantizado en 4, 5 y 8 bits, cabe en movil, portatil y CPU de escritorio, lo que lo hace apto para asistencia de codigo local y RAG pequeno sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-Coder-1.5B, no se detallan mas capas ni atencion |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica, no es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, ~940,4 MB), Q5_K_M (5 bits, ~1072,9 MB), Q8_0 (8 bits, ~1570,3 MB) |
| Idiomas soportados | No disponibles en la model card; hereda del base Qwen2.5-Coder, sin lista oficial publicada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; modelo base original en Sol-ance/solance-1.5b-v1.1 (formato no disponible) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen2.5-Coder-1.5B, un transformer decoder-only. El autor describe cuatro fases de entrenamiento sobre el base: CPT de codigo (fase 2), SFT de razonamiento e instrucciones (fase 4A), SFT de RAG anclado a contexto (fase 4B) y DPO de alineacion contra alucinaciones y directrices (fase 4C). No se publican el volumen de tokens, la composicion del dataset, hiperparametros ni detalles del pipeline de DPO.

La innovacion destacable es la combinacion de SFT de RAG con DPO anti-alucinacion, orientada a que el modelo responda anclandose al contexto suministrado en lugar de completar con conocimiento memorizado. No hay datos publicados sobre atencion, decodificacion especulativa ni tecnicas de aceleracion adicionales.

## Capacidades

- Generacion de texto conversacional en formato ChatML con roles system, user y assistant.
- Generacion de codigo, dada su base Qwen2.5-Coder y el entrenamiento CPT de codigo.
- Razonamiento e instrucciones siguiendo turnos, segun la fase SFT 4A.
- RAG con grounding: responder apoyandose en el contexto inyectado en el prompt, segun la fase 4B.
- Reduccion de alucinaciones mediante DPO anti-alucinacion (fase 4C).
- Compatible con endpoints de chat estilo OpenAI por el formato ChatML declarado.
- Capacidades multilingues: no detalladas en la informacion disponible.
- No se documentan tool calling, function calling, modo thinking, vision ni audio.

## Casos de uso

- Asistente de codigo en movil: con Q4_K_M (~940 MB) el modelo cabe en iPhone, iPad o Android mediante llama.rn o PocketPal AI, permite autocompletar y explicar fragmentos de codigo sin conexion.
- Autocompletado y revision local en portatil: Q5_K_M o Q8_0 en CPU/Metal permite revisar diffs y sugerir parches sin enviar codigo a la nube.
- RAG sobre documentacion local: la fase 4B de SFT con grounding esta disenada para responder citando el contexto inyectado, util en asistentes sobre manuales internos o repositorios.
- Chat de soporte tecnico de bajo coste: 1.5B cuantizado en Q4 permite desplegar en CPU con throughput alto para preguntas frecuentes con contexto acotado.
- Filtro anti-alucinacion en pipelines: la alineacion DPO permite usarlo como primer paso que responde solo si el contexto lo sustenta, derivando el resto a un modelo mayor.
- Educacion y prototipado de agentes: su tamano permite iterar rapido en entornos con memoria limitada y servir de base para pruebas de prompting estructurado con ChatML.
- Inferencia en entornos sin GPU: Q8_0 (~1570 MB) corre en CPU de escritorio con llama.cpp para tareas de generacion de codigo y explicaciones tecnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ~940 MB de pesos, aproximadamente 1,2-1,5 GB de RAM total con overhead; Q5_K_M ~1073 MB, aproximadamente 1,5-1,8 GB; Q8_0 ~1570 MB, aproximadamente 2-2,5 GB.
- GPU recomendadas: no hay requisitos minimos publicados; cualquier GPU consumer con al menos 2-4 GB de VRAM puede ejecutarlo, incluidas RTX 3050, RTX 4060, RTX 4090, A100 o H100 por exceso de capacidad.
- Cabe en GPU consumer: si, en practicamente toda GPU consumer moderna desde 4 GB de VRAM, y en moviles iPhone/iPad/Android con Q4_K_M.
- Opciones de despliegue: llama.cpp, llama.rn, PocketPal AI; cualquier runtime compatible con GGUF y con el chat template ChatML.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion GGUF | Licencia | Estado en la info |
|---|---|---|---|---|---|
| Solance 1.5B v1.1 GGUF | 1,5B | No disponible | Q4_K_M, Q5_K_M, Q8_0 | Apache 2.0 | Ficha actual |
| Qwen2.5-Coder-1.5B | 1,5B | No disponible | Si (disponible en GGUF oficial) | Apache 2.0 | Modelo base |
| Solance 1.5B v1.1 (pesos originales) | 1,5B | No disponible | No aplica | Apache 2.0 | Modelo origen |
| Otros modelos de 1,5B con grounding RAG | No disponible | No disponible | No disponible | No disponible | No identificados en la informacion |

## Limitaciones y advertencias

- Sesgos no evaluados: no se publica analisis de sesgos ni de seguridad.
- Riesgo de alucinacion: aunque el DPO se orienta a reducirla, un modelo de 1,5B sigue teniendo riesgo relevante en preguntas fuera del contexto; conviene validar respuestas en produccion.
- Contexto maximo: no se documenta la longitud de ventana, por lo que no debe asumirse un contexto largo para RAG.
- Idiomas: no se lista el conjunto de idiomas soportados; el comportamiento fuera de ingles y codigo debe validarse antes de usar en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y los avisos del proyecto base Qwen2.5-Coder.
- Despliegue: el repo tiene 0 descargas y 0 likes en el momento de la ficha; es un modelo recien publicado y sin validacion comunitaria.
- Prompt: es obligatorio respetar el formato ChatML; una plantilla distinta puede degradar el comportamiento.
- Capacidades avanzadas: no hay evidencia publicada de tool calling, agentes multi-paso ni vision; no deben asumirse.

## Enlaces

- Hugging Face del GGUF: https://huggingface.co/Sol-ance/solance-1.5b-v1.1-GGUF
- Modelo base original: https://huggingface.co/Sol-ance/solance-1.5b-v1.1
- Modelo de referencia Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Otros enlaces (papers, blog, demo): no disponibles en la informacion proporcionada.
