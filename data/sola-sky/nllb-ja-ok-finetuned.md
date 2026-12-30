# sola-sky/nllb-ja-ok-finetuned

## Resumen

`sola-sky/nllb-ja-ok-finetuned` es un modelo de traduccion automatica japones-okinawense (uchinaaguchi) desarrollado por Sola Murakami como proyecto experimental de investigacion. Parte de la arquitectura NLLB (No Language Left Behind) de Meta, un transformer encoder-decoder de secuencia a secuencia, y ha sido ajustado sobre un corpus paralelo propio entre japones (`ja`) y okinawense (`ryu`).

El objetivo es cubrir una lengua ryukyuense gravemente amenazada y con recursos digitales muy limitados. Aunque el okinawense comparte parte de su sistema de escritura con el japones, tiene vocabulario, pronunciacion y estructuras gramaticales propias que los modelos japoneses genericos no recogen de forma fiable.

El repositorio pesa 13,4 GB, contiene 3.349.330.126 parametros de pesos y usa el formato safetensors con la libreria `transformers` (clase `mbart`). Es un modelo de nicho con muy poca traccion en el Hub (4 descargas, 0 likes) y el propio autor lo describe como no listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (familia NLLB, configuracion `mbart`) |
| Parametros totales | 3.349.330.126 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | japones (`ja`) y okinawense (`ryu`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de secuencia a secuencia con arquitectura NLLB, cargado en Hugging Face mediante `AutoModelForSeq2SeqLM` y con la etiqueta de libreria `mbart`. Los metadatos del Hub confirman 3.349.330.126 parametros, lo que corresponde a una variante de tamano medio-grande de la familia NLLB (compatible con la escala del NLLB-200 distil 1.3B/600M no se especifica en la ficha del autor; el dato disponible es solo el recuento de parametros).

El ajuste fino se realizo sobre un corpus paralelo japones-okinawense propio del autor, publicado en Kaggle como "Okinawan–Japanese Parallel Corpus (sentence pairs)". La model card no detalla el numero de pares, el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO o alguna tecnica de alineamiento adicional. Tampoco se documentan innovaciones tecnicas especificas del ajuste. El corpus sigue ampliandose como parte del proyecto mas amplio del autor sobre herramientas computacionales para el okinawense.

## Capacidades

- Traduccion de texto entre japones y okinawense (direccionalidad exacta no especificada en la model card).
- Generacion de texto condicionada a una secuencia de entrada (text2text-generation).
- Exploracion y aprendizaje del okinawense mediante traduccion asistida.
- Investigacion en procesamiento de lenguaje natural de bajos recursos.
- Base para el desarrollo de herramientas computacionales para lenguas ryukyuenses.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion experimental japones-okinawense: el modelo permite generar versiones en okinawense de frases en japones (o al reves) para proyectos de documentacion linguistica, con revision posterior por hablantes nativos.
- Aprendizaje del okinawense: estudiantes o curiosos pueden consultar traducciones orientativas de frases japonesas cotidianas y comprobar vocabulario y estructuras propias del okinawense frente al japones.
- Investigacion en NLP de bajos recursos: sirve como punto de partida para experimentos de ajuste fino con corpus paralelos reducidos y para comparar estrategias de transferencia desde modelos multilingues grandes.
- Revitalizacion linguistica: alimenta iniciativas de digitalizacion de materiales en okinawense, como la generacion de borradores bilingues para fichas de vocabulario o textos didacticos.
- Integracion con el IME de okinawense del mismo autor: el modelo puede asistir en la desambiguacion o propuesta de conversiones dentro del flujo de escritura del editor de metodos de entrada.
- Prototipado de demos y API: al ser compatible con `transformers` y con endpoints, permite levantar rapidamente una demo web de traduccion japones-okinawense para validacion con hablantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 13-14 GB solo para pesos (3.349 millones de parametros); en fp16/bf16, aproximadamente 7 GB.
- El tamano del repositorio (13,4 GB) es coherente con pesos en precision completa; no hay versiones cuantizadas publicadas.
- GPU recomendadas: A100 40GB, H100 o L40S para inferencia comoda en fp16/bf16; RTX 4090 (24 GB) suficiente en fp16 y en fp32 con margen ajustado.
- Consumo en GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, en fp16, en GPUs de 8-12 GB con overhead reducido; no cabe en GPUs integradas.
- Opciones de despliegue: `transformers` (referencia oficial), servidores compatibles con el pipeline de traduccion y endpoints compatibles segun los tags del Hub. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un encoder-decoder seq2seq, las herramientas orientadas a modelos causales no son directamente aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sola-sky/nllb-ja-ok-finetuned` | 3.349.330.126 | no disponible | `ja`, `ryu` | no disponible | Hugging Face, 4 descargas |
| NLLB-200 (base de Meta) | no disponible en la informacion | no disponible | multilingue, incluido `ryu` segun la familia NLLB | no disponible en la informacion | Hugging Face |
| Modelos japoneses genericos (traduccion) | no disponible | no disponible | `ja` y otros, sin `ryu` documentado | no disponible | Hugging Face |

La comparativa se limita a la familia NLLB de la que deriva el modelo; no se dispone de datos cuantitativos de rendimiento para comparar y no hay otros modelos japones-okinawenses publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es un proyecto experimental de investigacion y no un sistema listo para produccion.
- Vocabulario poco frecuente y expresiones no vistas en el corpus de entrenamiento: alto riesgo de errores.
- Construcciones gramaticales complejas y variacion dialectal u ortografica del okinawense: manejo poco fiable.
- Dominios subrepresentados en el corpus: traducciones pobres o incorrectas.
- Riesgo de produccion de okinawense poco natural, con errores gramaticales, elecciones lexicas incorrectas o cambios de significado.
- Recomendacion del autor: revision por hablantes competentes antes de usar las salidas en materiales educativos, publicaciones o contextos donde la exactitud sea critica.
- Licencia no disponible: no se puede confirmar el permiso de uso comercial ni las obligaciones de atribucion; conviene contactar con el autor antes de cualquier uso en produccion.
- No se documenta la direccionalidad de la traduccion ni la longitud maxima de secuencia aceptada.
- Traccion minimo (4 descargas, 0 likes): sin validacion comunitaria ni reportes de rendimiento independientes.
- No hay datos de benchmarks, sesgos evaluados ni cuantizaciones probadas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sola-sky/nllb-ja-ok-finetuned
- Dataset "Okinawan–Japanese Parallel Corpus": https://www.kaggle.com/datasets/solasky/okinawan-japanese-parallel-corpus-sentence-pairs
- Okinawan IME, demo en vivo: https://sola-murakami.github.io/okinawan-ime/
- Okinawan IME, codigo fuente: https://github.com/Sola-Murakami/okinawan-ime
