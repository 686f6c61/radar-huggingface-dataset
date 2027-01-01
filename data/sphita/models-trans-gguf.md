# sphita/models-trans-gguf

## Resumen

`sphita/models-trans-gguf` es un repositorio de cuantizaciones GGUF en formato texto de los modelos alojados en el bucket `sphita/models-trans`, identificados en la model card como «indic-translate, Gemma 4 E4B, 7.94B». Lo publica el usuario `sphita` el 1 de enero de 2027 y su proposito es ofrecer versiones cuantizadas de un modelo de traduccion para lenguas indicas, ejecutables con llama.cpp en equipos con recursos limitados.

El repo contiene dos ficheros: una cuantizacion Q5_K_M de aproximadamente 4,95 GB y una IQ4_XS de aproximadamente 3,9 GB. Segun el autor, la primera cabe en 8 GB de RAM con unas pocas capas descargadas a CPU y 4 GB de VRAM, mientras que la segunda se puede cargar casi por completo en una GPU de 4 GB. La conversacion se realizo con `convert_hf_to_gguf.py` de llama.cpp y la cuantizacion con `llama-quantize`, y se excluyeron las torres de vision y audio del modelo original: las GGUF son estrictamente texto.

El interes actual del repo es doble. Por un lado, pone al alcance de hardware de consumo un modelo de traduccion de unos 7.400 millones de parametros. Por otro, sirve como ejemplo de publicacion de cuantizaciones GGUF generadas en Kaggle, aunque la informacion publicada es muy escasa: no consta el pipeline, el modelo base exacto dentro del bucket ni la naturaleza de la licencia «other», lo que obliga a verificar el bucket de origen antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se describe como «Gemma 4 E4B, 7.94B»; se excluyen torres de vision y audio) |
| Parametros totales | 7.463.019.050 (metadatos del Hub); la model card cita 7,94B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M e IQ4_XS |
| Idiomas soportados | no disponibles |
| Licencia | other (sin texto de licencia en la model card) |
| Formato de pesos | GGUF (safetensors de origen, no incluidos) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el dataset de entrenamiento, los tokens vistos ni si se aplico RLHF o DPO. La model card solo indica que las cuantizaciones se derivan de los modelos del bucket `sphita/models-trans` (indic-translate, Gemma 4 E4B, 7.94B) y que la conversion se hizo con `convert_hf_to_gguf.py` de llama.cpp sin incluir las torres de vision y audio, y posteriormente se cuantizo con `llama-quantize`.

El unico detalle tecnico verificable es el procedimiento de cuantizacion: los dos ficheros publicados (Q5_K_M e IQ4_XS) siguen los esquemas K-quant e I-quant de llama.cpp, lo que implica que los pesos se almacenan en bloques mixtos de 5 y 4 bits respectivamente, con escalas por superbloque. Las dos cuantizaciones fueron generadas el 2027-01-01 en Kaggle.

## Capacidades

- Generacion de texto en contexto conversacional (el tag `conversational` aparece en el Hub).
- Traduccion, segun la denominacion indic-translate del bucket de origen; no se detallan pares de idiomas concretos.
- Capacidades multilingues: los idiomas no estan listados en el repo, solo se sugiere el ambito indico por el nombre.
- Vision y audio: NO disponibles, las torres correspondientes no se incluyeron en las GGUF.
- Tool calling / function calling: no disponible.
- Uso como agente y razonamiento multi-paso: no disponible.
- Thinking mode: no disponible.

## Casos de uso

- Traduccion offline de documentos personales en equipos sin conexion: el fichero IQ4_XS ocupa unos 3,9 GB y, segun el autor, se carga casi por completo en una GPU de 4 GB, lo que permite ejecutar el modelo localmente en un portatil con una GTX 1650 o similar.
- Procesamiento por lotes en un servidor modesto: la Q5_K_M con unas pocas capas descargadas a CPU y 8 GB de RAM permite servir traducciones mediante llama.cpp o un servidor compatible con la API de OpenAI sin necesidad de GPUs de datacenter.
- Prototipado en notebooks de Kaggle: el repo se genero en Kaggle y las cuantizaciones caben en las instancias estandar de ese entorno, por lo que es una ruta natural para evaluar el modelo antes de pasar al original en safetensors.
- Integracion en pipelines de traduccion en castellano a lenguas indicas: al ser un formato GGUF con etiqueta `endpoints_compatible`, se puede envolver en un endpoint HTTP tipo llama-server y llamarlo desde servicios que ya consuman APIs de chat.
- Aplicaciones de accesibilidad y transcripcion con traduccion posterior: combinando el modelo GGUF con un motor de ASR local, se puede traducir la salida de voz a otro idioma en tiempo casi real, siempre que la carga de contexto y latencia se validen en el hardware objetivo.
- Investigacion comparativa de cuantizaciones: los dos ficheros permiten medir la degradacion de calidad entre Q5_K_M y IQ4_XS sobre la tarea de traduccion, un experimento util para elegir el compromiso entre huella de memoria y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas (BLEU, chrF, MMLU u otras) ni medidas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB para la IQ4_XS (~3,9 GB de fichero) y alrededor de 5 GB para la Q5_K_M (~4,95 GB); segun el autor, la Q5_K_M cabe en 8 GB de RAM con unas pocas capas descargadas a CPU y 4 GB de VRAM, y la IQ4_XS cabe casi por completo en 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para la IQ4_XS (RTX 3050 6GB, RTX 4060, GTX 1650 4GB con margen justo); para la Q5_K_M conviene una GPU de 6-8 GB (RTX 3060, RTX 4060 Ti) con descarga parcial a CPU.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas con la cuantizacion IQ4_XS.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (importando el GGUF), LM Studio y, con `endpoints_compatible`, despliegue detras de un endpoint HTTP compatible con la API de OpenAI.
- Latencia y throughput: no disponibles; no hay medidas publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que no es posible una comparativa cuantitativa. A modo referencial:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sphita/models-trans-gguf (este repo) | ~7,46B (7,94B segun model card) | no disponible | other | Hugging Face, GGUF |
| Alternativas de traduccion en 7B-8B (p. ej. modelos tipo NLLB o MADLAD) | ~1,3B a ~7B | no verificado | no disponible | no disponible en la informacion aportada |

## Limitaciones y advertencias

- La licencia es «other» y la model card no incluye el texto de la licencia; antes de cualquier uso comercial o de redistribucion hay que consultar el bucket y la licencia del modelo base.
- No se documentan los idiomas soportados ni el modelo base exacto con el que se generaron las cuantizaciones, por lo que la cobertura multilingue no esta verificada.
- Las GGUF son solo texto: si se necesita vision o audio hay que acudir al bucket original con las torres completas.
- La cuantizacion IQ4_XS introduce perdida de calidad respecto a los pesos completos; para tareas sensibles conviene validar la Q5_K_M.
- No hay benchmarks publicados que permitan estimar alucinacion o calidad por idioma; se recomienda evaluar con un conjunto propio antes de produccion.
- El repo se publico el mismo dia 1 de enero de 2027 con 0 descargas y 0 likes, por lo que no existe validacion comunitaria.
- No se especifican la longitud de contexto ni las plantillas de chat en la model card; habra que comprobarlas sobre la GGUF con `llama.cpp`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sphita/models-trans-gguf
- Bucket de origen: https://huggingface.co/buckets/sphita/models-trans
- llama.cpp (conversion y cuantizacion): https://github.com/ggml-org/llama.cpp
