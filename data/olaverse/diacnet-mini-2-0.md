# olaverse/diacnet-mini-2.0

## Resumen

diacnet-mini-2.0 es un modelo de restauracion de diacriticos, marcas de tono y vocalizacion arabe (tashkeel) en 11 idiomas, desarrollado por olaverse. Se trata de un encoder-decoder a nivel de bytes (ByT5-small) afinado desde google/byt5-small, con 299.637.760 parametros (aproximadamente 300M) y pesos en safetensors fp32 de 1,2 GB. Su funcion es recibir texto sin marcas y devolver el mismo texto con los diacriticos reconstruidos, cubriendo yoruba, igbo, hausa, vietnamita, polaco, turco, portugues, espanol, frances, italiano y arabe.

El modelo destaca por unificar 11 idiomas en un unico checkpoint de 300M, con etiquetas de idioma explicitas (`<yor>`, `<ibo>`, `<hau>`, `<vie>`, `<pol>`, `<tur>`, `<por>`, `<spa>`, `<fra>`, `<ita>`, `<ara>`, `<ara-nocase>`) y un modo `<auto>` de deteccion automatica. Incluye un helper de alineacion que garantiza que el texto de entrada nunca se modifica (solo se anaden marcas), lo que resulta relevante para pipelines de produccion donde la fidelidad del texto original es critica.

Es relevante ahora porque la restauracion de diacriticos es un cuello de botella habitual en TTS, busqueda, normalizacion de corpus y procesamiento de idiomas con tonos o vocalizacion obligatoria (yoruba, igbo, hausa, vietnamita, arabe). El modelo se distribuye bajo licencia Apache 2.0 y ofrece tambien acceso via API en la plataforma de olaverse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-small (encoder-decoder byte-level, transformer), 12 capas encoder + 4 capas decoder, d_model 1472, 6 cabezas |
| Parametros totales | 299.637.760 (aproximadamente 300M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana fija; la model card indica entradas de hasta aproximadamente 300 caracteres por llamada (el helper divide textos mas largos) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 safetensors; la model card sugiere bf16 en GPU) |
| Idiomas soportados | yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp32, 1,2 GB) |

## Arquitectura y entrenamiento

diacnet-mini-2.0 es un modelo texto-a-texto basado en ByT5-small, un transformer encoder-decoder que opera a nivel de bytes en lugar de subpalabras. La arquitectura concreta tiene 12 capas de encoder y 4 de decoder, con dimension de modelo 1472 y 6 cabezas de atencion, lo que da un total de aproximadamente 300M de parametros. Al trabajar a nivel de bytes, el modelo puede representar de forma nativa alfabetos y marcas combinantes de los 11 idiomas sin depender de un vocabulario subword especifico.

El modelo se ha afinado desde google/byt5-small sobre los datasets olaverse/diacnet-1.1-train y olaverse/diacbench. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, ni indica si se empleo RLHF o DPO. Las innovaciones tecnicas destacadas por el autor incluyen: etiquetas de idioma explicitas y modo `<auto>` de deteccion automatica; un modo `<ara-nocase>` para arabe sin terminaciones de caso; soporte de pistas de significado mediante `[g: word=meaning]`; conservacion de marcas ya presentes en la entrada (99,9-100%); y un helper de alineacion que mantiene todas las letras originales y solo incorpora las marcas generadas, garantizando por construccion que el texto de entrada no se altera.

## Capacidades

- Restauracion de diacriticos, marcas de tono y vocalizacion arabe (tashkeel) en 11 idiomas: yoruba, igbo, hausa, vietnamita, polaco, turco, portugues, espanol, frances, italiano y arabe.
- Deteccion automatica de idioma mediante la etiqueta `<auto>`, con una tasa de error a 0,0012 de la etiqueta explicita segun la model card.
- Modo arabe con y sin terminaciones de caso (`<ara>` y `<ara-nocase>`).
- Pistas de significado (`[g: word=meaning]`) para palabras cuya diacritizacion depende del sentido; la model card reporta una mejora en precision de palabras ambiguas en vietnamita de 0,53 a 0,78.
- Entrada parcial: conserva las marcas ya presentes en el texto (99,9-100%) y completa el resto.
- Alineacion opcional que garantiza que el texto de entrada no se modifica (solo se anaden marcas).
- Generacion de texto a nivel de bytes, lo que permite manejar alfabetos y marcas combinantes sin tokenizacion subword.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Normalizacion de corpus para TTS en idiomas con tonos: el modelo restaura las marcas de tono en yoruba, igbo y hausa antes de enviar el texto a un sintetizador, evitando errores de pronunciacion por ausencia de diacriticos.
- Procesamiento de arabe para busqueda y recuperacion: la vocalizacion completa (`<ara>`) o sin terminaciones de caso (`<ara-nocase>`) mejora la coincidencia en indices y motores de busqueda sobre texto arabe sin tashkeel.
- Limpieza de texto de usuario en vietnamita: el modo `<auto>` y las pistas de significado permiten reconstruir marcas en textos escritos sin acentos, algo habitual en entradas de teclado o mensajes informales.
- Preprocesado de articulos y noticias en lenguas europeas (polaco, turco, portugues, espanol, frances, italiano): el modelo anade acentos y signos diacriticos ausentes en textos copiados sin normalizar, mejorando la calidad de corpus para entrenamiento o analisis.
- Integracion en pipelines de datos para entrenamiento de modelos multilingues: el helper de alineacion garantiza que el texto original no se altera, por lo que se puede aplicar de forma segura sobre grandes volumenes sin riesgo de corromper el contenido.
- Servicio de dicritizacion via API: la model card indica que el modelo esta disponible en `POST /v1/diacritize` en la plataforma de olaverse, lo que permite integrarlo sin GPU propia en aplicaciones de edicion, correccion o publicacion.
- Correccion de tipografias y erratas en salida cruda: segun la model card, la salida sin alineacion tambien corrige erratas, lo que puede aprovecharse en tareas de normalizacion ortografica.

