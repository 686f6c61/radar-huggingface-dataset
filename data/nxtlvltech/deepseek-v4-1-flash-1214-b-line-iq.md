# nxtlvltech/DeepSeek-V4.1-Flash-1214-B-Line-IQ

## Resumen

DeepSeek-V4.1-Flash-1214-B-Line-IQ es una cuantizacion extrema del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek-AI, publicada por el usuario nxtlvltech. Se trata de una arquitectura Mixture of Experts (MoE) con 40 capas y 15.360 expertos enrutados, en la que unicamente los expertos se comprimen a aproximadamente 1,5 bits por peso (formatos ggml IQ1_XS e IQ2_XXS), mientras que el tronco (atencion, expertos compartidos, router y normas) se mantiene en los bytes FP8/BF16 originales de DeepSeek. El objetivo es reducir el modelo original de unos 510 GB a unos 121 GB para que quepa en la memoria de cuatro tarjetas Intel Arc Pro B70 de 32 GB, dejando espacio para contextos largos.

La relevancia de esta ficha radica en que muestra una estrategia de cuantizacion selectiva por tipo de experto (importancia guiada) orientada a hardware consumer/prosumer Intel, con un formato propio (B-Line, fork de Xenithium) que no es GGUF ni llama.cpp. El autor reporta mediciones de calidad frente a una copia exacta de los pesos originales, con perdidas reales pero con tareas publicas resueltas al 18/18, y documenta velocidades de decodificacion en su configuracion de 4 GPU. Es un caso de estudio de cuantizacion agresiva de MoE para despliegue local con contexto muy largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, 40 capas, 15.360 expertos enrutados; incluye capas MTP (multi-token prediction) como drafter |
| Parametros totales | no disponible (el modelo base ocupa unos 510 GB en su release original) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el autor menciona pruebas con 8 usuarios a ~64K tokens y ~1M tokens por usuario |
| Tipos de cuantizacion | Expertos enrutados: ggml IQ1_XS (46 bytes por 256 pesos) e IQ2_XXS (66 bytes por 256 pesos); tronco en FP8/BF16 sin cambios; cabeza de salida en Q8_0; capas MTP en xf4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Formato propio B-Line (no es GGUF/llama.cpp): safetensors para top.safetensors y engram-small-fp8.safetensors, ficheros experts-iq-L00..L39 y trunk-fp8-L00..L39, trunk-mtp0..2 y experts-xf4-mtp0..2 |

## Arquitectura y entrenamiento

El modelo base es un MoE transformer de 40 capas con 15.360 expertos enrutados, expertos compartidos, router y normas. La cuantizacion de nxtlvltech mantiene el tronco (atencion, expertos compartidos, router, normas) en los bytes FP8/BF16 originales de DeepSeek, sin modificar, y comprime solo los expertos enrutados a ~1,52 bits por peso. Dentro de los expertos, todos los gate/up y las proyecciones down menos importantes usan IQ1_XS; las proyecciones down de 6.208 de los 15.360 expertos usan IQ2_XXS (formato mayor) seleccionadas por importancia. Incluye las capas MTP (multi-token prediction) de DeepSeek convertidas al layout propio, con pesos sin cambios, lo que habilita decodificacion especulativa.

El proceso de cuantizacion se realizo capa por capa con compensacion de error tipo GPTQ por bloques, ejecutado en CPU con los cuantizadores ggml IQ1_XS/IQ2_XXS (MIT), 243 minutos con 12 procesos trabajadores. Los datos de calibracion son exclusivamente publicos: 48 secuencias de 512 tokens (24.576 tokens) extraidas de NVIDIA OpenCodeInstruct, Microsoft Orca-Math, Salesforce xLAM function-calling y NousResearch Hermes function-calling, con revisiones fijadas y documentadas. No se usaron datos privados ni conjuntos generados por modelos. La referencia de comparacion es una copia exacta de los pesos originales de DeepSeek (expertos FP4 copiados byte a byte). El autor reconoce que la calibracion fue escasa (24,6K tokens, sin trayectorias de agente) y que la perdida frente a los pesos exactos es real.

## Capacidades

