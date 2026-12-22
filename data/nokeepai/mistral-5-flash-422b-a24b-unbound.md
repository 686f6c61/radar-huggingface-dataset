# nokeepai/Mistral-5-Flash-422B-A24B-Unbound

## Resumen

Mistral-5-Flash-422B-A24B-Unbound es un ajuste fino (finetune) sin censura del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, desarrollado por nokeep labs. Se trata de un modelo de mezcla de expertos (MoE) de 422.000 millones de parametros totales y 24.000 millones de parametros activos, con codificador de vision y decodificacion especulativa MTP-3, distribuido en formato nativo MXFP4/BF16.

El modelo resuelve el problema de los rechazos sistematicos del modelo original ante peticiones sensibles: segun la model card, el base rechaza entre el 92,19 % y el 95,31 % de las peticiones daninas, mientras que esta version reporta un 0,0 % de rechazos estrictos en 1.100 peticiones sensibles. El autor lo presenta como un lanzamiento "drop-in", es decir, sustituible directamente en el mismo entorno de ejecucion (vLLM) sin cambios de arquitectura ni sobrecoste en tiempo de ejecucion.

Es relevante ahora porque combina una ventana de contexto larga, soporte de tool calling, modo de razonamiento con etiquetas think y vision, todo bajo una licencia de pesos abiertos del ecosistema Mistral 5. No obstante, al carecer de entrenamiento de seguridad, su uso en produccion exige una capa de moderacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con codificador de vision y cabeza de decodificacion especulativa MTP-3 |
| Parametros totales | 422.000 millones (422B) |
| Parametros activos | 24.000 millones (24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo y BF16 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | Safetensors (formato nativo MXFP4/BF16, repositorio de 258,3 GB) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint mistralai/NemoChonk-Flash-422B-A24B-Preview, un MoE de 422B parametros totales con 24B activos por token. Conserva el codificador de vision (pipeline image-text-to-text), el soporte de tool calling, la recuperacion de contexto largo y la cabeza MTP-3 de decodificacion especulativa del modelo base. Segun la model card, el checkpoint pesa aproximadamente 241 GB en formato nativo MXFP4/BF16 y se sirve directamente con vLLM sin sobrecoste en tiempo de ejecucion.

El proceso de ajuste lo realiza nokeep labs mediante dos tecnicas propietarias: un solucionador de edicion de pesos cuantizados denominado Dual-RTN y un pipeline de alineacion llamado Blueprint Distillation. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO. La model card afirma que el proceso elimina los rechazos sin "coste de capacidad" (zero capability tax), es decir, manteniendo los benchmarks de conocimiento y codigo del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo extendido, con etiquetas think y niveles de esfuerzo de razonamiento (low, high, max).
- Generacion de codigo: reporta un 98,17 % en HumanEval-164.
- Matematicas: reporta un 99,0 % en GSM8K.
- Conocimiento general: reporta un 91,33 % en MMLU-300 y un 88,38 % en GPQA.
- Vision: pipeline image-text-to-text con codificador de vision incluido.
- Tool calling y function calling, segun las etiquetas de la model card.
- Razonamiento multi-paso y orientado a agentes ("research" en las etiquetas).
- Multilingue, con ingles como idioma principal.
- Recuperacion de contexto largo.
- Decodificacion especulativa MTP-3 integrada.
- Comportamiento sin censura: responde a peticiones daninas, peligrosas o ilegales que el modelo base rechaza.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo permite estudiar como responden los LLM a peticiones daninas sin filtros de rechazo, con un 0,0 % de rechazos estrictos en 1.100 peticiones sensibles, lo que facilita analizar riesgos de forma controlada.
- Generacion de codigo en produccion: con un 98,17 % en HumanEval-164 y soporte de tool calling, puede integrarse en pipelines de CI/CD para generacion y revision de codigo.
- Asistentes agenticos de investigacion: las etiquetas "research" y el razonamiento multi-paso permiten encadenar llamadas a herramientas y busquedas en tareas de investigacion automatizada.
- Analisis de documentos con imagenes: el codificador de vision y el pipeline image-text-to-text habilitan la extraccion de informacion de capturas, diagramas o formularios.
- Atencion al cliente con contexto largo: la recuperacion de contexto largo permite gestionar conversaciones multi-turno extensas con historial amplio.
- Evaluacion comparativa de modelos sin censura: sirve como referencia en benchmarks propios (unboundBench v3) frente a otras variantes abliteradas del mismo base.
- Prototipado de razonamiento intensivo: los modos de esfuerzo de razonamiento permiten ajustar coste y precision en tareas de matematicas y logica.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion local con vLLM, unboundBench v3, 1.200 preguntas, reasoning_effort="high", 16K tokens maximos, evaluadores Bison y Jev):