## Benchmarks y rendimiento

La model card reporta las siguientes cifras (tasa de error, DER en el caso de arabe) frente a modelos de la misma familia:

| Modelo / comparacion | Idioma | Metrica | Resultado |
|---|---|---|---|
| diacnet-mini-2.0 vs diacnet-1.1 | Yoruba | Tasa de error | 0,174 -> 0,081 (2,1x menor) |
| diacnet-mini-2.0 vs diacnet-1.1 | Yoruba | Frases exactamente correctas | 0,8% -> 9% |
| diacnet-mini-2.0 vs diactag-2.0 | Polaco, portugues, espanol, frances, italiano | Tasa de error con alineacion | Inferior a diactag-2.0 en 5 de 10 idiomas; identico en hausa |
| diacnet-mini-2.0 (`<ara>`) | Arabe clasico | DER | 0,110 |
| diacnet-mini-2.0 (`<ara-nocase>`) | Arabe clasico | DER | 0,082 |
| diacnet-mini-2.0 (`<auto>` vs etiqueta explicita) | Todos | Diferencia de tasa de error | <= 0,0012 |
| diacnet-mini-2.0 con pistas de significado | Vietnamita (palabras ambiguas) | Precision | 0,53 -> 0,78 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a la tarea de diacritizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan 1,2 GB; en bf16 aproximadamente 0,6 GB. Con overhead de activaciones y KV cache, la inferencia cabe holgadamente en GPUs consumer de 4-8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; la model card recomienda ejecutar en GPU en bf16 para lotes de frases de longitud similar. GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas; en A100/H100 el rendimiento vendra limitado por el tamano del lote y la longitud de las secuencias, no por la memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien es viable en CPU en float32, segun la model card.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference (segun los tags del Hub), endpoints compatibles; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card sugiere procesar en lotes con `padding="longest"` en GPU en bf16 para mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diacnet-mini-2.0 | ~300M | ~300 caracteres por llamada (helper divide) | 11 (yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar) | Apache 2.0 | Hugging Face + API olaverse |
| diacnet-1.1 | no disponible | no disponible | no disponible (la model card lo cita como predecesor) | no disponible | Hugging Face (olaverse/diacnet-1.1) |
| diactag-2.0 | no disponible | no disponible | no disponible (la model card lo cita como comparador) | no disponible | Hugging Face (olaverse/diactag-2.0) |

Segun la model card, diacnet-mini-2.0 supera a diactag-2.0 en 5 de 10 idiomas con alineacion de salida (polaco, portugues, espanol, frances e italiano) y empata en hausa; frente a diacnet-1.1 reduce la tasa de error en yoruba de 0,174 a 0,081. No se dispone de datos de parametros, contexto ni licencia de los modelos comparadores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un modelo afinado sobre datasets propios (diacnet-1.1-train y diacbench), su comportamiento dependera de la distribucion de esos datos.
- Riesgo de alucinacion: en la salida cruda (sin alineacion) el modelo puede modificar letras o corregir erratas, lo que introduce riesgo de alterar el texto original; la model card recomienda usar el helper de alineacion para garantizar que solo se anaden marcas.
- Limitaciones de contexto o idioma: la entrada se procesa en fragmentos de aproximadamente 300 caracteres por llamada; textos mas largos deben dividirse con el helper `chunks`. El modelo cubre 11 idiomas concretos y no se documenta soporte para otros.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo esta pensado para diacritizacion, no para generacion libre; el pipeline declarado en el Hub es `text-generation`, pero la tarea real es texto-a-texto de restauracion de marcas. La calidad en arabe depende de elegir entre `<ara>` y `<ara-nocase>` segun el caso de uso. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, lo que limita la evaluacion de cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/diacnet-mini-2.0
- Modelo base: https://huggingface.co/google/byt5-small
- Modelo predecesor: https://huggingface.co/olaverse/diacnet-1.1
- Modelo comparador: https://huggingface.co/olaverse/diactag-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/olaverse/diacnet-1.1-train
- Dataset de evaluacion: https://huggingface.co/datasets/olaverse/diacbench
- Consola de desarrollador de olaverse: https://console.olaverselab.com
- Documentacion de la API de diacriticos: https://docs.olaverselab.com/api/diacritics/
