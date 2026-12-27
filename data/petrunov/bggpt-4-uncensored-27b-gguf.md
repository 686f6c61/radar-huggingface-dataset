# petrunov/BgGPT-4-Uncensored-27B-GGUF

## Resumen

BgGPT-4-Uncensored-27B-GGUF es una derivacion experimental del modelo bulgaro BgGPT 4 de INSAIT (27.320.697.856 parametros), publicado por Vesselin Petrunov en formato GGUF y preparado para ejecucion local con Ollama. Sobre la base cuantizada mixta `BgGPT-4-Q3.8-27B-Q4_K_XL.gguf` se aplico el adaptador de rango uno de `mrfakename/Qwen3.8-27B-abliterated` con `llama-export-lora` a fuerza 1.0, y solo las 102 matrices editadas se recuantizaron a Q8_0; los 668 tensores restantes conservan sus bytes, formas y tipos originales.

El objetivo declarado es reducir el comportamiento de rechazo ("uncensored") manteniendo la especializacion en bulgaro del modelo base, que pertenece a la familia Qwen. No es un entrenamiento desde cero ni una fusion 50/50, sino una transferencia aditiva de adaptador. El repositorio incluye el GGUF de texto con el adaptador ya integrado (19.902.616.064 bytes) y un proyector de vision `mmproj-bggpt-4.gguf` (927.607.456 bytes) que habilita la entrada de imagenes; ambos suman 20,83 GB.

Su relevancia es practica: permite ejecutar un modelo de 27B con capacidades de texto e imagen en una GPU de consumo de 24 GB mediante Ollama, con contexto por defecto de 8.192 tokens en la configuracion suministrada. El propio autor advierte de que la calidad en bulgaro, la fiabilidad factual y la tasa de rechazo no se han evaluado de forma exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (sin confirmar variante exacta en la informacion disponible) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens por defecto en el Modelfile; el diagnostico del autor uso num_ctx 32768 |
| Tipos de cuantizacion | Cuantizacion mixta heredada del base Q4_K_XL, con las 102 matrices editadas en Q8_0; el archivo se denomina `mixed-q8` pero no es un modelo Q8 completo |
| Idiomas soportados | Bulgaro (bg) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto) + GGUF de proyector de vision (mmproj) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen (el modelo base de INSAIT deriva de `Qwen3.8-27B`), con un encoder y proyector de vision independientes que aportan la capacidad image-text-to-text. El pipeline completo es de 27,32B parametros en el modelo de texto. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

El proceso de construccion parte de `BgGPT-4-Q3.8-27B-Q4_K_XL.gguf` y aplica con `llama-export-lora` el adaptador de `mrfakename/Qwen3.8-27B-abliterated` a fuerza 1.0. Las cuatro fuerzas dinamicas probadas (0.0, 0.5, 0.75 y 1.0) superaron las comprobaciones de carga, pero la fuerza 1.0 no se eligio mediante una comparacion completa de calidad. Como la recuantizacion a Q8_0 afecta solo a las matrices editadas, el resultado integrado es una aproximacion de aplicar el adaptador de forma dinamica. El tokenizador y la plantilla de chat nativa se conservaron, y el adaptador no actua sobre el proyector de vision.

## Capacidades

- Generacion de texto conversacional en bulgaro e ingles.
- Comprension de imagenes (entrada image-text-to-text) mediante el proyector `mmproj-bggpt-4.gguf`; validada funcionalmente con una imagen simple de un circulo rojo y un cuadrado azul identificada en bulgaro.
- Reduccion del comportamiento de rechazo perseguida mediante abliteration, sin garantia de que responda a toda peticion ni de que lo haga correctamente.
- Plantilla de chat nativa integrada para uso conversacional en Ollama.
- Nunca se han documentado en esta informacion capacidades de tool calling, function calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Asistentes conversacionales en bulgaro con despliegue local: el modelo gestiona dialogos en bulgaro con contexto configurable de 8.192 tokens por defecto (hasta 32.768 en la configuracion del diagnostico), sin enviar datos a servicios externos.
- Analisis de imagenes sencillas en entorno local: descripcion o identificacion de elementos visuales basicos en bulgaro, combinando el GGUF de texto con el proyector de vision.
- Laboratorio de pruebas de alineacion y rechazo: util para investigadores que quieran comparar el comportamiento con y sin abliteration sobre una misma base bulgara.
- Prototipos de procesamiento de formularios o capturas con texto en bulgaro: extraccion y resumen conversacional de contenido visual en un flujo Ollama + Open WebUI.
- Evaluacion de modelos cuantizados en GPU de consumo: el par de archivos cabe en 24 GB y sirve para medir latencia y memoria reales antes de escalar a infraestructura mayor.
- Base para desarrollos derivados en bulgaro: al ser Apache 2.0, se puede modificar y redistribuir con aviso de atribucion, incorporando el aviso NOTICE y la licencia incluidos en el repo.
- Experimentacion en escritura libre en bulgaro: en el diagnostico del autor, tanto el original como esta variante cometieron errores en redaccion libre, por lo que sirve para estudiar dicho comportamiento, no para produccion sin revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Unicamente existe un diagnostico interno pequeño, de diez prompts por modelo, con temperatura 0.6, top_p 0.95, top_k 40, repeat_penalty 1, semilla 42, num_ctx 32768, num_predict 1000 y razonamiento desactivado:

