# s1lvrn0/parakeet-ultra-ggml

## Resumen

Parakeet Ultra GGML es una conversión al formato ggml del modelo de reconocimiento automático del habla Parakeet Ultra, desarrollado por Moondream como un post-entrenamiento de NVIDIA parakeet-tdt-0.6b-v3. El modelo mantiene la misma arquitectura TDT (Token-and-Duration Transducer), el mismo tokenizador y las mismas 25 lenguas europeas que su base, pero con tasas de error menores. Esta conversión concreta, publicada por el usuario s1lvrn0, lo empaqueta para el runtime Parakeet de whisper.cpp, lo que permite ejecutarlo en CPU y dispositivos móviles sin dependencias de Python.

La relevancia de esta ficha radica en que ofrece inferencia de ASR de calidad en hardware modesto: el archivo ggml cuantizado a q8_0 ocupa unos 669 MB y es un reemplazo directo del fichero v3 de ggml-org/parakeet-GGUF, con el mismo diseño, tamano y velocidad. Ademas, el repositorio incluye binarios del encoder compilados para las NPU de Qualcomm Snapdragon y MediaTek Dimensity, lo que habilita aceleración en telefonos de gama alta.

El modelo resuelve transcripción multilingüe en 25 idiomas europeos con un encoder de aproximadamente 0,6 mil millones de parametros, y su licencia CC-BY-4.0 permite uso comercial con atribución. Es relevante ahora porque combina un modelo base reciente con un ecosistema de despliegue maduro (whisper.cpp) y soporte de NPU móvil, algo poco habitual en ASR open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), encoder + decoder + joint; post-entrenada desde NVIDIA parakeet-tdt-0.6b-v3 |
| Parametros totales | aproximadamente 0,6 mil millones (heredado de parakeet-tdt-0.6b-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 1320 frames (13,2 s) en los binarios NPU; en ggml, ventana gestionada por whisper.cpp |
| Tipos de cuantizacion | q8_0 (matrices grandes) con resto en float32; fp16 en binarios NPU |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt (25 lenguas europeas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ggml binario (`.bin`), QNN context binary (`.bin`), LiteRT/TFLite (`.tflite`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT de NVIDIA parakeet-tdt-0.6b-v3: un encoder que procesa frames de audio, un decoder autorregresivo y una red joint que predice tokens y duraciones. Parakeet Ultra es un post-entrenamiento de ese modelo base, con la misma arquitectura y tokenizador (8.192 de 8.192 piezas verificadas), pero con tasas de error menores segun el autor. No se dispone de detalles sobre el dataset de post-entrenamiento, el numero de tokens ni si se empleo RLHF o DPO; esa informacion no esta disponible en la model card.

La conversión a ggml reutiliza el fichero v3 como plantilla: conserva la cabecera (hiperparametros, filtro mel, ventana, duraciones TDT, vocabulario) y sustituye cada tensor por el de Parakeet Ultra, verificado por nombre y forma, con una correlación mínima de 0,95 respecto a v3. Las matrices grandes se cuantizan a q8_0 y el resto se mantiene en float32. Las puertas LSTM de la red de predicción se reordenan de (i, f, g, o) a (i, f, o, g) para whisper.cpp, y se omite la cabeza de actividad de voz (6 tensores) porque whisper.cpp no la usa. Los binarios NPU son solo el encoder, exportado a ONNX y compilado a QNN (Snapdragon) o convertido con LiteRT Torch 0.10 y compilado con el plugin de MediaTek (Dimensity), en fp16. En MediaTek, la mascara se pasa como tres entradas float (660, 330 y 165 frames) y LayerNorm normaliza por el valor máximo de cada frame para evitar desbordamiento en fp16. No se reentrenó nada.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 lenguas europeas, incluyendo espanol, ingles, aleman, frances, italiano, portugues, ruso, ucraniano y lenguas eslavas, balticas, nordicas y del sureste europeo.
- Transcripción de audio con ventana fija de 13,2 s en los binarios NPU; en ggml, la segmentación la gestiona whisper.cpp.
- Ejecución en CPU sin Python mediante whisper.cpp (v1.9.5 o posterior) con el binario `parakeet-cli`.
- Aceleración en NPU de Qualcomm Snapdragon 8 Elite (SM8750), 8 Gen 2 (SM8550), 8 Elite Gen 5 (SM8850) y 8 Gen 3 (SM8650), con runtime QNN 2.50 o posterior.
- Aceleración en NPU de MediaTek Dimensity 9300/9300+ (MT6989) y 9400/9400+ (MT6991) con LiteRT 2.3.0 y su libreria de despacho MediaTek.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de ASR.
- No es multimodal mas alla del audio de entrada; no procesa vision ni genera audio.

## Casos de uso

- Transcripcion de reuniones y notas de voz en movil: el archivo ggml q8_0 de 669 MB cabe en almacenamiento de telefono y se ejecuta en CPU con whisper.cpp, permitiendo transcribir grabaciones sin conexion en cualquiera de las 25 lenguas soportadas.
- Subtitulado automatico de video en produccion: al ser un reemplazo directo del fichero v3 de ggml-org, se integra en pipelines existentes de whisper.cpp sin cambios de codigo, generando subtitulos en espanol, ingles, aleman, frances, etc.
- Asistentes de voz en dispositivos embebidos: los binarios NPU para Snapdragon y Dimensity permiten ejecutar el encoder en la NPU del telefono (13,2 s de ventana, fp16) y delegar mel y decoder en el fichero ggml, reduciendo consumo y latencia en comparacion con CPU sola.
- Transcripcion de llamadas de atencion al cliente: el modelo cubre las principales lenguas europeas, lo que permite un mismo despliegue para mercados de la UE sin cambiar de modelo por idioma.
- Investigacion en ASR multilingue: al estar bajo CC-BY-4.0 y con pesos abiertos, sirve para evaluar el post-entrenamiento de Moondream frente a la base NVIDIA v3 en las mismas condiciones de hardware.
- Archivado y busqueda de audio en servidores sin GPU: el formato ggml corre en CPU, lo que permite indexar grandes volumenes de audio en infraestructura sin aceleradores, siempre que se acepte la ventana de 13,2 s por segmento en NPU o la segmentacion de whisper.cpp en CPU.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones para personas con discapacidad auditiva en telefonos de gama alta con NPU compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que Parakeet Ultra tiene "tasas de error menores" que parakeet-tdt-0.6b-v3, pero no proporciona cifras de WER, MMLU, HumanEval ni GSM8K (no aplicables a ASR). No se inventan numeros.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el fichero ggml, que corre en CPU; el archivo q8_0 ocupa 668.757.119 bytes (unos 669 MB) en disco y un consumo de RAM del mismo orden.
- GPU recomendadas: no se documenta soporte GPU para el runtime Parakeet de whisper.cpp en la informacion disponible; el modelo esta pensado para CPU y NPU movil.
- Cabe en GPU consumer: no hay datos de despliegue en GPU consumer; el enfasis es CPU y NPU de telefono.
- Opciones de despliegue: whisper.cpp v1.9.5 o posterior con `parakeet-cli`; runtime QNN 2.50 o posterior para los binarios Snapdragon; LiteRT 2.3.0 con plugin MediaTek para los `.tflite` de Dimensity.
- Latencia y throughput estimados: no disponibles. El autor afirma que el fichero ggml tiene "la misma velocidad" que el v3 de ggml-org, pero sin cifras concretas.
- Los binarios NPU son especificos de chip: SM8750, SM8550, SM8850, SM8650, MT6989 y MT6991; no funcionan en otros SoC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet Ultra GGML (este) | ~0,6 B | 13,2 s por ventana en NPU; gestionada por whisper.cpp en ggml | 25 europeos | CC-BY-4.0 | ggml, QNN, TFLite |
| NVIDIA parakeet-tdt-0.6b-v3 | ~0,6 B | no disponible | 25 europeos | CC-BY-4.0 | safetensors (Transformers) |
| Moondream parakeet-ultra | ~0,6 B | no disponible | 25 europeos | CC-BY-4.0 | safetensors |
| OpenAI Whisper (referencia de categoria) | 0,039 B a 1,55 B segun variante | 30 s por ventana | ~99 idiomas | MIT | multiples |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos. Frente a Whisper, Parakeet Ultra cubre menos idiomas pero esta optimizado para lenguas europeas y ofrece despliegue en NPU movil, algo que Whisper no documenta en esta informacion.

## Limitaciones y advertencias

- Solo cubre 25 lenguas europeas; no soporta idiomas fuera de esa lista, a diferencia de Whisper.
- Ventana fija de 13,2 s en los binarios NPU; audios mas largos requieren segmentacion externa.
- Los binarios NPU son especificos de chip y runtime: un archivo SM8750 no funciona en SM8550 ni en MediaTek, y viceversa.
- Los binarios para SM8850 y SM8650 solo se verificaron en telefonos alojados de Qualcomm AI Hub, no en dispositivos fisicos, segun el autor.
- La primera subida de los `.tflite` de MediaTek carecia de la libreria de despacho y "no escribia nada util"; hay que usar la version corregida.
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion, puede generar texto plausible en segmentos con ruido o silencio; no se documentan mitigaciones.
- Sesgos: no se documentan sesgos conocidos por idioma, acento o dominio en la model card.
- Licencia CC-BY-4.0: permite uso comercial con atribucion a Moondream y NVIDIA; el repositorio no esta afiliado ni respaldado por ellos.
- La cabeza de actividad de voz se omite en la conversion ggml, por lo que no hay deteccion de voz integrada en ese fichero.
- No es un modelo de lenguaje general: no sirve para generacion de texto, codigo, matematicas ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/s1lvrn0/parakeet-ultra-ggml
- Modelo base Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo NVIDIA parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Ficheros v3 de referencia ggml-org: https://huggingface.co/ggml-org/parakeet-GGUF
- Proyecto Whiscribe (herramientas NPU): https://github.com/s1lvrn/Whiscribe
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Web de Moondream: https://moondream.ai
