# udgamlabs/shruti-dogri

## Resumen

Shruti Dogri es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, diseñado específicamente para transcribir dogri —una lengua indoaria hablada principalmente en Jammu y Cachemira— y inglés, incluyendo conversaciones con mezcla de ambos idiomas (code-switching). Forma parte de la familia Shruti, que sigue la filosofía de un modelo pequeño por idioma, y se construye sobre Cactus Whistle (Apache-2.0) a través de Shruti Hindi, cuyos pesos fueron reentrenados íntegramente con voz en dogri e inglés, añadiendo 400 piezas de vocabulario propias del dogri.

El modelo tiene aproximadamente 56 millones de parámetros (55.722.313), con una arquitectura encoder-decoder de 8 capas en cada componente y anchura 512. Se distribuye en un archivo de 29,7 MB con pesos cuantizados a 4 bits y activaciones a 8 bits para el motor Cactus, lo que permite ejecución completamente offline en dispositivos móviles, portátiles y navegadores mediante WebAssembly. En un Samsung Galaxy F62 de 2021 transcribe aproximadamente 10 veces más rápido que tiempo real usando 64 MB de memoria.

Su relevancia radica en cubrir una lengua con escasos recursos computacionales con un modelo extremadamente compacto y desplegable en el borde, sin servidor ni conexión. El autor advierte explícitamente que no formula comparaciones ventajosas frente a alternativas mayores y que ningún hablante nativo de dogri ha revisado aún las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (8 capas encoder + 8 capas decoder, anchura 512), basada en Cactus Whistle |
| Parametros totales | ~56M (55.722.313) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de cualquier longitud como entrada) |
| Tipos de cuantizacion | 4 bits pesos / 8 bits activaciones (formato .cact); fp32 en safetensors |
| Idiomas soportados | Dogri (doi), inglés (en) y dogri mezclado con inglés |
| Licencia | Apache-2.0 (modelo); condiciones de los datos de entrenamiento sujetas a sus términos |
| Formato de pesos | .cact (motor Cactus), safetensors (fp32) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder de tipo transformer con 8 capas en el encoder y 8 en el decoder, anchura de 512 y aproximadamente 56 millones de parámetros. Se construye sobre Cactus Whistle (Apache-2.0) pasando por Shruti Hindi: Udgam Labs reentrenó todos los pesos con voz en dogri e inglés y amplió el vocabulario con 400 piezas específicas de dogri. La entrada es audio a 16 kHz de cualquier duración; la salida es texto en dogri escrito en devanagari, manteniendo las palabras inglesas en caracteres latinos cuando el modelo las conserva en inglés.

Los datos de entrenamiento provienen de ai4bharat/IndicVoices y openslr/librispeech_asr, según los tags del repositorio. No se detalla en la información disponible el número exacto de horas ni la composición precisa del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). La innovación principal es la compresión extrema: pesos a 4 bits y activaciones a 8 bits en un archivo de 29,7 MB, con un motor (Cactus) que ofrece ejecución nativa y WebAssembly, permitiendo inferencia offline en teléfonos, portátiles y navegadores.

## Capacidades

- Transcripción de voz a texto en dogri, con salida en escritura devanagari.
- Transcripción de inglés, con salida en caracteres latinos en minúscula cuando mantiene las palabras en inglés.
- Manejo de code-switching dogri-inglés dentro de una misma frase, preservando el script correspondiente a cada palabra.
- Detección automática del idioma de la entrada (dogri o inglés) sin configuración manual.
- Procesamiento de audio de cualquier longitud a 16 kHz.
- Ejecución completamente offline y on-device (nativo y WebAssembly).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de conversaciones cotidianas en dogri en dispositivos móviles: el modelo funciona sin conexión y con 64 MB de memoria, adecuado para aplicaciones de notas de voz o accesibilidad en zonas con conectividad limitada.
- Subtitulado local de contenido audiovisual en dogri: al procesar audio de cualquier longitud y ser ~10 veces más rápido que tiempo real en un teléfono de 2021, permite generar subtítulos en el propio dispositivo.
- Asistentes de voz para hablantes de dogri: la salida en devanagari facilita la integración en interfaces de texto en lengua local.
- Documentación de reuniones o entrevistas con mezcla dogri-inglés: el manejo de code-switching con preservación de script reduce la necesidad de post-edición manual.
- Aplicaciones web de transcripción sin backend: la build WebAssembly permite incrustar el modelo en una página y transcribir en el navegador, como demuestra udgamlabs.com.
- Digitalización de archivos orales en dogri para preservación lingüística: el tamaño reducido y la licencia Apache-2.0 permiten desplegarlo en hardware modesto para proyectos de documentación.
- Prototipado rápido de pipelines ASR multilingües en el borde: al ser un archivo único con motor Apache-2.0, se integra en flujos de investigación sin infraestructura de servidor.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, %, menor es mejor), mismos clips y evaluador para cada modelo; Shruti Dogri medido en su motor on-device sobre un Mac el 3 de noviembre de 2026.