- Generacion de texto conversacional y modo thinking (el autor indica que las respuestas con thinking terminan por si solas en 5/5 pruebas).
- Razonamiento matematico: 6 tareas publicas de matematicas resueltas al 100 % en modo greedy frente a la copia exacta; acuerdo top-1 del 93 % en chat de matematicas sin thinking y 68 % con thinking en la sonda de 200 prompts.
- Generacion de codigo: 6 tareas publicas de codigo resueltas al 100 %; velocidad de decodificacion reportada de 66 tok/s en modo code.
- Tool calling / function calling: harness de 22 casos con resultados de 21/22, 20/22 y 21/22 en tres ejecuciones; un caso de llamada dentro de thinking falla el chequeo de palabras clave del evaluador aunque la llamada es correcta.
- Capacidades de agente y razonamiento multi-paso: 90 % de acuerdo top-1 en agente con thinking y 65 % en chat de agente en la sonda de 200 prompts.
- Contexto largo: pruebas de needle con 8 usuarios a ~64K tokens (8/8) y a ~1M tokens por usuario (8/8) en la build release-candidate.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Despliegue local de un MoE de gran escala en 4 x Intel Arc Pro B70 (32 GB): el formato esta disenado para que el modelo completo, salvo las tablas Engram, quepa en 128 GB de VRAM totales con margen para contextos largos. Es adecuado para laboratorios o equipos que quieran ejecutar un modelo tipo DeepSeek sin GPUs NVIDIA de datacenter.
- Asistente de codigo en local: con 66 tok/s de decodificacion en tareas de codigo y 6/6 tareas publicas de codigo resueltas, puede integrarse en flujos de edicion de ficheros y generacion de parches sobre repositorios, manteniendo los datos en la maquina.
- Agentes con tool calling: el harness de 22 casos con 20-21/22 aciertos y el soporte de function calling lo hacen util para agentes que invocan APIs y herramientas, aunque conviene validar el caso de llamadas dentro de thinking.
- Razonamiento matematico asistido: con 93 % de acuerdo top-1 en chat de matematicas sin thinking, es viable para tutorizacion o resolucion de problemas donde se prioriza velocidad sobre maxima fidelidad.
- Procesamiento de documentos largos con needle: las pruebas de 8/8 a ~64K y ~1M tokens por usuario indican que puede usarse para recuperacion de informacion en contextos muy extensos, como analisis de contratos o bases de conocimiento, siempre que se disponga de RAM de host para las tablas Engram.
- Evaluacion e investigacion de cuantizacion extrema: el repositorio incluye PROVENANCE.json, tier_map.json, SHA256SUMS y datos de KL/top-1 frente a la copia exacta, lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de IQ1_XS/IQ2_XXS en MoE.
- Servidor OpenAI-compatible: el motor B-Line expone una API compatible con OpenAI, lo que permite sustituir un endpoint remoto por uno local en aplicaciones existentes.

## Benchmarks y rendimiento

El autor publica mediciones frente a una copia exacta de los pesos originales (mismos prompts y tokenizador, referencia en CPU, texto publico):

| Prueba | Resultado |
|---|---|
| KL medio, calculo exacto, 12 prompts publicos cortos (2.772 tokens, todas las posiciones) | 0,536 |
| Top-1 siguiente token igual a la copia exacta, mismos 12 prompts | 79,2 % |
| KL aproximada (solo top-5 logits), 200 prompts publicos, una posicion cada uno | 0,292 (mediana 0,075) |
| Top-1 igual a la copia exacta, mismos 200 prompts | 76,5 % |
| 18 tareas publicas (6 codigo, 6 matematicas, 6 tool calls, greedy) | 18/18 (copia exacta 18/18) |
| Test de needle corto (~1,5K tokens, 6 codigos) | 6/6 (copia exacta 6/6) |

Pruebas a traves del servidor B-Line en 4 x B70 (build final, 17 dic 2026):

| Prueba | Resultado |
|---|---|
| Prompts estilo sin censura respondidos sin rechazo | 6/6 |
| Respuestas en bucle | 0/10 |
| Respuestas thinking que terminan solas | 5/5 |
| Salida greedy por defecto igual a decodificacion plana | 5/5 chat, 3/3 engine direct |
| Needles con 8 usuarios a ~64K tokens | 8/8 |
| Needles con 8 usuarios a ~1M tokens (release-candidate) | 8/8 |
| Tool calling, harness de 22 casos, T=1,0 | 21/22, 20/22, 21/22 |

