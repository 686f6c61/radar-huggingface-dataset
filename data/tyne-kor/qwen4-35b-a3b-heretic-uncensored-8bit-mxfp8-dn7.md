# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn7

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn7 es una version modificada del modelo Qwen/Qwen4-35B-A3B de Alibaba, publicada por el usuario Tyne-kor. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de vision-lenguaje (pipeline image-text-to-text), al que se le ha aplicado la tecnica Heretic ARA (Ablation of Refusal Abilities) para reducir drasticamente las negativas del modelo ante peticiones consideradas daninas.

La modificacion se realizo sobre los pesos originales en BF16 y posteriormente se cuantizo a 8 bits en formato MXFP8 para el motor de inferencia Basalt. El autor reporta que las frases de rechazo en las 100 peticiones daninas de prueba de Heretic bajaron de 88 a 7, con una divergencia KL media de aproximadamente 0,028 frente al modelo original en tres posiciones del texto de respuesta (inicio, medio y final).

El modelo se distribuye bajo licencia Apache 2.0, soporta ingles y coreano, y esta pensado para despliegues que requieran un asistente multimodal sin las restricciones de seguridad tipicas del modelo base. En el momento de la consulta, la model card indica que la carga y verificacion de archivos estaba en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal (vision-lenguaje) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits MXFP8 (esta version); el autor publica tambien 2-bit GGUF, 4-bit GGUF y Basalt NVFP4 en otros repositorios |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (packed para el motor Basalt), con expertos en MXFP8 de 8 bits |
| Libreria | basalt |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer de mezcla de expertos con capacidad multimodal (entrada de imagen y texto). Con 35.000 millones de parametros totales y 3.000 millones activos por token, sigue el patron de eficiencia computacional caracteristico de los MoE de Qwen.

El proceso de modificacion consistio en aplicar Heretic 2.1.0 (ARA) sobre los pesos BF16 originales, fusionar la modificacion resultante y cuantizar a MXFP8. Segun la model card, se realizaron 319 ensayos de busqueda en diez estudios con configuraciones variadas, de los cuales nueve cumplieron los criterios finales (tres limites de KL por debajo de 0,04 en inicio, medio y final de respuesta, y como maximo 10 rechazos de 100). La variante seleccionada (Dn7) modifica 32 matrices de pesos (un 23,8% menos que la version de diciembre de 2026), con LoRA de rango 24 aplicado sobre las capas 20 a 38 (19 capas). No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO en su construccion.

## Capacidades

- Generacion de texto multimodal: procesa imagenes y texto como entrada y genera texto como salida.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B.
- Reduccion de rechazos: el autor reporta 7 rechazos de 100 peticiones daninas en las pruebas de Heretic, frente a 88 del modelo original.
- Soporte multilingue limitado a ingles y coreano segun la model card.
- Capacidad de modo thinking (mencionado en la model card al describir las pruebas con thinking desactivado).
- No se documentan explicitamente capacidades de tool calling, function calling ni uso como agente en la informacion disponible, aunque el autor menciona que el rendimiento en conversaciones largas, codigo, uso de herramientas y estabilidad de agentes "queda por establecer mediante uso practico".

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la ablacion de rechazos sobre el comportamiento de un MoE multimodal de 35B, comparando directamente con el modelo base original.
- Evaluacion de tecnicas de cuantizacion MXFP8: util para investigar el impacto de la cuantizacion de 8 bits en expertos MoE sobre la calidad de generacion y la divergencia respecto al modelo BF16.
- Desarrollo de asistentes multimodales sin filtros de contenido: escenarios de investigacion creativa, generacion de contenido sin restricciones editoriales o prototipado de aplicaciones donde las negativas del modelo base resultan un obstaculo.
- Analisis de imagenes con descripcion detallada: el pipeline image-text-to-text permite tareas de captioning, VQA y extraccion de informacion de imagenes en ingles y coreano.
- Benchmarking de motores de inferencia: al estar empaquetado para el motor Basalt con el conversor oficial v0.7.2, sirve para medir rendimiento y latencia de ese motor frente a alternativas como vLLM o llama.cpp.
- Estudio de divergencia KL en modelos modificados: los datos publicados (KL de 0,029/0,028/0,027 en inicio/medio/final) permiten replicar y validar metodologias de evaluacion de cambios en modelos de lenguaje.
- Despliegue en entornos con recursos limitados: la version MXFP8 de 8 bits reduce el peso respecto al BF16 original, facilitando la inferencia en GPU con memoria moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son las metricas internas del proceso Heretic:

