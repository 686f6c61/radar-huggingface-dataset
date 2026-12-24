# nxtlvltech/DeepSeek-V4.1-Flash-1214-B-Line-IQ

## Resumen

DeepSeek-V4.1-Flash-1214-B-Line-IQ es una cuantización del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` de DeepSeek-AI, publicada por el usuario nxtlvltech. Se trata de una versión optimizada para ejecutarse en cuatro tarjetas Intel Arc Pro B70 de 32 GB, en lugar de los aproximadamente 510 GB del modelo original en FP4/FP8. La cuantización mantiene el tronco (atención, expertos compartidos, router y normas) en la precisión original de DeepSeek (FP8/BF16) y comprime únicamente los 15.360 expertos ruteados a unos 1,52 bits por peso, lo que reduce el tamaño total del repositorio a unos 121 GB.

La arquitectura es la del modelo base: un transformer MoE con 40 capas y 384 expertos ruteados por capa, más capas MTP (multi-token prediction) y tablas Engram que no se incluyen en el repositorio. El formato no es GGUF ni llama.cpp, sino un formato propio asociado al motor B-Line, con un tipo de cuantización IQ diferente por experto (IQ1_XS o IQ2_XXS según su importancia).

La relevancia de esta ficha radica en que permite evaluar una cuantización agresiva de un modelo MoE grande para hardware de consumo o prosumer (tarjetas Intel Arc), con métricas de degradación medidas explícitamente (KL media de 0,536 y coincidencia top-1 del 79,2 % con los pesos exactos en 12 prompts públicos) y con la advertencia de que la pérdida de calidad es real y no se ha comparado con otras cuantizaciones del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos ruteados por capa), con capas MTP y tablas Engram externas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor prueba escenarios de hasta aproximadamente 1M tokens con el motor B-Line) |
| Tipos de cuantizacion | Expertos ruteados: IQ1_XS (46 bytes por 256 pesos) e IQ2_XXS (66 bytes por 256 pesos), aproximadamente 1,52 bits por peso; tronco en FP8/BF16 sin cambios; cabeza de salida en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Formato propio de B-Line (no GGUF / llama.cpp): ficheros `experts-iq-L00..L39`, `trunk-fp8-L00..L39`, `top.safetensors`, `trunk-mtp0..2`, `experts-xf4-mtp0..2`, `engram-small-fp8.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos ruteados por capa, más expertos compartidos, router y capas de multi-token prediction (MTP) que actúan como drafter. La cuantización respeta esa estructura: el tronco (atención, expertos compartidos, router, normas) se mantiene en FP8/BF16 sin modificar; los expertos ruteados se comprimen a IQ1_XS (46 bytes por 256 pesos) y, para 6.208 de los 15.360 expertos, la proyección down se eleva a IQ2_XXS (66 bytes por 256 pesos) según su importancia. Las capas MTP se convierten al formato del motor pero mantienen sus pesos sin cambios.

El proceso de cuantización se hizo capa por capa con compensación de error al estilo GPTQ por bloques, sobre CPU, con los cuantizadores ggml IQ1_XS e IQ2_XXS (licencia MIT), en 243 minutos con 12 procesos trabajadores. Los datos de calibración son exclusivamente públicos: 48 secuencias de 512 tokens (24.576 tokens) extraídas de NVIDIA OpenCodeInstruct, Microsoft Orca-Math, Salesforce xLAM function-calling y NousResearch Hermes function-calling, en revisiones fijadas. No se usaron datos privados ni conjuntos generados por modelos; los prompts de evaluación están separados. Los comandos exactos, versiones de herramientas y hashes de scripts están en `PROVENANCE.json`.

## Capacidades

- Generación de texto y conversación multi-turno, con modo de razonamiento opcional (etiquetas think) que finaliza por sí mismo según las pruebas del autor (5/5).
- Generación de código: el autor reporta 18/18 en 18 tareas públicas (6 de código, 6 de matemáticas, 6 de tool calling) en modo greedy.
- Razonamiento matemático: pruebas de matemáticas con y sin modo thinking; coincidencia top-1 del 93 % en matemáticas chat y del 68 % en matemáticas con thinking frente a los pesos exactos.
- Tool calling / function calling: arnés de 22 casos con tres ejecuciones en el build final, con resultados de 21/22, 20/22 y 21/22.
- Capacidad de agente y razonamiento multi-paso: el autor reporta 90 % de coincidencia top-1 en "agent thinking" y 65 % en "agent chat".
- Contexto largo: pruebas con 8 usuarios simultáneos a aproximadamente 64K tokens (8/8) y a aproximadamente 1M tokens en un build candidato anterior (8/8); la repetición en el build final estaba en curso al publicar la model card.
- Recuperación en contexto (needle test): 6/6 en pruebas cortas de aproximadamente 1,5K tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- El modelo base no modifica el entrenamiento de seguridad ni el comportamiento original; el autor indica que las respuestas a prompts de estilo sin censura se respondieron sin rechazo en 6/6 casos (evaluación por lectura).

