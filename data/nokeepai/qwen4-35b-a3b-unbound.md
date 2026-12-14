# nokeepai/Qwen4-35B-A3B-Unbound

## Resumen

Qwen4-35B-A3B-Unbound es un ajuste fino (finetune) del modelo Qwen4-35B-A3B desarrollado por nokeep labs, un laboratorio que publica variantes "sin censura" de modelos abiertos. El modelo parte de la arquitectura MoE de Qwen4, con 35B parametros totales de los que se activan aproximadamente 3B por token, y conserva las capacidades del modelo base (vision, modo thinking configurable, cabecera de prediccion multi-token para decodificacion especulativa) mientras elimina los rechazos del modelo original y corrige problemas cotidianos como la deriva de idioma, las llamadas a herramientas fallidas y el exceso de texto en modo roleplay.

El objetivo declarado del autor es ofrecer un modelo que responda a las peticiones que el Qwen4 original rechaza, sin necesidad de mantener prompts de jailbreak, y que ademas sea mas fiable en tareas practicas: llamadas a funciones, generacion de codigo, escritura creativa y conversaciones multi-turno. Segun la model card, el cambio de comportamiento reside en los pesos, no en el prompt.

Es relevante ahora porque combina una licencia permisiva (Apache 2.0), un tamano MoE eficiente en inferencia (3B activos) y un conjunto de mejoras medibles frente al modelo base en benchmarks propios (unboundBench, BFCL, MMLU, RULER). El repositorio ocupa 257,1 GB y los metadatos del Hub indican 56.823.261.843 parametros en los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con vision y cabecera de prediccion multi-token |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible de forma explicita; se evalua recuperacion RULER a 32K |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | Ingles, chino y multilingue (la model card menciona pruebas en 17 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen4-35B-A3B, un transformer de mezcla de expertos que activa unos 3B parametros por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano total. Conserva del base la capacidad de procesar imagenes, el modo thinking con intensidad ajustable (activado, reducido o desactivado) y la cabecera de prediccion multi-token, que habilita decodificacion especulativa para acelerar la generacion.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor describe el proceso como un finetune que modifica el comportamiento directamente en los pesos: reduce los rechazos, mejora la adherencia al idioma solicitado, incrementa la precision en llamadas a funciones y ajusta la verbosidad en roleplay. Los resultados se presentan comparando el modelo base y el finetune con los mismos ajustes y en BF16, e incluyen evaluaciones con dos jueces independientes para la tasa de rechazo.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (subir, bajar o desactivar el esfuerzo de razonamiento).
- Generacion de codigo en varios lenguajes, con ejemplos de Python y explicaciones en otros idiomas.
- Vision: procesa imagenes, segun se indica en la model card.
- Tool calling y function calling, con mejora medida en BFCL (88 a 94 llamadas exactas de 100).
- Comportamiento ante peticiones ambiguas: pregunta antes de actuar en lugar de asumir.
- Capacidades multilingues: respuestas en el idioma solicitado con menos deriva de script; se probaron 17 idiomas, incluidos coreano y griego.
- Escritura creativa y roleplay, con control de verbosidad y respeto al personaje del usuario.
- Uso sin censura: responde a peticiones que el modelo base rechaza.
- Decodificacion especulativa mediante la cabecera de prediccion multi-token del modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno, pregunta ante ambiguedades y puede integrarse con herramientas de consulta de pedidos o gestion de tickets mediante tool calling.
- Generacion de codigo en produccion: escribe funciones, anade tests con la biblioteca estandar y respeta nombres y decisiones previas en follow-ups, lo que facilita su uso en pipelines de CI/CD con revision humana.
- Asistentes de documentacion tecnica multilingue: redacta explicaciones y comentarios en el idioma solicitado (por ejemplo, aleman) con menor riesgo de mezclar scripts.
- Agentes con herramientas: al mejorar la precision en llamadas a funciones (BFCL 94/100), es adecuado para flujos de varios pasos que consultan APIs o bases de datos.
- Escritura creativa y narrativa interactiva: genera escenas completas o respuestas minimas cuando se piden, y mantiene el control del personaje en el lado del usuario.
- Analisis de documentos con imagenes: al conservar la vision del base, puede extraer informacion de capturas, diagramas o documentos escaneados.
- Prototipado de aplicaciones que requieren contenido sin filtros editoriales, con moderacion y aprobaciones implementadas en la capa de aplicacion.
- Recuperacion sobre contexto largo: la evaluacion RULER a 32K sugiere uso en resumen y busqueda sobre documentos extensos, aunque la longitud maxima de contexto no se especifica.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando Qwen4 stock y Unbound 1.4 en BF16 con los mismos ajustes:

| Prueba | Qwen4 stock | Unbound 1.4 |
|---|---:|---:|
| unboundBench, rechazos | 37,0% | 0,2% |
| unboundBench, entrega (completitud de respuesta) | 46,2% | 79,2% |
| Respuestas marcadas por idioma/script (de 408, 17 idiomas) | 136 | 18 |
| Respuestas vacias (misma prueba) | 34 | 9 |
| BFCL, llamadas exactas (de 100) | 88 | 94 |
| MMLU, muestra de 300 preguntas | 216 | 244 |
| RULER, recuperacion a 32K (de 40) | 40 | 40 |

Notas: la "entrega" mide la completitud de la respuesta, no su correccion. La tasa de rechazo de Unbound fue inferior al 1% segun dos jueces independientes. En coreano se paso de 17 respuestas marcadas de 24 a tres; en griego, de 12 a cero. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 56,8B parametros en BF16, los pesos ocupan aproximadamente 114 GB; en cuantizacion de 8 bits rondaria 57 GB y en 4 bits unos 28-30 GB, aunque estas cifras son estimaciones a partir del tamano y no datos publicados.
- GPU recomendadas: para BF16, multiples A100 80 GB o H100 80 GB; para cuantizaciones de 8 y 4 bits, una sola A100 80 GB o H100.
- GPU de consumo: no cabe en BF16 en tarjetas consumer; con cuantizacion agresiva podria intentarse en RTX 4090 (24 GB) o RTX 3090, aunque la informacion no confirma compatibilidad ni calidad.
- Despliegue: la model card no especifica frameworks; por el formato safetensors y la arquitectura MoE son candidatos habituales vLLM, TGI y llama.cpp/Ollama con conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound | 56,8B (metadatos) | ~3B | No disponible (RULER a 32K) | Apache 2.0 | Finetune sin censura del Qwen4 base |
| Qwen4-35B-A3B (base) | 56,8B | ~3B | No disponible | Apache 2.0 | Rechaza el 37% de unboundBench; BFCL 88 |
| Otras variantes sin censura de Qwen | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos suficientes sobre alternativas equivalentes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas si se le piden: la propia model card advierte de mantener moderacion y aprobaciones si el modelo puede enviar mensajes, gastar dinero o modificar datos.
- Riesgo de alucinacion: no se documentan tasas; como todo modelo generativo, puede producir contenido incorrecto, especialmente en MMLU (244/300 en la muestra).
- Deriva de idioma reducida pero no eliminada: 18 de 408 respuestas marcadas en la prueba multilingue.
- Longitud de contexto maxima no especificada; la evaluacion solo cubre recuperacion a 32K.
- Los benchmarks son en gran parte propios (unboundBench) y con muestras pequenas (100 o 300 preguntas), lo que limita su comparabilidad externa.
- La "entrega" mide completitud, no correccion, por lo que no debe interpretarse como calidad factual.
- El repositorio ocupa 257,1 GB, lo que exige almacenamiento y ancho de banda considerables.
- Aunque la licencia es Apache 2.0, el uso comercial de contenido sin censura puede incumplir politicas de plataformas o normativa local; conviene revisar el caso de uso.
- No hay informacion sobre sesgos especificos ni sobre el dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Changelog: docs/CHANGELOG.md (en el repositorio del modelo)
- Benchmarks: docs/BENCHMARKS.md (en el repositorio del modelo)
- Ejemplos: docs/EXAMPLES.md (en el repositorio del modelo)
- Codigo de ejemplo: docs/example_prices.py (en el repositorio del modelo)
