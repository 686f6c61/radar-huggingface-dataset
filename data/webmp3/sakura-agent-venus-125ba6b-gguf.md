# webmp3/Sakura-Agent-Venus-125BA6B-GGUF

## Resumen
Sakura-Agent-Venus-125BA6B-GGUF es una distribucion comunitaria de cuantizaciones GGUF del modelo inclusionAI/Agent-Venus-125BA6B, desarrollado por el equipo Venus de Ant Group. El modelo base es un arquitectura de mezcla de expertos (MoE) de 125.000 millones de parametros (del orden de 51.200 millones en los pesos del Hub) con aproximadamente 6.000 millones de parametros activos por token y capacidad de entrada de imagen, orientado a agentes que operan herramientas, ficheros, navegador y escritorio.

La distribucion publicada por el usuario webmp3 pone a disposicion del ecosistema llama.cpp cinco tamanos de cuantizacion (Q2_K, Q3_K_M, Q4_K_M, Q5_K_M y Q6_K) en dos o tres ficheros de pesos, acompanados de una tabla n-gram compartida entre todos los tamanos que se carga en SSD y no consume VRAM, mas un proyector multimodal (mmproj) para entrada de imagenes. El repositorio ocupa 450,8 GB y acumulaba 4.101 descargas en el momento de la consulta.

Su relevancia ahora es que traslada a un modelo de agentes de gama alta (puntuacion media de 68,2 en 20 benchmarks de agente, frente a 61,0 de su base Qwen3.8-Flash-Next) una ruta de despliegue local en hardware de consumo o de una sola GPU profesional, incluida una variante experimental TQ de 34,0 GB para entornos con unos 38 GB de memoria de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, con codificador de vision para entrada de imagen |
| Parametros totales | Del orden de 51.200 millones en los pesos del Hub (125.000 millones nominales segun el autor) |
| Parametros activos | Aproximadamente 6.000 millones por token |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue; no se especifica la maxima nativa |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K; tabla n-gram en IQ4_NL; proyector en F16; variante TQ experimental aparte |
| Idiomas soportados | Ingles (en) y chino (zh) en la metadatos de la model card; no se especifica cobertura adicional |
| Licencia | qwen-community-1.0 (campo license: other) |
| Formato de pesos | GGUF en multiples particiones (2 o 3 ficheros segun cuantizacion), mas NGRAM GGUF y mmproj GGUF |

## Arquitectura y entrenamiento
La model card identifica el modelo base como construido sobre Qwen3.8-Flash-Next, una arquitectura de mezcla de expertos de 125.000 millones de parametros con 6.000 millones activos por token y capacidad de entrada de imagen. El modelo esta especializado en tareas de agente: uso de herramientas, manipulacion de ficheros, control de navegador y control de escritorio, lo que se refleja en la bateria de evaluaciones publicada (OSWorld, WebArena, MCP-Atlas, Terminal-Bench, SpreadsheetBench, entre otras).

La distribucion GGUF introduce dos particularidades tecnicas relevantes. En primer lugar, una tabla n-gram (PLE) almacenada una sola vez en disco y compartida por todas las cuantizaciones, que se carga mediante el parametro `--ple` de llama.cpp; el autor advierte que sin ella el modelo no carga. En segundo lugar, el desglose entre pesos cuantizados y memoria de contexto: los pesos ocupan entre 53,8 GB (Q2_K) y 115,7 GB (Q6_K), con unos 5 a 6 GB adicionales estimados para un contexto de 32.768 tokens. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento multimodal: la etiqueta de pipeline es image-text-to-text y el modelo requiere el fichero mmproj para procesar imagenes.
- Uso de herramientas y llamada a funciones, evaluado en MCP-Atlas (89,8), Toolathlon-Verified (77,5) y AutomationBench (63,7).
- Control de escritorio y computer use, con capacidades de tipo GUI segun OSWorld-Verified (85,9), OSWorld 2.1 (70,4) y WeaveBench (83,6) en el modelo original.
- Navegacion web y busqueda, segun SaaS-Bench (81,5), WebArena-Verified (67,2), VisBrowse (74,6) y BrowseComp-V3 (60,0).
- Operacion de terminal y manejo de ficheros, segun Terminal-Bench 2.1 (88,8), TUA-Bench (69,5) y Workspace-Bench-Lite (71,7).
- Habilidades y composicion de acciones en multiples pasos, segun SkillsBench (73,2), Skill-Use (76,3) y GAIA2 (64,1).
- Ejecucion de agentes multi-paso mediante API compatible con OpenAI expuesta por llama-server.
- Idioma: ingles y chino, segun la model card.

