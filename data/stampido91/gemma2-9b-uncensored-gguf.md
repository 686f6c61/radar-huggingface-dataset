# Stampido91/gemma2-9b-uncensored.gguf

## Resumen

Stampido91/gemma2-9b-uncensored.gguf es un repositorio de pesos cuantizados en formato GGUF derivado nominalmente de Gemma 2 de 9.000 millones de parametros, publicado por el usuario Stampido91 bajo licencia Apache 2.0 y con el sufijo "uncensored" en el nombre, lo que indica una variante con las capas de rechazo o alineacion de seguridad presumiblemente atenuadas. El repositorio fue creado y actualizado el 1 de enero de 2027 y registra cero descargas y cero valoraciones en el momento de la consulta.

La model card asociada no contiene documentacion tecnica: unicamente declara la licencia Apache 2.0, sin descripcion, sin ficha de arquitectura, sin detalles del proceso de cuantizacion ni del metodo empleado para eliminar los filtros de seguridad. El campo de pipeline, los idiomas soportados y cualquier informacion de entrenamiento figuran como no disponibles.

Su relevancia practica es limitada como objeto de evaluacion: se trata de un repositorio sin traccion, sin garantias de trazabilidad sobre el proceso de abliteration o fine-tuning aplicado y sin especificaciones verificables. Cualquier uso en produccion exigiria auditar los pesos, validar el origen del checkpoint base y asumir la ausencia de soporte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (derivado nominalmente de Gemma 2) |
| Parametros totales | 9.000 millones (segun el identificador del repositorio) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Formato GGUF; niveles concretos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura en la documentacion del repositorio. Por el identificador "gemma2-9b", cabe asumir que se parte de la arquitectura transformer de Gemma 2 9B, pero el repositorio no confirma ni la variante exacta del checkpoint base ni las modificaciones introducidas. El sufijo "uncensored" sugiere un proceso de abliteration o un ajuste fino orientado a suprimir los comportamientos de rechazo, si bien no se documenta la tecnica, el dataset utilizado, el numero de pasos ni si hubo evaluacion posterior.

Tampoco se detallan datos de entrenamiento: no hay cifras de tokens, composicion del corpus, ni confirmacion de si se empleo RLHF, DPO u otra fase de alineacion. En consecuencia, la ficha no puede verificar ningun aspecto del pipeline de entrenamiento o del proceso de cuantizacion a GGUF.

## Capacidades

- Generacion de texto en castellano y, probablemente, en los idiomas del modelo base, aunque el repositorio no lista idiomas soportados.
- Razonamiento y generacion de codigo solo presumibles por herencia de Gemma 2 9B, sin confirmacion documental ni evaluacion publicada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido, vision o audio: no disponibles.

## Casos de uso

- Prototipado local de generacion de texto: el formato GGUF permite cargar el modelo con llama.cpp u Ollama en una estacion de trabajo, algo util para experimentar sin depender de APIs, siempre que se acepte la ausencia de documentacion.
- Evaluacion comparativa de variantes sin filtros: investigadores de seguridad pueden medir cuanto se degrada la utilidad con respecto al Gemma 2 9B original, aunque el repositorio no certifica que el checkpoint base sea el oficial.
- Generacion de texto creativo o narrativa sin restricciones de contenido, en entornos de investigacion controlados y bajo supervision humana.
- Pruebas de red teaming y evaluacion de robustez de filtros de seguridad, usando el modelo como caso de estudio de abliteration.
- Inferencia offline en portatiles con GPU de consumo, aprovechando las cuantizaciones GGUF para reducir la huella de memoria, en tareas de baja latencia y baja concurrencia.
- Benchmarks de cuantizacion: comparar la perdida de calidad entre niveles GGUF frente al modelo original, si se dispone de los pesos base para contrastar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio; por el tamano de 9.000 millones de parametros en GGUF, una cuantizacion Q4 ronda los 5 a 6 GB de pesos y una Q8 los 9 a 10 GB, mas la cache KV.
- GPU recomendadas: no disponible; por tamano encajaria en GPU de 8 a 16 GB de memoria.
- GPU de consumo: presumiblemente compatible con tarjetas de 8 GB en cuantizaciones bajas y de 12 a 16 GB en cuantizaciones medias, aunque no hay requisitos oficiales.
- Opciones de despliegue: llama.cpp y Ollama por ser formato GGUF; vLLM y TGI no admiten GGUF de forma nativa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stampido91/gemma2-9b-uncensored.gguf | 9.000 millones (segun identificador) | No disponible | Apache 2.0 | Repositorio sin descargas ni documentacion |
| Google Gemma 2 9B oficial | 9.000 millones | No disponible en esta ficha | Gemma Terms of Use | Repositorio oficial con model card |
| Variantes "uncensored" de la comunidad | Variable | No disponible | Variable | Repositorios comunitarios sin soporte |

La comparativa cuantitativa de rendimiento no esta disponible: el repositorio no publica benchmarks ni la model card describe el metodo de modificacion, por lo que no se puede afirmar equivalencia ni superioridad frente al Gemma 2 9B original.

## Limitaciones y advertencias

- Repositorio sin documentacion tecnica: solo declara la licencia, sin ficha de arquitectura, contexto, idiomas ni proceso de cuantizacion.
- Cero descargas y cero valoraciones: no hay evidencia comunitaria de funcionamiento ni de calidad de las cuantizaciones publicadas.
- Riesgo elevado de alucinacion y de comportamiento impredecible al haberse presuntamente eliminado las capas de rechazo sin evaluacion publicada.
- Sesgos desconocidos: la ausencia de evaluacion impide conocer el impacto del proceso de "uncensoring" sobre sesgos sociales o de contenido.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero el modelo base Gemma de Google se distribuye bajo Gemma Terms of Use, lo que puede generar conflicto de licencias para uso comercial; conviene revisar la compatibilidad antes de desplegar.
- Trazabilidad dudosa: no se especifica que checkpoint base ni que tecnica de modificacion se uso, lo que impide reproducir el proceso.
- No apto para produccion sin auditoria de pesos y pruebas de seguridad previas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Stampido91/gemma2-9b-uncensored.gguf
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
