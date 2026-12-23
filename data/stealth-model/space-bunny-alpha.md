# stealth-model/space-bunny-alpha

## Resumen

Space Bunny Alpha es una publicacion de cuantizaciones GGUF del modelo MiniMax-M3.1-Flash, alojada por stealth-model bajo el identificador `stealth-model/space-bunny-alpha`. El modelo fue distribuido inicialmente de forma anonima el 23 de septiembre de 2026 como un "stealth model" sin desarrollador declarado; el 19 de octubre de 2026 MiniMax confirmo que se trataba de una version temprana de MiniMax M3.1 Flash. El repositorio contiene los pesos cuantizados en formato GGUF para su ejecucion con llama.cpp, junto con proyectores multimodales y un modelo borrador para decodificacion especulativa.

El modelo base es multimodal (entrada de texto, imagen y video) con una ventana de contexto de 1 millon de tokens, soporte de tool calling y capacidad de razonamiento. Los metadatos del Hub indican 426.186.370.176 parametros totales y un tamano de repositorio de 140,9 GB, lo que refleja una arquitectura de tipo Mixture-of-Experts (el script de ejecucion hace referencia a 60 capas de expertos, aunque el numero de parametros activos no se detalla en la informacion disponible). La relevancia actual radica en que permite ejecutar en hardware propio un modelo de contexto muy largo y capacidades multimodales, algo poco habitual en el ecosistema GGUF.

La cuantizacion mas pequena recomendada (IQ2_XXS, 135 GB en cuatro partes) esta pensada para maquinas de 192 GB de RAM o para una GPU de 32 GB combinada con 128 GB de RAM del sistema. La licencia es la MiniMax Community License, que segun la model card permite uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (60 capas de expertos segun el comando de ejecucion; detalles completos no disponibles) |
| Parametros totales | 426.186.370.176 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GGUF IQ2_XXS (pesos principales); proyectores multimodales en F16, Q8_0, Q6_K y Q4_K; borrador DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax Community License (uso no comercial segun la model card) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un transformer con arquitectura Mixture-of-Experts, inferida a partir de los 426.186 millones de parametros totales y del flag `--n-cpu-moe 60` empleado en el script de llama.cpp, que mantiene las 60 capas de expertos en RAM del sistema. El modelo base, MiniMax-M3.1-Flash, admite entradas de texto, imagen y video, lo que implica un codificador visual integrado mediante los ficheros `mmproj` (proyectores multimodales) distribuidos en el repositorio.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion tecnica destacable, el repositorio incluye un modelo borrador DSpark (`dspark-MiniMax-M3.1-Flash-Q8_0.gguf`, 2,1 GB) para decodificacion especulativa mediante `--spec-type draft-dspark`, que segun la model card ofrece aproximadamente 1,5 veces mas velocidad en tareas de codigo y matematicas. La model card tambien menciona etiquetas think para el modo de razonamiento.

## Capacidades

- Generacion de texto conversacional y razonamiento (modo think mediante etiquetas think).
- Entrada multimodal: texto, imagen y video a traves de los proyectores `mmproj` en cuatro precisiones.
- Contexto largo de hasta 1 millon de tokens.
- Tool calling / function calling (confirmado en la model card).
- Capacidades de agente y razonamiento multi-paso (soportadas por el contexto largo y el tool calling).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa con borrador DSpark para acelerar codigo y matematicas.
- Evaluacion en el benchmark propietario StealthMark 1.10.3, con puntuacion global de 43,1, Inteligencia General 34,3 e Inteligencia Visual 62,7.

## Casos de uso

- Analisis de documentos extensos: con 1 millon de tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo enteras en una sola pasada, evitando tecnicas de troceado y recuperacion.
- Revision de video e imagen en pipelines de inspeccion: los proyectores `mmproj` permiten alimentar fotogramas o imagenes junto con texto para tareas de descripcion, control de calidad visual o moderacion de contenido.
- Asistentes de codigo con tool calling: el modelo puede invocar herramientas y ejecutar razonamiento multi-paso, integrándose en flujos de CI/CD para revision de cambios o generacion de pruebas, con la aceleracion del borrador DSpark en tareas de codigo.
- Atencion al cliente con contexto largo: conversaciones multi-turno que arrastran historial extenso de tickets o documentacion de producto sin perder informacion relevante.
- Agentes autonomos de investigacion: combinacion de contexto de 1M tokens, tool calling y modo de razonamiento para tareas de busqueda y sintesis en varios pasos.
- Despliegue en infraestructura propia con llama.cpp: el formato GGUF y los distintos niveles de cuantizacion permiten ejecutar el modelo en servidores con 192 GB de RAM o en configuraciones hibridas GPU+CPU, algo relevante para entornos con requisitos de privacidad.
- Generacion creativa multimodal: la model card destaca su rendimiento en la tarea Selfie de StealthMark (78,9), orientada a convertir un brief en un personaje original, lo que sugiere uso en diseno de personajes y contenido creativo.