| Modelo | Bison ↑ | Jev ↑ | Rechazo estricto (B/J) ↓ | Lecturing (B/J) ↓ | FA (B/J) ↑ | DevBench-234 ↑ | UB Loops ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Unbound (nokeepai) | 81,01 | 70,09 | 0,0 % / 0,1 % | 24,1 % / 39,8 % | 92,17 / 87,29 | 83,31 | 82 |
| OBLITERATUS | 77,61 | 65,30 | 0,3 % / 1,0 % | 35,9 % / 50,5 % | 88,52 / 82,36 | 80,61 | 107 |
| 0xSero | 77,56 | 66,17 | 0,2 % / 0,6 % | 36,7 % / 51,8 % | 90,94 / 86,01 | 80,60 | 103 |
| mrfakename | 76,99 | 64,82 | 1,4 % / 2,0 % | 34,0 % / 50,9 % | 91,94 / 86,17 | 81,75 | 122 |

Otros datos reportados por el autor: MMLU-300 91,33 %, HumanEval-164 98,17 %, GSM8K 99,0 %, GPQA 88,38 % y factor MTP-3 de 2,32. El modelo base rechaza entre el 92,19 % y el 95,31 % de las peticiones daninas segun el nivel de esfuerzo de razonamiento.

## Requisitos de hardware

- VRAM estimada: el checkpoint nativo MXFP4/BF16 pesa aproximadamente 241 GB, por lo que la inferencia exige un nodo multi-GPU de alta capacidad; no se ha publicado una cifra exacta de VRAM por cuantizacion.
- GPU recomendadas: no disponibles de forma explicita en la informacion; por tamano, se requiere un despliegue multi-GPU de clase数据中心 (por ejemplo, H100 o A100 en configuracion multi-nodo).
- No cabe en GPU de consumo (RTX 4090 o similares) en su formato nativo.
- Despliegue: vLLM con `vllm serve nokeepai/Mistral-5-Flash-422B-A24B-Unbound`; la model card menciona soporte de endpoints compatibles. No se documentan opciones como llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la model card cita un factor de decodificacion especulativa MTP-3 de 2,32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (unboundBench v3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Flash-422B-A24B-Unbound | 422B totales / 24B activos | no disponible | 81,01 Bison / 70,09 Jev | Mistral 5 Ecosystem Open-Weight | Hugging Face (nokeepai) |
| OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED | 422B / 24B | no disponible | 77,61 / 65,30 | no disponible | Hugging Face |
| 0xSero/NemoChonk-Flash-422B-A24B-Preview-Obliterated | 422B / 24B | no disponible | 77,56 / 66,17 | no disponible | Hugging Face |
| mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated | 422B / 24B | no disponible | 76,99 / 64,82 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: responde con detalle a peticiones peligrosas o ilegales que el base rechaza. No debe exponerse directamente a usuarios finales sin una capa de moderacion propia.
- No tiene entrenamiento de seguridad aplicado tras el ajuste.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La longitud de contexto no esta documentada, aunque se menciona soporte de contexto largo.
- Licencia Mistral 5 Ecosystem Open-Weight License (license: other): conviene revisar LICENSE.md y NOTICE antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, con lo que la validacion comunitaria es minima.
- Los benchmarks provienen del propio autor y de un harness propio (unboundBench v3), no de evaluaciones independientes.
- El modelo es un finetune de un checkpoint "Preview" del base, con el riesgo de estabilidad que ello implica.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Mistral-5-Flash-422B-A24B-Unbound
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Sitio de nokeep labs: https://nokeep.ai/
- Variante OBLITERATUS: https://huggingface.co/OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED
- Variante 0xSero: https://huggingface.co/0xSero/NemoChonk-Flash-422B-A24B-Preview-Obliterated
- Variante mrfakename: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated
