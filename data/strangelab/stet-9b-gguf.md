# strangelab/stet-9b-GGUF

## Resumen

Stet-9B GGUF es la version cuantizada en formato GGUF del modelo Stet-9B, desarrollado por Strange Lab (strangelab). Se trata de un modelo especializado en edicion de texto en ingles: reescritura de prosa, correccion de estilo (copyediting), edicion factual y proofreading con fidelidad a la fuente. Su propuesta diferencial es un flujo de dos pasadas: un editor Q4_K_M que genera el borrador y un auditor F16 (adaptador LoRA) opcional que verifica el resultado contra el texto fuente y puede devolver el pasaje corregido. Ambos corren en un unico servidor llama.cpp.

El lanzamiento es relevante porque reduce el peso combinado de editor y auditor de 18,07 GB (BF16 original) a 5,71 GB en GGUF, un 68,4% menos, manteniendo los mismos resultados en las pruebas declaradas por el autor: 2/4 borradores defectuosos corregidos por completo sin introducir errores nuevos, 3/5 borradores limpios aprobados sin reparaciones innecesarias y 4/5 ediciones que conservan todos los hechos y matizaciones materiales. El modelo esta orientado a ejecucion local en ingles y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: strangelab/stet-9b) |
| Parametros totales | no disponible para el editor; el auditor F16 tiene 40,1 M de parametros (adaptador LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (editor) y F16 (auditor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Stet-9B (tipo de transformer, atencion, datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO). Lo que si se documenta es la organizacion en dos componentes: un editor cuantizado en Q4_K_M de 5.629.108.800 bytes (5,63 GB) que funciona de forma autonoma, y un auditor F16 de 80.243.648 bytes (80 MB) implementado como adaptador LoRA que requiere el editor para ejecutarse. El conjunto suma 5.709.352.448 bytes (5,71 GB), frente a los 18.068.148.864 bytes (18,07 GB) de los cinco shards BF16 originales y el auditor.

La innovacion tecnica destacable es este esquema de edicion en dos pasadas con verificacion contra la fuente: el editor redacta y el auditor comprueba fidelidad factual y puede devolver el pasaje corregido. El autor advierte que dos conversiones de terceros de 3,93 GB no pudieron cargar el auditor sin modificaciones, por lo que recomienda usar los dos ficheros oficiales juntos. Los comandos de ejemplo usan la etiqueta think desactivada (`--think=false`) en Ollama.

## Capacidades

- Generacion de texto en ingles orientada a reescritura de prosa y conversion de notas fuente en parrafos.
- Copyediting y proofreading: correccion de estilo y deteccion de errores en borradores.
- Edicion factual con preservacion de hechos: mantiene nombres, numeros, unidades y matizaciones del texto fuente.
- Auditoria de fidelidad a la fuente mediante el adaptador F16, que puede devolver el pasaje corregido.
- Escritura tecnica con instrucciones de restriccion estricta ("usar solo los hechos proporcionados").
- Ejecucion local en llama.cpp y Ollama, con soporte de modo think desactivable.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Correccion de documentacion tecnica en local: el editor Q4_K_M reescribe pasajes manteniendo cifras y unidades, y el auditor F16 verifica contra la fuente antes de publicar, lo que encaja en flujos donde el contenido no puede salir de la maquina.
- Redaccion de parrafos a partir de notas: convertir notas estructuradas (por ejemplo, listas de especificaciones) en prosa clara sin anadir suposiciones, usando la instruccion de preservar nombres, numeros y matizaciones.
- Proofreading de articulos y ayuda editorial: en la prueba declarada con Obsidian Help, con prompt enfocado obtuvo 8/12 correcciones exactas y 12/12 lineas publicadas sin cambios, lo que lo hace adecuado para revisiones conservadoras que no toquen texto correcto.
- Control de calidad previo a publicacion: el par editor-auditor actua como segunda revision automatizada de borradores generados por IA, detectando errores introducidos respecto al material fuente.
- Asistente de escritura en estaciones de trabajo sin GPU de gran memoria: el par completo pesa 5,71 GB, de modo que puede desplegarse en equipos con recursos moderados frente a los 18,07 GB del BF16.
- Edicion de contenido regulatorio o factual sensible: la metrica de retencion de hechos materiales (4/5) y la posibilidad de auditoria contra la fuente resultan utiles en textos donde una alteracion de una cifra o cualificacion es critica, siempre con revision humana.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Prueba | Metrica | Resultado |
|---|---|---|
| Strange Lab test (Q4 editor + F16 auditor) | Ediciones que conservan todos los hechos y matizaciones materiales | 4/5 |
| Strange Lab test | Borradores defectuosos corregidos por completo sin errores nuevos | 2/4 |
| Strange Lab test | Borradores limpios aprobados sin reparacion innecesaria | 3/5 |
| Strange Lab test | Peso combinado editor + auditor (GGUF) | 5,71 GB |
| Strange Lab test | Peso combinado editor + auditor (BF16) | 18,07 GB |
| Obsidian Help, prompt integrado (Q4 en Local GPT 4.3.13 con Ollama, sin auditor) | Correcciones exactas | 0/12 |
| Obsidian Help, prompt integrado | Lineas publicadas sin cambios | 0/12 |
| Obsidian Help, prompt integrado | Timeouts (24 intentos a 115 s) | 1 |
| Obsidian Help, prompt enfocado | Correcciones exactas | 8/12 |
| Obsidian Help, prompt enfocado | Lineas publicadas sin cambios | 12/12 |
| Obsidian Help, prompt enfocado | Timeouts (24 intentos a 115 s) | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La comparativa BF16 frente a GGUF muestra resultados identicos en las tareas de edicion y auditoria con nombres de runtime ocultos.

## Requisitos de hardware

- Peso en disco: 5,63 GB para el editor Q4_K_M y 80 MB para el auditor F16; 5,71 GB en total.
- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que la memoria en ejecucion depende de la configuracion del servidor. Como referencia, el peso de los ficheros marca un minimo de 5,71 GB de memoria para cargar ambos componentes.
- GPU recomendadas: no disponibles. El autor no publica requisitos de GPU para este modelo.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el peso de 5,71 GB es compatible con tarjetas de 8 GB o mas, pero no hay dato oficial.
- Opciones de despliegue: llama.cpp (ambos componentes en un mismo servidor), Ollama (`ollama pull hf.co/strangelab/stet-9b-GGUF:Q4_K_M`), Unsloth Studio (puede seleccionar primero el auditor de 80 MB en maquinas pequenas).
- Latencia y throughput: no disponibles. En la prueba con Obsidian Help se registraron timeouts a 115 segundos (1 de 24 intentos con prompt integrado, 0 con prompt enfocado), sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stet-9B GGUF | no disponible (editor Q4_K_M 5,63 GB + auditor 80 MB) | no disponible | Edicion de prosa en ingles con auditoria factual | Apache 2.0 | Hugging Face, Ollama |
| Stet-9B (BF16 original) | no disponible | no disponible | Mismo modelo sin cuantizar; 18,07 GB con auditor | Apache 2.0 | Hugging Face |
| Byline GGUF (strangelab) | no disponible | no disponible | Humanizacion de borradores de IA, reescritura extensa | no disponible | Hugging Face, Ollama |

No se dispone de datos de benchmarks estandar ni de especificaciones de arquitectura de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a peso, enfoque y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados; las muestras son muy pequenas (5 ediciones, 4 borradores defectuosos, 5 limpios, 12 correcciones).
- El auditor F16 no funciona por si solo: requiere el editor Q4_K_M. El recuento de 40,1 M de parametros del Hub corresponde al auditor, no al editor.
- Dos conversiones GGUF de terceros de 3,93 GB no cargaron el auditor sin cambios; el flujo de dos pasadas solo esta validado con los ficheros oficiales.
- Con el prompt integrado en la prueba de Obsidian Help no logro ninguna correccion exacta (0/12) y altero las 12 lineas de control; solo con prompt enfocado obtuvo 8/12, lo que indica alta sensibilidad al formato de instruccion.
- Riesgo de alucinacion y de introducir errores nuevos: en la prueba principal solo 2 de 4 borradores defectuosos quedaron completamente corregidos sin errores nuevos.
- Se recomienda revision humana antes de usar el resultado, segun el propio autor.
- No se documentan capacidades de tool calling, agentes, codigo o vision, por lo que no es adecuado para esos usos.
- La licencia Apache 2.0 permite uso comercial, pero no hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/stet-9b-GGUF
- Modelo base: https://huggingface.co/strangelab/stet-9b
- Release original BF16: https://huggingface.co/strangelab/stet-9b/tree/58c454b36c1d8e046f6fc377a80477cf88f9abb2
- Descarga directa del editor Q4_K_M: https://huggingface.co/strangelab/stet-9b-GGUF/resolve/main/stet-9b-Q4_K_M.gguf?download=true
- Mediciones y limitaciones (README): https://huggingface.co/strangelab/stet-9b-GGUF/blob/fb0ff1eddb12406f5cdf002261c7e1e62087d357/README.md
- Resultados de proofreading Obsidian: https://huggingface.co/strangelab/stet-9b-GGUF/blob/main/obsidian-proofreading.json
- Modelo relacionado Byline GGUF: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