| Modelo | Tamano de archivo | IndicVoices valid | DiarBench, ingles en ingles | DiarBench, nativo |
|---|---|---|---|---|
| Shruti Dogri | 29,7 MB | 43,5 | 34,5 | 37,0 |
| IndicConformer Dogri (int8) | 137,7 MB | 38,5 | 39,7 | 37,4 |

Notas del autor: IndicVoices valid es el split held-out de IndicVoices (hablantes excluidos del entrenamiento y frases bloqueadas), pero de la misma fuente que los datos de entrenamiento, por lo que favorece al modelo. DiarBench es conversación real externa: 24 turnos de 17 conversaciones, 479 palabras de referencia, 40 en inglés, en 16 turnos. Los intervalos de confianza pareados al 95% (Shruti Dogri menos el otro modelo, en puntos de WER) incluyen el 0 en la mayoría de comparaciones de DiarBench, por lo que no muestran ventaja clara en ningún sentido. En LibriSpeech test-clean, Shruti Dogri obtiene 6,1 (Shruti Hindi: 5,95). En silencio, 0 palabras inventadas.

## Requisitos de hardware

- VRAM/memoria estimada: 64 MB de memoria en el dispositivo según el autor (motor Cactus, pesos 4 bits); el archivo pesa 29,7 MB.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y ejecución on-device.
- Cabe en cualquier GPU de consumo e incluso en teléfonos; probado en un Samsung Galaxy F62 (2021), un Mac y Chrome en ese teléfono.
- Opciones de despliegue: motor Cactus (nativo y WebAssembly), paquete Python `cactus-compute` (`from cactus import Whistle`), binario `cactus` de línea de comandos, build wasm para navegador.
- Latencia y throughput: aproximadamente 10 veces más rápido que tiempo real en el Galaxy F62 citado; no se publican cifras adicionales de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER IndicVoices valid | WER DiarBench (nativo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shruti Dogri | ~56M | No disponible (audio de cualquier longitud) | 43,5 | 37,0 | Apache-2.0 | Hugging Face, offline, on-device |
| IndicConformer Dogri (int8) | No disponible | No disponible | 38,5 | 37,4 | No disponible en la informacion | Hugging Face (ONNX int8, 137,7 MB) |
| Shruti Hindi | ~56M (misma familia) | No disponible | No aplica (otro idioma) | No aplica | Apache-2.0 | Hugging Face |

IndicConformer Dogri obtiene mejor WER en IndicVoices valid (38,5 frente a 43,5), mientras que en DiarBench nativo las diferencias no son concluyentes según los intervalos publicados. Shruti Dogri destaca por su tamaño (29,7 MB frente a 137,7 MB) y por su ejecución offline en el dispositivo.

## Limitaciones y advertencias

- El autor declara explícitamente que no formula ninguna afirmación comparativa de superioridad frente a otros modelos.
- IndicConformer Dogri supera a Shruti Dogri en IndicVoices valid (38,5 frente a 43,5); el test de conversación DiarBench tiene solo 24 turnos, insuficiente para conclusiones estadísticas.
- Ningún hablante nativo de dogri ha revisado las salidas del modelo; la calidad lingüística en producción no está validada por lectores humanos.
- Las líneas de ejemplo de la model card fueron leídas por voces sintéticas de bibliotecas hindi, no por hablantes nativos de dogri.
- Riesgo de alucinación: el autor reporta 0 palabras inventadas en silencio, pero no se documentan otras pruebas de robustez ante ruido o audio degradado.
- Solo cubre dogri e inglés; otras lenguas requieren sus propios modelos de la familia Shruti.
- El archivo safetensors en fp32 se incluye pero no ha sido probado por el autor.
- El paquete `cactus-compute` envía recuentos anónimos de uso por defecto; debe configurarse `CACTUS_TELEMETRY=0` para desactivarlo.
- La licencia del modelo es Apache-2.0, pero los términos de los datos de entrenamiento (IndicVoices, LibriSpeech) deben consultarse por separado para uso comercial.
- El rendimiento medido (~10x tiempo real) corresponde a un dispositivo concreto (Galaxy F62, 2021); no se garantiza en hardware inferior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-dogri
- Colección de la familia Shruti: https://huggingface.co/collections/udgamlabs/shruti-6ad5f80d9d300685a6249c9b
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Releases del binario Cactus 4.1.0: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/shruti/dogri
- Código y ejemplos (documentación dogri): https://github.com/udgamlabs/shruti/blob/main/docs/dogri.md
- Modelo comparable IndicConformer Dogri (ONNX int8): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-doi-onnx
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