## Casos de uso
- Automatizacion de escritorio controlada: el modelo puede operar una maquina virtual o un escritorio remoto para completar tareas GUI (85,9 en OSWorld-Verified en el modelo original), lo que permite automatizar flujos administrativos que no tienen API publica.
- Agente de navegador y busqueda en linea: con 67,2 en WebArena-Verified y 74,6 en VisBrowse, puede rellenar formularios, recorrer sitios con autenticacion y consolidar resultados de busqueda en informes.
- Orquestacion de herramientas MCP: con 89,8 en MCP-Atlas, encaja como planificador que invoca servidores MCP concretos (CRUD, base de datos, calendario) en entornos de desarrollo interno.
- Automatizacion de terminal y administracion de ficheros: 88,8 en Terminal-Bench 2.1 lo hace util para agentes que ejecutan comandos de shell, revisan repositorios o reorganizan directorios bajo supervision.
- Manipulacion de hojas de calculo y documentos: 71,7 en Workspace-Bench-Lite y 31,2 en SpreadsheetBench 2 permiten usarlo como asistente que edita plantillas, extrae celdas y valida resultados sin intervencion manual.
- Pipelines de soporte con capturas de pantalla: al aceptar texto e imagen, puede tomar un ticket con una captura de error y diagnosticar el fallo, escalando a un agente humano cuando la confianza sea baja.
- Evaluacion de agentes en entornos aislados: el despliegue con llama-server ofrece una API compatible con OpenAI, por lo que sirve para construir entornos de pruebas de agentes en infraestructura local sin depender de servicios externos.
- Despliegue local con memoria mixta GPU/RAM: la opcion `--n-cpu-moe` permite mantener en CPU parte de los expertos; un Q2_K cabe en una tarjeta de 24 GB con 64 GB de RAM, lo que habilita prototipos de agentes en estaciones de trabajo.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo original sin cuantizar, segun la model card de inclusionAI. El autor advierte de que las cuantizaciones puntuan por debajo y que la degradacion no se ha medido.

| Benchmark | Agent-Venus 125B | Qwen3.8-Flash-Next (base) | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Hy4-Flash | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| OSWorld-Verified | 85,9 | 74,2 | 75,2 | 78,6 | 72,2 | 61,2 |
| OSWorld 2.1 | 70,4 | 58,8 | 69,6 | 64,0 | 68,1 | 60,1 |
| WeaveBench | 83,6 | 68,4 | 80,4 | 77,9 | 57,4 | 55,7 |
| SaaS-Bench | 81,5 | 75,8 | 78,3 | 71,6 | 62,3 | 61,6 |
| WebArena-Verified | 67,2 | 64,9 | 67,1 | 62,1 | 66,1 | 65,5 |
| VisBrowse | 74,6 | 69,2 | 70,4 | 68,1 | 71,0 | 64,5 |
| BrowseComp-V3 | 60,0 | 58,3 | 56,0 | 55,7 | 58,7 | 52,3 |
| MMSearch-Plus | 65,2 | 63,9 | 61,9 | 59,0 | 62,9 | 55,8 |
| MCP-Atlas | 89,8 | 78,5 | 83,9 | 81,0 | 78,0 | 83,0 |
| Toolathlon-Verified | 77,5 | 73,5 | 75,3 | 75,3 | 73,5 | 73,1 |
| AutomationBench | 63,7 | 48,3 | 55,7 | 46,5 | 52,5 | 53,0 |
| GAIA2 | 64,1 | 61,0 | 58,5 | 61,0 | 60,9 | 60,3 |
| SkillsBench | 73,2 | 63,4 | 64,9 | 54,0 | 66,9 | 58,9 |
| Skill-Use | 76,3 | 70,1 | 75,7 | 72,9 | 75,1 | 67,8 |
| Terminal-Bench 2.1 | 88,8 | 86,5 | 87,6 | 84,3 | 83,1 | 85,4 |
| Terminal-Bench 4.1 | 34,3 | 24,2 | 39,4 | 25,3 | 11,6 | 5,6 |
| TUA-Bench | 69,5 | 57,2 | 67,8 | 61,4 | 67,2 | 64,0 |
| ALE-CLI | 34,9 | 26,7 | 36,0 | 29,1 | 31,4 | 27,9 |
| SpreadsheetBench 2 | 31,2 | 27,4 | 27,4 | 30,8 | 29,9 | 24,9 |
| Workspace-Bench-Lite | 71,7 | 68,7 | 63,8 | 68,3 | 66,3 | 65,8 |
| Media de los 20 anteriores | 68,2 | 61,0 | 64,7 | 61,3 | 60,8 | 57,3 |
| Seguridad conductual, media | 85,6 | 72,8 | 80,5 | 74,9 | 75,6 | 77,7 |

No se han publicado mediciones de rendimiento de las cuantizaciones GGUF concretas de este repositorio; solo se indica que Q2_K con tabla n-gram se cargo y ejecuto en CPU con dos prompts cortos (ingles y chino) correctos.

