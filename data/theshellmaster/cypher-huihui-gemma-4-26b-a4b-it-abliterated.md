# TheShellMaster/cypher-Huihui-gemma-4-26B-A4B-it-abliterated

## Resumen

cypher-Huihui-gemma-4-26B-A4B-it-abliterated es una publicacion de pesos GGUF realizada por el usuario TheShellMaster para alimentar a Cypher, su agente de codificacion basado en OpenCode. El modelo no es un entrenamiento original: se trata de una republicacion sin modificaciones del repositorio huihui-ai/Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-GGUF, que a su vez deriva de un modelo Gemma de cuarta generacion con arquitectura MoE (26B totales, 4B activos segun la nomenclatura A4B) y variante instruct.

La particularidad del modelo es doble. Por un lado, incorpora la tecnica de abliteration, que elimina o atenua la direccion de rechazo en el espacio de activaciones para reducir las negaciones del modelo ante peticiones que considera sensibles. Por otro, conserva la cuantizacion QAT (quantization-aware training) q4_0 aplicada por el autor original, lo que permite ejecutar el modelo en GPUs de consumo y en entornos gratuitos como Kaggle o Colab con T4.

El interes practico reside en su empaquetado: incluye el archivo de pesos en Q4_K y un proyector multimodal mmproj en bf16, lo que sugiere soporte de vision heredado del modelo base. El repositorio tiene 18 GB, sin descargas ni likes en el momento de la consulta, y esta pensado para desplegarse con llama-server mediante el comando indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, segun nomenclatura A4B del nombre |
| Parametros totales | 25.233.142.046 (dato real de safetensors) |
| Parametros activos | 4B aproximados (segun sufijo A4B; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (GGUF), QAT q4_0 en el modelo origen, mmproj en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors en el modelo origen |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma de cuarta generacion en configuracion MoE, con aproximadamente 25.230 millones de parametros totales y unos 4.000 millones activos por token, segun la nomenclatura A4B del nombre. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica destacable es la combinacion de tres procesos: el entrenamiento con quantization-aware training (QAT) en formato q4_0, que reduce la perdida de calidad al cuantizar; la abliteration, que modifica los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento; y la conversion posterior a GGUF en Q4_K para su uso con llama.cpp. La republicacion no anade cambios propios, por lo que todas las decisiones tecnicas corresponden a los autores originales.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo Gemma instruct.
- Razonamiento y respuesta a instrucciones en modo chat.
- Capacidades multimodales: el repositorio incluye un proyector mmproj en bf16, lo que indica soporte de entrada de imagenes (no confirmado explicitamente en la model card).
- Comportamiento sin censura parcial gracias a la abliteration, con menor tasa de rechazos ante peticiones sensibles.
- Integracion con llama.cpp y llama-server, con soporte de plantillas Jinja mediante el flag --jinja.
- Compatibilidad con endpoints tipo OpenAI (tag endpoints_compatible).
- Soporte de tool calling y agentes: no confirmado en la informacion disponible, aunque el modelo se usa dentro de un agente OpenCode.

## Casos de uso

- Agente de codificacion autonomo: el modelo se emplea como motor de Cypher, un agente OpenCode, lo que permite generar, revisar y modificar codigo en tareas multi-paso dentro de un flujo de desarrollo.
- Despliegue en hardware gratuito: gracias a la cuantizacion Q4_K y a los 4B parametros activos, puede ejecutarse en 2x T4 de Kaggle o en una T4 de Colab, escenario util para prototipado sin coste.
- Asistente conversacional sin filtros estrictos: la abliteration reduce los rechazos, lo que resulta util en investigacion sobre seguridad, red teaming y analisis de sesgos.
- Procesamiento de documentos con imagenes: el proyector mmproj permite alimentar capturas, diagramas o paginas escaneadas junto a texto para tareas de extraccion y resumen.
- Servidor local compatible con API OpenAI: mediante llama-server se puede exponer el modelo como endpoint y conectarlo a herramientas que esperan la interfaz de OpenAI.
- Experimentacion con modelos MoE: util para estudiar el comportamiento de mezclas de expertos con activacion dispersa en entornos con VRAM limitada.
- Generacion de texto creativo y roleplay: el modelo base instruct y la ausencia de rechazos lo hacen adecuado para narrativa y simulacion de personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K de un modelo de 25B ocupa aproximadamente 14-16 GB, por lo que se necesita al menos esa cantidad de VRAM para cargar todos los pesos en GPU con -ngl 99.
- GPU recomendadas: 2x T4 (16 GB cada una) segun la model card, o una unica GPU con 16-24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura, y en RTX 3090 (24 GB); en GPUs de 16 GB como la T4 puede requerir reparto entre dos unidades o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp y llama-server (comando indicado: `llama-server -m <archivo>.gguf --jinja -ngl 99 -fa on`), con soporte de flash attention mediante -fa on. Ollama y vLLM no estan confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cypher-Huihui-gemma-4-26B-A4B-it-abliterated | 25,2B totales / ~4B activos | no disponible | Apache 2.0 | GGUF en HF |
| huihui-ai/Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-GGUF (origen) | 25,2B totales / ~4B activos | no disponible | Apache 2.0 | GGUF en HF |
| Gemma 4 26B A4B it (modelo base) | 25,2B totales / ~4B activos | no disponible | Gemma license (no confirmada) | Pesos en HF |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina parcialmente el alineamiento de seguridad, por lo que el modelo puede generar contenido danino, ofensivo o inseguro sin filtros; no es apto para produccion orientada al publico general sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se dispone de evaluaciones de fidelidad.
- No hay informacion sobre sesgos especificos ni sobre la composicion del dataset de entrenamiento.
- La longitud de contexto no esta documentada; conviene verificarla antes de disenar flujos con ventanas largas.
- Los idiomas soportados no estan confirmados; el modelo base Gemma suele ser multilingue, pero no hay garantia en esta variante.
- La licencia Apache 2.0 se hereda del modelo origen, aunque el modelo base Gemma puede tener condiciones adicionales; conviene revisar los terminos de Gemma antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria; su calidad y estabilidad no estan contrastadas.
- La model card esta redactada en frances y es escueta; faltan detalles sobre el proceso de abliteration y sobre el proyector multimodal.
- El uso de un modelo abliterated en un agente autonomo de codificacion incrementa el riesgo de ejecutar acciones no deseadas si no se aplican salvaguardas externas.

## Enlaces

- Hugging Face: https://huggingface.co/TheShellMaster/cypher-Huihui-gemma-4-26B-A4B-it-abliterated
- Modelo origen: https://huggingface.co/huihui-ai/Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-GGUF
- llama.cpp: https://github.com/ggerganov/llama.cpp
- OpenCode: no disponible
