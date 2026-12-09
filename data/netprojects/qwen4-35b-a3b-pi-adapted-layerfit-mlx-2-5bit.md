# netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit es una distribucion cuantizada del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen, adaptado posteriormente por harness-hub mediante el adaptador Pi y empaquetado por netprojects para su ejecucion en Apple Silicon con la libreria MLX. El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en equipos con memoria unificada limitada, ofreciendo una build de aproximadamente 29,2 GB de pesos que cabe en Macs de gama alta.

La relevancia de esta ficha es acotada: se trata de una build experimental, con cero descargas y cero likes en el momento de la consulta, publicada el 9 de diciembre de 2026, y cuyo autor declara explicitamente que solo se han realizado pruebas de humo (smoke tests) sin benchmarks ni afirmaciones de mejora de rendimiento. La etiqueta "2.5bit" del nombre no corresponde a una precision uniforme, sino a una asignacion mixta de precision por capas (LayerFit) que retiene vision en BF16 y la cabeza MTP en BF16.

El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto. La licencia es Apache 2.0. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`); el modelo base es Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el nombre comercial indica 35B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta por capas (LayerFit), etiquetada como 2.5-bit; vision y cabeza MTP en BF16; tabla n-gram de 4 bits mapeada en memoria por el runner local |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); repo de 29,2 GB |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen4-35B-A3B-pi-adapted (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4, con nomenclatura 35B-A3B que en la convencion habitual de Qwen indica aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token. El recuento real de safetensors asciende a 56.823.261.843 parametros, discrepancia que la informacion disponible no explica y que conviene tratar con cautela. El pipeline image-text-to-text confirma que el modelo acepta entradas de imagen y texto, aunque no se detalla el codificador visual ni la resolucion de imagen soportada.

Sobre el proceso de construccion: el adaptador Pi de harness-hub (variante "all-effort") se fusiono en Qwen4 con pesos MTP actualizados. Las 40 proyecciones de atencion se fusionaron en BF16 antes de la cuantizacion. La cuantizacion LayerFit aplica una asignacion mixta de precision por capas, no una precision uniforme; el autor advierte explicitamente que la etiqueta 2.5-bit no implica bits efectivos por peso medidos. Se conservan en BF16 tanto el modulo de vision como la cabeza MTP (multi-token prediction) actualizada. El runner local emplea una tabla n-gram de 4 bits mapeada en memoria y desactiva la especulacion; la inferencia MTP y el cliente Pi no fueron probados segun la model card. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text); validado con una prueba visual sintetica.
- Llamada a herramientas estructurada (tool calling): la model card confirma que la build paso una prueba de llamada a herramienta con continuacion de resultado.
- Razonamiento multi-turno y continuacion tras resultado de herramienta, segun la prueba de humo realizada.
- Cabeza MTP (multi-token prediction) presente en BF16, aunque no probada en esta build.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.
- Audio: no disponible.

## Casos de uso

- Prototipado local en Apple Silicon: desarrolladores con un Mac de memoria unificada alta pueden ejecutar un MoE multimodal de gran escala sin GPU dedicada, usando MLX y el runner `run_qwen4.py` incluido en la guia de ejecucion.
- Evaluacion de tecnicas de cuantizacion mixta: investigadores interesados en LayerFit pueden estudiar como afecta una asignacion no uniforme de precision por capas a la calidad frente a cuantizaciones uniformes de 4 u 8 bits.
- Pruebas de pipeline multimodal en local: el modelo acepta imagen y texto, lo que permite validar flujos de descripcion de imagenes o respuesta a preguntas visuales antes de migrar a infraestructura mayor.
- Validacion de tool calling en entornos aislados: la build supero una llamada a herramienta estructurada con continuacion, lo que sirve para verificar integraciones de agentes en fase de desarrollo, no en produccion.
- Investigacion sobre adaptadores de comportamiento: al incorporar el adaptador Pi fusionado, permite estudiar el efecto de dicho adaptador sobre el modelo base en tareas conversacionales.
- Reproducibilidad de builds comunitarias: util para auditar el proceso de fusion y cuantizacion documentado (fusion en BF16 de 40 proyecciones de atencion antes de cuantizar) y compararlo con otras builds del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente "smoke tests only; no benchmarks or claims of improved Pi performance".

## Requisitos de hardware

- VRAM o memoria unificada: los pesos ocupan 29,16 GB; se necesita memoria adicional para el runner, la tabla n-gram de 4 bits y el contexto, por lo que en la practica se requiere un equipo con al menos 32-36 GB de memoria unificada, y mas margen para contextos largos.
- Plataforma: exclusivamente Apple Silicon (tag `apple-silicon`, libreria MLX); no es ejecutable en CUDA sin conversion previa.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para Mac con memoria unificada (familias M-series Pro, Max y Ultra). No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en su formato actual.
- Opciones de despliegue: MLX con el runner `run_qwen4.py` y las dependencias oMLX 0.8.5 indicadas en la guia; vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: no disponibles. La especulacion esta desactivada en el runner y MTP no fue probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit | 56,8B (segun safetensors) | no disponible | MLX safetensors, mixta LayerFit | Apache 2.0 | Hugging Face, 0 descargas |
| harness-hub/Qwen4-35B-A3B-pi-adapted (base) | no disponible | no disponible | safetensors | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | ~35B nominales | no disponible | safetensors | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. Las diferencias observables se limitan al formato (MLX frente a safetensors estandar), la cuantizacion mixta y la presencia del adaptador Pi fusionado.

## Limitaciones y advertencias

- Build experimental sin benchmarks: el autor declara solo pruebas de humo; no hay evidencia de calidad frente al modelo base sin cuantizar.
- La etiqueta "2.5bit" es enganosa: describe una asignacion mixta por capas, no una precision uniforme ni bits efectivos medidos.
- Discrepancia de parametros: el nombre indica 35B y safetensors reporta 56,8B; la informacion no aclara el motivo.
- Inferencia MTP y cliente Pi no probados; la especulacion esta desactivada en el runner.
- Dependencia estricta de Apple Silicon y MLX: no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- Idiomas soportados no documentados; riesgo de comportamiento irregular fuera del ingles.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva y la ausencia de evaluacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base cuyas condiciones no se detallan, conviene verificar la licencia del Qwen4 original y del adaptador antes de un despliegue en produccion.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit
- Modelo base (adaptador Pi): https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Revision concreta del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted/tree/fc5d7b652f820183ebbefd03e344e5bfc17a3d53
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