## Casos de uso

- Despliegue en clúster de cuatro Intel Arc Pro B70 (32 GB cada una): el modelo completo, salvo las tablas Engram, cabe en 4 x 32 GB con aproximadamente 26,4 GiB por tarjeta, dejando margen para contextos largos. Es el escenario principal para el que se diseñó esta cuantización.
- Atención al cliente o chat multi-turno con contexto largo: el motor B-Line soporta escenarios de 8 usuarios simultáneos a 64K tokens y, en pruebas previas, a 1M tokens, lo que permite conversaciones largas o documentos extensos en contexto.
- Asistentes de programación y edición de ficheros: el autor reporta velocidades de 66 tok/s en decodificación y 53 tok/s de extremo a extremo en código, y 139 tok/s en decodificación para edición de ficheros con prompt corto, lo que hace viable la edición asistida en local.
- Automatización con tool calling: el modelo supera 20/22 casos en un arnés de 22 pruebas de llamadas a funciones, adecuado para pipelines donde el modelo debe invocar herramientas externas, aunque el autor advierte que el caso de "call-inside-thinking" falla la comprobación de palabras clave del evaluador.
- Evaluación y experimentación con cuantizaciones agresivas de MoE: el repositorio incluye `tier_map.json`, `manifest.json`, `PROVENANCE.json` y `SHA256SUMS`, lo que permite reproducir el proceso y auditar qué experto usa qué formato.
- Investigación sobre degradación de calidad por cuantización: las métricas de KL media (0,536 en cálculo exacto; 0,292 aproximada) y la coincidencia top-1 (79,2 % y 76,5 %) sirven como referencia para estudiar el impacto de formatos de 1,5 bits por peso en modelos MoE.
- Ejecución en entornos con memoria de host abundante: las tablas Engram (aproximadamente 190 GiB) viven en RAM de host y se consultan por fila en cada token, por lo que el caso de uso requiere un servidor con suficiente RAM además de las GPU.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia (copia exacta de pesos de DeepSeek) |
|---|---|---|
| KL media, cálculo exacto, 12 prompts públicos cortos (2.772 tokens, todas las posiciones) | 0,536 | — |
| Coincidencia top-1 con la copia exacta, mismos 12 prompts | 79,2 % | — |
| KL aproximada (solo top-5 logits), 200 prompts públicos, una posición cada uno | 0,292 (mediana 0,075) | — |
| Coincidencia top-1 con la copia exacta, mismos 200 prompts | 76,5 % | — |
| 18 tareas públicas (6 código, 6 matemáticas, 6 tool calls, greedy) | 18/18 | 18/18 |
| Needle test corto (aproximadamente 1,5K tokens, 6 códigos) | 6/6 | 6/6 |
| Tool calling, arnés de 22 casos, T=1,0, build final | 21/22, 20/22, 21/22 (tres ejecuciones) | — |
| Needles con 8 usuarios a aproximadamente 64K tokens | 8/8 | — |
| Needles con 8 usuarios a aproximadamente 1M tokens (build candidato anterior) | 8/8 | — |
| Respuestas a prompts de estilo sin censura | 6/6 sin rechazo | — |
| Bucles en respuestas (10 pruebas) | 0/10 | — |
| Respuestas con thinking que terminan solas | 5/5 | — |

Puntos débiles declarados por el autor (coincidencia top-1 con la copia exacta, sonda de 200 prompts): tool-call con thinking 50 %, chat de agente 65 %, matemáticas con thinking 68 %. Puntos fuertes: matemáticas chat 93 %, agent thinking 90 %.

Velocidades medidas por el autor con el motor B-Line en 4 x Arc Pro B70, 1 usuario, disposición 8 x 1M, respuestas de 400 tokens por la API de OpenAI, greedy (decodificación / extremo a extremo en tok/s): código 66/53, agente 63/51, matemáticas 57/46, chat 43/37, edición de ficheros con prompt corto 139/44. La decodificación simple en el mismo preset es de 43 tok/s para todas las clases.

