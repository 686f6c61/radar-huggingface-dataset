# spokedotso/cohere-transcribe-2.0-nano-mlx-8bit

## Resumen

`spokedotso/cohere-transcribe-2.0-nano-mlx-8bit` es una copia sin modificaciones de la cuantizacion MLX en 8 bits del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 Nano, publicado por el usuario `spokedotso` (Spoke) para dictado local en equipos con Apple Silicon. El modelo original pertenece a Cohere Labs y esta pensado para transcripcion de audio multilingue en entornos de baja latencia.

La ficha disponible del repositorio es minima: no documenta arquitectura, numero de parametros, datos de entrenamiento ni resultados de benchmarks. La informacion tecnicamente utilizable se reduce al pipeline (`automatic-speech-recognition`), la libreria de carga (`mlx-audio` 0.6.13 o superior), los 14 idiomas soportados, la licencia Apache 2.0 y el tamano del repositorio (0,6 GB), que corresponde a los pesos cuantizados en formato safetensors.

Su relevancia es practica: ofrece una alternativa local y ligera frente a servicios de transcripcion en la nube, facilmente integrable en flujos de dictado o procesamiento de audio en macOS mediante `mlx-audio`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (la ficha indica alcance del recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La ficha no proporciona informacion sobre la arquitectura del modelo base (tipo de transformer, encoder/decoder o cualquier hibrido), ni sobre la composicion del dataset de entrenamiento, numero de tokens o si se empleo RLHF/DPO. La unica informacion arquitectonica disponible es que el modelo esta etiquetado como `cohere_asr_v2` y que se distribuye como una cuantizacion MLX de 8 bits del modelo `CohereLabs/cohere-transcribe-2.0-nano`.

El proceso de cuantizacion lo realizo `mlx-community` (revision `a672c2ff33b580749bd81473b4526a1a0b021e9f`) y `spokedotso` lo replica tal cual. No se documentan innovaciones tecnicas especificas ni detalles del procedimiento de cuantizacion mas alla de los 8 bits y del uso de MLX.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Transcripcion de audio con seleccion explicita de idioma (`language="en"`) y modo de salida `transcript_mode="clean"`.
- Ejecucion local en dispositivos Apple Silicon mediante `mlx-audio` (version 0.6.13 o superior).
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision, tool calling ni modo de razonamiento.

## Casos de uso

- Dictado local en macOS: integracion con aplicaciones de escritura mediante `mlx-audio`, aprovechando que el modelo pondera 0,6 GB y se ejecuta en Apple Silicon sin conexion a la nube.
- Transcripcion de reuniones en ingles y espanol: uso del modo `transcript_mode="clean"` para obtener salidas sin marcas adicionales, con seleccion del idioma por pista.
- Subtitulado de contenido audiovisual en los 14 idiomas soportados, procesando segmentos cortos en lotes locales.
- Procesado de notas de voz en aplicaciones moviles o de escritorio: dado el tamano compacto de la cuantizacion de 8 bits, es viable en un portatil sin GPU dedicada.
- Pipelines de investigacion en PLN: generacion de transcripciones locales para corpus de audio sin enviar datos a terceros, un requisito habitual en proyectos con datos sensibles.
- Automatizacion de archivado de grabaciones multilingues: transcripcion por lotes con fallback de idioma por archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: no disponible de forma explicita; el repositorio ocupa 0,6 GB, por lo que el requisito de memoria deberia ser del orden de esa cifra mas el overhead de activaciones, pero no se confirma en la ficha.
- GPU recomendadas: no disponible. El modelo esta empaquetado para MLX, por lo que esta destinado a Apple Silicon (chips M1, M2, M3 y M4); no se documenta soporte en CUDA.
- Cabe en GPUs de consumo: no disponible en terminos de VRAM; funcionalmente esta orientado a Macs con Apple Silicon.
- Opciones de despliegue: `mlx-audio` 0.6.13 o superior (unica libreria documentada). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. La ficha no incluye datos de rendimiento ni comparativas con otras alternativas de ASR.

## Limitaciones y advertencias

- La ficha del modelo es muy escasa: no se documentan arquitectura, numero de parametros, contexto, datos de entrenamiento ni evaluacion, lo que dificulta valorar su calidad en produccion.
- No se conocen sesgos del modelo ni tasas de alucinacion o de errores (WER) por idioma.
- El repositorio lo publica un usuario tercero (`spokedotso`), no Cohere Labs, aunque se declara una copia sin modificaciones de la cuantizacion de `mlx-community`; conviene verificar la integridad antes de usarlo en produccion.
- Dependencia estricta de `mlx-audio` 0.6.13 o superior y de hardware Apple Silicon; no es portable a entornos Linux/CUDA sin reconvertir.
- El recuento de parametros no esta verificado segun la propia ficha, por lo que no deben inferirse requisitos de memoria a partir de el.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda revisar los terminos del modelo base `CohereLabs/cohere-transcribe-2.0-nano` por si existieran condiciones adicionales no reflejadas aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spokedotso/cohere-transcribe-2.0-nano-mlx-8bit
- Cuantizacion original de mlx-community: https://huggingface.co/mlx-community/cohere-transcribe-2.0-nano-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Sitio del publicador: https://spoke.so
