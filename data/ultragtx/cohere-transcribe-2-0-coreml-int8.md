# ultragtx/cohere-transcribe-2.0-coreml-int8

## Resumen

Cohere Transcribe 2.0 CoreML int8 es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0 (2B parámetros) al formato Core ML, compilada para ejecutarse directamente sobre el Apple Neural Engine (ANE) sin necesidad de compilación en el dispositivo. Lo publica el usuario ultragtx, no afiliado a Cohere, y está pensado específicamente para subtitulado en tiempo real en Macs con Apple Silicon. La conversión no modifica la arquitectura del modelo base: mantiene su licencia Apache-2.0 y su cobertura de 14 idiomas.

El valor diferencial de esta ficha es la optimización de despliegue. El encoder se divide en seis fragmentos de 8 capas cada uno (el encoder completo no cabe en el Neural Engine), y el decoder se ofrece en dos variantes, de 16 tokens y de 1 token, sobre una caché KV de 128 posiciones gestionada por el host. Además, el sistema re-reconoce la frase abierta (hasta 12 s) en cada refresco y verifica los tokens del refresco anterior de 16 en 16, en lugar de decodificarlos de nuevo.

Es relevante ahora porque demuestra que un modelo ASR de 2B puede ejecutarse en tiempo real en hardware de consumo Apple con un consumo moderado del Neural Engine (alrededor del 20% por pista en dos pistas de reunión simultáneas), lo que abre la puerta a transcripción local sin GPU dedicada ni servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR basado en encoder-decoder (arquitectura interna del modelo base no detallada en la informacion disponible); exportado a Core ML con encoder dividido en 6 partes de 8 capas y decoder con cache KV de 128 posiciones |
| Parametros totales | 2B (segun el titulo de la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 12 s por refresco; cache KV de 128 posiciones en el decoder |
| Tipos de cuantizacion | Int8 por canal de salida en pesos; computo en fp16 |
| Idiomas soportados | Ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mlmodelc` compilado (Core ML); version equivalente en `.mlpackage` disponible en otro repositorio |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 (tipo de transformer, composicion del dataset o proceso de entrenamiento). Lo que si se documenta es la estructura de la exportacion a Core ML: el encoder se fragmenta en seis submodelos de 8 capas que se ejecutan en orden sobre una ventana de 12 s de audio, porque el encoder completo excede la capacidad del Neural Engine. El decoder se exporta en dos variantes, una de 16 tokens y otra de 1 token, ambas operando sobre una cache KV de 128 posiciones que mantiene el host.

La innovacion tecnica destacable es el esquema de decodificacion incremental para subtitulado en tiempo real: en cada refresco se vuelve a reconocer la frase abierta (hasta 12 s) y se contrastan los tokens del refresco anterior en bloques de 16, evitando decodificarlos de nuevo. Los pesos se cuantizan a int8 por canal de salida con computo en fp16, y el objetivo de despliegue es macOS 14 sobre Apple Silicon. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Subtitulado en tiempo real: re-reconocimiento de la frase abierta con ventana de hasta 12 s y verificacion incremental de tokens en bloques de 16.
- Ejecucion sobre el Apple Neural Engine sin compilacion en el dispositivo (modelos `.mlmodelc` precompilados).
- Procesamiento de multiples pistas de audio simultaneas: la model card reporta dos pistas de reunion subtituladas en tiempo real con un uso del Neural Engine de aproximadamente el 20% por pista.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Subtitulado en directo de reuniones: el modelo re-reconoce la frase abierta cada pocos cientos de milisegundos y verifica los tokens previos en bloques de 16, lo que permite mostrar subtitulos actualizados sin decodificar de nuevo todo el texto. El bajo uso del Neural Engine (20% por pista) permite procesar varias pistas a la vez en un mismo Mac.
- Transcripcion local de reuniones y clases en Mac: al ejecutarse sobre el Neural Engine con modelos precompilados, no requiere GPU dedicada ni conexion a la nube, lo que facilita el cumplimiento de requisitos de privacidad de datos.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en tiempo real en el propio dispositivo, con soporte de 14 idiomas, util en entornos educativos y eventos presenciales.
- Postproduccion de video y podcasts: transcripcion de audio en espanol, ingles, frances, aleman y otros idiomas para generar subtitulos y guiones, aprovechando la ventana de 12 s para segmentar el audio.
- Asistentes de voz y dictado en aplicaciones macOS: integracion del decoder de 1 token (8-10 ms por llamada) para dictado de baja latencia en herramientas nativas de Apple Silicon.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones multilingues en un Mac, con la ventaja de que el modelo base cubre 14 idiomas y la version Core ML mantiene esa cobertura.
- Investigacion en ASR eficiente: el repositorio de GitHub asociado incluye codigo de exportacion, interfaces y mediciones, lo que permite reproducir y comparar el rendimiento del esquema de decodificacion incremental frente a decodificacion completa.

## Benchmarks y rendimiento

La informacion disponible no incluye resultados de benchmarks de calidad (WER, MMLU, etc.). Si se documentan mediciones de velocidad en un M1 Max sobre el Neural Engine:

| Medicion | Valor |
|---|---|
| Encoder (ventana de 12 s) | ~118 ms |
| Llamada al decoder de 16 tokens | 11-15 ms |
| Llamada al decoder de 1 token | 8-10 ms |
| Uso del Neural Engine en dos pistas de reunion en tiempo real | ~20% por pista |
| Primera carga en un Mac (especializacion para el ANE) | ~75 s en M1 Max |
| Cargas posteriores | ~1 s |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (M1 Max medido en la model card); despliegue sobre macOS 14 o superior.
- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta sobre el Neural Engine y la memoria unificada del SoC. El repositorio ocupa 2.1 GB en disco.
- GPU recomendadas: no requiere GPU dedicada; el Apple Neural Engine es el acelerador principal. No hay datos de rendimiento en GPUs NVIDIA o AMD.
- Cabe en hardware de consumo Apple: si, en cualquier Mac con Apple Silicon y macOS 14, segun la model card.
- Opciones de despliegue: Core ML con modelos `.mlmodelc` precompilados; la version `.mlpackage` esta disponible en ultragtx/cohere-transcribe-coreml-ane. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- Latencia y throughput: encoder de 12 s en ~118 ms; decoder de 16 tokens en 11-15 ms; decoder de 1 token en 8-10 ms; dos pistas en tiempo real con ~20% de uso del ANE por pista.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otras conversiones Core ML del mismo modelo en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo base y con la variante `.mlpackage` del mismo autor:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ultragtx/cohere-transcribe-2.0-coreml-int8 | 2B | Ventana de 12 s; cache KV de 128 | `.mlmodelc` compilado | Apache-2.0 | Hugging Face (este repositorio) |
| ultragtx/cohere-transcribe-coreml-ane | 2B | Ventana de 12 s; cache KV de 128 | `.mlpackage` | Apache-2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 | 2B | No disponible | No disponible | Apache-2.0 | Hugging Face |

No hay datos de rendimiento comparativo (WER u otras metricas de calidad) en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de calidad (WER por idioma) en la informacion disponible; no es posible evaluar la precision frente a alternativas.
- La ventana de audio por refresco esta limitada a 12 s, lo que condiciona la segmentacion en frases largas.
- La cache KV del decoder es de 128 posiciones, un limite que puede afectar a segmentos muy largos.
- La primera carga en un Mac tarda aproximadamente 75 s en un M1 Max debido a la especializacion de los modelos para el Neural Engine; las cargas posteriores son de aproximadamente 1 s.
- El modelo esta restringido a macOS 14 sobre Apple Silicon; no se documenta soporte para otras plataformas.
- El proyecto no esta afiliado a Cohere; la calidad de la conversion depende del autor de la exportacion.
- Aunque la licencia es Apache-2.0, conviene verificar los terminos del modelo base CohereLabs/cohere-transcribe-2.0 antes de un uso comercial.
- No se documentan sesgos conocidos ni riesgo de alucinacion especifico para esta conversion; en ASR, los errores tipicos se manifiestan como sustituciones u omisiones de palabras, especialmente en audio con ruido o acentos no cubiertos por el entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ultragtx/cohere-transcribe-2.0-coreml-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante `.mlpackage`: https://huggingface.co/ultragtx/cohere-transcribe-coreml-ane
- Codigo de exportacion, interfaces y mediciones: https://github.com/ultragtx/cohere-transcribe-coreml-ane
