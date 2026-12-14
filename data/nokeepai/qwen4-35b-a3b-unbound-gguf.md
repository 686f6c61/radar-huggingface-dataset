# nokeepai/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound es una variante "abliterated" y sin censura del modelo Qwen4-35B-A3B, publicada por nokeepai (nokeep-labs) bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, disenado para generacion de texto, razonamiento, codigo, tool calling y escritura creativa sin las restricciones de alineacion del modelo original.

La ficha que nos ocupa corresponde a la cuantizacion GGUF del modelo base, distribuida en 13 variantes estandar de cuantizacion (desde IQ2_M hasta Q8_0) mas variantes "Paired" para runners que exigen precisiones coincidentes en las compuertas y proyecciones de los expertos. El repositorio ocupa 1.997,1 GB en total e incluye una tabla de embeddings separada en un segundo fichero, lo que permite mantenerla en RAM del sistema y reducir la presion sobre la VRAM.

La relevancia de esta publicacion radica en su enfoque practico: corrige problemas conocidos del modelo original (respuestas en idioma incorrecto, tool calls inestables, falta de espacio para responder tras el modo de razonamiento), ofrece un preset para SillyTavern, y documenta exhaustivamente el proceso de cuantizacion con imatrix y layouts especificos. Con mas de un millon de descargas, es una de las cuantizaciones mas populares de la familia Qwen4 en el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun el nombre del modelo |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa 8.192 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q3_K_M, Q3_K_S, RCO-IQ3_S, IQ3_XXS, RCO-IQ3_XXS, IQ2_M; variantes Paired para Q4_K_M, Q5_K_M, Q6_K, IQ3_M |
| Idiomas soportados | No disponible (etiqueta "multilingual" en el modelo, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros: modelo principal y tabla de embeddings |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: 35.000 millones de parametros totales de los cuales solo 3.000 millones se activan por token, lo que permite un throughput cercano al de un modelo denso de 3B manteniendo la capacidad de representacion de un modelo mucho mayor. La variante Unbound aplica una tecnica de "abliteration" (ablacion de la direccion de rechazo en el espacio de activaciones) para eliminar el comportamiento de rechazo del modelo original, y anade correcciones sobre el modelo stock: menor tasa de respuestas en idioma incorrecto, tool calls mas estables y margen para emitir una respuesta final tras el bloque de razonamiento.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO sobre el modelo base. La cuantizacion GGUF se ha realizado con imatrix (matriz de importancia) y layouts especificos documentados en el repositorio, con una tabla de embeddings separada que puede residir en RAM del sistema. Las variantes Paired igualan la precision de las compuertas (gate) y proyecciones (up) de los expertos para kernels fusionados que lo requieren.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" con etiquetas think, con espacio reservado para la respuesta final.
- Generacion de codigo y asistencia en tareas de programacion.
- Tool calling / function calling, con mejoras de estabilidad respecto al modelo stock segun el autor.
- Capacidades multimodales de entrada (pipeline image-text-to-text declarado en el Hub).
- Escritura creativa y roleplay, con preset especifico para SillyTavern incluido en el repositorio.
- Soporte multilingue (etiqueta "multilingual", sin listado de idiomas disponible).
- Comportamiento sin censura ("uncensored") orientado a contenido sin las restricciones de alineacion del modelo original.

## Casos de uso

- Roleplay y escritura creativa: el modelo incluye un preset de SillyTavern y ajustes de muestreo recomendados (temperatura 0.7, top-p 0.95, top-k 20) pensados para conversaciones largas y coherentes con el personaje.
- Asistentes conversacionales sin filtros: la variante abliterated permite gestionar conversaciones sobre temas que el modelo original rechazaria, util en entornos de investigacion sobre alineacion y seguridad.
- Generacion de codigo en local: con tool calling estable y cuantizaciones Q4_K_M de 37,31 GB, puede integrarse en flujos de desarrollo sobre hardware de gama alta de consumo o estaciones de trabajo.
- Automatizacion de agentes multi-paso: el modo de razonamiento con margen para respuesta final facilita pipelines de agentes que encadenan tool calls y sintetizan resultados.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados en entornos locales.
- Despliegue en servidor local con llama.cpp: el ejemplo oficial arranca llama-server con contexto de 8K y la tabla de embeddings en CPU, adecuado para prototipos y demos internas.
- Investigacion sobre cuantizacion: las 13 variantes estandar y las Paired permiten estudiar el impacto de la precision en un MoE con tabla de embeddings separada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere 37,31 GB en total (23,23 GB del fichero principal en GPU y 14,08 GB de tabla de embeddings que puede residir en RAM del sistema). IQ2_M baja a 25,52 GB totales; Q8_0 sube a 59,99 GB.
- La tabla de embeddings puede mantenerse en CPU mediante la opcion `-ot per_layer_token_embd=CPU` de llama.cpp, reduciendo la VRAM necesaria para el modelo principal.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU con RTX 4090 (24 GB) para las cuantizaciones mas bajas; Q4_K_M con tabla en CPU es viable en una unica GPU de 24 GB si el fichero principal cabe.
- Cabe en GPU de consumo: si, con cuantizaciones IQ2_M, IQ3_XXS o Q3_K_S y la tabla de embeddings en RAM; Q4_K_M requiere al menos 24 GB de VRAM para el fichero principal.
- Opciones de despliegue: llama.cpp (llama-server), con builds compatibles con Qwen4; el repositorio esta etiquetado como endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con 3B activos, el throughput deberia aproximarse al de un modelo denso de 3B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound (este) | 35B (56,4B en metadatos) | 3B | No disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (stock) | 35B | 3B | No disponible | No disponible | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo "abliterated" y sin censura: puede generar contenido que el modelo original rechazaria; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- El autor reconoce problemas residuales del modelo stock (respuestas en idioma incorrecto) que la variante Unbound mitiga pero no necesariamente elimina por completo.
- El modo de razonamiento consume tokens antes de la respuesta final; en tareas de codigo largas hay que reservar margen para la respuesta tras el bloque think.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados pueden estar sujetos a terminos adicionales no documentados en la informacion disponible.
- El repositorio ocupa 1.997,1 GB; la descarga selectiva por carpeta es imprescindible para no saturar el almacenamiento.
- Las variantes Paired son necesarias solo si el runner rechaza capas con precisiones mixtas en gate/up; usar la variante estandar en caso contrario para ahorrar espacio.
- No hay listado explicito de idiomas soportados ni datos de contexto maximo verificados en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Seccion "What it fixes": https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound#what-unbound-fixes
- Seccion "What's new in 1.4": https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound#whats-new-in-14
- Documentacion de cuantizacion: docs/QUANTIZATION.md (dentro del repositorio)
- Guia de actualizacion desde 1.3: docs/UPGRADE.md (dentro del repositorio)
- Preset SillyTavern: sillytavern_qwen4_unbound_v1_4.json (dentro del repositorio)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
