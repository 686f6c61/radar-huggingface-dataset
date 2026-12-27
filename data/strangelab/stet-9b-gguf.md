# strangelab/stet-9b-GGUF

## Resumen

Stet-9B GGUF es la distribucion cuantizada en formato GGUF de Stet-9B, un modelo de 9.000 millones de parametros desarrollado por Strange Lab y especializado en edicion de prosa en ingles: reescritura fiel a la fuente, correccion de estilo y verificacion factual. El paquete incluye un editor principal en cuantizacion Q4_K_M (5,63 GB) y un auditor opcional en F16 (80 MB) que funciona como adaptador LoRA y comprueba el borrador contra el texto de origen.

La relevancia de esta release esta en el ahorro de peso: el par editor-auditor en GGUF ocupa 5,71 GB frente a los 18,07 GB de los pesos BF16 originales, un 68,4% menos, manteniendo los mismos resultados declarados por el autor en las pruebas de edicion (2/4 borradores defectuosos corregidos y 3/5 borradores limpios aprobados sin reparaciones innecesarias). Se ejecuta en llama.cpp y Ollama, lo que permite un flujo de edicion local en dos pasadas sin depender de APIs externas.

El modelo trabaja exclusivamente en ingles y su caso de uso declarado es la reescritura de notas fuente a parrafos y la correccion de textos tecnicos preservando nombres, cifras, unidades y matices.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | no disponible (el ID indica 9B; el recuento de 40,1 M del Hub corresponde solo al adaptador auditor F16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (editor) y F16 (auditor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la organizacion en dos componentes: un editor principal cuantizado a Q4_K_M que genera el borrador y un adaptador LoRA en F16 que actua como auditor. Ambos se cargan en un unico servidor llama.cpp y la pasada de auditoria compara el borrador con el texto fuente para devolver, si procede, un pasaje corregido.

El autor advierte que dos conversiones GGUF de terceros de 3,93 GB no pudieron cargar el auditor sin modificaciones, por lo que el flujo de dos pasadas debe hacerse con los dos ficheros publicados en este repositorio. Tambien indica que el auditor requiere el editor para funcionar y no puede ejecutarse de forma autonoma.

## Capacidades

- Reescritura de prosa en ingles a partir de notas fuente, con instruccion de preservar hechos, nombres, cifras, unidades y cualificaciones.
- Correccion de estilo y proofreading sobre borradores existentes.
- Edicion factual: comprobacion del borrador contra el texto de origen mediante el auditor opcional.
- Generacion de texto de un solo parrafo o pasaje a partir de material estructurado.
- Flujo en dos pasadas (editor + auditor) dentro de un mismo servidor llama.cpp.
- Ejecucion local via llama.cpp y Ollama.
- Modo de razonamiento desactivable en Ollama (`--think=false`); la model card menciona etiquetas think.
- Soporte de tool calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Edicion de documentacion tecnica: el modelo reescribe notas de producto o especificaciones en parrafos limpios manteniendo cifras y unidades, como muestra el ejemplo de la model card con tamanos de modelo (210 MB, 620 MB, 2,7 GB) y la recomendacion de GPU.
- Correccion de articulos y entradas de ayuda: el test con Obsidian Help (12 correcciones y 12 lineas publicadas) muestra un uso realista de proofreading sobre lineas cortas con un prompt enfocado, que logro 8/12 correcciones exactas y 12/12 lineas sin cambios.
- Preparacion de notas de prensa o resumenes internos: convertir puntos sueltos en un parrafo publicable sin anadir suposiciones, con el auditor comprobando que no se pierdan matices.
- Revision de borradores generados por IA: la pasada de auditor detecta errores introducidos y devuelve el pasaje corregido, util en flujos editoriales donde se exige fidelidad a la fuente.
- Edicion offline con requisitos de privacidad: al ejecutarse en llama.cpp/Ollama, el texto no sale de la maquina, adecuado para documentacion confidencial.
- Preprocesado en pipelines de publicacion: integracion del editor Q4_K_M en un script que normalice borradores antes de pasar por revision humana, con el auditor como segundo filtro opcional.
- Asistencia a redaccion tecnica en ingles: redaccion de parrafos a partir de fichas de producto, changelogs o notas de version, con instruccion explicita de no anadir explicaciones.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el model-index y la model card:

| Prueba | Resultado | Notas |
|---|---|---|
| Prueba local Strange Lab — Q4_K_M editor + F16 auditor | 5,71 GB | Peso combinado del par en GGUF |
| Prueba local Strange Lab — BF16 original | 18,07 GB | Referencia de pesos |
| Ediciones que conservan todos los hechos y cualificaciones materiales | 4/5 | Mismo resultado en BF16 y GGUF |
| Borradores defectuosos corregidos sin introducir nuevos errores | 2/4 | Mismo resultado en BF16 y GGUF |
| Borradores limpios aprobados sin reparacion innecesaria | 3/5 | Mismo resultado en BF16 y GGUF |
| Obsidian Help, prompt integrado — correcciones exactas | 0/12 | Stet Q4 en Local GPT 4.3.13 con Ollama, sin auditor |
| Obsidian Help, prompt integrado — lineas publicadas sin cambios | 0/12 | |
| Obsidian Help, prompt integrado — timeouts | 1/24 intentos | Limite de 115 segundos |
| Obsidian Help, prompt enfocado — correcciones exactas | 8/12 | |
| Obsidian Help, prompt enfocado — lineas publicadas sin cambios | 12/12 | |
| Obsidian Help, prompt enfocado — timeouts | 0/24 intentos | Limite de 115 segundos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para el editor Q4_K_M: fichero de 5,63 GB; el autor indica que el par completo editor-auditor pesa 5,71 GB y que la memoria en ejecucion depende de la configuracion del servidor. No se proporciona una cifra exacta de VRAM.
- Auditor F16: 80 MB, requiere el editor cargado; Unsloth Studio puede seleccionar primero el auditor en maquinas pequenas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el autor menciona ejecucion en Mac con Ollama 0.40.22 y el uso de llama.cpp.
- Opciones de despliegue: llama.cpp (servidor unico para editor y auditor), Ollama (`ollama pull hf.co/strangelab/stet-9b-GGUF:Q4_K_M`), Local GPT 4.3.13 con Ollama y Unsloth Studio.
- Latencia y throughput: no disponible; el test con Obsidian Help registro 1 timeout de 24 intentos con limite de 115 segundos usando el prompt integrado y 0 con el prompt enfocado.
- Aviso de compatibilidad: dos conversiones GGUF de terceros de 3,93 GB no cargaron el auditor sin cambios; usar los ficheros del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stet-9B GGUF (Q4_K_M + auditor) | 9B (segun ID; no disponible el recuento | no disponible | 4/5 fidelidad factual, 2/4 reparaciones, 3/5 aprobados | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Stet-9B BF16 original | 9B | no disponible | Mismos resultados declarados que la version Q4_K_M | Apache 2.0 | Hugging Face (5 shards + auditor) |
| Byline-9B Humanizer GGUF | 9B (no disponible el recuento | no disponible | no disponible | no disponible | Hugging Face, Ollama |

El autor menciona Byline GGUF como alternativa para reescrituras mas extensas de borradores generados por IA; no se ofrecen datos comparativos adicionales en la informacion disponible.

## Limitaciones y advertencias

- Idioma: solo ingles; no disponible soporte multilingue.
- Riesgo de edicion no deseada: en el test con Obsidian Help, con prompt integrado no se consiguio ninguna correccion exacta ni se preservaron las 12 lineas publicadas; se recomienda prompt enfocado y revision humana.
- El auditor F16 no funciona de forma autonoma: necesita el editor; no usar cuantizaciones GGUF de terceros sin verificar la carga del adaptador.
- El recuento de 40,1 M de parametros del Hub corresponde al adaptador auditor, no al editor; no debe usarse para estimar VRAM.
- Resultados de benchmarks declarados por el autor y marcados como no verificados.
- No hay datos publicados sobre sesgos, contexto maximo, latencia ni cuantizaciones alternativas (Q5, Q8, etc.).
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos.
- En produccion, conviene revisar la salida antes de publicar y enmarcar la tarea con instrucciones explicitas de preservar hechos, cifras y cualificaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/stet-9b-GGUF
- Modelo base: https://huggingface.co/strangelab/stet-9b
- Release original (arbol de ficheros): https://huggingface.co/strangelab/stet-9b/tree/58c454b36c1d8e046f6fc377a80477cf88f9abb2
- Fichero editor Q4_K_M: https://huggingface.co/strangelab/stet-9b-GGUF/resolve/main/stet-9b-Q4_K_M.gguf?download=true
- Resultados Obsidian Help (JSON): https://huggingface.co/strangelab/stet-9b-GGUF/blob/main/obsidian-proofreading.json
- README con mediciones y limitaciones: https://huggingface.co/strangelab/stet-9b-GGUF/blob/fb0ff1eddb12406f5cdf002261c7e1e62087d357/README.md
- Byline GGUF (alternativa del mismo autor): https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
