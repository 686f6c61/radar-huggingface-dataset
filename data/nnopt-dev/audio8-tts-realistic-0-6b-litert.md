# nnopt-dev/Audio8-TTS-Realistic-0.6b-LiteRT

## Resumen

Audio8-TTS-Realistic-0.6b-LiteRT es un port optimizado para dispositivo del modelo de sintesis de voz Audio8-TTS-Realistic-0.6b, publicado originalmente por Edge0. El trabajo de portabilidad y optimizacion lo ha realizado nnopt (job NN-983499), que ha compilado el modelo para la NPU Hexagon HTP v81 del Qualcomm Snapdragon 8 Elite Gen 5 (SM8850), el chip que monta el Samsung Galaxy S26+. El resultado son 18 grafos LiteRT en formato .tflite con pesos int8 y activaciones int16 en las etapas de decodificacion, y fp16 en prefill, LM head y codec.

El modelo resuelve la sintesis texto-a-voz (text-to-speech) ejecutandose integramente en la NPU del telefono, sin depender de la nube. Con aproximadamente 0,6 mil millones de parametros, alcanza un factor de tiempo real (RTF) de 0,449 y un tiempo hasta el primer audio de 2,42 s en el dispositivo verificado, con un consumo de memoria pico de 2.519 MB.

