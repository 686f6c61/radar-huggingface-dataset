# Zubr-AI/zubr-notes-0.5b

## Resumen

Zubr Notes 0.5B es un modelo compacto de 494 millones de parametros especializado en la conversion de dictados de voz y transcripciones sin procesar en notas estructuradas y planes de accion. Lo desarrolla Zubr-AI y parte de Qwen2.5-0.5B-Instruct como modelo base, sobre el que se ha realizado un ajuste fino completo combinado con generacion de tokens restringida por vocabulario (VCTG, por sus siglas en ingles) y grupos semanticos jerarquicos. El modelo se distribuye en formato GGUF y esta pensado para ejecutarse en CPU, dispositivos moviles y entornos con menos de 1 GB de RAM.

Su relevancia radica en el enfoque de inferencia: en lugar de confiar unicamente en el ajuste fino, la VCTG restringe el espacio de busqueda de tokens para imponer una estructura determinista en la salida (cabeceras, fechas, divisas como BYN, USD, EUR o RUB) y evitar derivas de idioma, como la aparicion de caracteres CJK no deseados. El modelo cubre tres idiomas (ruso, bielorruso e ingles) y esta publicado bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-0.5B-Instruct, ajuste fino completo) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Q4_0, Q6_K, Q8_0, F16 |
| Idiomas soportados | Ruso (ru), bielorruso (be), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen2.5-0.5B-Instruct, con 494 millones de parametros y una ventana de contexto de 4.096 tokens. El entrenamiento parte de un ajuste fino completo del modelo base, al que se anade la capa de inferencia VCTG (Vocabulary-Constrained Token Generation) y una estructura de grupos semanticos jerarquicos en tres niveles (grupo general, subgrupos y mini-grupos). Esta jerarquia permite mantener contexto local, rastrear autocorrecciones del hablante a mitad de frase y propagar memoria rodante en grabaciones de audio extensas.

La innovacion principal es la VCTG, que restringe el espacio de busqueda de tokens durante la generacion. Segun la model card, esto produce tres efectos: inferencia rapida en CPU y hardware movil, salida con estilo consistente (cabeceras, fechas y divisas uniformes) y ausencia de deriva de idioma. El motor admite dos modos: filtrado estricto VCTG y sesgo suave de logits mediante el parametro `vctg_boost`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de notas estructuradas a partir de dictados de voz y transcripciones sin procesar.
- Extraccion de metadatos clave: tareas, presupuestos, plazos, responsables y preguntas abiertas.
- Gestion de autocorrecciones a mitad de frase del hablante.
- Planificacion y generacion de planes de accion.
- Soporte trilingue (ruso, bielorruso e ingles) sin mezcla de gramatica entre idiomas.
- Generacion restringida por vocabulario (VCTG) en modo estricto o con sesgo suave de logits.
- Organizacion de transcripciones largas mediante arbol semantico jerarquico de tres niveles.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones a notas accionables: el modelo convierte el dictado o la transcripcion de una reunion en una lista estructurada de tareas, plazos y responsables, gracias a la extraccion de metadatos y a la estructura determinista que impone la VCTG.
- Gestion de tareas personales por voz: un usuario dicta en movil sus pendientes y el modelo genera notas limpias con fechas y presupuestos en la divisa correcta (BYN, USD, EUR o RUB), ejecutandose en el propio dispositivo con menos de 1 GB de RAM.
- Grabaciones de audio extensas: el arbol semantico jerarquico permite procesar dictados largos manteniendo contexto local y memoria rodante entre segmentos, algo util para actas de sesiones prolongadas.
- Atencion al cliente en ruso o bielorruso: el bloqueo de deriva de idioma y la ausencia de mezcla gramatical permiten generar resumenes de conversaciones en el idioma del cliente sin contaminacion de otros idiomas.
- Integracion en aplicaciones de notas con Ollama: el repositorio incluye un `Modelfile` listo para usar, de modo que un equipo puede desplegar el modelo en local con `ollama create` y `ollama run` sin infraestructura adicional.
- Procesamiento por lotes en CPU: con cuantizacion Q4_0 (unos 350 MB) el modelo puede ejecutarse en servidores sin GPU para normalizar y estructurar grandes volumenes de transcripciones de forma economica.
- Asistentes de planificacion para equipos pequenos: el modelo separa preguntas abiertas del resto de metadatos, lo que facilita generar listas de seguimiento a partir de notas de reunion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: menos de 1 GB en total, aproximadamente 500-800 MB incluyendo una ventana de contexto de 4K tokens, segun la model card.
- Tamanos por cuantizacion: Q4_0 unos 350 MB; Q6_K unos 415 MB (recomendada); Q8_0 unos 531 MB; F16 unos 988 MB.
- GPU recomendadas: no se especifican modelos concretos; el modelo esta disenado para CPU y hardware movil, por lo que cualquier GPU consumer con 1 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, dado su reducido tamano.
- Opciones de despliegue: llama-cpp-python con el motor de referencia `zubr_notes_vctg.py` (VCTG + arbol semantico) y Ollama mediante el `Modelfile` incluido. No se mencionan vLLM, TGI ni otros servidores.
- Latencia y throughput: no disponibles; la model card solo indica que la VCTG acelera la generacion en CPU y movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zubr Notes 0.5B | 494M | 4.096 | Notas estructuradas con VCTG, ru/be/en | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-0.5B-Instruct | ~494M | 32.768 | Instrucciones generales, multilingue | Apache-2.0 | safetensors y GGUF en Hugging Face |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable claro es el propio modelo base, Qwen2.5-0.5B-Instruct, que ofrece un contexto mucho mayor (32.768 tokens frente a 4.096) y capacidades generales, pero no incorpora la restriccion de vocabulario ni la estructura jerarquica para notas. No se han identificado en la informacion disponible otros modelos especializados en notas estructuradas con VCTG.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al estar entrenado principalmente en ruso, bielorruso e ingles, es previsible un rendimiento inferior en otros idiomas.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que midan la fidelidad de la extraccion de tareas, plazos o presupuestos.
- La ventana de contexto de 4.096 tokens es reducida frente a los 32.768 del modelo base; las transcripciones muy largas dependen del arbol semantico para no perder informacion.
- Los metadatos del Hub listan los idiomas ru, be y en, mientras que la model card anade es y fr; esta discrepancia debe tenerse en cuenta si se planea usar espanol o frances.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan condiciones adicionales sobre los datos de entrenamiento.
- La model card menciona que `GGUF_MODEL_PATH` debe apuntar a `Qwen_Qwen2.5-0.5B-Instruct.Q6_K.gguf`, un nombre de fichero distinto del listado en el repositorio (`zubr-notes-0.5b.Q6_K.gguf`), lo que puede causar confusion en la configuracion.
- El modelo no declara soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Zubr-AI/zubr-notes-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Los resultados de busqueda web no contienen enlaces relevantes al modelo; los enlaces encontrados (zubr.co, articulos de Wikipedia sobre la clase Zubr y el bisonte europeo) no guardan relacion con este modelo.
