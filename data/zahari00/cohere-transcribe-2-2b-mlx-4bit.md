# zahari00/cohere-transcribe-2-2b-mlx-4bit

## Resumen

Cohere Transcribe 2 Large es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere, distribuido aqui en una conversion a MLX con cuantizacion de 4 bits realizada por el usuario zahari00. El modelo original cuenta con aproximadamente 2.147 millones de parametros (2,1 B) y esta disenado para la transcripcion de audio a texto. Esta version concreta esta pensada para ejecutarse en hardware Apple Silicon mediante el framework MLX, lo que permite inferencia local eficiente en equipos Mac.

La relevancia de esta ficha radica en que se trata de una conversion comunitaria (no oficial) de un modelo ASR de tamano medio, empaquetada con un layout de tensores especifico para un port en Swift (`coscribe-mlx-1`) y no para el ecosistema `mlx-audio`. Esto condiciona fuertemente su uso practico: no es un drop-in replacement para pipelines estandar de MLX Audio. El repositorio tiene un tamano de 1,2 GB y solo 1 descarga registrada en el momento de la consulta, lo que indica una adopcion practicamente nula.

La licencia es Apache-2.0, heredada del modelo original, lo que permite uso comercial con atribucion. No obstante, la informacion disponible sobre el modelo base es muy limitada: el campo `base_model` aparece como marcador sin resolver (`UPSTREAM-REPO-TO-FILL-ON-7-DEC`), por lo que no se puede confirmar la revision exacta del modelo de origen ni sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para ASR (tipo `cohere_asr_v2`), detalles no disponibles |
| Parametros totales | 2.147.268.983 (~2,1 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 (capas Linear y embedding de tokens atado); head de limites de palabra en float32; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), un unico `model.safetensors` de ~1,25 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia `cohere_asr_v2`, un modelo de transcripcion de voz a texto. La model card unicamente confirma que se trata de un modelo ASR con una "word boundary head" (cabeza de deteccion de limites de palabra) que se mantiene en float32 tras la conversion, lo que sugiere que el modelo emite, ademas del texto transcrito, marcas de alineacion a nivel de palabra. No se dispone de informacion sobre el numero de capas, dimension del modelo, tipo de encoder/decoder, ni sobre el mecanismo de atencion.

En cuanto al entrenamiento, no hay datos disponibles sobre el volumen de tokens o horas de audio, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La unica innovacion tecnica documentada es la propia conversion: cuantizacion affine 4-bit con group size 64 aplicada a todas las capas Linear y al embedding de tokens atado, manteniendo la cabeza de limites de palabra en float32 para preservar precision en la alineacion. El layout de tensores y convoluciones esta adaptado a un port en Swift (`coscribe-mlx-1`), no al formato estandar de `mlx-audio`.

## Capacidades

- Transcripcion de audio a texto (automatic speech recognition).
- Deteccion de limites de palabra mediante una cabeza dedicada, util para alineacion temporal o segmentacion.
- Inferencia local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en el repositorio).
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion local en Mac: el modelo puede ejecutarse en equipos Apple Silicon mediante MLX, permitiendo transcribir audio sin enviar datos a servicios en la nube, lo que resulta adecuado para material sensible.
- Generacion de subtitulos con alineacion: la cabeza de limites de palabra en float32 permite obtener marcas por palabra, util para subtitulado sincronizado o para herramientas de edicion de video.
- Prototipado de pipelines ASR en Swift: dado que el layout esta pensado para `coscribe-mlx-1`, encaja en proyectos que ya usen ese port en Swift para integrar transcripcion en aplicaciones nativas de macOS o iOS.
- Investigacion y experimentacion con cuantizacion: sirve como caso de estudio de como afecta la cuantizacion 4-bit de MLX a un modelo ASR de 2,1 B, comparando con el modelo original en bf16.
- Transcripcion de reuniones o notas de voz en local: con 1,2 GB de pesos, es viable mantenerlo cargado en memoria en un Mac con RAM unificada suficiente para procesar grabaciones de forma puntual.
- Evaluacion comparativa de modelos ASR: util para investigadores que quieran medir el impacto del formato MLX frente a otras implementaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ocupan aproximadamente 1,25 GB en disco; en memoria, el modelo en 4-bit requiere del orden de 1,5-2 GB, mas el overhead de activaciones y del audio de entrada (no cuantificado en la documentacion).
- GPU recomendadas: al ser MLX, esta orientado a Apple Silicon (series M1, M2, M3, M4) con memoria unificada. No esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada, aunque se recomienda 16 GB para margen.
- Opciones de despliegue: MLX con el port en Swift `coscribe-mlx-1`; no es compatible de forma directa con `mlx-audio`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Large (esta version MLX 4-bit) | ~2,1 B | no disponible | Apache-2.0 | Hugging Face (comunidad) | Conversion no oficial, layout Swift |
| Whisper large-v3 (OpenAI) | ~1,55 B | 30 s por ventana | MIT | Amplia, multiples formatos | Estandar de facto en ASR, ecosistema maduro |
| Whisper large-v3-turbo | ~809 M | 30 s por ventana | MIT | Amplia | Version destilada, mas rapida |
| Parakeet / Canary (NVIDIA) | variable | variable | variable | Hugging Face / NGC | Alternativas ASR con buen rendimiento en ingles |

Los datos de rendimiento comparado no estan disponibles para este modelo, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La informacion sobre el modelo base esta incompleta: el campo `base_model` no esta resuelto, por lo que no se puede verificar la revision exacta ni el comportamiento del modelo de origen.
- El layout de tensores esta adaptado a `coscribe-mlx-1` (Swift), no a `mlx-audio`; usarlo con herramientas estandar de MLX Audio probablemente falle.
- No se declaran idiomas soportados, lo que impide evaluar su cobertura multilingue.
- No hay benchmarks publicados, por lo que no se puede estimar la calidad de transcripcion (WER) ni compararla con alternativas.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada: no documentado, pero comun en modelos ASR.
- Adopcion practicamente nula (1 descarga, 0 likes): no hay evidencia de uso en produccion ni reportes de la comunidad.
- La cuantizacion 4-bit puede degradar la precision de transcripcion frente al modelo original en bf16; no se ha publicado ninguna evaluacion al respecto.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del modelo original.
- El repositorio incluye un `manifest.json` con digests de tensores, pero no se ha verificado su integridad de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zahari00/cohere-transcribe-2-2b-mlx-4bit
- Modelo base: no disponible (marcador `UPSTREAM-REPO-TO-FILL-ON-7-DEC` sin resolver)
- Paper: no disponible
- Blog o documentacion oficial de Cohere sobre el modelo: no disponible
- Repositorio `coscribe-mlx-1`: no disponible en la informacion proporcionada
