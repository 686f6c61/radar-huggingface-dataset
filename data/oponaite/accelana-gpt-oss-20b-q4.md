# oponaite/accelana-gpt-oss-20b-q4

## Resumen

Accelana-gpt-oss-20b-q4 es una conversion no oficial de openai/gpt-oss-20b, el modelo abierto de 20.000 millones de parametros publicado por OpenAI, realizada por el usuario oponaite. El objetivo de esta conversion no es mejorar el modelo original, sino adaptarlo al formato de ficheros que lee Accelana, un runtime de inferencia concreto. El autor advierte explicitamente de que el resultado solo funciona con Accelana y no puede cargarse en otras herramientas.

La conversion mantiene los pesos originales de los expertos en MXFP4 (4 bits) y cuantiza a 8 bits las capas de atencion, embeddings y salida, mientras que router, normas y sesgos se conservan en bf16. El tokenizer, la plantilla de chat y los ficheros de configuracion se copian sin cambios del repositorio base. El repositorio ocupa 12,1 GB e incluye un manifest.json con la lista de tensores y el SHA-256 de cada fichero de pesos.

Es relevante ahora porque gpt-oss-20b es uno de los modelos abiertos de mayor interes para despliegue local y porque este repositorio demuestra una via de empaquetado orientada a un motor especifico. No obstante, el propio autor lo etiqueta como alpha temprana y sin haber superado las pruebas de calidad de respuesta y sesiones largas de Accelana, por lo que no debe considerarse listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: openai/gpt-oss-20b) |
| Parametros totales | 20.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos, 8 bits en atencion, embeddings y capa de salida, bf16 en router, normas y sesgos |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (con USAGE_POLICY de OpenAI) |
| Formato de pesos | Formato propietario de Accelana (no safetensors ni GGUF); manifest.json con SHA-256 por fichero |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Por el nombre y la referencia al modelo original, se trata de gpt-oss-20b de OpenAI, pero esta ficha no puede confirmar detalles como el tipo de transformer, si es denso o MoE, ni el numero de parametros activos. Tampoco hay datos sobre tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en esta conversion es el formato de empaquetado: cada experto se almacena como un bloque contiguo para que Accelana pueda cargarlo de forma individual. Los pesos de los expertos conservan los valores MXFP4 originales de OpenAI, mientras que atencion, embeddings y capa de salida pasan a 8 bits, y router, normas y sesgos permanecen en bf16. El tokenizer, la plantilla de chat y la configuracion se copian sin modificaciones del commit 6cee5e81ee83917806bbde320786a8fb61efebee del repositorio base.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base openai/gpt-oss-20b, aunque no se detallan en la informacion disponible.
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Carga en runtime: exclusivamente en Accelana; el autor indica que otras herramientas no pueden cargar estos pesos.

## Casos de uso

- Evaluacion de Accelana como runtime: este repositorio sirve para probar la carga de un modelo de 20.000 millones de parametros en formato nativo de Accelana, verificando que el manifiesto y los bloques de expertos se leen correctamente.
- Pruebas de cuantizacion mixta: permite comparar el efecto de mantener MXFP4 en expertos y 8 bits en atencion frente a otras configuraciones, midiendo degradacion de calidad en tareas controladas.
- Desarrollo de pipelines de empaquetado: el manifest.json con SHA-256 por fichero y el esquema de bloques contiguos sirven como referencia para construir conversores de otros modelos al formato de Accelana.
- Validacion de integridad de pesos: los hashes SHA-256 permiten verificar en CI que los ficheros descargados no estan corruptos antes de desplegar en un entorno de pruebas.
- Experimentacion en entornos aislados: al ser una alpha temprana y no apta para produccion, su uso realista se limita a laboratorio, comparativas internas y pruebas de regresion del runtime.
- Investigacion sobre formatos de cuantizacion: util para estudiar como se comporta una mezcla de MXFP4, 8 bits y bf16 en un modelo de 20.000 millones de parametros dentro de un motor concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica ademas que esta conversion no ha completado las pruebas de calidad de respuesta ni de sesiones largas de Accelana.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 12,1 GB en disco; la VRAM necesaria depende del runtime Accelana y no se detalla en la informacion disponible.
- GPU recomendadas: no disponible. El autor no especifica GPU compatibles ni minimas.
- Cabe en consumer GPU: no disponible; con 12,1 GB de pesos seria plausible en GPUs de 16 GB o mas, pero no hay confirmacion en la documentacion.
- Opciones de despliegue: exclusivamente Accelana. No es compatible con vLLM, llama.cpp, Ollama, TGI ni otras herramientas, segun el propio autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oponaite/accelana-gpt-oss-20b-q4 | 20.000 millones (base) | no disponible | Formato Accelana | Apache-2.0 | Solo Accelana |
| openai/gpt-oss-20b | 20.000 millones | no disponible | Pesos originales de OpenAI | Apache-2.0 | Multiples runtimes |
| Otras cuantizaciones de gpt-oss-20b (GGUF, etc.) | 20.000 millones | no disponible | GGUF u otros | Apache-2.0 | llama.cpp, Ollama, etc. |

La diferencia clave frente al modelo base y frente a cuantizaciones estandar es la compatibilidad: este repositorio solo funciona con Accelana, mientras que el original y las cuantizaciones GGUF se cargan en una variedad mucho mayor de herramientas. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Conversion no oficial: OpenAI no ha creado ni respalda esta conversion, segun el propio autor.
- Compatibilidad restringida: solo funciona con Accelana; otras herramientas no pueden cargar los pesos.
- Estado alpha temprana: no ha superado las pruebas de calidad de respuesta ni de sesiones largas de Accelana.
- Sin benchmarks: no hay datos publicados que permitan estimar la degradacion introducida por la cuantizacion mixta.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en esta conversion.
- Idiomas soportados: no declarados en el repositorio.
- Licencia: Apache-2.0, pero sujeta a la USAGE_POLICY de OpenAI, que debe revisarse antes de cualquier uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oponaite/accelana-gpt-oss-20b-q4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Commit de referencia del modelo base: 6cee5e81ee83917806bbde320786a8fb61efebee
