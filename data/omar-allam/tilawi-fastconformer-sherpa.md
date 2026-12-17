# omar-allam/tilawi-fastconformer-sherpa

## Resumen

Tilawi FastConformer for sherpa-onnx es una adaptacion del modelo Tilawi FastConformer (orientado a recitacion del Coran) para su ejecucion en el runtime sherpa-onnx como modelo CTC de NeMo. Lo publica el usuario omar-allam a partir del modelo original de muhdur/tilawi-fastconformer-quran, desarrollado por el proyecto Tilawi, y se emplea para la tarea de tasmee (recitar el Coran de memoria) en la aplicacion Naba.

La adaptacion elimina el extractor de caracteristicas integrado en el grafo (`/preprocessor`) y expone el modelo para recibir directamente caracteristicas log-mel de 80 dimensiones normalizadas por caracteristica, junto con sus longitudes, que sherpa-onnx calcula por su cuenta. Ademas se anaden metadatos que sherpa-onnx necesita (`vocab_size` 1025, `subsampling_factor` 8, `normalize_type` per_feature) y un fichero `tokens.txt` derivado del `vocab.json` original. Los pesos no se modifican.

El modelo es relevante porque permite desplegar reconocimiento de voz especializado en arabe coranico en entornos ligeros mediante ONNX y sherpa-onnx, con un repositorio de apenas 0,1 GB y cuantizacion mixta int4/int8 incluida. Su alcance es acotado: un unico idioma (arabe) y un dominio muy especifico (recitacion coranica).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabecera CTC (modelo NeMo CTC) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; factor de subsampling 8) |
| Tipos de cuantizacion | Mixta int4/int8 (la publicada en el modelo original) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.onnx`) |

Datos adicionales de la adaptacion: entrada de caracteristicas log-mel de 80 dimensiones normalizadas por caracteristica con forma `[batch, 80, frames]` y longitudes; `vocab_size` 1025; `subsampling_factor` 8; `normalize_type` per_feature; token blank (id 1024) escrito como `<blk>` en `tokens.txt`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer, un transformer convolucional de NeMo, con cabecera CTC para reconocimiento automatico del habla. El modelo original fue ajustado (fine-tuning) a partir de NVIDIA `stt_ar_fastconformer_hybrid_large_pcd_v1.0`, segun indica la model card. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

La innovacion de esta version concreta es de empaquetado y despliegue, no de modelado: se ha retirado el subgrafo `/preprocessor` del grafo ONNX para que sherpa-onnx aporte las caracteristicas log-mel, y se han anadido los metadatos y el fichero de tokens que el runtime espera. Los pesos se mantienen sin cambios y, segun el autor, las transcripciones sobre grabaciones de prueba coinciden con las del modelo original.

## Capacidades

- Reconocimiento automatico del habla en arabe, especializado en recitacion coranica.
- Decodificacion CTC con vocabulario de 1025 unidades y token blank identificado como `<blk>`.
- Tarea de tasmee: seguimiento de la recitacion del Coran de memoria en la aplicacion Naba.
- Ejecucion en sherpa-onnx mediante un unico fichero ONNX y `tokens.txt`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de pensamiento.

## Casos de uso

- Aplicaciones de recitacion coranica (tasmee): integrar el modelo en una app movil o de escritorio con sherpa-onnx para transcribir la recitacion del usuario y compararla con el texto esperado, aprovechando el bajo peso del repositorio (0,1 GB).
- Verificacion de memorizacion en entornos educativos: un sistema que transcribe la recitacion de un estudiante y detecta omisiones o errores respecto al texto de referencia.
- Despliegue en dispositivos con recursos limitados: al estar en ONNX con cuantizacion mixta int4/int8 y sin preprocesador integrado, puede ejecutarse en CPU y en equipos de gama media.
- Transcripcion offline de grabaciones de recitacion: procesar audios almacenados sin conexion gracias a la naturaleza local de sherpa-onnx.
- Pipeline de busqueda o indexacion de audio coranico: transcribir archivos de recitacion para generar metadatos y permitir busqueda por texto.
- Integracion en servicios backend ligeros: servir la transcripcion como microservicio ONNX para aplicaciones web o moviles, con un modelo de un solo fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, en grabaciones de prueba, las transcripciones coinciden con las del modelo original; no se aportan metricas numericas como WER o CER.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeno y cuantizado, es apto para ejecucion en CPU.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del fichero y la cuantizacion int4/int8, aunque no se documentan pruebas concretas.
- Opciones de despliegue: sherpa-onnx (runtime objetivo); al ser ONNX, podria ejecutarse con otros runtimes ONNX, aunque la adaptacion esta pensada para sherpa-onnx.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tilawi FastConformer for sherpa-onnx | no disponible | no disponible (subsampling 8) | sin benchmarks publicados | CC BY 4.0 | Hugging Face, ONNX |
| muhdur/tilawi-fastconformer-quran (original) | no disponible | no disponible | sin benchmarks publicados | CC BY 4.0 | Hugging Face |
| NVIDIA stt_ar_fastconformer_hybrid_large_pcd_v1.0 | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La diferencia principal frente al original es el formato de entrada (caracteristicas log-mel externas frente a preprocesador integrado) y la presencia de metadatos para sherpa-onnx. Frente al modelo base de NVIDIA, el ajuste de Tilawi esta especializado en recitacion coranica.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado y ajustado para recitacion coranica en arabe; el rendimiento fuera de ese dominio no esta documentado.
- Unico idioma soportado: arabe.
- No hay benchmarks publicados, por lo que no se puede evaluar cuantitativamente la precision (WER/CER).
- Riesgo de alucinacion o transcripciones incorrectas en audio con ruido, acentos no vistos o recitacion no canonica; no se documenta comportamiento en esos casos.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio acreditar al proyecto Tilawi y a NVIDIA como origen del modelo base, e indicar los cambios realizados.
- La adaptacion depende del formato de entrada de sherpa-onnx (log-mel de 80 dimensiones normalizadas por caracteristica); usarla fuera de ese runtime requiere replicar ese preprocesado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omar-allam/tilawi-fastconformer-sherpa
- Modelo original: https://huggingface.co/muhdur/tilawi-fastconformer-quran
- Proyecto Tilawi: https://tilawi.ai
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base de NVIDIA: https://huggingface.co/nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
