# strangelab/stet-9b-GGUF

## Resumen

Stet-9B GGUF es la distribucion cuantizada en formato GGUF del modelo Stet-9B de Strange Lab, disenada como corrector de estilo (copy editor) local para prosa en ingles. Su proposito es reescribir texto o transformar notas fuente en parrafos manteniendo todos los hechos materiales, nombres, cifras, unidades y matices del original, tarea conocida como edicion fiel a la fuente (source-faithful editing).

El paquete se compone de dos piezas: un editor por cuantizacion Q4_K_M de aproximadamente 5,63 GB y un auditor opcional en F16 de unos 80 MB implementado como LoRA que verifica el borrador contra la fuente y puede devolver el pasaje corregido. Ambos corren en un mismo servidor llama.cpp. Frente a la pareja original en BF16, la version GGUF reduce la descarga de 18,07 GB a 5,71 GB, un 68,4 % menos, manteniendo resultados equivalentes en el conjunto de prueba del autor.

Su relevancia actual reside en que permite ejecutar un flujo de edicion con verificacion factica en maquinas locales (incluso consumer) mediante Ollama o llama.cpp, sin depender de APIs en la nube, con licencia Apache 2.0 y soporte limitado al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 9B, inferido del nombre; detalles arquitectonicos no publicados) |
| Parametros totales | 40,1 M en el archivo F16 auditor (recuento del Hub, sin verificar); editor ~9B segun el nombre, recuento exacto no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (editor, 5.629.108.800 bytes) y F16 (auditor, 80.243.648 bytes) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), distribuido para llama.cpp y Ollama |

## Arquitectura y entrenamiento

No se han publicado detalles tecnicos de la arquitectura del modelo base (`strangelab/stet-9b`) en la informacion disponible. Por nomenclatura y tamano se trata de un modelo de aproximadamente 9.000 millones de parametros; la model card no documenta si es denso o Mixture of Experts, ni su ventana de contexto, composicion del dataset, numero de tokens de entrenamiento o si hubo RLHF/DPO.

La innovacion destacable de esta publicacion es operativa y de producto mas que arquitectonica: el diseno de dos pasadas con un editor y un auditor en forma de adaptador LoRA de 80 MB, empaquetados ambos como GGUF para ejecutarse en un unico servidor llama.cpp. El autor indica que intento dos conversiones de terceros de 3,93 GB y ninguna pudo cargar el auditor sin modificarlo, lo que sugiere que la pareja editor-auditor tiene un acoplamiento especifico de versiones.

## Capacidades

- Edicion y reescritura de prosa en ingles manteniendo hechos materiales, cifras, unidades y cualificaciones.
- Correccion de textos con errores (proofreading) y correccion factica contra una fuente dada.
- Auditoria opcional en dos pasadas: el auditor compara el borrador con la fuente y puede devolver el pasaje corregido.
- Transformacion de notas fuente en parrafos coherentes sin anadir suposiciones ni explicaciones.
- Compatible con Ollama y llama.cpp; soporta el parametro de control de razonamiento estilo `--think=false` en Ollama (etiquetas think).
- Redaccion tecnica y de soporte (tags: technical-writing, writing-assistant, source-faithful).
- Capacidades observadas en pruebas del autor: con prompt enfocado consigue 8/12 correcciones exactas en texto de ayuda de Obsidian y mantiene intactas 12/12 lineas publicadas.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Edicion de articulos tecnicos: el modelo reescribe parrafos manteniendo cifras y cualificaciones exactas, adecuado para documentacion donde alterar un numero o un "solo en modelos grandes" cambia el significado.
- Revision de notas internas: entrada de notas desordenadas y salida de un parrafo limpio usando solo los hechos dados, sin inventar contexto.
- Correccion factica asistida de borradores: flujo de dos pasadas (editor Q4_K_M + auditor F16) para detectar discrepancias entre el borrador y la fuente.
- Control de calidad editorial en local: integrable como paso previo a publicacion en un pipeline de contenidos, ejecutando el par completo en ~5,7 GB de pesos.
- Correccion estilistica en herramientas de escritorio: la model card demuestra compatibilidad con Local GPT con Ollama, util para editores Markdown tipo Obsidian (8/12 correcciones exactas con prompt enfocado).
- Prototipado de asistentes de escritura sin nube: modelos que corren en consumer GPU o Mac con Ollama, apropiado cuando los textos no pueden salir de la organizacion.
- Generacion de parrafos a partir de fuentes estructuradas: especificaciones, notas de producto o fichas con cifras que deben conservarse literales.
- Flujo de revision de menciones: borradores con lineas ya correctas que el modelo debe dejar intactas (en prueba del autor, 3/5 pasadas limpias sin reparaciones innecesarias y 12/12 controles sin cambios con prompt enfocado).

Es importante estructurar prompts enfocados: con el prompt por defecto de la herramienta, la prueba de Obsidian registro 0/12 correcciones exactas y 0/12 lineas de control sin cambios, mientras que con prompt enfocado paso a 8/12 y 12/12 respectivamente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), todos sobre pruebas locales propias y no comparables con productos:

