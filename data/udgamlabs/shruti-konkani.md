# udgamlabs/shruti-konkani

## Resumen

Shruti Konkani es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Udgam Labs, disenado especificamente para transcribir konkani y conversaciones con mezcla de konkani e ingles (code-switching). Forma parte de la familia Shruti, que sigue la filosofia de un modelo pequeno por idioma, y se construye sobre Cactus Whistle (Apache-2.0) a traves de Shruti Hindi, cuyos pesos fueron reentrenados sobre voz en konkani e ingles anadiendo 400 piezas de vocabulario konkani. Con aproximadamente 56 millones de parametros y un fichero de 29,7 MB en cuantizacion de 4 bits, el modelo esta pensado para inferencia totalmente local: telefono, portatil o navegador, sin servidor ni conexion a internet.

El modelo resuelve un problema concreto: la mayoria de sistemas ASR multilingues no cubren idiomas de bajos recursos como el konkani, y los que lo hacen son demasiado grandes para ejecutarse en dispositivo. Shruti Konkani transcribe audio de 16 kHz de cualquier duracion y devuelve konkani en escritura devanagari, manteniendo aproximadamente la mitad de las palabras en ingles en caracteres latinos. En la propia model card se reporta una velocidad de transcripcion unas 12 veces superior al tiempo real en un Samsung Galaxy F62 de 2021 usando 64 MB de memoria.

La relevancia actual del modelo radica en su enfoque de eficiencia extrema y despliegue offline: compite con IndicConformer Konkani (unos 137,7 MB, casi cinco veces mas grande) en conversaciones reales con code-switching, aunque pierde frente a el en los conjuntos de validacion de IndicVoices. Es un modelo de nicho, con un unico rival medido y sin revision por parte de hablantes nativos de konkani, lo que conviene tener presente al evaluarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer (8 capas de encoder + 8 de decoder, anchura 512), basada en Cactus Whistle via Shruti Hindi |
| Parametros totales | Aproximadamente 56M (55.722.313) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta audio de cualquier duracion) |
| Tipos de cuantizacion | 4 bits en pesos y 8 bits en activaciones (fichero .cact); se incluye fichero fp32 sin probar |
| Idiomas soportados | Konkani (devanagari), ingles y mezcla konkani-ingles |
| Licencia | Apache-2.0 (sujeta a los terminos de los datos de entrenamiento) |
| Formato de pesos | .cact (motor Cactus) y .safetensors (fp32) |

## Arquitectura y entrenamiento

Shruti Konkani es un modelo encoder-decoder de tipo transformer con 8 capas en el encoder y 8 en el decoder, anchura 512 y aproximadamente 55,7 millones de parametros. Se construye sobre Cactus Whistle (Apache-2.0), un motor y modelo de reconocimiento del habla de Cactus Compute, a traves de la variante Shruti Hindi de Udgam Labs. El proceso de adaptacion consistio en reentrenar todos los pesos sobre voz en konkani e ingles y anadir 400 piezas de vocabulario especificas del konkani, lo que permite generar texto en escritura devanagari y conservar parte del lexico ingles en caracteres latinos.

Los datos de entrenamiento declarados incluyen ai4bharat/IndicVoices, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. La model card no detalla el numero total de horas ni de tokens de audio, ni si se aplicaron etapas de alineamiento, aumento de datos o ajuste fino supervisado adicionales. El modelo se distribuye principalmente en un fichero cuantizado de 4 bits (pesos) y 8 bits (activaciones) para el motor Cactus, con un fichero fp32 incluido pero no probado por el autor. La innovacion tecnica destacable es la integracion con el runtime Cactus, que ofrece ejecucion nativa y WebAssembly, lo que habilita inferencia en navegador y en dispositivos moviles sin servidor.

## Capacidades

- Transcripcion de voz a texto en konkani con salida en escritura devanagari.
- Manejo de code-switching konkani-ingles: aproximadamente la mitad de las palabras en ingles se mantienen en caracteres latinos.
- Deteccion automatica del idioma de entrada (konkani o ingles) sin configuracion adicional.
- Acepta audio de 16 kHz de cualquier duracion como entrada.
- Inferencia totalmente local y offline: nativa en Mac, Android y navegador mediante WebAssembly.
- Motor optimizado para dispositivos de bajos recursos: unos 64 MB de memoria en un Samsung Galaxy F62.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de conversaciones cotidianas en konkani: el modelo convierte audio de 16 kHz de cualquier duracion en texto devanagari, adecuado para diarios personales o archivos familiares sin conexion.
- Subtitulado local de reuniones con code-switching: al conservar parte del lexico ingles en latin, facilita la lectura de actas donde se mezclan terminos tecnicos en ingles con konkani.
- Aplicaciones moviles de accesibilidad: su tamano de 29,7 MB y su consumo de 64 MB de memoria permiten integrarlo en apps Android para transcripcion en tiempo real sin servidor.
- Herramientas web sin backend: el build WebAssembly del motor Cactus permite ofrecer transcripcion en una pagina web sin enviar audio a ningun servidor, util para entornos con requisitos de privacidad.
- Digitalizacion de archivos orales en konkani: transcripcion por lotes en portatil de grabaciones historicas o entrevistas, con salida en devanagari para su posterior indexacion.
- Asistentes de voz embebidos en dispositivos de bajo consumo: el modelo corre en un telefono de gama media de 2021 a unas 12 veces el tiempo real, lo que habilita dictado offline en entornos sin conectividad.
- Prototipado e investigacion en ASR de bajos recursos: al ser Apache-2.0 y de pequeno tamano, sirve como base para experimentos de ajuste fino en otras lenguas o variantes del konkani.

