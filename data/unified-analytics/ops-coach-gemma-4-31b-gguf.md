# unified-analytics/ops-coach-gemma-4-31b-GGUF

## Resumen

`ops-coach-gemma-4-31b-GGUF` es un ajuste fino del modelo `google/gemma-4-31B-it` publicado por Unified Analytics, orientado a coaching operativo, liderazgo y comunicacion de equipos en entornos laborales. Se distribuye exclusivamente en formato GGUF cuantizado, con el objetivo declarado de ejecutarse de forma totalmente local en Ollama, LM Studio o `llama.cpp`, de modo que notas internas, planes operativos y conversaciones de trabajo no salgan del equipo o servidor del usuario.

El modelo cubre diez idiomas europeos (noruego, sueco, danes, neerlandes, aleman, polaco, frances, espanol, italiano e ingles) y hereda del modelo base una ventana de contexto nativa de 262.144 tokens y soporte de razonamiento por pasos. Su enfoque de comportamiento es "curiosity-first": prioriza preguntas de aclaracion sobre el contexto real del usuario antes de proponer planes, en lugar de responder con listas genericas.

Los pesos completos declarados en el Hub suman 30.697.345.596 parametros (unos 30,7 mil millones) y el repositorio ocupa 146,3 GB, lo que incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0). El modelo registra 1.228 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it; detalles no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos (256K) |
| Tipos de cuantizacion | Q4_K_M (18,69 GB), Q5_K_M (21,85 GB), Q8_0 (32,64 GB) |
| Idiomas soportados | en, nb, sv, da, nl, de, pl, fr, es, it |
| Licencia | No disponible |
| Formato de pesos | GGUF |
| Modelo base | google/gemma-4-31B-it |
| Libreria | gguf |
| Pipeline | text-generation |
| Tamano del repositorio | 146,3 GB |

## Arquitectura y entrenamiento

Arquitectura de tipo transformer, heredada de `google/gemma-4-31B-it`, con 30.697.345.596 parametros y 262.144 tokens de contexto nativo. El ajuste fino se ha realizado especificamente para tareas de coaching operativo, gestion de equipo, liderazgo y mejora continua, con soporte declarado para razonamiento por pasos ("thinking") activado o desactivado.

No se han publicado en la model card datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares. Tampoco se detalla si hubo tecnicas de cuantizacion especificas aparte de las tres cuantizaciones GGUF ofrecidas. El modelo base aporta razonamiento nativo y soporte de etiquetas think; el ajuste conserva esa capacidad y funciona correctamente tanto con razonamiento activo como desactivado.

## Capacidades

