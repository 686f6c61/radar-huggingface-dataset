# Xylolabs/Ling-3.0-tiny-Uncensored-MLX-4bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-4bit es una cuantizacion en 4 bits para el framework MLX del modelo Ling-3.0-tiny de inclusionAI, publicada por el usuario Xylolabs. El modelo base emplea una arquitectura hibrida (etiqueta `bailing_hybrid`) con componentes de mezcla de expertos (MoE) y ha sido sometido a un proceso de "abliteration" para eliminar las capas de rechazo, de modo que el resultado se presenta como un modelo sin censura ("uncensored") orientado a generacion de texto y conversacion.

La ficha se publica el 12 de diciembre de 2026 (actualizada el 1 de enero de 2027), con licencia MIT, formato MLX/safetensors y un tamano de repositorio de 4,9 GB. El acceso esta restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La relevancia practica reside en que permite ejecutar en hardware Apple Silicon, mediante MLX, un modelo MoE hibrido cuantizado a 4 bits, con la contrapartida de que la cuantizacion y la eliminacion de salvaguardas degradan fiabilidad y seguridad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`bailing_hybrid`), codigo personalizado (`custom_code`) |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible (modelo MoE; numero de expertos y activos no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX / safetensors (4-bit) |
| Modelo base | inclusionAI/Ling-3.0-tiny |
| Framework | MLX |
| Pipeline | text-generation |
| Tamano del repositorio | 4,9 GB |
| Acceso | Restringido (gated) en Hugging Face |
| Descargas / likes | 587 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo deriva de inclusionAI/Ling-3.0-tiny, cuyo tag `bailing_hybrid` indica una arquitectura hibrida con capas de mezcla de expertos (MoE). Esta version concreta no es un entrenamiento nuevo, sino una derivacion post-entrenamiento en dos pasos: primero un proceso de abliteration (eliminacion de direcciones de rechazo) sobre el modelo base, y despues una cuantizacion a 4 bits para el framework de inferencia de Apple, MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base fue ajustado con RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones tecnicas especificas de esta cuantizacion (por ejemplo, si usa grupo de cuantizacion, escalas por canal o calibracion). El hecho de que el repositorio incluya `custom_code` implica que la carga requiere ejecutar codigo remoto o configuracion especifica del modelo, algo a tener en cuenta antes de desplegarlo.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tags `conversational`).
- Razonamiento y codigo: capacidades atribuibles al modelo base Ling-3.0-tiny, aunque no hay evaluaciones publicadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo sin censura ("abliterated"): el proceso de abliteration reduce los rechazos del modelo base, lo que permite generacion de contenido sensible o controvertido.
- Capacidad de vision o audio: no disponible.

## Casos de uso

- Investigacion de seguridad y evaluacion de red teaming: el modelo permite estudiar el efecto de la abliteration sobre tasas de rechazo y calidad de respuesta, comparandolo con el modelo base inclusionAI/Ling-3.0-tiny en condiciones controladas.
- Generacion creativa sin restricciones en entornos locales: para escritura de ficcion, guiones o dialogos que el modelo base rechazaria, ejecutando en un Mac con Apple Silicon via MLX y sin exponer datos a servicios en la nube.
- Prototipado en portatil Apple: con 4,9 GB de repo y cuantizacion 4-bit, es viable ejecutar inferencia local en memoria unificada de un MacBook con 16 GB, util para pruebas rapidas de prompts antes de pasar a un modelo mayor.
- Clasificacion y reescritura de textos sensibles: escenarios de moderacion o analisis de contenido donde se requiere que el modelo procese material explicito sin rechazar la peticion.
- Generacion de datos sinteticos de entrenamiento: brainstorming y generacion de pares instruccion-respuesta en dominios con contenido delicado (literatura adulta, seguridad ofensiva) que luego se filtran y etiquetan manualmente.
- Educacion y divulgacion sobre seguridad de modelos: talleres donde se demuestra como funciona una abliteration y que riesgos introduce en el despliegue de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 4,9 GB en safetensors cuantizados a 4 bits; se requiere memoria unificada o VRAM suficiente para los pesos mas el estado de la cache KV.
- Entorno de ejecucion principal: MLX, pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). En un chip con 16 GB de memoria unificada deberia caber con margen; con 8 GB la viabilidad depende de la longitud de contexto.
- No es directamente ejecutable con vLLM, llama.cpp, Ollama o TGI sin reconversion de pesos a otro formato; el formato MLX 4-bit no es compatible con GGUF.
- La longitud de contexto real y el consumo de memoria de la cache KV no estan documentados; conviene monitorizar el uso en ejecuciones largas.
- Latencia y throughput: no disponibles.
- Nota sobre parametros: el recuento de parametros aparece sin verificar en la informacion, por lo que no se debe inferir tamano de modelo ni VRAM a partir de ese dato; la estimacion de memoria debe basarse en los 4,9 GB del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-Uncensored-MLX-4bit | no disponible (MoE) | no disponible | 4-bit MLX | MIT | Gated |
| inclusionAI/Ling-3.0-tiny | no disponible (MoE hibrido) | no disponible | no disponible | no disponible | no disponible |
| Alternativas Uncensored MLX 4-bit | no disponible | no disponible | 4-bit MLX | no disponible | no disponible |

La unica comparativa fiable que se puede establecer en la informacion disponible es frente a su propio modelo base, inclusionAI/Ling-3.0-tiny: esta version anade el proceso de abliteration y la cuantizacion MLX 4-bit, con coste potencial en la calidad de respuesta y en las salvaguardas. No se dispone de datos para comparar rendimiento, tamano o contexto con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina o reduce las capas de rechazo del modelo: es esperable que aumente el riesgo de contenido danino, ilegal o inapropiado, por lo que no deberia exponerse al publico sin moderacion de salida y filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; en tareas factuales se recomienda verificar las salidas.
- Licencia MIT en el repositorio, pero la licencia del modelo base inclusionAI/Ling-3.0-tiny no se detalla en la informacion; antes de uso comercial conviene confirmar que los terminos de ambos componentes permiten el uso pretendido.
- Acceso restringido (gated): hay que aceptar las condiciones en Hugging Face; esto condiciona la distribucion automatizada y los despliegues en CI/CD.
- Requiere `custom_code`: la carga ejecuta codigo remoto, con el riesgo de seguridad asociado; conviene auditar la implementacion antes de desplegar.
- Formato MLX cuantizado 4-bit: sin herramientas de exportacion a GGUF no puede portarse a llama.cpp u Ollama; quedaria limitado al ecosistema Apple.
- Idiomas soportados no documentados: el rendimiento en castellano no esta verificado.
- Parametros y contexto no documentados: no es posible dimensionar infraestructura ni comparar con otros modelos de forma rigurosa con los datos actuales.
- No apto para uso en produccion sin validacion especifica de calidad tras la cuantizacion y la abliteration.

## Enlaces

- [Hugging Face: Xylolabs/Ling-3.0-tiny-Uncensored-MLX-4bit](https://huggingface.co/Xylolabs/Ling-3.0-tiny-Uncensored-MLX-4bit)
- Modelo base: [inclusionAI/Ling-3.0-tiny](https://huggingface.co/inclusionAI/Ling-3.0-tiny)
- Documentacion de MLX: [ml-explore/mlx en GitHub](https://github.com/ml-explore/mlx)