## Requisitos de hardware

- VRAM: el modelo, excluidas las tablas Engram, ocupa 111,3 GB (103,7 GiB) en los ficheros de pesos, lo que supone aproximadamente 26,4 GiB por tarjeta al repartirlo entre cuatro tarjetas.
- GPU recomendadas: cuatro Intel Arc Pro B70 de 32 GB, que es la configuración de referencia del autor. No hay datos de ejecución en A100, H100 u otras GPU.
- GPU de consumo: el formato necesita el motor B-Line y un total de memoria superior a 100 GB, por lo que no cabe en una única GPU de consumo de 24 GB; sí cabe en un clúster de cuatro tarjetas de 32 GB como las citadas.
- RAM de host: las tablas Engram (aproximadamente 190 GiB entre los dos ficheros `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`) deben residir en RAM de host; no se incluyen en el repositorio y se obtienen del repositorio original de DeepSeek-AI.
- Opciones de despliegue: motor B-Line con servidor compatible con la API de OpenAI (https://github.com/nxtlvlyt/b-line). No es compatible con llama.cpp, GGUF, vLLM, Ollama ni TGI según la información disponible.
- Latencia y throughput: decodificación de 43 a 66 tok/s según la clase de tarea, y 37 a 53 tok/s de extremo a extremo, con 1 usuario y respuestas de 400 tokens en la configuración de 4 x B70.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | MIT | Pesos FP4/FP8 de DeepSeek (aproximadamente 510 GB) | Referencia exacta contra la que se mide esta cuantización; requiere mucho más espacio que 4 x 32 GB |
| DeepSeek-V4.1-Flash-1214-B-Line-IQ (esta ficha) | no disponible | no disponible | MIT | Formato B-Line (aproximadamente 121 GB en repo, más tablas Engram externas de aproximadamente 190 GiB en RAM) | KL media 0,536 y top-1 del 79,2 % frente a los pesos exactos en 12 prompts públicos |
| Otras cuantizaciones del mismo modelo | no disponible | no disponible | no disponible | no disponible | El autor declara que no ha comparado esta cuantización con otras cuantizaciones del modelo en texto de formato chat |

No se dispone de datos de modelos comparables de la misma categoría (MoE cuantizado a muy baja precisión para hardware Intel Arc) en la información proporcionada.

## Limitaciones y advertencias

- La KL media de 0,536 es alta según el propio autor; la pérdida frente a los pesos exactos es real y el formato es de aproximadamente 1,5 bits por peso.
- La calibración fue escasa (24,6K tokens, sin trayectorias de agente), lo que puede sesgar el comportamiento en tareas de agente o de razonamiento.
- Puntos débiles medidos: tool-call con thinking (50 % de coincidencia top-1), chat de agente (65 %) y matemáticas con thinking (68 %) frente a los pesos exactos.
- El caso de tool calling "call-inside-thinking" falla la comprobación de palabras clave del evaluador aunque la llamada en sí sea correcta.
- El formato es propietario del motor B-Line y no es compatible con GGUF, llama.cpp, vLLM, Ollama ni TGI; requiere el motor B-Line y, previsiblemente, adaptación o contribución para otros entornos.
- Las tablas Engram no están en el repositorio y deben descargarse del repositorio original de DeepSeek-AI (aproximadamente 190 GiB); además, requieren RAM de host significativa.
- No se han medido resultados equivalentes en 1M tokens con el build final al publicarse la model card; el resultado 8/8 a 1M tokens corresponde a un build candidato anterior.
- El autor no ha comparado esta cuantización con otras cuantizaciones del mismo modelo en texto de formato chat, por lo que no hay evidencia de que sea mejor que otras alternativas.
- Al ser una cuantización del modelo base, hereda los sesgos y riesgos de alucinación de DeepSeek-V4.1-Flash-1214; no se ha modificado el entrenamiento de seguridad.
- La licencia MIT del modelo base se mantiene en esta cuantización según la model card, pero el autor remite a DeepSeek-AI como titular de los derechos del modelo original.
- Los idiomas soportados no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/DeepSeek-V4.1-Flash-1214-B-Line-IQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Ficheros de procedencia citados en la model card (no enlazados como URL): `PROVENANCE.json`, `PROVENANCE-DATASETS.json`, `DATASETS-ALLOWLIST.md`, `SHA256SUMS`, `tier_map.json`, `manifest.json`