Es relevante porque demuestra que un modelo TTS de calidad realista puede desplegarse en hardware movil de consumo con aceleracion NPU nativa, manteniendo una inteligibilidad muy cercana a la referencia (WER de 4,67 % frente a 4,28 % del modelo original). La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS basado en transformer con codec de audio; arquitectura interna no detallada en la model card) |
| Parametros totales | 0,6 mil millones (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 pesos + int16 activaciones (a16w8) en grafos de decodificacion; fp16 en prefill, LM head y codec |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .tflite (LiteRT), 18 grafos compilados AOT para SM8850; tablas de embedding bf16 en build/stage/ |
| Modelo base | Edge0/Audio8-TTS-Realistic-Air |
| Runtime | LiteRT 2.3.1 con dispatch Qualcomm, QNN 2.50.0 |
| Dispositivo verificado | Samsung Galaxy S26+, Android 16, Snapdragon 8 Elite Gen 5 (SM8850) |
| Tamano del repo | 2,8 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo original de Edge0. Lo que si se documenta es el proceso de portabilidad: nnopt exporto el modelo base a 18 grafos LiteRT compilados ahead-of-time (AOT) para el SoC SM8850, con precision mixta. Las etapas de decodificacion usan cuantizacion a16w8 (pesos int8, activaciones int16), mientras que el prefill, la LM head y el codec de audio (encoder, post-modulo y decodificador en streaming) se mantienen en fp16. Las tablas de embedding se conservan en bf16 en el directorio build/stage/.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base se publico originalmente como Edge0/Audio8-TTS-Realistic-0.6b (ahora redirigido a Edge0/Audio8-TTS-Realistic-Air). La innovacion tecnica destacable es la ejecucion integra en la NPU Hexagon (NPU 100 % segun el informe de verificacion), con la CPU reservada para tokenizador, muestreo y logica de glue. No se emplea decodificacion especulativa.

## Capacidades

- Sintesis de voz realista a partir de texto (text-to-speech), con salida en formato WAV.
- Generacion controlada por semilla (flag --seed) para reproducibilidad.
- Ejecucion integra en NPU del dispositivo, sin conexion a red.
- Soporte de entrada desde fichero de texto (--text-file) y salida a fichero de audio (--out).
- Exportacion de metricas de ejecucion (--metrics) en JSON.
- Inferencia en streaming con decodificador dedicado (streaming decoder).
- No se documentan capacidades de clonacion de voz, control de estilo, tool calling ni agentes.

## Casos de uso

- Lectura de notificaciones y accesibilidad en Android: el modelo puede convertir texto a voz en el propio telefono con un RTF de 0,449, lo que permite sintetizar frases mas rapido que tiempo real y sin latencia de red, adecuado para lectores de pantalla y aplicaciones de accesibilidad.
- Asistentes de voz offline: al ejecutarse en la NPU con 2.519 MB de memoria pico, puede integrarse en asistentes que deban funcionar sin conectividad, manteniendo la privacidad del texto del usuario en el dispositivo.
- Audiolibros y podcasts generados localmente: la capacidad de sintetizar texto largo por fragmentos con un decodificador en streaming permite generar narraciones por lotes en el telefono antes de transferirlas.
- Avisos de navegacion y conduccion: el tiempo hasta el primer audio de 2,42 s y el bajo consumo de NPU lo hacen viable para instrucciones de navegacion, aunque la latencia inicial debe tenerse en cuenta en turnos cortos.
- Prototipado de interfaces conversacionales en movil: desarrolladores pueden desplegar el runner de nnopt via adb y probar el modelo en un Galaxy S26+ real para validar experiencias de voz antes de integrar en una app.
- Investigacion en TTS on-device: sirve como referencia reproducible (REPRO.md, report.html) para comparar estrategias de cuantizacion a16w8 y despliegue en NPU Hexagon frente a ejecucion en CPU o GPU.
- Generacion de contenido de audio en dispositivos de borde: en escenarios donde no se quiere enviar texto a la nube, el modelo permite producir voz en el terminal con licencia Apache 2.0.

## Benchmarks y rendimiento

Resultados verificados por nnopt en un Samsung Galaxy S26+ real (Snapdragon 8 Elite Gen 5, Hexagon HTP v81):

| Metrica | Valor |
|---|---|
| WER (modelo portado) | 4,67 % |
| WER (referencia) | 4,28 % |
| Cambio en WER | +0,4 puntos (umbral maximo +5,0) |
| Tiempo hasta primer audio | 2,42 s |
| Factor de tiempo real (RTF) | 0,449 |
| Latencia | 2,42 s |
| Tiempo de carga | 2,23 s |
| Memoria pico | 2.519 MB |
| Grafos | 18 |
| Uso de NPU | 100 % |
| Decodificacion especulativa | No |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- Dispositivo verificado: Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5 (SM8850), Android 16. El modelo esta compilado AOT especificamente para este SoC.
- Memoria: aproximadamente 2.519 MB pico en el dispositivo; se recomienda disponer de al menos 3 GB libres de almacenamiento para el despliegue.
- NPU: Hexagon HTP v81 obligatoria para los grafos compilados; la CPU se usa solo para tokenizador, muestreo y glue.
- Runtime: LiteRT 2.3.1 con dispatch Qualcomm y QNN 2.50.0 (este ultimo se descarga desde Maven Central mediante fetch.sh).
- Herramientas de host: adb, curl y unzip para el despliegue; el NDK se descarga automaticamente si se reconstruye con build.sh.
- No cabe en GPU de consumo convencional en este formato: los grafos .tflite estan compilados para SM8850 y no son portables a otras plataformas sin recompilacion.
- Opciones de despliegue: runner de nnopt via adb (deploy.sh y run.sh). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: RTF de 0,449 implica sintesis mas rapida que tiempo real una vez iniciada; la latencia inicial es de 2,42 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audio8-TTS-Realistic-0.6b-LiteRT (este) | 0,6 B | No disponible | NPU Hexagon SM8850 (LiteRT) | Apache 2.0 | Hugging Face |
| Edge0/Audio8-TTS-Realistic-Air (base) | 0,6 B | No disponible | Generico (pesos originales) | Apache 2.0 | Hugging Face |
| Otros TTS on-device | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos TTS alternativos comparables, por lo que no es posible establecer una comparativa cuantitativa con otras soluciones.

## Limitaciones y advertencias

- El modelo esta compilado exclusivamente para el Snapdragon 8 Elite Gen 5 (SM8850); no funciona en otros SoCs sin recompilacion AOT.
- La verificacion se realizo en un unico dispositivo (Galaxy S26+); el comportamiento en otros terminales con el mismo chip no esta documentado.
- El WER empeora ligeramente respecto a la referencia (+0,4 puntos), dentro del umbral aceptado pero no identico al modelo original.
- La latencia hasta el primer audio de 2,42 s puede ser excesiva para interacciones conversacionales de turnos muy cortos.
- No se documentan los idiomas soportados; se desconoce si el modelo cubre castellano u otras lenguas.
- No hay informacion sobre sesgos, alucinaciones o fidelidad de pronunciacion en dominios especificos.
- El runtime QNN de Qualcomm se distribuye bajo su propia licencia, distinta de la Apache 2.0 del modelo y del port; debe revisarse antes de uso comercial.
- El modelo base pertenece a Edge0; el port es trabajo de nnopt. Cualquier redistribucion debe respetar los avisos LICENSE y NOTICE incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnopt-dev/Audio8-TTS-Realistic-0.6b-LiteRT
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air
- Carpeta del port SM8850: https://huggingface.co/nnopt-dev/Audio8-TTS-Realistic-0.6b-LiteRT/tree/main/sm8850-npu-a16w8
- Plataforma nnopt: https://nnopt.dev