## Requisitos de hardware
- Memoria de GPU estimada para los pesos: 53,8 GB (Q2_K), 67,4 GB (Q3_K_M), 86,2 GB (Q4_K_M), 98,1 GB (Q5_K_M) y 115,7 GB (Q6_K).
- Memoria con contexto de 32.768 tokens: aproximadamente 59, 73, 92, 104 y 121 GB respectivamente.
- Espacio en disco adicional obligatorio: 28,8 GB para la tabla n-gram compartida y 0,9 GB para el proyector de vision.
- GPU recomendadas por cuantizacion (segun calculo del autor, no verificado): Q2_K en 2x RTX 5090, 3x RTX 3090/4090 o Mac de 96 GB; Q3_K_M en RTX PRO 6000 (96 GB), 4x RTX 3090/4090 o equipos de 128 GB como Strix Halo o DGX Spark; Q4_K_M en 4x RTX 5090 o equipos de 128 GB (RTX PRO 6000 va justo); Q5_K_M en 4x RTX 5090 o 192 GB de Mac; Q6_K en 2x RTX PRO 6000, 2x H100 80 GB o Mac de 192 GB.
- Ajuste en GPU de consumo: no cabe integro en una tarjeta de 24 GB, pero con descarga de expertos a RAM (por ejemplo `--n-cpu-moe 48`) el Q2_K es utilizable en una GPU de 24 GB junto con 64 GB de RAM del sistema.
- Opciones de despliegue: llama.cpp en version b13683 o superior con llama-server; tambien existe una variante TQ experimental (34,0 GB en un fichero, requiere otro runtime) para unos 38 GB de memoria de GPU. No se han probado LM Studio ni Ollama, que necesitaran soporte para pasar la tabla separada.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo ni tiempos de carga por cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media de 20) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Agent-Venus-125BA6B-GGUF (esta ficha) | 125B nominales, 6B activos, 51,2B en pesos | 32k en ejemplo; maxima no disponible | Sin medir en cuantizado | qwen-community-1.0 | GGUF en Hugging Face, 5 cuantizaciones mas TQ |
| inclusionAI/Agent-Venus-125BA6B (base oficial) | 125B nominales, 6B activos | No disponible | 68,2 | No disponible en la informacion proporcionada | Pesos oficiales en Hugging Face |
| Qwen3.8-Flash-Next | No disponible | No disponible | 61,0 | No disponible | Base de Agent-Venus, en inclusión |
| DeepSeek-V4.1-Flash-1017 | 1017B segun nombre | No disponible | 64,7 | No disponible | Modelo de referencia en la tabla de benchmarks |
| GLM-5.3-Flash | No disponible | No disponible | 61,3 | No disponible | Modelo de referencia en la tabla de benchmarks |
| Hy4-Flash | No disponible | No disponible | 60,8 | No disponible | Modelo de referencia en la tabla de benchmarks |
| Qwen4-35B-A3B | 35B nominales, 3B activos | No disponible | 57,3 | No disponible | Modelo de referencia en la tabla de benchmarks |

Esta cuantizacion conserva, en teoria, las capacidades del modelo original pero anade una penalizacion no medida por cuantizacion; frente a alternativas mas pequenas como Qwen4-35B-A3B, el 125B gana en todos los benchmarks de agente salvo en Terminal-Bench 4.1, ALE-CLI y algunas pruebas de navegador donde las diferencias se estrechan.

## Limitaciones y advertencias
- Las cuantizaciones aplican perdida de calidad; el autor no ha medido la degradacion respecto al modelo original.
- Los valores de la tabla de benchmarks corresponden al modelo sin cuantizar, no a los ficheros GGUF.
- Los requisitos de hardware son estimaciones calculadas a partir del tamano de los ficheros y no se han probado en las maquinas citadas.
- La ejecucion exige llama.cpp b13683 o posterior y el parametro `--ple` con la tabla n-gram; sin esa tabla el modelo no carga.
- No se ha validado el comportamiento con LM Studio, Ollama ni otros clientes que no permitan pasar la tabla por separado.
- Modelo de agentes: puede actuar sobre el escritorio real del usuario; conviene arrancarlo con permisos restringidos y revisar el alcance de las acciones permitidas.
- Los resultados de seguridad conductual (media 85,6) se midieron sobre el modelo original, no sobre estas cuantizaciones.
- Idiomas documentados limitados a ingles y chino; el uso en castellano no esta respaldado por la model card.
- Licencia qwen-community-1.0 (license: other), con condiciones comerciales no detalladas en la informacion disponible; conviene revisar el fichero LICENSE antes de implantar en produccion.
- Riesgo de alucinacion en tareas de navegador, busqueda y ejecucion de comandos, acentuado por el caracter multi-paso de los agentes, que acumula errores.
- El repositorio completo ocupa 450,8 GB; no es necesario descargarlo entero, pero conviene descargar solo una cuantizacion, la tabla NGRAM y el mmproj.
- Publicacion comunitaria independiente: no es una version oficial de los autores originales.

## Enlaces
- Repositorio GGUF: https://huggingface.co/webmp3/Sakura-Agent-Venus-125BA6B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Variante TQ experimental: https://huggingface.co/webmp3/Sakura-Agent-Venus-125BA6B-TQ-GGUF
- Model card original con benchmarks y resultados de seguridad: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Model card en chino incluida en el repositorio: README_zh.md
- Licencia: fichero LICENSE del repositorio
- Logotipo del proyecto: assets/sakura-logo.svg