## Benchmarks y rendimiento

Los resultados publicados en la model card (medidos el 3 de noviembre de 2026, mismos clips y mismo scorer para todos los modelos, Shruti Konkani en su motor on-device sobre un Mac) son los siguientes. La tasa de error de palabras (WER, %, menor es mejor):

| Modelo | Tamano de fichero | IndicVoices valid | DiarBench, ingles en ingles | DiarBench, nativo |
|---|---|---|---|---|
| Shruti Konkani | 29,7 MB | 41,4 | 40,0 | 47,3 |
| IndicConformer Konkani (int8) | 137,7 MB | 33,4 | 47,0 | 37,3 |

DiarBench es un conjunto de conversaciones reales fuera del entrenamiento: 90 turnos de 23 conversaciones, 1.457 palabras de referencia, 278 de ellas en ingles, en 71 turnos. La columna "ingles en ingles" puntua contra referencias que escriben las palabras inglesas en caracteres latinos y solo cuenta las palabras inglesas si estan en letras inglesas; la columna "nativo" puntua contra referencias que escriben esas palabras en devanagari. Segun la model card, en DiarBench con ingles en ingles Shruti Konkani obtiene 40,0 frente a 47,0 de IndicConformer Konkani, mientras que en la columna nativo y en IndicVoices valid IndicConformer Konkani va por delante (37,3 frente a 47,3 y 33,4 frente a 41,4, respectivamente). El autor advierte que IndicVoices valid procede de la misma fuente que los datos de entrenamiento y favorece a su modelo. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 64 MB de memoria en el dispositivo medido (Samsung Galaxy F62); el fichero cuantizado ocupa 29,7 MB. No se especifica VRAM para GPU dedicada.
- GPU recomendadas: no disponibles; el modelo esta disenado para CPU y ejecucion on-device, no para aceleracion en GPU de datacenter.
- Cabe en cualquier GPU de consumo e incluso en telefonos moviles; el autor lo ha medido en un Mac, un Android y Chrome en ese telefono.
- Opciones de despliegue: motor Cactus (nativo y WebAssembly), paquete Python `cactus-compute` (clase `Whistle`), binario `cactus` de linea de comandos y build WASM para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este runtime.
- Latencia y throughput: aproximadamente 12 veces mas rapido que el tiempo real en un Samsung Galaxy F62 de 2021. No se publican cifras de latencia absoluta ni de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER IndicVoices valid | WER DiarBench (ingles en ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shruti Konkani | ~56M | No disponible (audio de cualquier duracion) | 41,4 | 40,0 | Apache-2.0 | Hugging Face, motor Cactus |
| IndicConformer Konkani (int8) | No disponible (fichero de 137,7 MB) | No disponible | 33,4 | 47,0 | No disponible en la informacion proporcionada | Hugging Face (ONNX) |

El unico rival medido por el autor es IndicConformer Konkani, de AI4Bharat, distribuido en ONNX int8. No se dispone de datos de otros modelos ASR para konkani en la informacion proporcionada, por lo que la comparativa se limita a estos dos sistemas.

## Limitaciones y advertencias

- El modelo escribe konkani en devanagari; no genera escritura romi ni kannada.
- Ningun hablante nativo de konkani ha revisado aun la salida del modelo, segun la propia model card.
- En los conjuntos de validacion de IndicVoices y en la columna nativo de DiarBench, IndicConformer Konkani obtiene mejor WER; la ventaja de Shruti Konkani se limita a DiarBench con ingles en ingles.
- Los datos de entrenamiento incluyen audios leidos por voces de IA de bibliotecas marathi, no por hablantes nativos de konkani, lo que puede introducir sesgos de pronunciacion.
- Riesgo de alucinacion y de errores en palabras inglesas: solo aproximadamente la mitad de las palabras en ingles se conservan en caracteres latinos.
- Cobertura limitada a konkani e ingles; otros idiomas requieren sus propios modelos Shruti.
- La licencia del modelo es Apache-2.0, pero los terminos de los datos de entrenamiento (IndicVoices, Vaani, LibriSpeech) pueden imponer restricciones adicionales para uso comercial; conviene revisarlos.
- El paquete Python `cactus-compute` envia conteos de uso anonimos por defecto; debe desactivarse con `CACTUS_TELEMETRY=0` si no se desea telemetria.
- El fichero fp32 incluido no ha sido probado por el autor.
- No se documentan resultados en otros dominios (audio ruidoso, acentos no vistos) ni pruebas de robustez fuera de DiarBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-konkani
- Coleccion de la familia Shruti: https://huggingface.co/collections/udgamlabs/shruti-6ad5f80d9d300685a6249c9b
- Modelo base Shruti Hindi: https://huggingface.co/udgamlabs/Shruti
- Cactus Whistle (Cactus Compute): https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Releases del binario Cactus: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Pagina del modelo en Udgam Labs: https://udgamlabs.com/models/shruti/konkani
- Codigo y ejemplos (documentacion konkani): https://github.com/udgamlabs/shruti/blob/main/docs/konkani.md
- IndicConformer Konkani (ONNX): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-kok-onnx
