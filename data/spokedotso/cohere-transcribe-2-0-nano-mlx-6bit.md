# spokedotso/cohere-transcribe-2.0-nano-mlx-6bit

## Resumen

Cohere Transcribe 2.0 Nano MLX 6-bit es una cuantización de 6 bits del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario spokedotso para su uso local en la aplicación de dictado Spoke. El modelo original lo desarrolla CohereLabs y la variante se distribuye en formato MLX, pensado para ejecutarse en hardware Apple Silicon.

Se trata de un modelo de la familia Cohere ASR v2, orientado a transcripción de audio multilingüe en 14 idiomas, entre ellos español, inglés, francés, alemán, árabe, japonés o chino. La cuantización reduce el tamaño del repositorio a 0,4 GB, una cifra adecuada para dictado en local en equipos de consumo con memoria unificada.

Su relevancia actual radica en que permite ejecutar un modelo ASR de Cohere completamente offline en un Mac, con licencia Apache 2.0 y con un proceso de carga documentado, aunque requiere un parche manual porque el checkpoint no carga con mlx-audio estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (transcripcion automatica del habla), variante cuantizada para MLX |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit afín (tamano de grupo 64) en capas lineales; embeddings y dos proyecciones pequenas en 8-bit |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0-nano, un modelo de reconocimiento automatico del habla de la familia cohere_asr_v2. La variante de spokedotso es una conversion a MLX hecha a partir de la version en bfloat16 de MLX de la revision `5c711e6`, en la que las capas lineales se cuantizan a 6 bits con cuantizacion afin de grupo 64. Los embeddings de palabras y dos proyecciones pequenas se mantienen en 8 bits.

La conversion introduce dos cambios estructurales sobre el modelo base. Por un lado, las convoluciones de anchura 1 del codificador se almacenan como capas lineales para poder cuantizarlas, lo que obliga a reemplazar esas capas al cargar el checkpoint: mlx-audio estándar (probado con 0.6.13) espera las convoluciones en su forma original. Por otro lado, se eliminan las cabezas de marcas temporales a nivel de palabra, de modo que esta compilacion no puede generar timestamps por palabra. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el proceso de ajuste (RLHF, DPO u otros) del modelo base.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi y zh.
- Transcripcion con seleccion de idioma explicita (`language="en"`) y modo de transcripcion limpia (`transcript_mode="clean"`).
- Ejecucion local en hardware Apple Silicon mediante MLX.
- Generacion de texto transcrito a partir de un fichero de audio (por ejemplo, `model.generate("audio.wav", ...)`).
- No dispone de marcas temporales por palabra: las cabezas correspondientes se han eliminado en esta cuantizacion.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Dictado local en Mac: integracion en la aplicacion Spoke, que puede transcribir audio de forma offline sin enviar datos a servicios en la nube, gracias a los 0,4 GB del checkpoint.
- Transcripcion privada de reuniones: procesar grabaciones en local con modelos ASR de Cohere sin exponer contenido sensible a terceros.
- Subtitulado de contenido en varios idiomas: generar transcripciones en 14 idiomas para videos y podcasts; conviene tener en cuenta que no hay timestamps por palabra.
- Investigacion en ASR: evaluar una version cuantizada de 6 bits frente al modelo base en bfloat16 sin necesitar infraestructura GPU.
- Prototipos de asistentes de voz: usar MLX para pruebas rapidas en Apple Silicon con una carga de modelo ligera.
- Aplicaciones de accesibilidad: transcripcion de notas de voz y audio de baja latencia en portatiles para usuarios con movilidad reducida.
- Pipelines de transcripcion multilingue: procesar audios en lote en español, ingles o frances con una licencia Apache 2.0 permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 0,4 GB: implica una huella de pesos reducida, adecuada para ejecucion local en Apple Silicon.
- VRAM estimada: no disponible de forma directa; el modelo esta pensado para memoria unificada de Apple Silicon.
- GPU recomendadas: chips de Apple Silicon compatibles con MLX; en GPU NVIDIA no se indica soporte.
- GPU de consumo: la cuantizacion de 6 bits sugiere viabilidad en Mac con memoria unificada modesta, pero no se proporciona un minimo oficial.
- Opciones de despliegue: MLX con `mlx-audio` 0.6.13 y el parche `LinearConvolution` documentado en la model card; no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| spokedotso/cohere-transcribe-2.0-nano-mlx-6bit | No disponible | No disponible | 14 | Apache 2.0 | MLX safetensors |
| spokedotso/cohere-transcribe-2.0-nano-mlx-8bit | No disponible | No disponible | No disponible | Apache 2.0 | MLX safetensors |
| CohereLabs/cohere-transcribe-2.0-nano (base) | No disponible | No disponible | No disponible | Apache 2.0 | Original (bfloat16) |

No se dispone de informacion suficiente para comparar con modelos ASR de otros proveedores.

## Limitaciones y advertencias

- El modelo no carga con `mlx-audio` estándar: es necesario reemplazar `cohere_asr_v2.Convolution` por `LinearConvolution` antes de invocar `load`.
- No genera marcas temporales por palabra: las cabezas correspondientes se eliminaron en esta cuantizacion.
- Cuantizacion de 6 bits: puede introducir degradaciones en precision de transcripcion respecto al modelo base en bfloat16.
- Sin benchmarks publicados: no hay datos que permitan evaluar calidad frente a alternativas.
- Dataset de entrenamiento y proceso de ajuste del modelo base no documentados.
- Licencia Apache 2.0: uso comercial permitido con atribucion, segun los terminos de la licencia.
- Soporte de idiomas limitado a los 14 indicados; no se garantiza cobertura de otros idiomas.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad en el momento de la consulta.

## Enlaces

- [Hugging Face: spokedotso/cohere-transcribe-2.0-nano-mlx-6bit](https://huggingface.co/spokedotso/cohere-transcribe-2.0-nano-mlx-6bit)
- [Modelo base: CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [Version 8-bit: spokedotso/cohere-transcribe-2.0-nano-mlx-8bit](https://huggingface.co/spokedotso/cohere-transcribe-2.0-nano-mlx-8bit)
- [Aplicacion Spoke](https://spoke.so)
