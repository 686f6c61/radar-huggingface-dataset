# starrylay/RC-OPD-4B

## Resumen

RC-OPD-4B es un adaptador LoRA publicado por el usuario starrylay sobre el modelo base Qwen/Qwen3-4B, orientado especificamente al razonamiento matematico. No se trata de un modelo completo, sino de un adaptador PEFT que debe cargarse junto con los pesos del modelo base; el repositorio ocupa aproximadamente 0,5 GB y contiene `adapter_model.safetensors` y `adapter_config.json`. El entrenamiento se describe como "targeted feedback on reasoning errors", es decir, un ajuste centrado en corregir errores de razonamiento en problemas matematicos.

El interes del modelo radica en su rendimiento reportado en benchmarks de competicion matematica: con solo 4B parametros en el modelo base, el autor declara un promedio de 66,11% en Avg@4 sobre AIME24, AIME25 y HMMT25, con 78,33% en AIME24. Estas cifras, si se confirman de forma independiente, situarian al adaptador en un rango competitivo para su tamano en tareas de matematicas de nivel olimpiada.

La relevancia actual viene dada por la tendencia a obtener mejoras sustanciales en razonamiento mediante adaptadores ligeros sobre modelos pequenos, en lugar de reentrenar modelos grandes. El repositorio incluye un paquete de reproduccion versionado con dependencias fijadas y verificacion de integridad de ficheros, lo que facilita la validacion de los resultados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | no disponible (adaptador; el modelo base Qwen3-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se aplica sobre Qwen/Qwen3-4B, un transformer decoder-only de 4B parametros. El adaptador no modifica la arquitectura del modelo base: se inyectan matrices de bajo rango en las capas del transformer segun la configuracion PEFT estandar, y en inferencia se combinan con los pesos originales. El repositorio incluye una revision fija del modelo base (`1cfa9a7208912126459214e8b04321603b3df60c`) y del adaptador (`68448d33077ef3ee09a75ed8b7314a87a0c1f345`) para garantizar reproducibilidad.

El entrenamiento se describe como "targeted feedback on reasoning errors" para razonamiento matematico, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realiza con el evaluador original de OPSD, extrayendo la respuesta final en caja y verificandola con `math_verify`, lo que sugiere un pipeline de evaluacion centrado en respuestas finales verificables mas que en el proceso intermedio.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion (AIME, HMMT).
- Resolucion de problemas con respuesta final en formato caja, verificable automaticamente.
- Generacion de multiples soluciones por problema (el benchmark usa 4 muestras por pregunta).
- Capacidades heredadas del modelo base Qwen3-4B (generacion general, codigo, multilingue), aunque el adaptador esta especializado en matematicas.
- No se documenta soporte de tool calling ni de function calling en la model card.
- No se documenta modo thinking explicito ni capacidades multimodales.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del propio razonamiento matematico.

## Casos de uso

- Evaluacion de razonamiento matematico: usar el adaptador para medir la capacidad de un modelo de 4B en problemas tipo AIME y comparar con modelos mayores, aprovechando el paquete de reproduccion versionado.
- Generacion de soluciones verificables: integrar el modelo en pipelines que extraigan la respuesta final en caja y la validen con `math_verify`, util para entornos educativos o de correccion automatica.
- Investigacion en adaptadores ligeros: servir como referencia para estudiar como el ajuste dirigido a errores de razonamiento mejora el rendimiento sin reentrenar el modelo base.
- Tutoria matematica asistida: desplegar el adaptador sobre Qwen3-4B para resolver paso a paso problemas de nivel preuniversitario, con la cautela de validar las respuestas.
- Benchmarking interno: incorporar el adaptador como baseline en comparativas de modelos pequenos especializados en matematicas.
- Reproduccion de resultados: ejecutar el script `reproduce.py` en cuatro H100 para validar las cifras declaradas antes de adoptar el modelo en produccion.
- Prototipado de bajo coste: al ser un adaptador de 0,5 GB sobre un base de 4B, permite experimentar con hardware modesto en comparacion con modelos de decenas de miles de millones de parametros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (Avg@4, precision en %; 30 problemas por benchmark, 4 soluciones por problema, 120 soluciones por benchmark):

| Benchmark | RC-OPD-4B |
|---|---:|
| AIME24 | 78,33 |
| AIME25 | 69,17 |
| HMMT25 | 50,83 |
| Media | 66,11 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni cifras de MMLU, HumanEval o GSM8K. Las cifras anteriores proceden exclusivamente de la model card y no han sido verificadas de forma independiente en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar Qwen3-4B en precision completa se requieren aproximadamente 8-10 GB, y menos con cuantizacion (4 bits en torno a 3-4 GB), segun el modelo base.
- GPU recomendadas: el paquete de reproduccion exige cuatro NVIDIA H100 80GB en exclusiva, CUDA 12.8 y Python 3.8 o superior; esta exigencia corresponde al benchmark completo con vLLM, no a la inferencia basica.
- Cabe en GPU consumer: si, en principio, al tratarse de un base de 4B; no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: transformers + PEFT (documentado); vLLM (configuracion empaquetada en el benchmark); otras opciones como llama.cpp u Ollama no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RC-OPD-4B | adaptador sobre 4B | no disponible | 66,11 media Avg@4 (AIME24/25, HMMT25) | Apache 2.0 | Hugging Face |
| RC-OPD-1.7B | adaptador sobre 1.7B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| RC-OPD-8B | adaptador sobre 8B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

El autor publica variantes de 1.7B y 8B del mismo enfoque, pero no se han incluido sus cifras porque no aparecen en la informacion proporcionada. No se dispone de comparaciones con otros modelos especializados en matematicas en la informacion disponible.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3-4B y las dependencias de PEFT; no funciona de forma aislada.
- Los benchmarks declarados no han sido verificados de forma independiente en esta ficha; conviene reproducirlos antes de adoptar el modelo en produccion.
- Especializacion estrecha en matematicas: el ajuste puede degradar capacidades generales del modelo base, aunque no se documenta el alcance de esta degradacion.
- Riesgo de alucinacion en pasos intermedios: el evaluador solo comprueba la respuesta final, por lo que una respuesta correcta puede ocultar razonamientos erroneos.
- Idiomas soportados no documentados; el rendimiento en castellano no esta caracterizado.
- Longitud de contexto no documentada en la model card; depende del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen3-4B.
- El paquete de reproduccion exige cuatro H100 en exclusiva, lo que limita la validacion a entornos con hardware de gama alta.
- El repositorio tiene muy pocas descargas (50) y ningun "like", lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/starrylay/RC-OPD-4B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Coleccion del proyecto: https://huggingface.co/collections/starrylay/rc-opd-6acbb487a58766dba48df3f5
- Guia de reproduccion: https://huggingface.co/starrylay/RC-OPD-4B/blob/main/benchmark/README.md
- Version anterior del benchmark: https://huggingface.co/starrylay/RC-OPD-4B/tree/benchmark-v1-20261016
- RC-OPD-1.7B: https://huggingface.co/starrylay/RC-OPD-1.7B
- RC-OPD-8B: https://huggingface.co/starrylay/RC-OPD-8B
