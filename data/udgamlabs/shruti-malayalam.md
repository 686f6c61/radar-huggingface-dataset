# udgamlabs/shruti-malayalam

## Resumen

Shruti Malayalam es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Udgam Labs, disenado especificamente para transcribir malayalam y malayalam mezclado con ingles (code-switching) en dispositivos locales sin conexion. Forma parte de la familia Shruti, que cubre diez idiomas indios, y se construye sobre Cactus Whistle (Apache-2.0) a traves de Shruti Hindi, con todos los pesos reentrenados sobre corpus de habla malayalam e ingles con licencias abiertas.

El modelo tiene aproximadamente 56 millones de parametros (55.875.913), con una arquitectura encoder-decoder de 8 capas en cada lado y anchura 512. Se distribuye principalmente en un archivo de 29,7 MB con pesos de 4 bits y activaciones de 8 bits para el motor Cactus, lo que permite ejecutarlo en telefonos moviles, portatiles y navegadores mediante WebAssembly. En un Samsung Galaxy F62 de 2021 transcribe aproximadamente 10 veces mas rapido que tiempo real usando 64 MB de memoria.

Su relevancia radica en la combinacion de tamano reducido, ejecucion totalmente offline y soporte nativo de code-switching malayalam-ingles, un escenario muy comun en la India urbana. El autor advierte explicitamente que no supera a IndicConformer Malayalam ni a SraVaani-1.0 en malayalam leido, y que en conversaciones mas de la mitad de las palabras son erroneas, por lo que debe evaluarse con cautela para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (8 capas encoder + 8 capas decoder, anchura 512) |
| Parametros totales | 55.875.913 (~56M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de cualquier longitud a 16 kHz (no se especifica limite duro) |
| Tipos de cuantizacion | 4 bits pesos / 8 bits activaciones (formato .cact); fp32 en safetensors |
| Idiomas soportados | Malayalam (ml), ingles (en), y mezcla malayalam-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | .cact (motor Cactus) y safetensors (fp32) |

## Arquitectura y entrenamiento

Shruti Malayalam emplea una arquitectura encoder-decoder de tipo transformer con 8 capas en el encoder y 8 en el decoder, anchura 512 y aproximadamente 56M de parametros. Deriva de Cactus Whistle (Apache-2.0) a traves de Shruti Hindi: se reentrenaron todos los pesos sobre habla malayalam e ingles con licencias abiertas y se anadieron 700 piezas de vocabulario malayalam. El modelo acepta audio de 16 kHz de cualquier duracion y produce texto con malayalam en escritura malayalam y palabras inglesas en minusculas latinas cuando las mantiene en ingles.

Los datos de entrenamiento provienen de varios corpus publicos: ai4bharat/IndicVoices, ai4bharat/Kathbath, SPRINGLab/SPRING_INX_Malayalam_R1 y R2, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. No se detalla en la informacion disponible el numero exacto de horas de audio ni la composicion porcentual del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). La innovacion principal es la compresion agresiva a 4 bits con activaciones de 8 bits y el soporte nativo de WebAssembly para ejecucion en navegador sin servidor.

## Capacidades

- Transcripcion de voz a texto en malayalam con salida en escritura malayalam.
- Manejo de code-switching malayalam-ingles: aproximadamente 4 de cada 10 palabras inglesas se mantienen en letras latinas (por ejemplo, "ഒരു cab book ചെയ്തു").
- Deteccion automatica del idioma de entrada (malayalam o ingles).
- Entrada de audio de cualquier duracion a 16 kHz.
- Ejecucion on-device totalmente offline, sin servidor ni conexion a internet.
- Ejecucion en navegador mediante WebAssembly.
- No se documentan capacidades de tool calling, agentes, vision, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de notas de voz en moviles: la aplicacion graba audio y el modelo transcribe en el propio dispositivo con 64 MB de memoria, sin enviar datos a la nube, lo que preserva la privacidad y funciona sin conectividad.
- Subtitulado offline de reuniones o entrevistas en malayalam: al aceptar audio de cualquier duracion, puede procesar grabaciones completas en un portatil y generar transcripciones con las palabras inglesas preservadas en latin.
- Asistentes de voz para hablantes de malayalam con mezcla de ingles: el soporte de code-switching permite transcribir frases como "ഒരു cab book ചെയ്തു" de forma natural para el usuario.
- Aplicaciones web de accesibilidad: mediante el build WebAssembly, se puede integrar la transcripcion en una pagina web sin backend, util para formularios dictados o busqueda por voz.
- Digitalizacion de archivos de audio en entornos con recursos limitados: el tamano de 29,7 MB permite distribuirlo en dispositivos de gama baja o embebidos.
- Preprocesado de datos para pipelines de NLP en malayalam: transcripcion rapida en local para generar corpus o alimentar sistemas posteriores, asumiendo la tasa de error documentada.
- Herramientas de campo sin cobertura: entrevistas o encuestas en zonas rurales donde la conectividad es intermitente y se requiere transcripcion inmediata.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, %, menor es mejor), mismos clips y scorer para todos los modelos, medido el 2 de noviembre de 2026. FLEURS, Kathbath y DiarBench tienen 200 clips o turnos cada uno.

