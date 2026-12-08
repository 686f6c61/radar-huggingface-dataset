# onnx-community/cohere-transcribe-2.0-ONNX

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automatico del habla (ASR) de codigo abierto con 2.000 millones de parametros, desarrollado por Cohere y Cohere Labs. Es el sucesor de `cohere-transcribe-03-2026` y anade marcas de tiempo a nivel de palabra, deteccion automatica del idioma y la posibilidad de generar transcripciones literales o limpias. Ademas funciona como alineador forzado (forced aligner). La version aqui descrita es una conversion a ONNX realizada por la comunidad `onnx-community`, lista para ejecutarse en el navegador mediante Transformers.js.

El modelo emplea una arquitectura encoder-decoder basada en Conformer: un encoder FastConformer (con embeddings posicionales rotatorios, normalizacion QK, SwiGLU y RMSNorm) extrae representaciones acusticas y un decoder Transformer ligero con grouped-query attention genera los tokens. Dos cabezas auxiliares sobre el encoder se encargan de la temporizacion de las palabras.

La relevancia de esta version ONNX radica en que permite desplegar un ASR de 2B parametros directamente en el navegador (WASM/WebGPU) o en Node.js sin infraestructura de GPU dedicada, con cuantizaciones q4 y q4f16. Cubre 14 idiomas, incluido el espanol, y su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basada en Conformer (encoder FastConformer + decoder Transformer con GQA) |
| Parametros totales | 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, q4, q4f16 (ONNX) |
| Idiomas soportados | 14: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, chino mandarin, japones, coreano, vietnamita y arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 12,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue un diseno encoder-decoder. El encoder FastConformer incorpora embeddings posicionales rotatorios, normalizacion QK, activaciones SwiGLU y RMSNorm para extraer representaciones acusticas a partir de un espectrograma log-Mel de la forma de onda de entrada (remuestreada a 16 kHz y convertida a mono si es multicanal). El decoder es un Transformer ligero con grouped-query attention que genera los tokens de transcripcion. Dos cabezas pequenas sobre el encoder predicen la temporizacion de las palabras.

El entrenamiento se realizo desde cero con un objetivo de entropia cruzada supervisada sobre los tokens de salida, complementado con CTC con riesgo de Bayes y entropia cruzada binaria para las dos cabezas de marcas de tiempo. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO. La model card tampoco especifica innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas, con deteccion automatica del idioma o seleccion manual.
- Generacion de marcas de tiempo a nivel de palabra.
- Alineacion forzada (forced alignment) entre audio y transcripcion.
- Dos modos de transcripcion: literal (verbatim, conserva muletillas y repeticiones) y limpia (clean, elimina disfluencias).
- Entrada de audio como fichero o URL, con remuestreo automatico a 16 kHz y conversion a mono.
- Ejecucion en navegador mediante Transformers.js (WASM/WebGPU) y en Node.js.
- Soporte de cuantizacion para reducir requisitos de memoria en entornos con recursos limitados.

## Casos de uso

- Subtitulado automatico de video: las marcas de tiempo a nivel de palabra permiten generar subtitulos sincronizados sin un paso posterior de alineacion, usando el modo limpio para eliminar muletillas.
- Transcripcion de reuniones y notas de voz: con deteccion automatica del idioma, un mismo pipeline puede procesar participantes que hablen espanol, ingles o frances sin configuracion previa.
- Aplicaciones web de dictado sin backend: la version ONNX con cuantizacion q4 se ejecuta en el navegador via Transformers.js, lo que permite transcribir audio localmente sin enviar datos a un servidor.
- Generacion de actas y busquedas sobre audio: el modo literal conserva el contenido exacto de la intervencion, util para registros legales o de compliance donde no deben eliminarse repeticiones.
- Alineacion forzada de transcripciones existentes: dado un texto y su audio, el modelo como forced aligner asigna tiempos a cada palabra para sincronizar locuciones, audiolibros o material de formacion.
- Procesamiento por lotes en servidor: con el modelo original en `transformers` y `device_map="auto"` se puede desplegar en GPU para transcripcion de alto volumen (centros de contacto, archivos de medios).
- Accesibilidad: transcripcion en tiempo real de contenido audiovisual para personas con discapacidad auditiva, con soporte multilingue en una sola instancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo en fp32 ronda los 8 GB de pesos (2B parametros); la cuantizacion q4 reduce el peso a aproximadamente 1,2-1,5 GB y q4f16 a un rango similar con menor precision.
- GPU recomendadas: A100 o H100 para despliegue de alto throughput en fp32; RTX 4090 o RTX 3090 para inferencia en fp32 con holgura.
- GPU de consumo: cabe en tarjetas con 8 GB o mas en fp32; en q4 puede ejecutarse en GPUs con 4-6 GB e incluso en CPU.
- Despliegue: Transformers.js (Node.js y navegador), `transformers` de Python con `device_map="auto"`, y opciones de serving de alto throughput mencionadas en la model card original (no detalladas en la informacion disponible).
- Latencia y throughput: no disponibles. La validacion de la conversion ONNX se realizo en CPU con Node; WASM y WebGPU en navegador no han sido validados segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Marcas de tiempo | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (esta ficha, ONNX) | 2B | 14 | A nivel de palabra | Apache 2.0 | ONNX |
| Cohere Transcribe 2.0 Nano | 450M | 14 (mismas funciones) | A nivel de palabra | Apache 2.0 | No disponible |
| Cohere Transcribe 03-2026 (predecesor) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks para comparar el rendimiento relativo con el modelo Nano ni con el predecesor.

## Limitaciones y advertencias

- La validacion de la conversion ONNX se realizo unicamente en CPU con Node.js; los entornos de navegador (WASM y WebGPU) no han sido validados.
- La normalizacion de alineacion puede diferir de la implementacion en Python para griego politonico.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible; como todo modelo ASR, puede producir transcripciones erroneas en audio con ruido, acentos no representados o vocabulario tecnico.
- La cobertura linguistica se limita a los 14 idiomas listados; otros idiomas no estan soportados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base original y citar adecuadamente a Cohere.
- El repositorio ONNX ocupa 12,6 GB, lo que puede ser un inconveniente para despliegues con almacenamiento limitado; conviene descargar solo la variante de cuantizacion necesaria.
- El modelo base original requiere Python 3.11+ y una version de `transformers` de la rama principal en el momento de la publicacion.

## Enlaces

- Repositorio ONNX en Hugging Face: https://huggingface.co/onnx-community/cohere-transcribe-2.0-ONNX
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
