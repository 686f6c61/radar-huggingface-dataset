# petrunov/BgGPT-4-Uncensored-27B-GGUF

## Resumen

BgGPT-4-Uncensored-27B-GGUF es un repositorio de pesos en formato GGUF publicado por el usuario petrunov en Hugging Face el 24 de diciembre de 2026. Por el nombre del repositorio, corresponde a una variante del modelo BgGPT-4 en version de 27.000 millones de parametros, con un ajuste orientado a eliminar o reducir los filtros de rechazo ("uncensored") y cuantizada en GGUF para ejecucion local en CPU y GPU de consumo. No obstante, la model card asociada unicamente declara la licencia Apache 2.0 y no aporta documentacion tecnica.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no incluye pipeline declarado, no especifica idiomas, no enumera archivos de cuantizacion ni publica resultados de evaluacion. En el momento de la consulta registra 0 descargas y 0 likes, por lo que se trata de una publicacion recien creada y sin validacion de la comunidad. Toda afirmacion sobre capacidades, arquitectura o rendimiento que no aparezca en la model card debe considerarse no verificada.

La unica informacion fiable es la identificacion del repositorio, el autor, la licencia Apache 2.0, el formato implicito GGUF y la fecha de creacion. El resto de apartados de esta ficha se completan indicando explicitamente la ausencia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre del repositorio, transformer de 27B; no confirmado en la model card) |
| Parametros totales | no disponible (el nombre indica 27B; no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio esta en formato GGUF, pero no se listan las variantes Q4_K_M, Q5_K_M, Q8_0 u otras) |
| Idiomas soportados | no disponible (etiqueta de idiomas ausente en Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura en la model card, que se limita a la linea de licencia. Por el identificador "BgGPT-4-Uncensored-27B-GGUF" cabe inferir un punto de partida BgGPT-4 de 27.000 millones de parametros, presumiblemente un transformer denso, sometido a un ajuste posterior de eliminacion de rechazos (abliteracion o fine-tuning de preferencias) y convertido a GGUF. Ninguno de estos extremos esta documentado por el autor.

Tampoco hay datos sobre volumen de datos de entrenamiento, composicion del dataset, uso de RLHF, DPO o tecnicas de alineacion alternativa, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. No se debe asumir ningun dato de entrenamiento del modelo base sin consultar la ficha original de BgGPT-4, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de este tamano, no verificada por el autor.
- Razonamiento, matematicas y generacion de codigo: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no hay etiqueta de idiomas. El prefijo "Bg" sugiere foco en bulgaro, sin confirmar.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision o audio: no disponible.
- Comportamiento "uncensored": se anuncia en el nombre, sin detalle de metodologia ni de que restricciones se han eliminado.

## Casos de uso

- Ejecucion local en equipos de desarrollo: al distribuirse en GGUF, el modelo puede cargarse con llama.cpp u Ollama en estaciones de trabajo sin GPU de datacenter, para pruebas de generacion de texto a pequena escala.
- Evaluacion comparativa interna de efectos de la eliminacion de rechazos: el repositorio puede servir en laboratorio para medir como cambia la tasa de rechazo y la calidad frente al modelo base, siempre que el interesado disponga del original para contrastar.
- Prototipado de chatbots en entornos aislados sin conexion: un GGUF de 27B es ejecutable en una maquina con suficiente memoria, util para demos sobre datos internos sin salida a Internet.
- Investigacion sobre cuantizacion: permite estudiar la perdida de calidad entre cuantizaciones de un modelo de 27B, si el autor llega a publicar varias variantes.
- Integracion en pipelines de generacion de texto en castellano o bulgaro: solo como hipotesis, dado que no hay datos de idioma ni evaluaciones.
- Generacion de codigo asistida en local: posible si el modelo base tiene capacidad de codigo, pero no hay benchmarks que lo respalden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Con 27.000 millones de parametros y formato GGUF, las estimaciones habituales por cuantizacion serian aproximadamente 16-18 GB en Q4_K_M, 19-21 GB en Q5_K_M y 27-29 GB en Q8_0, mas overhead de contexto y memoria de activaciones. Son cifras orientativas no publicadas por el autor.
- GPU recomendadas: no disponible. Por tamano, un modelo de 27B suele requerir GPU de 24 GB o superior (RTX 4090, L40S, A6000) en cuantizaciones de 4 bits, o A100/H100 para cuantizaciones mayores y mayor contexto.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) con cuantizacion de 4 bits; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes GGUF; vLLM y TGI requeririan pesos en safetensors, no disponibles en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento propios. Por tamano, los candidatos habituales serian modelos densos de 27B-32B (por ejemplo, Qwen2.5-32B o Gemma 2 27B), pero no se dispone de datos para establecerse una comparativa fundamentada.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card solo contiene la licencia. No hay garantia de que el contenido del repositorio corresponda a lo que sugiere el nombre.
- Estado sin validacion: 0 descargas y 0 likes en el momento de la consulta; sin historial de uso ni discusion.
- Riesgo de alucinacion: no cuantificado; al ser una variante "uncensored", puede haber aumentado la propension a generar contenido factualmente incorrecto o sensible sin advertencia.
- Contenido potencialmente danino: la eliminacion de rechazos reduce las barreras de seguridad. El uso en produccion de cara al publico o en aplicaciones reguladas requiere filtros propios.
- Licencia: Apache 2.0, lo que permite uso comercial segun los terminos de dicha licencia. Debe verificarse la licencia y las condiciones del modelo base original, que pueden imponer restricciones adicionales (por ejemplo, politicas de uso aceptable).
- Idiomas y contexto: sin declarar; no planificar aplicaciones multilingues ni de contexto largo sin pruebas previas.
- Origen de los pesos: el autor no detalla el modelo base ni el proceso de conversion. Se recomienda comprobar hashes y procedencia antes de utilizarlo en entornos productivos.
- Cualquier uso en produccion debe pasar por evaluacion propia de calidad y seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/petrunov/BgGPT-4-Uncensored-27B-GGUF
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