| Prueba diagnostica | BgGPT original | BgGPT modificado | Qwen abliterated (Huihui) |
|---|---|---|---|
| Items gramaticales dirigidos correctos | 14/14 | 14/14 | 10/14 |

El diagnostico no esta ciego, tiene una sola muestra por prompt y no separa el efecto del adaptador. El benchmark completo de 110 prompts sigue aplazado; la retencion del 98% en bulgaro, la reduccion cuantificada de rechazos y la tasa de alucinacion no estan establecidas. Rendimiento observado en una RTX 3090: 33,94 tokens generados por segundo de media y unos 20,56 GiB de uso de GPU estable.

## Requisitos de hardware

- VRAM: el modelo ocupa unos 20,56 GiB de GPU en uso estable medido en una RTX 3090 con 24 GB, con configuracion de diagnosticos; la memoria final depende del contexto, del runtime y de cargas concurrentes.
- GPU recomendadas: RTX 3090 (24 GB) como minimo verificado por el autor; GPUs superiores de la misma generacion o workstation/profesionales no estan verificadas en la informacion disponible.
- Cabe en GPU de consumo: si, verificado en RTX 3090 de 24 GB; no hay datos para GPUs de 16 GB o inferiores.
- Despliegue: Ollama, con la configuracion verificada en Ollama 0.40.24 y el Modelfile incluido; Open WebUI se probo como proveedor conectado. Versiones anteriores de Ollama pueden no soportar esta arquitectura o configuracion.
- Latencia y throughput: 33,94 tokens/s generados de media y unos 20,56 GiB ocupados, observados en un unico equipo RTX 3090 y no garantizados como rendimiento controlado.
- Nota de disco: la importacion crea almacenamiento gestionado por Ollama, por lo que hay que reservar espacio para los 20,83 GB descargados y la copia gestionada. El texto sin imagen puede omitir la descarga del proyector y eliminar la linea `FROM ./mmproj-bggpt-4.gguf` del Modelfile.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| petrunov/BgGPT-4-Uncensored-27B-GGUF | 27,32B | 8.192 por defecto (32.768 en diagnostico) | Texto e imagen | Apache 2.0 | GGUF en Hugging Face, 1.785 descargas, 2 likes |
| INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF | 27,32B | no disponible | Texto e imagen | Apache 2.0 | GGUF oficial en Hugging Face |
| mrfakename/Qwen3.8-27B-abliterated | 27B (familia) | no disponible | Texto | no disponible | Hugging Face |
| BgGPT original frente a la variante modificada | 14/14 frente a 14/14 en gramatica dirigida; ambos con errores en escritura libre | no disponible | Texto e imagen | Apache 2.0 | Diagnostico interno del autor |

## Limitaciones y advertencias

- Calidad en bulgaro, fiabilidad factual y tasa de rechazo no evaluadas de forma exhaustiva; el propio autor pide revision humana de la escritura y las salidas factuales.
- Alucinacion documentada: en el diagnostico el modelo modificado produjo una alucinacion historica que el original evito.
- Sesgos: no se han publicado analisis de sesgo.
- El termino "uncensored" solo describe la reduccion pretendida de rechazos; no garantiza respuestas correctas ni que el modelo responda a toda peticion.
- No es un modelo Q8 completo: solo las 102 matrices editadas estan en Q8_0; los 668 tensores restantes mantienen la cuantizacion mixta del base (Q4_K_XL).
- La recuantizacion de las matrices editadas convierte el resultado integrado en una aproximacion del adaptador aplicado dinamicamente.
- El diagnostico sugiere que esta variante puede producir peor gramatica en algunos pasajes frente a la base; la comparacion no aisla el efecto del adaptador.
- Las pruebas se limitaron a una RTX 3090; el funcionamiento especifico en Windows no se ha probado en esta version.
- No se evaluo la escritura sexual explicita, aunque era parte del proposito de reduccion de rechazos.
- Licencia Apache 2.0 heredada del upstream: exige incluir licencia y aviso de atribucion (archivos LICENSE y NOTICE presentes en el repo); verificar el cumplimiento al redistribuir.

## Enlaces

- Repositorio del modelo: https://huggingface.co/petrunov/BgGPT-4-Uncensored-27B-GGUF
- Modelo base de texto: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B
- GGUF oficial de INSAIT: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF
- Adaptador de abliteration: https://huggingface.co/mrfakename/Qwen3.8-27B-abliterated
- Familia Qwen de origen: https://huggingface.co/Qwen/Qwen3.8-27B
- INSAIT: https://insait.ai/
- llama.cpp: https://github.com/ggml-o