| Modelo | Tamano de archivo | FLEURS (leido) | Kathbath test-unknown (leido) | DiarBench, ingles en ingles (conversacion) | DiarBench, referencia nativa |
|---|---|---|---|---|---|
| Shruti Malayalam | 29,7 MB | 36,0 | 44,9 | 56,8 | 65,4 |
| Whisper tiny | 43,5 MB | 509,4 | no disponible | no disponible | no disponible |

El autor indica que IndicConformer Malayalam y SraVaani-1.0 son mas precisos en malayalam leido y contra la referencia nativa. En conversaciones, contando solo palabras inglesas en letras latinas, Shruti Malayalam tiene menos errores de palabra que IndicConformer Malayalam por clip (56,8 frente a 61,7), pero esa ventaja no se mantiene al remuestrear conversaciones completas (-9,45 a +1,23) ni al ignorar la escritura (-4,48 a +1,50). En Kathbath, el 44,9% de las palabras son erroneas pero solo el 9,0% de los caracteres, debido a la fusion de palabras en malayalam. No se han publicado resultados completos de IndicConformer ni SraVaani-1.0 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 64 MB de memoria en el motor Cactus con cuantizacion 4 bits; el archivo pesa 29,7 MB.
- GPU recomendadas: no requiere GPU; se ejecuta en CPU. El autor lo midio en un Mac, un Android (Samsung Galaxy F62 de 2021) y Chrome en ese telefono.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles de gama baja; no necesita GPU dedicada.
- Opciones de despliegue: motor Cactus (nativo y WebAssembly), paquete Python `cactus-compute`, binario `cactus` de linea de comandos y build `wasm/` para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 10 veces mas rapido que tiempo real en un Samsung Galaxy F62 de 2021.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS (leido) | WER Kathbath | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shruti Malayalam | ~56M | Audio de cualquier duracion | 36,0 | 44,9 | Apache-2.0 | Hugging Face, on-device |
| Whisper tiny | no disponible | 30 s por ventana (tipico) | 509,4 | no disponible | MIT | Hugging Face, ampliamente soportado |
| IndicConformer Malayalam | no disponible en la informacion | no disponible | mas preciso que Shruti segun el autor | no disponible | no disponible | no disponible en la informacion |
| SraVaani-1.0 | no disponible en la informacion | no disponible | mas preciso que Shruti segun el autor | no disponible | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Precisión limitada en conversaciones: mas de la mitad de las palabras son erroneas en DiarBench (56,8% WER contando ingles en latin; 65,4% contra referencia nativa).
- Inferior a IndicConformer Malayalam y SraVaani-1.0 en malayalam leido y contra referencia nativa, segun el propio autor.
- La ventaja frente a IndicConformer en conversaciones no es robusta: desaparece al remuestrear conversaciones completas o al ignorar la escritura.
- Ningun lector nativo de malayalam ha revisado aun la salida del modelo, por lo que pueden existir errores de escritura no detectados.
- El texto generado no es palabra por palabra: une palabras (por ejemplo, ഇപ്പോൾ എത്തും) y comete errores reales (തേങ്ങയിടാൻ transcrito como തേങ്ങയുടെ തന്നെ).
- Los resultados pueden diferir entre el motor nativo y el de navegador (WebAssembly): en el ejemplo, "airport" se mantuvo en latin en el navegador y se translitero en el motor nativo.
- El archivo en fp32 (safetensors) se incluye pero no ha sido probado por el autor.
- El paquete `cactus-compute` envia conteos de uso anonimos por defecto; debe configurarse `CACTUS_TELEMETRY=0` para desactivarlo.
- Solo soporta malayalam e ingles; otros idiomas requieren sus propios modelos Shruti.
- Licencia Apache-2.0 permite uso comercial, pero la precision en conversaciones reales hace recomendable una validacion exhaustiva antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-malayalam
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Pagina del modelo en Udgam Labs: https://udgamlabs.com/models/shruti/malayalam
- Codigo y ejemplos (GitHub): https://github.com/udgamlabs/shruti/blob/main/docs/malayalam.md
- Modelo base Shruti Hindi: https://huggingface.co/udgamlabs/Shruti
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Binarios Cactus 4.1.0: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Shruti Marathi: https://huggingface.co/udgamlabs/shruti-marathi
- Shruti Tamil: https://huggingface.co/udgamlabs/shruti-tamil
- Shruti Bengali: https://huggingface.co/udgamlabs/shruti-bengali
- Shruti Telugu: https://huggingface.co/udgamlabs/shruti-telugu
- Shruti Gujarati: https://huggingface.co/udgamlabs/shruti-gujarati
- Shruti Odia: https://huggingface.co/udgamlabs/shruti-odia
- Shruti Kannada: https://huggingface.co/udgamlabs/shruti-kannada
- Shruti Urdu: https://huggingface.co/udgamlabs/shruti-urdu
- Whisper tiny (comparativa): https://huggingface.co/openai/whisper-tiny
