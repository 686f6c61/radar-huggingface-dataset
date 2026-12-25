# sarissio/d1-3B-RAD

## Resumen

`d1-3B-RAD` es una conversion cuantizada a 8 bits en formato `.rad` del modelo base `LiquidAI/d1-3B`, publicada por el usuario `sarissio`. El peso original lo desarrolla Liquid AI y, segun la model card del autor de la conversion, se trata de un modelo de decision, no de un modelo conversacional: responde preguntas de si/no, de eleccion y de puntuacion a traves del endpoint `/v1/systemone` del motor Radiance (o del servidor Sarissio).

La relevancia de esta ficha es acotada y debe leerse con cautela. La publicacion tiene 0 descargas y 0 likes, se creo y actualizo el 24 de diciembre de 2026, y el propio autor declara explicitamente que no ha probado el modelo tras la conversion ("We have not tested it yet"). No es una publicacion de Liquid AI ni esta avalada por ellos.

El dato tecnico mas util es la ventana de contexto de 32k tokens y el tamano del repositorio, 4,1 GB, coherente con pesos en precision de 8 bits mas los ficheros auxiliares. El resto de metadatos (idiomas soportados, arquitectura concreta, parametros activos) no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3B (segun el nombre del modelo base `LiquidAI/d1-3B`; no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k tokens |
| Tipos de cuantizacion | 8 bits, formato `.rad` |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`other`) |
| Formato de pesos | `.rad` (formato propietario del motor Radiance); no se distribuyen pesos safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La model card solo indica que `d1-3B-RAD` es una conversion del modelo base `LiquidAI/d1-3B` con relacion `quantized`: los ficheros originales se convirtieron a `.rad` y se cuantizaron a 8 bits. No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas del autor de la conversion.

Conviene subrayar que la model card describe el modelo original como un "decision model" que responde preguntas de si/no, de eleccion y de puntuacion, y que se sirve por `/v1/systemone`. Es decir, el contrato de inferencia no es el de un chat generativo estandar. El autor de la conversion no documenta si la cuantizacion a 8 bits degrada la calibracion de las probabilidades o puntuaciones que devuelve el modelo, un aspecto critico en modelos de decision. Tampoco se documenta el proceso de validacion: la model card afirma literalmente que no lo han probado.

## Capacidades

- Clasificacion binaria (preguntas de si/no) sobre texto de entrada.
- Seleccion entre opciones multiples (preguntas de eleccion).
- Asignacion de puntuaciones a candidatos.
- Manejo de entradas de hasta 32k tokens de contexto.
- Servicio via API compatible con el endpoint `/v1/systemone` de Sarissio/Radiance.
- Uso como componente de decision dentro de un pipeline mayor, no como generador de texto libre.

No se documenta soporte de tool calling, function calling, modos de razonamiento extendido, vision, audio ni capacidades multilingues explicitas.

## Casos de uso

- Filtrado de entradas en un pipeline RAG: usar el modelo para responder si un fragmento recuperado es relevante para la consulta antes de pasarlo a un generador, con decisiones binarias de baja latencia.
- Enrutamiento de peticiones entre modelos: evaluar con una pregunta de eleccion que modelo o que flujo debe atender cada peticion, aprovechando el formato de salida de decision en lugar de generar texto libre.
- Moderacion preliminar de contenido: plantear preguntas de si/no sobre texto de usuario para marcar casos que deben revisarse, con la ventaja de que la respuesta es una decision directa y no una generacion larga.
- Ranking de candidatos en busqueda o recomendacion: puntuar un conjunto de documentos o articulos frente a una consulta y ordenarlos por la puntuacion devuelta por el modelo.
- Evaluacion de calidad en generacion de codigo: preguntar si un parche cumple un criterio concreto (por ejemplo, si modifica el fichero correcto) antes de lanzar pruebas completas, siempre que el criterio se formule como decision cerrada.
- Control de calidad de anotaciones: validar etiquetas humanas o sinteticas con preguntas de eleccion sobre la categoria correcta, usando el contexto de 32k para incluir ejemplos y guias de anotacion en la misma peticion.
- Despliegue en entornos con memoria limitada: al estar cuantizado a 8 bits y ocupar un repositorio de 4,1 GB, permite servir el modelo en infraestructura modesta si el motor Radiance esta disponible, aunque no hay mediciones de latencia ni de memoria en uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el autor declara que no ha probado el modelo tras la conversion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 4,1 GB, lo que sugiere un peso en memoria de ese orden para los pesos en 8 bits, mas la memoria de trabajo del contexto de 32k tokens, no cuantificada.
- GPUs recomendadas: no disponible. No hay datos de pruebas en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: plausible por tamano de pesos, pero no confirmado por el autor; no hay datos de ejecucion en tarjetas concretas.
- Opciones de despliegue: el motor Radiance (repositorio en Codeberg) o un servidor Sarissio mediante `sarissio pull d1-3b`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `.rad` no es estandar en esos ecosistemas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sarissio/d1-3B-RAD` | 3B (segun nombre del base) | 32k | `.rad`, 8 bits | LFM Open License v1.0 | 0 descargas, 0 likes, no probado por el autor |
| `LiquidAI/d1-3B` (modelo base) | 3B | 32k | no disponible en la informacion | LFM Open License v1.0 | Publicado por Liquid AI; es el origen de esta conversion |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de la conversion, por lo que no es posible establecer una comparativa cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Modelo no probado: el autor indica explicitamente que no ha testeado la conversion, por lo que no hay garantia de que la cuantizacion a 8 bits preserve el comportamiento del modelo original.
- Cuantizacion sin evaluacion de calibracion: en un modelo de decision, la precision de las puntuaciones y la fiabilidad de las respuestas binarias son el nucleo funcional; no hay datos sobre su degradacion.
- Restriccion de licencia: la LFM Open License v1.0 no autoriza uso comercial a organizaciones con ingresos anuales iguales o superiores a 10 millones de dolares. Revisar el texto completo antes de un uso en produccion.
- No es un modelo conversacional: no debe emplearse como chat generativo; su interfaz prevista es `/v1/systemone`.
- Lock-in de formato y herramienta: el formato `.rad` solo es utilizable con el motor Radiance o con Sarissio, lo que limita la portabilidad frente a GGUF o safetensors.
- Falta de datos de idiomas: no se conoce la cobertura linguistica del modelo, lo que impide recomendar su uso en castellano sin validacion previa.
- Riesgo de sesgos y alucinacion: no documentado, pero sin evaluaciones publicadas no hay evidencia de control de sesgos ni de tasas de error en decisiones.
- Sin aval del desarrollador original: esta construccion no esta hecha ni respaldada por Liquid AI.
- Metadatos de baja senal: 0 descargas y 0 likes en el momento de la consulta, y ausencia total de resultados de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sarissio/d1-3B-RAD
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia del modelo base: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
- Sarissio: https://sarissio.com
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
