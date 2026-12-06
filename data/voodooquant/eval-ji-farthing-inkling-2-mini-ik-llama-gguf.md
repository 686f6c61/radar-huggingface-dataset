# voodooquant/Eval-ji-farthing-Inkling-2-Mini-ik-llama-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje de tipo transformer publicado originalmente por Thinking Machines Lab y redistribuido en formato GGUF por el usuario ji-farthing. Esta ficha concreta, alojada bajo el identificador `voodooquant/Eval-ji-farthing-Inkling-2-Mini-ik-llama-GGUF`, es una copia de evaluación que fija los pesos del publicador original para un experimento comparativo de cuantización (denominado PTQR) y que incluye únicamente dos ficheros GGUF con cuantizaciones IQ4_KS e IQ4_KT.

El modelo cuenta con 494.983.424 parámetros totales (aproximadamente 495 millones), lo que lo sitúa en la categoría de modelos pequeños, aptos para inferencia en hardware de consumo. La información disponible no detalla la longitud de contexto, la composición del dataset de entrenamiento ni los idiomas soportados; la model card se limita a indicar la licencia Apache 2.0, el pipeline de generación de texto y la procedencia de los pesos.

La relevancia de esta ficha es fundamentalmente práctica para quien quiera reproducir el experimento de cuantización o comparar el comportamiento de las variantes IQ4_KS e IQ4_KT sobre el mismo checkpoint. No se trata de una release oficial del modelo, sino de un artefacto de evaluación derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 494.983.424 (~495 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_KS, IQ4_KT (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna más allá de la designación "ik-llama" en el nombre del repositorio, que sugiere una implementación compatible con el ecosistema llama.cpp. No se especifica si emplea atención estándar, atención lineal u otra variante, ni se documentan el número de capas, la dimensión oculta o el número de cabezas de atención.

Tampoco hay información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa. El único dato técnico verificable es el recuento de parámetros (494.983.424 según safetensors) y la existencia de dos cuantizaciones de 4 bits del tipo IQ (importance-aware quantization) en formato GGUF.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- No se documentan capacidades de razonamiento avanzado, código, matemáticas o visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes o razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Reproducción de experimentos de cuantización: la ficha permite descargar las variantes IQ4_KS e IQ4_KT del mismo checkpoint para comparar métricas de calidad y tamaño, tal como propone el registro de experimentos PTQR.
- Evaluación comparativa de cuantizaciones en pipelines de investigación: útil para medir la degradación de perplejidad entre IQ4_KS e IQ4_KT sobre un modelo pequeño de ~495 M de parámetros.
- Prototipado de chatbots ligeros en local: al ser un modelo de menos de 500 M de parámetros en 4 bits, puede ejecutarse en CPU o GPU modesta para pruebas de concepto conversacionales.
- Pruebas de integración con llama.cpp: sirve para validar el soporte de tipos de cuantización IQ en versiones concretas del runtime.
- Docencia y formación: modelo de tamaño reducido para explicar el flujo de cuantización GGUF y la comparación entre variantes K-quant.
- Validación de pipelines de despliegue: útil para comprobar compatibilidad con endpoints y con herramientas de serving antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~495 M de parámetros en 4 bits, el peso de los ficheros ronda los 300-400 MB; la VRAM necesaria para inferencia completa es inferior a 1 GB, dependiendo del contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series GTX antiguas) y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama (previa importación del GGUF), y servidores compatibles con GGUF; no se documenta soporte nativo en vLLM o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini (esta ficha) | ~495 M | no disponible | Apache 2.0 | GGUF (IQ4_KS, IQ4_KT) |
| Modelos comparables de ~500 M | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos de la misma categoría en la documentación proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Esta ficha es una copia de evaluación no oficial; los pesos provienen de `ji-farthing/Inkling-2-Mini-ik-llama-GGUF` y no de Thinking Machines Lab directamente.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se documentan sesgos conocidos, pero al ser un modelo pequeño es probable una mayor tasa de alucinación y menor coherencia en contextos largos.
- No se especifican los idiomas soportados; el rendimiento en castellano es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero se indica que también aplica la política de uso aceptable del modelo original de Thinking Machines Lab, que puede imponer restricciones adicionales.
- El tamaño del repositorio (95,6 GB) es desproporcionado para un modelo de ~495 M de parámetros, lo que sugiere que puede contener ficheros adicionales no documentados o duplicados; conviene revisar el contenido antes de descargar.
- No hay información sobre el contexto máximo, lo que impide garantizar su uso en tareas que requieran ventanas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/voodooquant/Eval-ji-farthing-Inkling-2-Mini-ik-llama-GGUF
- Modelo base (GGUF del publicador): https://huggingface.co/ji-farthing/Inkling-2-Mini-ik-llama-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- README del publicador (commit fijado): https://huggingface.co/ji-farthing/Inkling-2-Mini-ik-llama-GGUF/blob/e2c77d2f561531ed77bc66ccbb8a97fab5da3f79/README.md
