# Xylolabs/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario Xylolabs en Hugging Face. Se trata de una variante "abliterated" o sin censura del modelo base de Nanbeige, orientada a generacion de texto conversacional mediante llama.cpp. El repositorio ocupa 7,0 GB e incluye archivos cuantizados con tecnicas de imatrix, lo que permite ejecutar el modelo en hardware de consumo con requisitos de memoria reducidos respecto a los pesos originales.

El modelo base Nanbeige4.3-3B tiene 4.169.800.704 parametros segun los metadatos del Hub y fue desarrollado por Nanbeige. La version de Xylolabs elimina los mecanismos de rechazo del modelo original (la modificacion conocida como abliteration), de modo que el sistema responde a practicamente cualquier peticion sin las filtraciones habituales de los modelos alineados. Esta orientacion lo hace relevante para investigacion sobre seguridad de modelos, evaluacion de comportamientos no restringidos y despliegues locales donde el operador prefiere aplicar sus propias politicas de contenido en lugar de depender de las del desarrollador original.

La publicacion es reciente (diciembre de 2026, con ultima actualizacion el 1 de enero de 2027) y cuenta con 3.269 descargas en el momento de redactar esta ficha. El repositorio esta marcado como restringido (gated), por lo que es necesario aceptar las condiciones de acceso en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0, la misma que la del modelo base. No se dispone de informacion publicada sobre longitud de contexto, idiomas soportados ni resultados de benchmarks en la ficha del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B; no se detalla en la informacion del repositorio) |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub) |
| Parametros activos | no disponible (no consta como modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado; el repositorio indica uso de imatrix, sin detalle de los niveles concretos (Q4_K_M, Q5_K_M, etc.) en los metadatos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de identificar el modelo base como Nanbeige4.3-3B, un modelo de generacion de texto con 4.169.800.704 parametros. No se especifica si emplea una arquitectura transformer estandar, atencion lineal, mezcla de expertos ni sus dimensiones internas (capas, cabezas, dimension del embedding). Tampoco se documenta el dataset de entrenamiento, el numero de tokens procesados, las tecnicas de alineacion (RLHF, DPO, etc.) ni los procedimientos de cuantizacion concretos aplicados sobre los pesos originales.

La modificacion clave respecto al base es la abliteration: una tecnica de edicion de pesos que identifica las direcciones de actuacion asociadas a los mecanismos de rechazo y las proyecta fuera de las matrices de pesos correspondientes. El resultado mantiene las capacidades generativas del modelo pero elimina la tendencia sistematica a rechazar solicitudes. Esta edicion se realiza sobre los pesos y despues se cuantiza a GGUF con imatrix, una tecnica que estima la importancia de cada peso usando datos de calibracion para minimizar la perdida de calidad en niveles bajos de precision. El propietario del repositorio describe el pipeline como orientado a generacion de texto conversacional y compatible con endpoints.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada al dialogo y al seguimiento de instrucciones.
- Razonamiento y matematica basicos derivados de un modelo de 4,2 mil millones de parametros, sin datos publicados que cuantifiquen el nivel alcanzado.
- Generacion de codigo y asistencia tecnica general.
- Comportamiento sin mecanismos de rechazo: responde a peticiones que modelos alineados suelen declinar.
- Compatibilidad con llama.cpp y con el formato GGUF, lo que facilita la integracion en entornos locales y en servidores compatibles con la API de endpoints.
- No consta soporte documentado de tool calling, function calling, capacidades multimodales (vision, audio) ni modos de razonamiento explicito con etiquetas think.
- Soporte multilingue: no disponible en la informacion del repositorio.

## Casos de uso

- Evaluacion de seguridad en investigacion: el modelo abstraido permite estudiar el comportamiento de sistemas no restringidos, comparandolo con versiones alineadas para medir la efectividad de las tecnicas de abliteration y disenar contramedidas. Es adecuado porque la ausencia de rechazos expone patrones de generacion que los modelos alineados ocultan.
- Despliegue local en estaciones de trabajo: al ofrecerse en GGUF cuantizado, se puede ejecutar con llama.cpp o Ollama en equipos sin GPU de datacenter. El operador controla la politica de contenido y la privacidad de los datos, sin trafico hacia servicios externos.
- Generacion creativa sin filtros: escritura de ficcion, guiones o dialogos donde el autor necesita libertad total de tono y tematica. La naturaleza no censurada evita las interrupciones de rechazo que degradan la fluidez en proyectos creativos.
- Prototipado rapido de asistentes de texto: para desarrolladores que quieren construir un chatbot con control propio de las reglas de seguridad, el modelo actua como base sobre la que se pueden aplicar filtros externos definidos por la aplicacion.
- Experimentacion academica con modelos pequenos: 4,2 mil millones de parametros facilita ejecutar cientos de pruebas comparativas (prompts, temperatura, cuantizacion) en una sola maquina con tarjeta grafica de gama media.
- Procesamiento por lotes de texto en entornos air-gapped: al ser un archivo GGUF autocontenido de 7 GB, se puede distribuir por medios internos y ejecutar sin acceso a Internet, lo que encaja en organizaciones con requisitos de aislamiento.
- Base para analisis de sesgos: al eliminar los rechazos, las respuestas son mas directas y permiten observar sesgos latentes del modelo de una forma menos mediada por las capas de alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio de Hugging Face no incluye evaluaciones con MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni en la ficha de Xylolabs ni en los metadatos consultados del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; depende del nivel de cuantizacion de cada archivo GGUF, que no se detalla en el repositorio. Como referencia dimensional, el modelo completo tiene 4.169.800.704 parametros: en pesos de 16 bits ocuparian aproximadamente 8,3 GB, y en cuantizacion de 4 bits rondarian los 2,5 a 3 GB de pesos mas el margen de contexto en memoria. El repo ocupa 7,0 GB en disco y normalmente contiene varias variantes cuantizadas.
- GPU recomendadas: no hay recomendaciones publicadas en la informacion consultada. Dado el tamano, tarjetas de clase consumidor como RTX 3060 12 GB, RTX 4070, RTX 4090 y tarjetas de 8 GB con cuantizacion agresiva serian candidatas razonables, aunque no existe confirmacion en la fuente.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones bajas (2 a 4 bits) segun el tamano de parametros; sin datos verificados en el repositorio.
- Opciones de despliegue: llama.cpp y cualquier motor compatible con GGUF (llama.cpp server, Ollama, LM Studio). El tag `endpoints_compatible` sugiere compatibilidad con servicios de despliegue que exponen la API de Hugging Face Endpoints.
- Latencia y throughput: no disponible. No se han publicado datos de tokens por segundo ni tiempos de respuesta.

## Comparativa con modelos similares

La informacion disponible no permite construir una comparativa cuantitativa con resultados medidos. Se ofrece una fila para el propio modelo y la indicacion de los modelos comparables de la misma categoria, aunque los datos de estos no provienen de la fuente consultada y no deben tomarse como mediciones verificadas en esta ficha.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-GGUF (Xylolabs) | 4.169.800.704 | no disponible | GGUF | apache-2.0 | HF gated |
| Nanbeige/Nanbeige4.3-3B (base) | 4.169.800.704 (herencia de los metadatos) | no disponible | no disponible en esta fuente | apache-2.0 | HF publico segun referencia del repositorio |
| Otras variantes GGUF de modelos de ~3-4B | no disponible | no disponible | GGUF | variable | no disponible |

No se dispone de datos verificados que permitan comparar rendimiento, calidad o velocidad frente a alternativas concretas.

## Limitaciones y advertencias

- Riesgo de alucinacion: un modelo de 4,2 mil millones de parametros tiende a fabricar hechos, citas y resultados con mayor frecuencia que modelos mayores. No se han publicado evaluaciones que midan este riesgo.
- Ausencia de filtros de rechazo: al ser una version abliterated, el modelo respondera a practicamente cualquier peticion. Su uso en produccion exige politicas externas de moderacion (filtros de entrada y salida, registro de peticiones) y una evaluacion legal segun la jurisdiccion y el caso de uso.
- Sesgos conocidos: no hay documentacion de sesgos del modelo base ni de cambios introducidos por la abliteration. La edicion de pesos puede alterar el comportamiento en tareas sensibles ademas de eliminar los rechazos, un efecto secundario habitualmente reportado para esta tecnica y no cuantificado aqui.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en el repositorio. No se debe asumir capacidades multilingues ni ventanas largas sin verificacion con el modelo base.
- Licencia: Apache 2.0 permite uso comercial y modificaciones siempre que se conserve la atribucion y los avisos de licencia. No obstante, el uso legal del modelo abstraido recae en el operador; la licencia no exime de obligaciones normativas sobre el contenido generado.
- Acceso restringido: el repositorio esta marcado como gated en Hugging Face y requiere aceptar las condiciones antes de descargar los pesos. Las condiciones concretas de acceso deben revisarse en la pagina del repositorio.
- Procedencia de la cuantizacion: el proceso de abliteration y cuantizacion lo firma un tercero (Xylolabs), no el desarrollador original (Nanbeige). No hay garantia publicada de conservacion de capacidades tras la edicion de pesos, y las metricas del base no son automaticamente extrapolables a esta variante.
- Compatibilidad: el modelo es GGUF e introduce dependencias de la implementacion (llama.cpp y derivados). No incorpora soporte documentado de tool calling ni de modos de razonamiento con etiquetas think, por lo que no debe asumirse un rendimiento de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
