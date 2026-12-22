# saai-sa/ASL-4B-v1

## Resumen

ASL-4B-v1 (أصل) es un modelo de lenguaje de 4.000 millones de parametros orientado al arabe, desarrollado por SAAI (Arabia Saudi) y construido sobre Qwen3.5. Su propuesta diferencial no es tanto el rendimiento bruto como la especializacion: el ajuste se ha realizado con datos propietarios de socios locales (libros saudies, obras literarias y publicaciones periodisticas) para reforzar el arabe estandar moderno, el dialecto saudie y el contexto institucional y cultural del pais. Es el primer lanzamiento de investigacion de SAAI y el punto de partida de una linea de modelos arabes pequenos y eficientes.

El modelo se distribuye en safetensors bajo licencia Apache-2.0, con 4.659.865.088 parametros totales y un repositorio de 9,3 GB. Soporta dos modos de generacion (con razonamiento y sin el), seleccionables mediante la plantilla de chat o el framework de servicio, lo que permite ajustar latencia y calidad segun la tarea. Su relevancia actual radica en que cubre un nicho poco atendido: modelos compactos con competencia real en dialecto saudie, desplegables en una sola GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5 (familia `qwen3_5`) |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Arabe (`ar`); el modelo base Qwen3.5 aporta capacidades multilingues no documentadas en la ficha |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen3.5 |
| Tamano del repositorio | 9,3 GB |
| Pipeline | text-generation |
| Descargas / likes (Hub) | 217 / 21 |

## Arquitectura y entrenamiento

ASL-4B-v1 es un transformer denso de aproximadamente 4,66 B de parametros construido sobre Qwen3.5. No se han publicado detalles sobre numero de capas, dimensiones ocultas, mecanismo de atencion ni si el modelo base emplea alguna innovacion concreta (atencion lineal, decodificacion especulativa, etc.); la informacion disponible solo identifica la familia `qwen3_5` como origen.

El ajuste se realizo sobre una mezcla de conjuntos de datos abiertos y datos propietarios aportados por socios de SAAI, que incluyen libros saudies, obras literarias y publicaciones periodisticas. El objetivo declarado es profundizar en arabe estandar moderno, dialecto saudie y contextos locales e institucionales. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo expone un modo de razonamiento activable mediante la plantilla de chat, con configuraciones de muestreo recomendadas distintas para cada modo (temperatura 0,6 / top_p 0,95 / top_k 20 con razonamiento; temperatura 0,7 / top_p 0,8 / top_k 20 sin el), junto con penalizaciones de presencia y repeticion.

## Capacidades

- Generacion de texto conversacional en arabe, con enfasis en registro formal (arabe estandar moderno) y dialecto saudie.
- Modo de razonamiento activable: pensamiento multi-paso para matematicas, analisis estructurado y resolucion de problemas complejos, con etiquetas think gestionadas por la plantilla de chat.
- Modo estandar sin razonamiento para chat general, extraccion, clasificacion y cargas sensibles a la latencia.
- Comprension de contexto local saudie: referencias culturales, literarias, periodisticas e institucionales.
- Generacion de codigo y matematicas: no documentada de forma especifica para este modelo; heredada potencialmente del base Qwen3.5, sin confirmar.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por el modo de razonamiento; no se documentan capacidades de agente con uso de herramientas.
- Capacidades multilingues: el modelo esta etiquetado unicamente como `ar`; el multilingueismo del base Qwen3.5 no esta verificado tras el ajuste.
- Vision y audio: no disponibles.

## Casos de uso