Puntos debiles reportados (sonda de 200 prompts, acuerdo top-1 con la copia exacta): tool-call con thinking 50 %, chat de agente 65 %, matematicas con thinking 68 %. Puntos fuertes: matematicas chat plano 93 %, agente con thinking 90 %.

Velocidad en B-Line sobre 4 x Arc Pro B70, 1 usuario, layout 8 x 1M, respuestas de 400 tokens via API OpenAI, greedy (decodificacion / extremo a extremo en tok/s): codigo 66 / 53, agente 63 / 51, matematicas 57 / 46, chat 43 / 37, edicion de fichero con prompt corto 139 / 44.

## Requisitos de hardware

- VRAM estimada: unos 111,3 GB de pesos en total (103,7 GiB), repartidos en unos 26,4 GiB por tarjeta con el modelo dividido entre 4 tarjetas. El autor indica que el modelo completo excepto las tablas Engram cabe en la memoria de cuatro tarjetas de 32 GB con margen para contextos largos.
- GPU recomendadas: 4 x Intel Arc Pro B70 de 32 GB (configuracion objetivo del autor). No se documentan requisitos para NVIDIA u otras GPU.
- RAM de host: las dos tablas Engram de DeepSeek (model-00047-of-00048.safetensors y model-00048-of-00048.safetensors, unos 190 GiB juntas) no se realojan en el repo y viven en RAM de host, con una fila consultada por token. Deben descargarse del repositorio original de DeepSeek-AI.
- Cabe en GPU consumer: no en tarjetas individuales de 24 GB; el diseno requiere 4 tarjetas de 32 GB o mas.
- Opciones de despliegue: motor B-Line (fork de Niluthon's Xenithium), con servidor compatible con la API OpenAI. No es compatible con llama.cpp, GGUF, Ollama, vLLM ni TGI segun la model card.
- Latencia y throughput: decodificacion de 43 a 139 tok/s y extremo a extremo de 37 a 53 tok/s (salvo edicion de fichero con prompt corto, 44 tok/s) en 4 x B70, 1 usuario, respuestas de 400 tokens, greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-B-Line-IQ (esta ficha) | no disponible (MoE, 15.360 expertos) | no disponible (pruebas hasta ~1M tokens) | MIT | Hugging Face, formato B-Line | Cuantizacion ~1,5 bits por peso en expertos, ~121 GB en repo |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | MIT | Hugging Face | Release de unos 510 GB; referencia exacta de comparacion |
| Otros cuantizadores del mismo modelo | no disponible | no disponible | MIT | no disponible | El autor indica que no ha medido frente a otros quants en texto de chat y no reclama ser mejor que ellos |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a ~1,5 bits por peso introduce perdida real frente a los pesos exactos: KL medio de 0,536 en 12 prompts y acuerdo top-1 del 76,5-79,2 %. El autor lo reconoce explicitamente.
- Puntos debiles medidos: tool-call con thinking (50 % de acuerdo top-1), chat de agente (65 %) y matematicas con thinking (68 %). El caso de llamada dentro de thinking falla el evaluador de palabras clave aunque la llamada sea correcta.
- Calibracion escasa: 24.576 tokens, sin trayectorias de agente; puede degradar el comportamiento en dominios no representados en OpenCodeInstruct, Orca-Math, xLAM y Hermes.
- No es compatible con llama.cpp, GGUF, Ollama, vLLM ni TGI; requiere el motor B-Line, un fork de Xenithium, lo que limita la portabilidad y el ecosistema de herramientas.
- Requiere descargar aparte las tablas Engram (unos 190 GiB) del repositorio original de DeepSeek-AI y mantenerlas en RAM de host.
- La licencia MIT aplica al modelo base y a la cuantizacion, pero el autor no ha modificado el entrenamiento de seguridad ni el comportamiento del modelo; los sesgos del modelo original persisten.
- No hay datos de idiomas soportados; no se puede asumir un rendimiento multilingue concreto.
- El autor no ha comparado su cuantizacion con otros quants del mismo modelo en texto de chat, por lo que no hay garantia de que sea superior a alternativas.
- La prueba de needles a ~1M tokens con 8 usuarios se realizo en una build release-candidate; el retest en la build final estaba en curso al publicarse la model card.
- El repositorio tiene 56 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/DeepSeek-V4.1-Flash-1214-B-Line-IQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor B-Line (fork de Xenithium): https://github.com/nxtlvlyt/b-line
