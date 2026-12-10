# Pan-Wang-123456/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una distribucion en formato GGUF de un modelo de lenguaje de la familia Inkling, publicada por el usuario Pan-Wang-123456 como espejo de seguridad del repositorio original de AtomicChat. El repositorio contiene unicamente dos ficheros: una cuantizacion IQ4_XS (15,08 GB) del modelo principal y un proyector multimodal en BF16 (0,64 GB), lo que indica que el modelo base incorpora capacidad de vision. El modelo cuenta con 26.070.385.152 parametros segun los datos de safetensors del repositorio, lo que lo situa en la categoria de modelos densos de aproximadamente 26B.

La etiqueta "Uncensored" sugiere que el modelo ha sido desbloqueado o ajustado para reducir las capas de rechazo y alineamiento, aunque la model card proporcionada no documenta el proceso de entrenamiento ni los datos utilizados. La licencia declarada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, si bien la ausencia de documentacion tecnica detallada obliga a tratar cualquier afirmacion sobre capacidades con cautela.

La relevancia de esta ficha es limitada: el repositorio no presenta descargas ni interacciones, no incluye informacion sobre arquitectura, contexto, idiomas ni benchmarks, y su propia model card se limita a describir la operacion de espejo. Se trata, por tanto, de un artefacto de distribucion mas que de un modelo documentado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer presumiblemente, no documentado) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no aplica (no se documenta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (modelo principal); BF16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Inkling-2-Mini. El dato de 26.070.385.152 parametros proviene de los metadatos de safetensors del repositorio, pero la model card no describe si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida. La presencia de un fichero `mmproj-Inkling-2-Mini-Uncensored-BF16.gguf` de 0,64 GB confirma que el modelo incorpora un proyector multimodal compatible con el pipeline de vision de llama.cpp, lo que implica soporte de entrada de imagenes ademas de texto.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste de rechazo (el sufijo "Uncensored" apunta a una intervencion de este tipo, pero sin detalles). La cuantizacion IQ4_XS emplea una matriz de importancia (imatrix), segun la etiqueta del repositorio, lo que sugiere una cuantizacion calibrada para preservar capas sensibles. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" indica un ajuste orientado a dialogo multi-turno.
- Entrada multimodal: el proyector `mmproj` permite procesar imagenes junto con texto, presumiblemente en tareas de descripcion, VQA o extraccion de informacion visual.
- Modo sin censura: el sufijo "Uncensored" sugiere menor tasa de rechazos ante peticiones sensibles, aunque no se documenta el grado ni el metodo.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el modelo puede servirse a traves de la infraestructura de endpoints de Hugging Face.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking explicito: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer: la cuantizacion IQ4_XS de 15,08 GB permite ejecutar el modelo en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, lo que facilita prototipado sin infraestructura de servidor.
- Procesamiento de documentos con imagenes: gracias al proyector multimodal, puede emplearse para extraer texto de capturas, describir diagramas o responder preguntas sobre figuras en un pipeline de digitalizacion.
- Asistente conversacional autoalojado: su naturaleza "uncensored" y licencia Apache 2.0 lo hacen adecuado para entornos donde se requiere control total sobre el filtrado de respuestas, como investigacion sobre seguridad o generacion creativa sin restricciones.
- Base para ajuste fino: al ser un modelo de 26B con licencia permisiva, puede servir como punto de partida para fine-tuning especifico de dominio, aunque la falta de documentacion sobre el modelo base anade riesgo.
- Evaluacion comparativa de cuantizaciones: el repositorio permite descargar una unica variante IQ4_XS, util para medir la degradacion de calidad frente al modelo original en BF16.
- Experimentacion con pipelines multimodales en llama.cpp: el par de ficheros (modelo + mmproj) esta listo para usarse con el servidor de llama.cpp y su soporte de vision, lo que simplifica pruebas de concepto.
- Espejo de respaldo: el propio proposito declarado del repositorio es servir como copia de seguridad ante una posible retirada del original, util para equipos que dependen de esta version concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,1 GB para el modelo en IQ4_XS mas 0,64 GB del proyector multimodal, con overhead adicional de contexto (del orden de 1-3 GB segun longitud de secuencia y backend).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB, justo para contexto corto), A100 40/80 GB, H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas con cuantizacion IQ4_XS; en 12 GB requeriria cuantizaciones mas agresivas no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (recomendado por el formato GGUF e imatrix), Ollama, servidor de llama.cpp con soporte mmproj para vision, y potencialmente vLLM si se convierte a otro formato (no incluido).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (este) | 26,07B | no disponible | Apache 2.0 | GGUF (IQ4_XS) | Repositorio espejo, sin benchmarks ni documentacion tecnica |
| Modelos densos de ~27B (p. ej. Gemma 2 27B) | ~27B | 8K-128K segun variante | Licencia propia (Gemma) | safetensors, GGUF | Documentacion completa y benchmarks publicos |
| Modelos de ~24B (p. ej. Mistral Small 24B) | ~24B | 32K-128K | Apache 2.0 | safetensors, GGUF | Amplia adopcion y soporte en herramientas |

La comparacion se limita a la categoria por tamano, ya que no se dispone de datos de rendimiento del modelo evaluado. No se conocen modelos comparables directos de la familia Inkling en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se especifican arquitectura, contexto, datos de entrenamiento ni idiomas, lo que impide evaluar su idoneidad para produccion.
- Riesgo elevado de alucinacion: sin benchmarks ni evaluaciones publicadas, no hay evidencia de calidad en tareas de razonamiento, codigo o matematicas.
- Modelo "uncensored": la reduccion de rechazos puede implicar respuestas inapropiadas, sesgadas o potencialmente daninas; requiere filtrado externo en aplicaciones de cara al usuario.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible caracterizar sesgos de genero, raza, idioma o ideologia.
- Idiomas no declarados: se desconoce el soporte real de castellano u otras lenguas; el rendimiento multilingue no esta garantizado.
- Repositorio espejo sin mantenimiento: el autor original es AtomicChat; este repositorio solo replica dos ficheros y podria quedar desactualizado o desaparecer.
- Sin descargas ni validacion comunitaria: cero descargas y cero likes implican ausencia de verificacion por terceros sobre la integridad o calidad de los pesos.
- Licencia Apache 2.0 declarada, pero la cadena de custodia (modelo base, ajuste uncensored) no esta documentada, lo que puede complicar auditorias de cumplimiento.
- Compatibilidad de vision limitada a llama.cpp: el uso del proyector mmproj depende del soporte del backend; otros motores pueden no interpretarlo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pan-Wang-123456/Inkling-2-Mini-Uncensored-GGUF
- Repositorio original (referenciado en la model card): https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Commit de origen citado: `08c8d66f208fc48bb0d801cd5374e38fc691cfd3`
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