- Atencion al cliente en Arabia Saudi: el modelo puede gestionar conversaciones multi-turno en dialecto saudie y arabe estandar, un registro que los modelos generalistas suelen mezclar o degradar. Adecuado por su ajuste especifico en habla local y su tamano compacto, que permite despliegue on-premise.
- Clasificacion y extraccion de documentos arabes: en modo sin razonamiento, con temperatura 0,7 y top_p 0,8, es util para etiquetar tickets, correos o formularios en arabe con baja latencia, gracias a la ventana de contexto del base (longitud no confirmada).
- Analisis de prensa y literatura arabe: el entrenamiento con publicaciones periodisticas y obras literarias saudies lo hace apto para resumen, analisis de tono y extraccion de entidades en corpus editoriales locales.
- Asistente educativo en arabe: el modo de razonamiento permite resolver problemas matematicos y explicaciones paso a paso en arabe estandar, con la configuracion de muestreo recomendada (temperatura 0,6, top_p 0,95).
- Generacion aumentada por recuperacion (RAG) sobre normativa institucional saudie: su familiaridad con contextos institucionales locales reduce errores de terminologia en dominios regulatorios y administrativos.
- Chatbot de soporte interno para organismos publicos: el modelo puede desplegarse en infraestructura propia con vLLM, cumpliendo requisitos de soberania de datos, y alternar entre modo rapido y modo razonamiento segun la consulta.
- Prototipado de aplicaciones arabes en GPU de consumo: con 4,66 B de parametros, es viable en una RTX 4090 o similar para desarrollo y evaluacion, sin depender de APIs externas.

## Benchmarks y rendimiento

La model card menciona una evaluacion con una version personalizada de LM Evaluation Harness, en ajuste zero-shot, comparando ASL (4B) con Qwen3.5 4B, Fanar 1 (9B), Fanar 2 (27B) y ALLaM 7B, incluyendo una evaluacion de razonamiento matematico en arabe ("Reasoning AraMath") con enfoque de parsing de respuestas. Sin embargo, la tabla de resultados numericos no esta incluida en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 9,3 GB solo de pesos, mas KV cache; en la practica, entre 10 y 12 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 3-4 GB de pesos (cuantizaciones no publicadas oficialmente; requeriria conversion propia).
- GPU recomendadas para produccion: A100 40 GB, H100, L40S o A10G; para desarrollo, RTX 4090 (24 GB) o RTX 3090 (24 GB) con holgura en BF16.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas en BF16, y en tarjetas de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM y Hugging Face Transformers estan documentados explicitamente en la model card con configuraciones de muestreo recomendadas. llama.cpp, Ollama y TGI no se mencionan; serian viables tras conversion a GGUF, no confirmada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASL-4B-v1 | 4,66 B | No disponible | Arabe + dialecto saudie | Apache-2.0 | Hugging Face (`saai-sa/ASL-4B-v1`) |
| Qwen3.5 4B | Aproximadamente 4 B | No disponible | Multilingue general | No disponible en la informacion | Base de ASL; referencia directa en los benchmarks del autor |
| Fanar 1 | 9 B | No disponible | Arabe | No disponible en la informacion | Citado como comparativa en la model card |
| Fanar 2 | 27 B | No disponible | Arabe | No disponible en la informacion | Citado como comparativa en la model card |
| ALLaM 7B | 7 B | No disponible | Arabe | No disponible en la informacion | Citado como comparativa en la model card |

La comparativa de rendimiento numerico entre estos modelos no esta disponible en la informacion proporcionada; la model card anuncia la comparacion pero no incluye la tabla de resultados.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento con datos propietarios de socios saudies puede introducir sesgo hacia perspectivas institucionales y culturales concretas de Arabia Saudi; no se documenta ninguna evaluacion de sesgo.
- Riesgo de alucinacion: no se han publicado metricas de fidelidad ni evaluaciones de hallucination; como modelo de 4 B, cabe esperar mayor propension a errores facticos que modelos de mayor tamano.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada. El modelo esta etiquetado solo para arabe; su rendimiento en otros idiomas tras el ajuste no esta verificado y no deberia asumirse a partir del base Qwen3.5.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; no obstante, los datos propietarios de entrenamiento no se distribuyen y podrian tener condiciones propias no detalladas.
- Caveats para produccion: la model card incluye un bug en el ejemplo de Transformers (`inputs.input_ids.shape[3]` en lugar de `shape[1]`), por lo que el codigo de referencia debe revisarse antes de usarlo. Las configuraciones de muestreo con penalizacion de presencia requieren un `LogitsProcessor` personalizado en Transformers, ya que no es un parametro nativo de `generate`.
- Madurez: es el primer lanzamiento de investigacion de SAAI; el ecosistema de cuantizaciones, plantillas y soporte en frameworks de terceros es limitado (217 descargas en el Hub).
- Trazabilidad: no se documentan tokens de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO), lo que dificulta auditar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saai-sa/ASL-4B-v1
- LM Evaluation Harness (herramienta de evaluacion citada): https://github.com/EleutherAI/lm-evaluation-harness
