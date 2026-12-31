# wysie/parakeet-tdt_ctc-110m-singlish-v1-mlx

## Resumen

Parakeet-TDT-CTC-110M Singlish v1 (MLX) es una conversion al framework MLX del modelo de reconocimiento automatico del habla (ASR) fine-tuneado por Scrya sobre el checkpoint base Parakeet-TDT-CTC-110M de NVIDIA. El modelo transcribe ingles de Singapur (singlish) en Macs con Apple Silicon, manteniendo la precision FP32 del checkpoint original y ambos cabezales de decodificacion (TDT y CTC).

La relevancia de esta version radica en que permite ejecutar inferencia local de ASR en hardware de Apple sin GPU dedicada, mediante la libreria parakeet-mlx. El modelo base fue ajustado con 1.562 horas de audio del National Speech Corpus de IMDA, que incluye conversaciones y frases con nombres, lugares, comidas y marcas locales de Singapur.

Con 114,6 millones de parametros y un tamano de repositorio de 0,5 GB, es un modelo ligero orientado a transcripcion de audio en tiempo real o por lotes en entornos de escritorio, no a despliegues en servidor con aceleradores NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR hibrida con cabezales TDT y CTC (arquitectura base Parakeet) |
| Parametros totales | 114.639.495 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de audio no especificada) |
| Tipos de cuantizacion | Solo FP32 en esta conversion; no se aplico cuantizacion |
| Idiomas soportados | Ingles (variante de Singapur, singlish) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (MLX), configuracion en JSON |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA Parakeet-TDT-CTC-110M, una arquitectura de reconocimiento del habla que combina un encoder con decodificacion TDT (Token-and-Duration Transducer) y un cabezal CTC alternativo. La conversion realizada por wysie para parakeet-mlx cambio los layout de convolucion, mapeo los pesos LSTM, combino los sesgos emparejados de las LSTM y exporto la configuracion a JSON, preservando ambos cabezales, la precision FP32 y el limite TDT de tres tokens por frame de Scrya.

El fine-tuning original de Scrya utilizo 1.562 horas de audio del National Speech Corpus de IMDA, con conversaciones y frases que contienen nombres, lugares, comidas y marcas locales. No se ha realizado entrenamiento adicional ni cuantizacion durante la conversion a MLX. No hay informacion disponible sobre tecnicas especificas de RLHF, DPO o decodificacion especulativa en la documentacion proporcionada.

## Capacidades

- Transcripcion de voz a texto en ingles de Singapur (singlish), con nombres, lugares, comidas y marcas locales.
- Generacion de texto con puntuacion y numeros escritos con letras.
- Decodificacion TDT mediante la CLI de parakeet-mlx (version 0.8.2).
- Acceso programatico al cabezal CTC a traves de `model.ctc_decoder` sobre la salida del encoder en Python.
- Ejecucion local en Apple Silicon mediante MLX, sin GPU dedicada.
- No se documentan capacidades de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones en Singapur: el modelo puede convertir grabaciones de reuniones con terminologia local (nombres, lugares, marcas) a texto puntuado en un Mac con Apple Silicon, sin conexion a servicios en la nube.
- Subtitulado de contenido audiovisual local: util para generar subtitulos de videos con acento y vocabulario singapurense en flujos de postproduccion de escritorio.
- Dictado en aplicaciones de escritorio: integrable via Python (parakeet-mlx) para convertir voz a texto en herramientas de notas o editores en macOS.
- Atencion al cliente en centros de contacto locales: transcripcion por lotes de llamadas grabadas con vocabulario y nombres propios de Singapur, aprovechando las 1.562 horas de entrenamiento especificas del dominio.
- Analisis de entrevistas y estudios cualitativos: transcripcion de audio de campo con hablantes de ingles de Singapur, con salida puntuada y numeros en letras que reduce el postprocesado manual.
- Prototipado de investigacion en ASR: el checkpoint FP32 con ambos cabezales (TDT y CTC) permite comparar decodificadores y experimentar con fine-tuning adicional en entornos MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que solo se probo con un clip sintetico corto en ingles y que no existe un benchmark independiente de tasa de error de palabras (WER) para singlish en esta conversion.

## Requisitos de hardware

- VRAM equivalente: el modelo esta en FP32 con 114,6 millones de parametros; la primera ejecucion descarga aproximadamente 459 MB.
- Hardware: disenado para Macs con Apple Silicon (memoria unificada), sin requerir GPU dedicada.
- GPU NVIDIA: no es el objetivo de esta conversion; para aceleradores NVIDIA se usaria el checkpoint original de NeMo.
- Despliegue: CLI `parakeet-mlx` (version 0.8.2) o Python con la libreria parakeet-mlx; requiere FFmpeg y uv instalados en macOS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| wysie/parakeet-tdt_ctc-110m-singlish-v1-mlx | 114,6 M | No disponible | CC BY 4.0 | Hugging Face (MLX) |
| Scrya/parakeet-tdt_ctc-110m-singlish-v1 | No disponible en la ficha (mismo base de 110 M) | No disponible | CC BY 4.0 | Hugging Face (checkpoint NeMo) |
| nvidia/parakeet-tdt_ctc-110m | 110 M (denominacion del modelo) | No disponible | No disponible | Hugging Face |

La diferencia principal entre las tres versiones es el formato y el ecosistema: la version de wysie es una conversion MLX para Apple Silicon, la de Scrya es el fine-tuning original en formato NeMo y la de NVIDIA es el checkpoint base en ingles general.

## Limitaciones y advertencias

- Puede omitir o reconocer incorrectamente habla en idiomas distintos del ingles de Singapur.
- No existe un benchmark independiente de WER para singlish en esta conversion; la validacion se limito a un clip sintetico.
- Al ser una conversion sin cuantizacion, el modelo ocupa FP32 completo y no se han publicado cifras de latencia o throughput.
- Licencia CC BY 4.0: permite uso comercial pero exige atribucion y citacion segun la model card de Scrya.
- El modelo esta orientado a Apple Silicon con MLX; no es directamente ejecutable en la infraestructura estandar de servidores con GPU NVIDIA sin volver al checkpoint NeMo original.
- Riesgo de alucinacion en transcripcion con audio de baja calidad o ruido, comportamiento habitual en modelos ASR de este tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wysie/parakeet-tdt_ctc-110m-singlish-v1-mlx
- Modelo base fine-tuneado (Scrya): https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1
- Checkpoint NeMo de Scrya: https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1/blob/07cb1a4790e2c5ed574b4a8d6b1fb47f9c8b63fa/nemo/parakeet-tdt-110m-singlish-v1.nemo
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Repositorio parakeet-mlx: https://github.com/senstella/parakeet-mlx
- Metodo de conversion de senstella: https://gist.github.com/senstella/77178bb5d6ec67bf8c54705a5f490bed
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Perfil de Scrya: https://huggingface.co/Scrya
- Perfil de wysie: https://huggingface.co/wysie
- Perfil de NVIDIA: https://huggingface.co/nvidia