| Prueba | Metrica | BF16 original | Q4_K_M GGUF |
|---|---|---|---|
| Test local Strange Lab (5 ediciones y 9 borradores) | Descarga de pesos editor + auditor | 18,07 GB | 5,71 GB |
| Test local Strange Lab | Borradores con errores corregidos sin anadir errores | 2/4 | 2/4 |
| Test local Strange Lab | Borradores limpios pasados sin reparacion innecesaria | 3/5 | 3/5 |
| Test local Strange Lab | Ediciones que retienen todos los hechos y cualificaciones | 4/5 | 4/5 |
| Obsidian Help, prompt por defecto | Correcciones exactas | — | 0/12 |
| Obsidian Help, prompt por defecto | Lineas publicadas sin cambios | — | 0/12 |
| Obsidian Help, prompt por defecto | Timeouts en 24 intentos a 115 s | — | 1 |
| Obsidian Help, prompt enfocado | Correcciones exactas | — | 8/12 |
| Obsidian Help, prompt enfocado | Lineas publicadas sin cambios | — | 12/12 |
| Obsidian Help, prompt enfocado | Timeouts en 24 intentos a 115 s | — | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Peso en disco de los archivos: editor Q4_K_M 5.629.108.800 bytes (~5,63 GB) mas auditor F16 80.243.648 bytes (~80 MB); total 5.709.352.448 bytes (~5,71 GB). El repositorio completo ocupa 5,7 GB.
- VRAM/RAM para inferencia: no disponible de forma explicita; la model card indica que la memoria en tiempo de ejecucion depende de la configuracion del servidor. Como referencia de peso, el editor Q4_K_M ronda 5,6-6 GB y el auditor apenas 80 MB.
- Cabe en consumer GPU: si el editor Q4_K_M se carga completo en una GPU con 8 GB o mas de VRAM; en GPUs con menos memoria puede ejecutarse via el auditor primero en Unsloth Studio o con offloading en llama.cpp. El autor sugiere seleccionar el auditor de 80 MB primero en maquinas pequenas.
- El auditor necesita el editor para funcionar; el archivo F16 de 80 MB no corre por si solo aunque el Hub liste 40,1 M de parametros.
- Opciones de despliegue: llama.cpp (servidor unico para dos pasadas enol) y Ollama (`ollama pull hf.co/strangelab/stet-9b-GGUF:Q4_K_M`). En Ollama, el autor recomienda ejecutar con `--think=false`. Tambien probado en Local GPT (version 4.3.13) con Ollama.
- Latencia: en la prueba de Obsidian con 24 intentos a limite de 115 s, hubo 1 timeout con prompt por defecto y 0 con prompt enfocado; no se publican throughputs ni tokens por segundo.
- Advertencia de descarga: si aparece F16 como opcion, cambiar a Q4_K_M antes de descargar (la F16 es el auditor, no el editor).

## Comparativa con modelos similares

No se dispone de datos tecnicos publicados del modelo base ni de benchmarks comparativos con alternativas. A continuacion se compara lo poco disponible:

| Aspecto | stet-9b-GGUF (Q4_K_M + auditor) | stet-9b BF16 (original) | byline-9b-humanizer-GGUF (mismo autor) |
|---|---|---|---|
| Tamano de pesos | 5,71 GB | 18,07 GB | no disponible |
| Tipo de tarea | Edicion fiel a la fuente con auditor | Edicion fiel a la fuente con auditor | Humanizacion de borradores IA |
| Despliegue | llama.cpp, Ollama | llama.cpp (shards) | Ollama |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |
| Resultado en test local | 2/4 correcciones, 3/5 limpias, 4/5 hechos | 2/4 correcciones, 3/5 limpias, 4/5 hechos | no disponible |

No hay datos para comparar con otros modelos de edicion de la misma categoria (parametros exactos, contexto, benchmarks estandar).

## Limitaciones y advertencias

- Solo ingles: lengua declarada unica; cualquier texto en otro idioma queda fuera de su alcance documentado.
- Sesgos conocidos: no documentados; al ser un modelo de texto en ingles entrenado por terceros, no se garantiza neutralidad ni ausencia de sesgos de idioma o estilo.
- Riesgo de alucinacion: el propio diseno exige auditor para mitigar cambios facticos; aun asi, el test del autor muestra que solo 4/5 ediciones retuvieron todos los hechos y que en 2/4 borradores con errores no se corrigieron completamente sin nuevos fallos. Revisar siempre el resultado.
- Alto riesgo de inutilidad con prompt generico: con el prompt por defecto de Local GPT en Obsidian, 0/12 correcciones exactas y 0/12 lineas de control sin cambios. Requiere prompts enfocados con instrucciones explicitas de preservar nombres, cifras, unidades y cualificaciones.
- El auditor F16 de 80 MB no funciona solo; necesita el editor. Dos conversiones GGUF de terceros de 3,93 GB no pudieron cargar el auditor sin modificarlo.
- La model card indica que la etiqueta `Q4_K_M` es la del editor y que F16 es el auditor; un usuario puede descargar el archivo equivocado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base no tiene informacion publicada sobre su origen de datos, por lo que no puede auditarse la procedencia del entrenamiento.
- Los resultados del autor son auto-declarados y `verified: false`; no hay benchmarks estandar ni comparadores.
- Longitud de contexto desconocida: pods de texto largo no han sido evaluados.
- No apto para uso como chat generalista, codigo, matematicas ni tareas con herramientas: no se documentan esas capacidades.

## Enlaces

- Hugging Face (repo GGUF): https://huggingface.co/strangelab/stet-9b-GGUF
- Editor Q4_K_M (descarga directa): https://huggingface.co/strangelab/stet-9b-GGUF/resolve/main/stet-9b-Q4_K_M.gguf?download=true
- Modelo base numérico: https://huggingface.co/strangelab/stet-9b
- Relación directa de la base: `base_model: strangelab/stet-9b`
- Modelo previo relacionado: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
- Detalles de medición y limitaciones (README en un commit concreto): https://huggingface.co/strangelab/stet-9b-GGUF/blob/fb0ff1eddb12406f5cdf002261c7e1e62087d357/README.md
- Datos de la prueba Obsidian (interruptor de configuracion y resultado emparejado): https://huggingface.co/strangelab/stet-9b-GGUF/blob/main/obsidian-proofreading.json