- Generacion de texto conversacional multilingue en diez idiomas europeos (en, nb, sv, da, nl, de, pl, fr, es, it).
- Coaching operativo y de liderazgo: gestion de equipo, comunicacion interna, flujos de trabajo y mejora continua.
- Comportamiento "curiosity-first": pregunta por el contexto real del usuario antes de proponer pasos concretos, en lugar de responder con plantillas genericas.
- Razonamiento por pasos con etiquetas think, activable o desactivable (Ollama `think: true`, `llama-server --jinja`).
- Uso en RAG local: la model card describe escenarios de sparring sobre documentos y planes cargados en la conversacion (PDF, Word).
- Compatible con entornos de inferencia local: Ollama, LM Studio, `llama.cpp`, Open WebUI.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Revision de planes operativos con RAG local: el modelo puede cargar planes en PDF o Word dentro de Open WebUI y hacer preguntas de aclaracion sobre el documento antes de criticarlo, gracias a la ventana de hasta 262.144 tokens y a la ejecucion local que evita enviar planes internos a terceros.
- Acompanamiento a mandos intermedios: sesiones multi-turno de coaching sobre un problema concreto de equipo (conflictos, priorizacion, reuniones), con el modelo pidiendo contexto antes de sugerir acciones, lo que encaja en entornos con datos sensibles de RRHH.
- Redaccion de comunicaciones internas en varios idiomas: borradores de mensajes a equipos distribuidos en Noruega, Suecia, Dinamarca, Alemania, Polonia, Francia, Espana o Italia, manteniendo un estilo coherente con temperatura 0.5 y top-p 0.9.
- Formacion y simulacion de conversaciones dificiles: practicar feedback o reuniones de rendimiento con un interlocutor que primero pregunta y luego estructura pasos de accion.
- Analisis de retrospectivas y continuidad operativa: procesar transcripciones o notas extensas de reuniones (hasta 32K o 65K de contexto en hardware de 48 GB+) y extraer acciones de mejora.
- Despliegue en entornos con requisitos de soberania de datos: ejecucion completamente local en estaciones de trabajo con RTX 4090 o Mac con Apple Silicon para equipos que no pueden usar APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada con contexto de 16K-32K: 24 GB VRAM para Q4_K_M (18,69 GB de pesos), 32-48 GB para Q5_K_M (21,85 GB) y 48-96 GB para Q8_0 (32,64 GB).
- GPU recomendadas segun la model card: RTX 3090 / 4090 / 5090 (24-32 GB), RTX 6000 Ada o A6000 (48 GB, configuracion usada en la demo en vivo), RTX PRO 6000 Blackwell (96 GB) para Q8_0 con contexto de 65K-131K.
- Apple Silicon: 32-48 GB de memoria unificada para Q4_K_M o Q5_K_M con 16K-32K de contexto; Mac Studio con 64-128 GB para Q8_0 con 32K-131K de contexto.
- Equipos de 12-16 GB: la propia model card remite al modelo hermano de 12B (`unified-analytics/ops-coach-gemma-4-12b-GGUF`, Q4_K_M de 7,4 GB), no a este modelo.
- Opciones de despliegue: Ollama (`ollama run hf.co/unified-analytics/ops-coach-gemma-4-31b-GGUF:Q4_K_M`), `llama-server` con `-ngl 99 -c 16384 --jinja`, LM Studio y Open WebUI conectado a Ollama local.
- Parametros de inferencia recomendados: temperatura 0.5 (0.6 para mayor variedad), top-p 0.9, `num_ctx` de 16384 por defecto y 32768 o superior para RAG extenso.
- Latencia y throughput: no disponibles; la model card senala que la generacion esta limitada por el ancho de banda de memoria y recomienda reservar 3-6 GB libres para la cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ops-coach-gemma-4-31b-GGUF | ~30,7 B | 262.144 | Coaching operativo multilingue, GGUF | No disponible | Hugging Face (GGUF), demo en coach.unifiedanalytics.no |
| ops-coach-gemma-4-12b-GGUF | No disponible (Q4_K_M de 7,4 GB) | No disponible | Mismo enfoque, 4 idiomas (nb, sv, da, en) | No disponible | Hugging Face |
| google/gemma-4-31B-it | No disponible | 262.144 | Modelo base generalista con soporte de razonamiento | No disponible | Hugging Face |

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible: no puede asumirse uso comercial libre sin verificarla en el repositorio o con el autor.
- El modelo esta ajustado para coaching operativo y de gestion: su uso fuera de ese dominio (codigo, matematicas, vision) no esta documentado y previsiblemente sera inferior al del modelo base.
- Riesgo de alucinacion en preguntas sobre normativa laboral, legislacion o datos internos no verificados; debe combinarse con RAG y supervision humana.
- El comportamiento "curiosity-first" puede alargar conversaciones en casos donde el usuario busca una respuesta directa; conviene ajustar instrucciones de sistema.
- La cobertura multilingue se declara en diez idiomas, pero no hay benchmarks publicados que permitan verificar la calidad relativa entre ellos.
- El tamano del repositorio (146,3 GB) y los requisitos de VRAM (24 GB minimos para Q4_K_M) limitan su uso a hardware de gama alta; la propia model card recomienda el modelo de 12B para GPUs de 12-16 GB.
- No se documentan capacidades de tool calling ni de agentes, por lo que no conviene asumirlas en pipelines automatizados sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
- Modelo hermano 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
- Modelo base: google/gemma-4-31B-it
- Web del autor: https://unifiedanalytics.no
- Demo en vivo: https://coach.unifiedanalytics.no
- Ollama: https://ollama.com
