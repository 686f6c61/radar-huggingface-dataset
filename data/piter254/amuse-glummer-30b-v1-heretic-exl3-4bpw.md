# Piter254/Amuse-Glummer-30B-v1-heretic-EXL3-4bpw

## Resumen
Amuse-Glummer-30B-v1-heretic-EXL3-4bpw es una cuantizacion de 4 bits por peso (4 bpw) en formato EXL3 (ExLlamaV3) del modelo coder3101/Amuse-Glummer-30B-v1-heretic, publicada por el usuario Piter254 en Hugging Face. El modelo base deriva, segun la etiqueta "muse_glimmer", de la familia Muse Glimmer, y la variante "heretic" indica que procede de un proceso de abliteracion o eliminacion de restricciones de rechazo. El resultado es una distribucion orientada a inferencia con ExLlamaV3 que reduce el peso del repositorio a 18,3 GB, con 9.113.262.464 parametros de pesos completos declarados en los metadatos del Hub.

El modelo se publica como un artefacto derivado y su pipeline, licencia e idiomas no aparecen definidos en la informacion disponible. Su relevancia es practica: permite ejecutar un modelo de aproximadamente 9.100 millones de parametros en tarjetas graficas de menor VRAM que las necesarias para pesos en fp16 o bf16, siempre que el runtime sea compatible con EXL3. No se dispone de informacion tecnica adicional sobre el entrenamiento del modelo base en los datos proporcionados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: muse_glimmer) |
| Parametros totales | 9.113.262.464 (parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por peso (4 bpw), formato EXL3 de ExLlamaV3; sin otras cantidades en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors cuantizados con EXL3 (formato de carga de ExLlamaV3) |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura del modelo base en los datos disponibles. La etiqueta "muse_glimmer" apunta a la familia Muse Glimmer, pero el repositorio no detalla si se trata de un transformer denso, un modelo de mezcla de expertos u otra variante. Los parametros de pesos completos ascendentes a 9.113.262.464 no equivalen al nombre comercial "30B" de la denominacion, por lo que el contenido real del modelo base debe verificarse en el repositorio coder3101/Amuse-Glummer-30B-v1-heretic.

Tampoco se documentan los datos de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si hubo etapas de RLHF o DPO. La parte observable del proceso es la cuantizacion a 4 bpw en EXL3, una tecnica de compresion de pesos de tipo group-wise que requiere ExLlamaV3 para la carga y que no es compatible con runtimes estandar como llama.cpp. La variante "heretic" del modelo base sugiere una modificacion de los pesos para reducir las respuestas de rechazo, aunque el procedimiento concreto no se describe en el repositorio.

## Capacidades
- Generacion de texto autoregresiva con pesos cargados por ExLlamaV3.
- Necesita runtime EXL3; no se garantiza el funcionamiento con otros formatos.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Restricciones de seguridad: la variante heretic implica una reduccion deliberada de los rechazos en el modelo base, sin garantia asociada de comportamiento.

## Casos de uso
- Prototipado local en GPU de 12-16 GB: el formato 4 bpw reduce el peso del modelo a 18,3 GB en disco y lo hace viable en tarjetas de gama media si el runtime EXL3 esta disponible.
- Evaluacion comparativa de cuantizaciones: sirve para medir el impacto de la cuantizacion EXL3 sobre el modelo base coder3101/Amuse-Glummer-30B-v1-heretic en tareas de codigo o generacion.
- Generacion de texto en entornos aislados sin acceso a servicios en la nube: al ser un repositorio autocontenido de pesos, puede desplegarse dentro de una red privada con ExLlamaV3.
- Experimentacion con modelos abliterados: util para investigadores que estudian el efecto de la eliminacion de restricciones de rechazo sobre la tasa de negativas y la calidad de respuesta.
- Pipeline de pruebas de inferencia con ExLlamaV3: el modelo puede integrarse en una bateria de validacion para comprobar latencia, consumo de VRAM y estabilidad con cuantizacion de 4 bpw.
- Despliegue en estacion de trabajo con una RTX 4090: el tamano de 18,3 GB encaja en los 24 GB de VRAM de esta GPU, siempre que se use el runtime correcto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 18,3 GB solo por pesos en 4 bpw, mas overhead de contexto KV cache; con contexto largo puede superar los 20 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100/H100 por su VRAM superior; con 16 GB o menos no se garantiza la carga del modelo en 4 bpw.
- Cabe en GPU consumer: si, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090; consulte el consumo real con el contexto que se vaya a usar.
- Opciones de despliegue: ExLlamaV3 es el runtime compatible con el formato EXL3; vLLM, llama.cpp, Ollama y TGI no soportan EXL3 de forma nativa segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Piter254/Amuse-Glummer-30B-v1-heretic-EXL3-4bpw | 9.113.262.464 (metadatos) | no disponible | no disponible | EXL3, 4 bpw | Cuantizacion de coder3101/Amuse-Glummer-30B-v1-heretic |
| coder3101/Amuse-Glummer-30B-v1-heretic | no disponible | no disponible | no disponible | safetensors presumiblemente en mayor precision | Modelo base del cual deriva la cuantizacion |
| Otras cuantizaciones del modelo base | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas comparables |

No se dispone de informacion suficiente para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias
- Licencia no disponible: la ausencia de licencia publicada impide asumir permisos de uso comercial o redistribucion.
- Modelo derivado etiquetado como heretic: implica una modificacion de los pesos para reducir rechazos, con posible degradacion de la calidad y riesgo de respuestas inapropiadas.
- Riesgo de alucinacion: no documentado, pero propio de cualquier modelo de lenguaje generativo sin datos de evaluacion publicados.
- Compatibilidad limitada: el formato EXL3 de ExLlamaV3 restringe el despliegue a ese runtime y excluye llama.cpp, Ollama y otros formatos habituales.
- Metadatos incompletos: no hay informacion de pipeline, idiomas, contexto ni arquitectura; la evaluacion requiere consultar el modelo base.
- Consumo de VRAM: la suma de 18,3 GB de pesos y la cache de contexto puede acercarse o superar los 24 GB en secuencias largas.
- Publicacion reciente y sin descargas ni likes en el momento de la consulta: no existe evidencia de comunidad sobre la estabilidad o calidad del artefacto.
- La diferencia entre el nombre "30B" y los 9.113.262.464 parametros de pesos completos debe verificarse antes de planificar el despliegue.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Piter254/Amuse-Glummer-30B-v1-heretic-EXL3-4bpw
- Modelo base: https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
- Paper del modelo: no disponible
- Blog o documentacion del autor: no disponible
- Repositorio de ExLlamaV3: no disponible en la busqueda web
