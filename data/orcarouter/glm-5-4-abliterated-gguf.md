# orcarouter/GLM-5.4-abliterated-GGUF

## Resumen

GLM-5.4-abliterated-GGUF es una cuantizacion GGUF de GLM-5.4 realizada por el usuario orcarouter, orientada a ejecucion local con llama.cpp. El modelo base es zai-org/GLM-5.4, un modelo de arquitectura MoE con 743.377.032.194 parametros totales (segun los metadatos del Hub), especializado en generacion de texto y razonamiento, con soporte de ingles y chino. La variante "abliterated" implica que se han eliminado o reducido las direcciones de rechazo del modelo, de modo que responde a solicitudes que el modelo original filtraria.

El repo pesa 284,0 GB y esta distribuido en ficheros GGUF con cuantizacion de precision mixta generada con imatrix. Es relevante porque permite desplegar un MoE de gran tamano en infraestructura propia sin depender de una API, aunque el acceso esta restringido (gated) y exige aceptar las condiciones en Hugging Face. La licencia declarada es "glm-5.4" (etiquetada como "other").

La ficha se basa exclusivamente en la informacion publicada en el Hub: no se dispone de model card detallada, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 743.377.032.194 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion de precision mixta e imatrix (niveles concretos no especificados) |
| Idiomas soportados | en (ingles), zh (chino) |
| Licencia | glm-5.4 (declarada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: tamano total 284,0 GB, pipeline text-generation, libreria gguf, acceso restringido (gated), compatible con endpoints, region us.

## Arquitectura y entrenamiento

El modelo base, zai-org/GLM-5.4, es un modelo MoE de aproximadamente 743.377 millones de parametros totales. La informacion disponible no detalla el numero de capas, expertos por capa, parametros activos por token, mecanismo de atencion ni la funcion de enrutamiento. Tampoco se han publicado en esta informacion el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Sobre esta variante, orcarouter aplica un proceso de abliteration combinado con cuantizacion GGUF de precision mixta y matrices de importancia (imatrix), un esquema habitual para mitigar la perdida de calidad al comprimir MoE grandes. La model card no describe el metodo de abliteration, las capas modificadas ni la calibracion utilizada. Los terminos "glm_loop" y "reasoning" aparecen en las etiquetas del repo, lo que sugiere capacidades de razonamiento y posiblemente un modo iterativo, aunque no hay descripcion tecnica del mecanismo.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun las etiquetas "reasoning" y "conversational".
- Posible modo de razonamiento extendido (etiquetas "glm_loop" y "reasoning"), sin especificacion del formato en la informacion disponible.
- Capacidad multilingue limitada a ingles y chino.
- Respuestas sin filtros de rechazo presumiblemente mas permisivas por el proceso de abliteration.
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o multimodalidad: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en ingles o chino: desplegar el GGUF con llama.cpp en un servidor propio para conversaciones generales, aprovechando el formato cuantizado para reducir el consumo de VRAM frente a los pesos completos.
- Investigacion sobre abliteration y seguridad: comparar las respuestas de esta variante con el modelo base zai-org/GLM-5.4 para medir el efecto del proceso sobre utilidad y rechazo.
- Pipelines de generacion de texto sin conexion para entornos aislados (air-gapped) donde no se puede llamar a una API externa con datos confidenciales.
- Revision y generacion de contenido bilingue en/zh en documentacion tecnica o soporte interno, dado que el modelo solo cubre esos dos idiomas.
- Prototipado de aplicaciones conversacionales con el endpoint compatible y sustituir despues por una version gestionada del mismo modelo base.
- Evaluacion de cuantizacion de precision mixta con imatrix sobre un MoE grande: usar los distintos ficheros GGUF para medir degradacion de perplexity y latencia segun el nivel de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos completos en bf16 de un modelo de ~743.000 millones de parametros rondan 1,5 TB de memoria, por lo que la inferencia en precision completa no es viable en hardware consumer.
- El repo GGUF ocupa 284,0 GB, por lo que la cuantizacion reduce el espacio en disco de forma significativa; la VRAM necesaria depende del fichero elegido y de cuantos expertos se descarguen de forma dinamica.
- GPU recomendadas: para el modelo completo se requiere un nodo multi-GPU con A100 80 GB, H100 80 GB o similar; la informacion disponible no incluye configuraciones validadas.
- Ejecucion en GPU consumer (RTX 4090, RTX 3090): no confirmada en la informacion disponible; el tamano del modelo y del repo lleva a esperar offload a RAM o a disco, con rendimiento bajo.
- Opciones de despliegue: llama.cpp (principal), servidores compatibles con llama.cpp y endpoints GGUF; vLLM, TGI y Ollama no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| orcarouter/GLM-5.4-abliterated-GGUF | 743.377.032.194 | no disponible | glm-5.4 ("other") | GGUF en Hugging Face, gated |
| zai-org/GLM-5.4 (base) | 743.377.032.194 | no disponible | glm-5.4 | modelo base en Hugging Face |
| Otros MoE abliterated en GGUF de la misma escala | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, que comparte pesos y licencia pero no incluye la modificacion de abliteration ni la cuantizacion GGUF. No se dispone de datos de rendimiento para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina filtros de seguridad: el modelo puede generar contenido inapropiado o danino que el modelo original rechazaria; conviene usar moderacion adicional en produccion.
- Riesgo de alucinacion: no hay datos de evaluacion de fiabilidad en la informacion disponible, y la cuantizacion puede incrementar la perdida de precision en un MoE de esta escala.
- Cobertura de idiomas limitada a ingles y chino; el rendimiento en espanol no esta garantizado.
- La licencia "glm-5.4" se declara como "other" en el Hub: hay que revisar los terminos antes de usar el modelo en productos comerciales.
- Repositorio gated: el acceso requiere aceptar las condiciones en Hugging Face, lo que puede afectar a la automatizacion de descargas en CI/CD.
- No se especifican los niveles de cuantizacion por fichero ni la metodologia de imatrix, lo que dificulta estimar la calidad relativa de cada GGUF.
- No hay informacion sobre longitud de contexto, tool calling ni soporte de agentes, por lo que no deben suponerse en produccion sin validacion propia.
- Modelo muy reciente (creado el 24/12/2026) y con 0 descargas y 1 like: sin evidencia de uso ni validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/GLM-5.4-abliterated-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Otros enlaces (paper, blog, repos, demos): no disponible en la informacion proporcionada.
