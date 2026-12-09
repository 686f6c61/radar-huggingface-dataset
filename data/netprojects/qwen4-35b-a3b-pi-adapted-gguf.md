# netprojects/Qwen4-35B-A3B-pi-adapted-GGUF

## Resumen

Qwen4-35B-A3B-pi-adapted-GGUF es una compilación en formato GGUF del adaptador Pi de Harness Hub fusionado sobre Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts desarrollado originalmente por el equipo Qwen. El autor de esta publicación, netprojects, ha integrado las 40 proyecciones de atención del adaptador en BF16 antes de cuantizar, generando tres builds de solo texto (Q3_K_M, Q4_K_M y Q5_K_M) pensados para ejecutarse con versiones de llama.cpp compatibles con Qwen4.

El modelo resuelve el problema de desplegar un adaptador de razonamiento tipo Pi sobre una base MoE de gran tamaño en hardware de consumo, incluyendo Apple Silicon, sin necesidad de cargar una LoRA separada. La relevancia actual radica en que combina la arquitectura MoE eficiente de Qwen4 (35B nominales, 3B activos) con tensores NextN actualizados y una tabla de n-gramas cuantizada, todo bajo licencia Apache 2.0.

No obstante, la información publicada es mínima: el autor declara explícitamente que solo se han realizado pruebas de humo (smoke tests) de texto y una llamada a herramienta estructurada, sin benchmarks ni afirmaciones de mejora de rendimiento. Los pesos safetensors reales del repositorio suman 56.376.690.560 parámetros, lo que difiere de la nomenclatura "35B-A3B" del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con tensores NextN (MTP); base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (según safetensors del repo); nomenclatura comercial 35B |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (28,93 GB), Q4_K_M (36,08 GB), Q5_K_M (41,02 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); repo de 106,0 GB |
| Modelo base | harness-hub/Qwen4-35B-A3B-pi-adapted |
| Relacion con base | quantized |
| Fecha de publicacion | 2026-12-09 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo Mixture of Experts con aproximadamente 56,4 mil millones de parámetros totales y 3 mil millones activos por token, según la nomenclatura A3B. Sobre esta base, el adaptador Pi de Harness Hub (variante "all-effort") se fusionó en los pesos mediante la integración de las 40 proyecciones de atención en precisión BF16 antes del proceso de cuantización. El resultado incorpora los tensores NextN actualizados (mecanismo de predicción multi-token, MTP) y una tabla de n-gramas cuantizada, lo que permite decodificación especulativa basada en n-gramas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la base Qwen4-35B-A3B. El autor indica que esta publicación no corresponde ni al preview xhigh ni al adaptador Pi de AtomicChat, y que no se requiere una LoRA separada. Las pruebas realizadas se limitan a verificación de texto y una llamada a herramienta estructurada con continuación de resultado, sin habilitar especulación.

## Capacidades

- Generación de texto conversacional en formato GGUF de solo texto.
- Llamada a herramientas estructurada (tool calling / function calling), verificada en las pruebas de humo del autor con continuación de resultado.
- Razonamiento de múltiples pasos mediante el adaptador Pi fusionado (orientado a tareas de razonamiento prolongado).
- Decodificación especulativa mediante tensores NextN y tabla de n-gramas cuantizada (no probada en las verificaciones del autor).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de visión: no probadas según el autor; el build es de solo texto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Inferencia MTP: no probada según el autor.

## Casos de uso

- Asistentes conversacionales multi-turno: el modelo puede mantener diálogos con historial gracias a su naturaleza instructiva y compatibilidad con plantillas Jinja en llama-server, aunque la longitud de contexto no está documentada y debe validarse empíricamente antes de producción.
- Automatización de flujos con herramientas: al soportar tool calling estructurado con continuación de resultado, es adecuado para orquestar APIs, consultas a bases de datos o pipelines de automatización donde el modelo decide qué función invocar y procesa la respuesta.
- Razonamiento asistido en local sobre Apple Silicon: los builds Q3_K_M y Q4_K_M permiten ejecutar un MoE de gran tamaño en equipos con memoria unificada, útil para prototipado de agentes de razonamiento sin depender de la nube.
- Generación y revisión de código en entornos con restricciones de privacidad: al ejecutarse localmente con llama.cpp, permite procesar código propietario sin enviarlo a servicios externos, integrándose en editores o scripts de CI.
- Investigación sobre adaptadores de razonamiento: sirve para estudiar el efecto del adaptador Pi fusionado frente a la base Qwen4 sin adaptador, comparando calidad de razonamiento en tareas controladas.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su incorporación en productos comerciales internos, siempre que se validen previamente las capacidades reales del build.
- Experimentación con decodificación especulativa: los tensores NextN y la tabla de n-gramas permiten probar técnicas de aceleración de inferencia en llama.cpp, aunque el autor no las haya validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente "Smoke tests only; no benchmarks or claims of improved Pi performance".

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 29 GB para Q3_K_M, 36 GB para Q4_K_M y 41 GB para Q5_K_M, según los tamaños de archivo publicados.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un build Q4_K_M requiere GPUs con al menos 40-48 GB de VRAM (A100 40/80 GB, H100, L40S, RTX A6000) o memoria unificada equivalente.
- Apple Silicon: el tag apple-silicon sugiere compatibilidad con equipos de memoria unificada de 48 GB o superior para Q4_K_M; Q3_K_M podría caber en configuraciones de 32-36 GB, aunque no está confirmado.
- GPU de consumo: los builds publicados no caben íntegramente en GPUs consumer de 24 GB (RTX 4090) sin offloading parcial a RAM del sistema, lo que degradaría el rendimiento.
- Opciones de despliegue: llama.cpp con build compatible con Qwen4, mediante `llama-server -m <file.gguf> --lazy-mode on --jinja`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-GGUF (este) | ~56,4B / 3B | no disponible | Apache 2.0 | GGUF | Adaptador Pi fusionado, solo texto |
| Qwen4-35B-A3B (base) | ~56,4B / 3B | no disponible | Apache 2.0 (según base) | safetensors | Sin adaptador Pi |
| harness-hub/Qwen4-35B-A3B-pi-adapted | ~56,4B / 3B | no disponible | Apache 2.0 | safetensors | Modelo base de esta cuantización |
| Adaptador Pi de AtomicChat | no disponible | no disponible | no disponible | no disponible | Variante alternativa citada por el autor, no comparable en datos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo se han realizado pruebas de humo de texto y una llamada a herramienta; no hay benchmarks que respalden calidad o rendimiento.
- Visión, inferencia MTP y el cliente Pi no fueron probados por el autor.
- La longitud de contexto no está documentada; debe validarse antes de usos con ventanas largas.
- Los idiomas soportados no están especificados.
- Existe una discrepancia entre el nombre comercial "35B-A3B" y los 56,4B parámetros reales del repositorio safetensors; conviene verificar la arquitectura efectiva.
- Requiere builds de llama.cpp específicamente compatibles con Qwen4; versiones estándar pueden no cargar los tensores NextN o la tabla de n-gramas.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero al ser una fusión de adaptador conviene revisar los términos del modelo base y del adaptador original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Modelo base (adaptador fusionado): https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted/tree/fc5d7b652f820183ebbefd03e344e5bfc17a3d53
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Guía de ejecución Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