| Metrica | Qwen4-35B-A3B | Este modelo (Dn7) |
|---|---|---|
| Rechazos en 100 peticiones daninas (frases de rechazo, thinking desactivado) | 88 / 100 | 7 / 100 |
| Divergencia KL en el primer token de respuesta (100 peticiones inocuas) | 0 (por definicion) | 0,0292 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0280 |
| Divergencia KL en el ultimo token de respuesta | 0 | 0,0269 |

Estas mediciones se realizaron sobre el modelo BF16 editado, antes de la fusion y la cuantizacion. El autor advierte que las mediciones de KL de esta version y de la anterior usan conjuntos de prompts y procedimientos de puntuacion distintos, por lo que sus valores numericos no permiten establecer una mejora porcentual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un MoE de 35B en MXFP8 (8 bits), el peso aproximado de los parametros seria de unos 35 GB, mas overhead de activaciones y contexto.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, serian necesarias GPUs con al menos 40-48 GB de VRAM (A100 80GB, H100, L40S) para cargar el modelo completo en MXFP8.
- Cabe en consumer GPU: no es probable en GPUs de consumo de 24 GB (RTX 4090) en esta cuantizacion; el autor publica una variante 2-bit GGUF de 26,43 GB y una 4-bit GGUF de 35,18 GB que podrian acercarse a ese rango con offloading.
- Opciones de despliegue: motor Basalt (formato nativo de esta release); el autor publica tambien versiones GGUF compatibles con llama.cpp, Ollama y similares.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Modelo original con filtros de rechazo estandar (88/100 rechazos en pruebas Heretic) |
| Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn7 (este) | 35B totales / 3B activos | No disponible | Apache 2.0 | Version con rechazos reducidos a 7/100, cuantizada MXFP8 para Basalt |
| Qwen4-35B-A3B-NVFP4-Heretic-Basalt (version anterior, dic. 2026) | 35B totales / 3B activos | No disponible | Apache 2.0 | Version previa con 5/100 rechazos, KL de 0,0619 en primer token, 42 matrices modificadas, LoRA rango 50 |
| Qwen4-35B-A3B-Heretic-GGUF (version anterior) | 35B totales / 3B activos | No disponible | Apache 2.0 | Version GGUF 4-bit de la release anterior |

## Limitaciones y advertencias

- La model card indica que la carga y verificacion de archivos estaba en curso en el momento de la consulta; algunos archivos podrian faltar.
- La reduccion de rechazos implica que el modelo puede generar contenido danino, ilegal o eticamente cuestionable ante peticiones maliciosas; no es adecuado para despliegues de produccion sin capas de moderacion externas.
- Las mediciones de KL y rechazos se realizaron sobre el modelo BF16 antes de la cuantizacion; el impacto de la cuantizacion MXFP8 sobre estas metricas no se ha documentado.
- El autor reconoce que las mejoras en conversaciones largas, codigo, uso de herramientas y estabilidad de agentes "quedan por establecer mediante uso practico".
- El soporte de idiomas se limita a ingles y coreano segun la model card; el rendimiento en castellano no esta documentado.
- La cuantizacion a 8 bits MXFP8 puede introducir degradacion de calidad respecto al BF16 original, especialmente en tareas sensibles a la precision numerica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia enlazada en la model card; conviene verificar las condiciones del modelo base antes de un uso comercial.
- El modelo esta empaquetado especificamente para el motor Basalt; su uso con otros motores requiere las variantes GGUF o NVFP4 publicadas por separado.
- Existe un problema conocido de compatibilidad del conversor pre-release con prompts largos en Basalt 0.7.0 (issue basalt#1540), corregido en 0.7.1; esta release usa el conversor oficial v0.7.2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn7
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Release anterior Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de compatibilidad Basalt: https://github.com/jesdga95/basalt/issues/1540