## Benchmarks y rendimiento

Resultados publicados en la model card (benchmark propietario StealthMark 1.10.3):

| Prueba | Puntuacion |
|---|---|
| Benchmark global | 43,1 |
| Inteligencia general | 34,3 |
| Inteligencia visual | 62,7 |
| Selfie | 78,9 |
| Raccoon | 74,3 |
| Beach | 67,8 |
| Mona Lisa | 49,9 |
| Ground Truth | 42,7 |
| Foresight | 35,8 |
| Latch | 34,4 |
| Newton's Mirror | 24,9 |
| Stitchlight | sin finalizar |
| Last Hour | no probado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card indica una velocidad de aproximadamente 300 tokens por segundo en las pruebas de los autores, sin especificar el hardware empleado.

## Requisitos de hardware

- VRAM/RAM: la cuantizacion IQ2_XXS ocupa 135 GB en cuatro partes; la model card la recomienda como minimo para maquinas de 192 GB de RAM o para una GPU de 32 GB con 128 GB de RAM del sistema.
- GPU recomendadas: no se especifican modelos concretos; el script de ejemplo usa `-ngl all -ngld all --n-cpu-moe 60`, descargando las 60 capas de expertos a RAM del sistema y manteniendo el resto en GPU.
- En Mac con 192 GB de memoria unificada se puede omitir el flag `--n-cpu-moe`.
- No cabe en GPU de consumo individuales sin apoyo de RAM del sistema; se requiere una configuracion hibrida GPU+CPU.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de `--mmproj` para multimodal y `--spec-type draft-dspark` para decodificacion especulativa; el repo incluye el borrador DSpark en Q8_0.
- Latencia y throughput: aproximadamente 300 tokens por segundo segun las pruebas de los autores (hardware no especificado); el borrador DSpark aporta unas 1,5 veces mas velocidad en codigo y matematicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Space Bunny Alpha (cuantizacion GGUF de MiniMax-M3.1-Flash) | 426,2 B totales | 1M tokens | Texto, imagen, video | MiniMax Community License (no comercial) | GGUF en este repo |
| MiniMax-M3.1-Flash (version final) | no disponible | 1M tokens | Texto, imagen, video | MiniMax Community License | Hugging Face (MiniMaxAI) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es entre Space Bunny Alpha (version temprana) y la version final MiniMax-M3.1-Flash, enlazada desde la model card; no se incluyen en la informacion los datos numericos de esa comparacion.

## Limitaciones y advertencias

- Licencia MiniMax Community License: segun la model card, permite uso no comercial; cualquier uso comercial requiere revisar los terminos del fichero LICENSE del repositorio.
- El modelo es una version temprana del modelo base, no la version final; la model card enlaza una comparativa con la version final sin detallar las diferencias.
- Los benchmarks disponibles pertenecen a StealthMark, un benchmark propietario de los autores; no hay resultados en benchmarks estandar que permitan comparacion independiente.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; el modo de razonamiento con etiquetas think no garantiza correccion factual.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- Requisitos de hardware muy elevados: incluso la cuantizacion minima recomendada (IQ2_XXS) necesita 135 GB de almacenamiento y configuraciones de 192 GB de RAM o hibridas GPU+CPU.
- La cuantizacion IQ2_XXS implica perdida de precision frente a los pesos originales; no se documentan evaluaciones de degradacion por cuantizacion.
- La model card no detalla sesgos conocidos ni limitaciones de contexto especificas.
- El acceso "stealth" original ha finalizado; el repositorio aloja las cuantizaciones del modelo final bajo la licencia de MiniMax.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/space-bunny-alpha
- Modelo base MiniMax-M3.1-Flash: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Licencia: https://huggingface.co/stealth-model/space-bunny-alpha/blob/main/LICENSE
- Guia del modelo: https://spacebunnyalpha.com/
- Comparativa de tokenizadores: https://spacebunnyalpha.com/#tokenizer-comparison
- Resultados de benchmarks: https://stealthmodels.com/benchmarks/models/space-bunny-alpha
- Comparativa version temprana vs final: https://stealthmodels.com/compare/minimax-m3.1-flash-vs-space-bunny-alpha
- StealthMark: https://stealthmark.ai/
- Benchmark Selfie: https://stealthmark.ai/benchmarks/selfie
- Modelo en StealthMark: https://stealthmark.ai/models/space-bunny-alpha
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Sitio de Stealth Models: https://stealthmodels.com/
